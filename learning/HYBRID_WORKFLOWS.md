# Quantum–HPC Integration

A QPU is typically one component of a larger workflow. Classical resources can prepare data, compile instructions, manage optimisation, collect results and perform statistical analysis. A quantum device executes suitable quantum operations; the entire pipeline must still be measured and evaluated.

## Conceptual workflow

```mermaid
flowchart LR
    A[Classical input preparation] --> B[Encode and compile circuit]
    B --> C[Simulator or authorised QPU execution]
    C --> D[Collect measurement outcomes]
    D --> E[Classical objective and analysis]
    E --> F{Further iterations?}
    F -->|Yes| B
    F -->|No| G[Save results and metadata]
```

The diagram is a generic instructional abstraction, not an implementation diagram of a particular EuroHPC facility.

## Execution considerations

- **Compilation:** use actual supported instructions and connectivity, and measure circuit depth and two-qubit gate changes.
- **Scheduling:** distinguish classical resource allocation from QPU access, queueing and completion.
- **Data movement:** avoid unnecessary transfers of large inputs and record serialization or communication overhead.
- **Resource accounting:** separate classical compute time, job waiting time and provider-defined QPU usage; they are not interchangeable.
- **Experimental control:** compare models with matched inputs, evaluation criteria and appropriate uncertainty measures.
- **Reproducibility:** retain software versions, seeds, shot counts, backend information, circuit compilation settings and results. Physical devices can change between runs, so exact replication is not always possible.
- **Checkpointing:** preserve completed iteration outputs so a failed job can be resumed without silently mixing incompatible experimental conditions.

## Official learning resources

- [IBM Quantum Learning — Integrating Quantum and High-Performance Computing](https://quantum.cloud.ibm.com/learning/en/courses/integrating-quantum-and-high-performance-computing): classical and quantum resources, workflow architecture and examples.
- [IBM Quantum Learning — Course introduction and prerequisites](https://quantum.cloud.ibm.com/learning/en/courses/integrating-quantum-and-high-performance-computing/introduction): preparation in distributed computing, resource management and quantum programming.
- [EuroHPC JU — European quantum computing infrastructure](https://www.eurohpc-ju.europa.eu/eurohpc-quantum-computers/our-quantum-computers_en): device modalities and integration with hosting supercomputers.

## Proposed benchmark design

1. Define a small, reproducible circuit and a scientifically relevant observable.
2. Establish a classical or ideal-simulator reference.
3. Vary one factor at a time, such as shots or circuit depth.
4. Record both outcome uncertainty and resource-use information.
5. If physical hardware access is authorised, document the target device, compiled circuit and calibration information; compare results only under appropriately matched conditions.
6. Interpret deviations and report limitations without claiming a computational advantage unless supported by an adequate baseline and workload.

This is a learning-oriented design template. It does not disclose or reproduce the portfolio author's unpublished experiments.
