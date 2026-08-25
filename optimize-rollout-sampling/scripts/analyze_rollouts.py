#!/usr/bin/env python3
"""Analyze grouped LLM/agent rollout JSONL without third-party dependencies.

This script intentionally separates generation coverage, selection quality, diversity,
cost, and reweighting diagnostics. It does not claim that reweighting creates samples.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Callable, Iterable


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSONL path, or - for stdin")
    parser.add_argument("--group-field", default="prompt_id", help="task grouping field")
    parser.add_argument("--k", default="1,2,4,8", help="comma-separated pass@k values")
    parser.add_argument(
        "--power-alpha",
        type=float,
        default=None,
        help="candidate-pool SNIS proxy for q_alpha(tau) proportional to p(tau)^alpha; requires base_logp",
    )
    parser.add_argument(
        "--clip-log-weight",
        type=float,
        default=None,
        help="upper-clip IS log(target/behavior) at this value; biased, reported explicitly",
    )
    parser.add_argument("--bootstrap", type=int, default=1000, help="task bootstrap replicates")
    parser.add_argument("--seed", type=int, default=0, help="bootstrap RNG seed")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    try:
        args.k = sorted({int(item.strip()) for item in args.k.split(",") if item.strip()})
    except ValueError as exc:
        parser.error(f"--k must contain integers: {exc}")
    if not args.k or any(k < 1 for k in args.k):
        parser.error("--k values must be positive")
    if args.power_alpha is not None and args.power_alpha <= 0:
        parser.error("--power-alpha must be positive")
    if args.bootstrap < 0:
        parser.error("--bootstrap must be nonnegative")
    return args


def load_rows(path: str) -> list[dict[str, Any]]:
    handle = sys.stdin if path == "-" else Path(path).open("r", encoding="utf-8")
    rows: list[dict[str, Any]] = []
    try:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"line {line_number}: invalid JSON: {exc}") from exc
            if not isinstance(row, dict):
                raise ValueError(f"line {line_number}: expected a JSON object")
            row["__line__"] = line_number
            rows.append(row)
    finally:
        if handle is not sys.stdin:
            handle.close()
    if not rows:
        raise ValueError("no rollout records found")
    return rows


def finite_number(value: Any) -> float | None:
    if isinstance(value, bool):
        return float(value)
    if isinstance(value, (int, float)):
        result = float(value)
        return result if math.isfinite(result) else None
    return None


def correct_value(row: dict[str, Any]) -> float | None:
    value = row.get("correct")
    if isinstance(value, bool):
        return float(value)
    number = finite_number(value)
    if number is None:
        return None
    return 1.0 if number > 0 else 0.0


def reward_value(row: dict[str, Any]) -> float | None:
    reward = finite_number(row.get("reward"))
    return reward if reward is not None else correct_value(row)


def pass_at_k(n: int, c: int, k: int) -> float | None:
    """Unbiased HumanEval-style estimator; unavailable when n < k."""
    if n < k:
        return None
    if c <= 0:
        return 0.0
    if n - c < k:
        return 1.0
    failure = 1.0
    for denominator in range(n - c + 1, n + 1):
        failure *= 1.0 - k / denominator
    return 1.0 - failure


def bootstrap_interval(values: list[float], replicates: int, rng: random.Random) -> tuple[float, float]:
    if not values:
        return (math.nan, math.nan)
    if len(values) == 1 or replicates == 0:
        return (values[0], values[0])
    n = len(values)
    means = []
    for _ in range(replicates):
        means.append(sum(values[rng.randrange(n)] for _ in range(n)) / n)
    means.sort()
    low = means[max(0, math.floor(0.025 * (replicates - 1)))]
    high = means[min(replicates - 1, math.ceil(0.975 * (replicates - 1)))]
    return (low, high)


def summarize(values: Iterable[float], replicates: int, rng: random.Random) -> dict[str, Any] | None:
    clean = [float(value) for value in values if math.isfinite(float(value))]
    if not clean:
        return None
    low, high = bootstrap_interval(clean, replicates, rng)
    return {
        "mean": sum(clean) / len(clean),
        "ci95": [low, high],
        "groups": len(clean),
    }


def stable_normalized_weights(log_weights: list[float]) -> list[float]:
    maximum = max(log_weights)
    scaled = [math.exp(value - maximum) for value in log_weights]
    total = sum(scaled)
    if not math.isfinite(total) or total <= 0:
        raise ValueError("importance weights could not be normalized")
    return [value / total for value in scaled]


def reweighted_group(
    rows: list[dict[str, Any]],
    log_weight: Callable[[dict[str, Any]], float | None],
    clip: float | None = None,
) -> dict[str, float] | None:
    pairs: list[tuple[float, float]] = []
    clipped = 0
    for row in rows:
        reward = reward_value(row)
        logw = log_weight(row)
        if reward is None or logw is None or not math.isfinite(logw):
            continue
        if clip is not None and logw > clip:
            logw = clip
            clipped += 1
        pairs.append((logw, reward))
    if not pairs:
        return None
    normalized = stable_normalized_weights([pair[0] for pair in pairs])
    estimate = sum(weight * pair[1] for weight, pair in zip(normalized, pairs))
    ess = 1.0 / sum(weight * weight for weight in normalized)
    return {
        "estimate": estimate,
        "ess": ess,
        "ess_fraction": ess / len(pairs),
        "max_normalized_weight": max(normalized),
        "clipping_fraction": clipped / len(pairs),
        "samples": float(len(pairs)),
    }


def trajectory_key(row: dict[str, Any]) -> str | None:
    if row.get("trajectory_hash") is not None:
        return str(row["trajectory_hash"])
    if row.get("trajectory") is None:
        return None
    payload = json.dumps(row["trajectory"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def add_metric(
    output: dict[str, Any],
    name: str,
    values: Iterable[float],
    args: argparse.Namespace,
    rng: random.Random,
) -> None:
    summary = summarize(values, args.bootstrap, rng)
    if summary is not None:
        output[name] = summary


def analyze(rows: list[dict[str, Any]], args: argparse.Namespace) -> dict[str, Any]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        if args.group_field not in row:
            raise ValueError(f"line {row['__line__']}: missing grouping field {args.group_field!r}")
        groups[str(row[args.group_field])].append(row)

    rng = random.Random(args.seed)
    metrics: dict[str, Any] = {}
    warnings: list[str] = []

    group_correct_rates = []
    group_reward_means = []
    oracle_correct = []
    oracle_reward = []
    majority_correct = []
    bon_correct = []
    bon_reward = []
    answer_diversity = []
    trajectory_diversity = []
    tie_groups = 0
    inconsistent_answer_groups = 0

    for group_rows in groups.values():
        correct = [value for row in group_rows if (value := correct_value(row)) is not None]
        rewards = [value for row in group_rows if (value := reward_value(row)) is not None]
        if correct:
            group_correct_rates.append(sum(correct) / len(correct))
            oracle_correct.append(max(correct))
        if rewards:
            group_reward_means.append(sum(rewards) / len(rewards))
            oracle_reward.append(max(rewards))

        answer_rows = [row for row in group_rows if row.get("answer") is not None]
        if answer_rows:
            answers = [str(row["answer"]) for row in answer_rows]
            counts = Counter(answers)
            answer_labels: dict[str, set[float]] = defaultdict(set)
            for row in answer_rows:
                if (label := correct_value(row)) is not None:
                    answer_labels[str(row["answer"])].add(label)
            inconsistent_answer_groups += int(any(len(labels) > 1 for labels in answer_labels.values()))
            max_count = max(counts.values())
            winners = sorted(answer for answer, count in counts.items() if count == max_count)
            tie_groups += int(len(winners) > 1)
            winner = winners[0]
            winner_correct = [
                value
                for row in answer_rows
                if str(row["answer"]) == winner and (value := correct_value(row)) is not None
            ]
            if winner_correct:
                majority_correct.append(sum(winner_correct) / len(winner_correct))
            answer_diversity.append(len(counts) / len(answer_rows))

        scored = [(score, index, row) for index, row in enumerate(group_rows) if (score := finite_number(row.get("score"))) is not None]
        if scored:
            _, _, selected = max(scored, key=lambda item: (item[0], -item[1]))
            selected_correct = correct_value(selected)
            selected_reward = reward_value(selected)
            if selected_correct is not None:
                bon_correct.append(selected_correct)
            if selected_reward is not None:
                bon_reward.append(selected_reward)

        keys = [key for row in group_rows if (key := trajectory_key(row)) is not None]
        if keys:
            trajectory_diversity.append(len(set(keys)) / len(keys))

    add_metric(metrics, "sample_success_rate", group_correct_rates, args, rng)
    add_metric(metrics, "mean_reward", group_reward_means, args, rng)
    add_metric(metrics, "oracle_at_N_success", oracle_correct, args, rng)
    add_metric(metrics, "oracle_at_N_reward", oracle_reward, args, rng)
    add_metric(metrics, "majority_vote_success", majority_correct, args, rng)
    add_metric(metrics, "best_of_N_success", bon_correct, args, rng)
    add_metric(metrics, "best_of_N_reward", bon_reward, args, rng)
    add_metric(metrics, "unique_answer_fraction", answer_diversity, args, rng)
    add_metric(metrics, "unique_trajectory_fraction", trajectory_diversity, args, rng)

    for k in args.k:
        values = []
        for group_rows in groups.values():
            correct = [value for row in group_rows if (value := correct_value(row)) is not None]
            if len(correct) != len(group_rows):
                continue
            estimate = pass_at_k(len(correct), int(sum(correct)), k)
            if estimate is not None:
                values.append(estimate)
        add_metric(metrics, f"pass@{k}", values, args, rng)
        if len(values) < len(groups):
            warnings.append(f"pass@{k} uses {len(values)}/{len(groups)} groups with complete correctness labels and n >= k")

    cost_fields = ["tokens", "model_calls", "verifier_calls", "environment_calls", "wall_time_s"]
    for field in cost_fields:
        totals = []
        for group_rows in groups.values():
            values = [finite_number(row.get(field)) for row in group_rows]
            present = [value for value in values if value is not None]
            if present:
                totals.append(sum(present))
        add_metric(metrics, f"per_group_total_{field}", totals, args, rng)

    is_results = []
    for group_rows in groups.values():
        result = reweighted_group(
            group_rows,
            lambda row: (
                target - behavior
                if (target := finite_number(row.get("target_logp"))) is not None
                and (behavior := finite_number(row.get("behavior_logp"))) is not None
                else None
            ),
            args.clip_log_weight,
        )
        if result is not None:
            is_results.append(result)
    if is_results:
        metrics["importance_sampling"] = {
            "estimator": "self-normalized importance sampling (finite-sample biased)",
            "log_weight_clip": args.clip_log_weight,
        }
        for field in ("estimate", "ess", "ess_fraction", "max_normalized_weight", "clipping_fraction"):
            add_metric(metrics["importance_sampling"], field, [item[field] for item in is_results], args, rng)
        if any(item["ess_fraction"] < 0.1 for item in is_results):
            warnings.append("at least one IS group has ESS below 10% of its usable samples")

    if args.power_alpha is not None:
        power_results = []
        for group_rows in groups.values():
            result = reweighted_group(
                group_rows,
                lambda row: (
                    (args.power_alpha - 1.0) * base
                    if (base := finite_number(row.get("base_logp"))) is not None
                    else None
                ),
            )
            if result is not None:
                power_results.append(result)
        if power_results:
            metrics["power_reweighting"] = {
                "alpha": args.power_alpha,
                "estimator": "candidate-pool SNIS proxy; this does not create independent power samples",
            }
            for field in ("estimate", "ess", "ess_fraction", "max_normalized_weight"):
                add_metric(metrics["power_reweighting"], field, [item[field] for item in power_results], args, rng)
            if any(
                row.get("behavior_logp") is not None
                and row.get("base_logp") is not None
                and abs(float(row["behavior_logp"]) - float(row["base_logp"])) > 1e-6
                for row in rows
                if finite_number(row.get("behavior_logp")) is not None and finite_number(row.get("base_logp")) is not None
            ):
                warnings.append("power reweighting assumes base-distribution candidates, but some behavior_logp values differ from base_logp")
        else:
            warnings.append("--power-alpha was requested but no usable base_logp/reward pairs were found")

    if tie_groups:
        warnings.append(f"majority vote had {tie_groups} tied groups; lexicographically smallest answer was selected")
    if inconsistent_answer_groups:
        warnings.append(
            f"{inconsistent_answer_groups} groups assign conflicting correctness labels to the same canonical answer; audit answer normalization"
        )

    group_sizes = [len(group_rows) for group_rows in groups.values()]
    return {
        "records": len(rows),
        "groups": len(groups),
        "group_size": {
            "min": min(group_sizes),
            "median": statistics.median(group_sizes),
            "max": max(group_sizes),
        },
        "metrics": metrics,
        "warnings": warnings,
    }


def format_number(value: Any) -> str:
    if isinstance(value, float):
        return f"{value:.6g}"
    return str(value)


def print_human(result: dict[str, Any]) -> None:
    size = result["group_size"]
    print(f"records={result['records']} groups={result['groups']} group_size={size['min']}/{size['median']}/{size['max']} (min/median/max)")
    for name, value in result["metrics"].items():
        if isinstance(value, dict) and "mean" in value:
            low, high = value["ci95"]
            print(f"{name}: {format_number(value['mean'])} 95% task-bootstrap CI [{format_number(low)}, {format_number(high)}] groups={value['groups']}")
            continue
        print(f"{name}:")
        for subname, subvalue in value.items():
            if isinstance(subvalue, dict) and "mean" in subvalue:
                low, high = subvalue["ci95"]
                print(f"  {subname}: {format_number(subvalue['mean'])} CI [{format_number(low)}, {format_number(high)}] groups={subvalue['groups']}")
            else:
                print(f"  {subname}: {subvalue}")
    if result["warnings"]:
        print("warnings:")
        for warning in result["warnings"]:
            print(f"  - {warning}")


def main() -> int:
    args = parse_args()
    try:
        result = analyze(load_rows(args.input), args)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        json.dump(result, sys.stdout, ensure_ascii=False, indent=2, sort_keys=True)
        print()
    else:
        print_human(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
