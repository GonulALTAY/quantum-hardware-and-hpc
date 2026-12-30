# Quantum Hardware: From Circuit to Physical Execution

## Learning objectives

A learner should be able to distinguish a logical circuit from its executable representation, identify the main constraints of a QPU and explain why measurements from a physical device may differ from ideal simulations.

| Concept | Technical meaning | Review question |
| --- | --- | --- |
| Qubit modality | Physical implementation, such as superconducting circuits, trapped ions, neutral atoms or photons. | Does the lesson distinguish the physical system from the abstract qubit model? |
| Native gates and connectivity | Supported instructions and permitted interactions between qubits. | Does the compiled circuit respect the target device's constraints? |
| Coherence and relaxation | Time scales that characterize the loss of quantum information and energy relaxation. | Are the limitations discussed without implying a single time scale determines all circuit outcomes? |
| Gate and measurement errors | Imperfections in operations and readout. | Are error estimates tied to their measurement conditions and calibration date? |
| Compilation and routing | Mapping, decomposition and optimisation of a logical circuit for a specific device. | Are changes in physical layout, depth and two-qubit gate count recorded? |
| Finite shots | Statistical variation from a limited number of repeated measurements. | Is sampling uncertainty separated from systematic device noise? |
| Error mitigation | Techniques that can reduce bias in estimated observables under assumptions. | Are costs, assumptions and limitations reported rather than promising fault tolerance? |

## Official learning resources

- [EuroHPC JU — Our Quantum Computers](https://www.eurohpc-ju.europa.eu/eurohpc-quantum-computers/our-quantum-computers_en): European quantum platforms, modalities, hosting sites and links to hardware access.
- [IBM Quantum — Introduction to transpilation](https://quantum.cloud.ibm.com/docs/en/qiskit/transpile): device-aware circuit mapping and optimisation.
- [IBM Quantum — Represent quantum computers for the transpiler](https://quantum.cloud.ibm.com/docs/en/qiskit/represent-quantum-computers): backend constraints, instruction support and connectivity.
- [IBM Quantum — View backend details](https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/qpu-information): device information and calibration measurements.

Hardware specifications are time-dependent. Consult the actual backend metadata and provider documentation for the run rather than assuming that a public overview identifies the precise allocated device.

## Suggested experiment

Predict the distribution of an elementary two-qubit circuit. Compare analytic probabilities, ideal sampled counts and a simplified classical readout-error model. If authorised hardware access is available, design a separate follow-up in which the compiled circuit and calibration metadata are retained.

The public [teaching exercise](../exercises/README.md) covers the first three stages only. It is not a physical-device benchmark.
