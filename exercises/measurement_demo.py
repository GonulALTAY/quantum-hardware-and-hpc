"""Educational sampling of an ideal Bell measurement with classical readout flips."""
import argparse
import math
import random


def simulate(shots, flip_probability, seed):
    if shots < 1 or not 0 <= flip_probability <= 1:
        raise ValueError("Provide positive shots and a flip probability between 0 and 1.")
    rng = random.Random(seed)
    counts = {"00": 0, "01": 0, "10": 0, "11": 0}
    for _ in range(shots):
        bit = rng.randrange(2)
        first = bit ^ int(rng.random() < flip_probability)
        second = bit ^ int(rng.random() < flip_probability)
        counts[f"{first}{second}"] += 1
    parity = (counts["00"] + counts["11"] - counts["01"] - counts["10"]) / shots
    expected = (1 - 2 * flip_probability) ** 2
    # Known-model standard deviation of a sample mean; not an estimated hardware error bar.
    model_se = math.sqrt(max(0.0, 1 - expected**2) / shots)
    return counts, parity, expected, model_se


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shots", nargs="+", type=int, default=[100, 1000, 10000])
    parser.add_argument("--flip-probability", type=float, default=0.02)
    parser.add_argument("--seed", type=int, default=123)
    args = parser.parse_args()
    print("Classical sampling demonstration; no physical QPU execution.")
    for i, shots in enumerate(args.shots):
        try:
            counts, parity, expected, se = simulate(shots, args.flip_probability, args.seed + i)
        except ValueError as exc:
            parser.error(str(exc))
        print(f"shots={shots:>6} seed={args.seed+i} counts={counts} "
              f"parity={parity:.4f} model_expected={expected:.4f} model_se={se:.4f}")


if __name__ == "__main__":
    main()
