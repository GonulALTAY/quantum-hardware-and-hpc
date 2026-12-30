# Independent Teaching Exercises

These examples are newly prepared for this learning portfolio. They are unrelated to the author's original training pipelines or unpublished quantum research.

## Exercise 1 — Finite-shot variation and a simplified readout-error model

The script samples the ideal measurement distribution of the Bell state (|00⟩ + |11⟩)/√2. It then optionally flips each observed bit independently with a user-defined probability p. This is a classical sampling exercise, not a general circuit simulator or a physical QPU noise model.

The expected parity is (1 − 2p)². Learners can compare the ideal parity, analytical noisy parity and empirical estimate and observe how sampling uncertainty changes with the shot count.

```bash
python exercises/measurement_demo.py --shots 100 1000 10000 --flip-probability 0.02 --seed 123
```

Tasks:
- Predict the odd-parity probability before running the exercise.
- Compare p = 0 and p = 0.02 using multiple seeds.
- Explain why an individual estimate can move farther from its expectation even with more shots.
- Distinguish sampling error from the deliberately imposed readout bias.
- Explain why the samples cannot establish physical quantum entanglement or validate real hardware.

## Exercise 2 — State-vector memory budgeting

```bash
python exercises/memory_budget.py --qubits 25 30 35 40
```

Estimate the minimum storage for a single dense state vector in complex128 precision. No large array is allocated. Change to complex64 to investigate the storage implications; reduced precision is not automatically appropriate for every numerical study.

## Verification

Python 3.10 or newer; standard library only. Run from the repository root:

```bash
python -m unittest discover -s tests -v
```

Examples were tested locally; no HPC cluster, physical QPU, quantum account or research data is required. No cluster execution or hardware validation is claimed.
