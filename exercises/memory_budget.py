"""Estimate dense state-vector storage without allocating an array."""
import argparse


def statevector_bytes(qubits, precision="complex128"):
    if not isinstance(qubits, int) or qubits < 0:
        raise ValueError("Qubit count must be a nonnegative integer.")
    size = {"complex64": 8, "complex128": 16}
    if precision not in size:
        raise ValueError("Choose complex64 or complex128.")
    return size[precision] * (1 << qubits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qubits", nargs="+", type=int, default=[25, 30, 35, 40])
    parser.add_argument("--precision", choices=["complex64", "complex128"], default="complex128")
    args = parser.parse_args()
    print(f"One dense state vector, {args.precision}; no overhead or allocation.")
    for n in args.qubits:
        if n > 100:
            parser.error("Teaching example accepts at most 100 qubits.")
        try:
            size = statevector_bytes(n, args.precision)
        except ValueError as exc:
            parser.error(str(exc))
        print(f"qubits={n:>3} | bytes={size:,} | GiB={size / 2**30:,.3f}")


if __name__ == "__main__":
    main()
