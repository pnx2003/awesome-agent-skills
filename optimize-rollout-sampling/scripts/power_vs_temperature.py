#!/usr/bin/env python3
"""Show why token-local temperature is generally not sequence-level power sampling."""

from __future__ import annotations

import argparse
import json
import math


BASE_TREE = {
    "A→a": (0.5, 0.9),
    "A→b": (0.5, 0.1),
    "B→a": (0.5, 0.5),
    "B→b": (0.5, 0.5),
}


def normalized_power(probabilities: list[float], alpha: float) -> list[float]:
    log_values = [alpha * math.log(probability) for probability in probabilities]
    maximum = max(log_values)
    values = [math.exp(value - maximum) for value in log_values]
    total = sum(values)
    return [value / total for value in values]


def calculate(alpha: float) -> dict[str, object]:
    names = list(BASE_TREE)
    base = [first * second for first, second in BASE_TREE.values()]
    sequence_power = normalized_power(base, alpha)

    root_names = ["A", "B"]
    root = normalized_power([0.5, 0.5], alpha)
    conditional_a = normalized_power([0.9, 0.1], alpha)
    conditional_b = normalized_power([0.5, 0.5], alpha)
    local_temperature = [
        root[root_names.index("A")] * conditional_a[0],
        root[root_names.index("A")] * conditional_a[1],
        root[root_names.index("B")] * conditional_b[0],
        root[root_names.index("B")] * conditional_b[1],
    ]

    total_variation = 0.5 * sum(abs(left - right) for left, right in zip(sequence_power, local_temperature))
    rows = [
        {
            "trajectory": name,
            "base_probability": base[index],
            "sequence_power_probability": sequence_power[index],
            "local_temperature_probability": local_temperature[index],
        }
        for index, name in enumerate(names)
    ]
    return {
        "alpha": alpha,
        "equivalent_local_temperature": 1.0 / alpha,
        "rows": rows,
        "total_variation": total_variation,
        "distributions_differ": not math.isclose(total_variation, 0.0, abs_tol=1e-12),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alpha", type=float, default=2.0, help="positive sequence-power exponent")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    if args.alpha <= 0 or not math.isfinite(args.alpha):
        parser.error("--alpha must be finite and positive")

    result = calculate(args.alpha)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print(f"alpha={args.alpha:g}; local temperature T=1/alpha={1 / args.alpha:g}")
    print("trajectory  base       sequence-power  local-temperature")
    for row in result["rows"]:
        print(
            f"{row['trajectory']:<10}"
            f"{row['base_probability']:>9.6f}   "
            f"{row['sequence_power_probability']:>12.6f}   "
            f"{row['local_temperature_probability']:>15.6f}"
        )
    print(f"total variation distance: {result['total_variation']:.6f}")
    print(
        "Reason: local sampling renormalizes at every prefix, so path-dependent "
        "normalizers do not cancel into the single global sequence normalizer."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
