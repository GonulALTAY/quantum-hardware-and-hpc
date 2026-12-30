# Classical HPC and Quantum Simulation

## Key concepts

| Topic | Learning focus |
| --- | --- |
| CPU and GPU | Distinguish task-level parallelism from throughput-oriented accelerator workloads. |
| Compute node and memory | Identify memory limits, core counts and node boundaries. |
| Shared and distributed memory | Understand when threads share address space and when processes exchange data through communication mechanisms such as MPI. |
| Job scheduling | Request appropriate resources, submit batch jobs and inspect job completion and utilisation. |
| State-vector simulation | Estimate memory requirements before choosing a simulator or requesting resources. |
| Distributed simulation | Identify communication costs and memory-placement constraints; more devices do not automatically eliminate overhead. |

For an ideal dense state-vector simulator, storing n qubits in complex128 precision requires 16 × 2^n bytes for one state vector, before temporary arrays, communication buffers and other overheads.

| Qubits | Minimum state-vector storage (complex128) |
| ---: | ---: |
| 25 | 0.5 GiB |
| 30 | 16 GiB |
| 35 | 512 GiB |
| 40 | 16 TiB |

These are mathematical storage estimates, not measurements of a particular simulator or physical QPU. Tensor-network, stabilizer and other structured simulation methods have different constraints.

## Official learning resources

- [EVITA — Competence and Qualification Framework](https://www.evitahpc.eu/cqf/): HPC competence areas and intended training outcomes.
- [NERSC — Basics of Running Jobs](https://docs.nersc.gov/jobs/): resource requests, job allocations and Slurm scheduling.
- [HPC Carpentry — HPC Workflow Management with Snakemake](https://hpc-carpentry.github.io/hpc-workflows/): workflow organisation and execution on HPC systems.
- [PennyLane Lightning — Simulation backends](https://docs.pennylane.ai/projects/lightning/en/stable/): CPU, GPU, tensor-network and distributed-simulation choices.
- [PennyLane Lightning-GPU installation](https://docs.pennylane.ai/projects/lightning/en/stable/lightning_gpu/installation.html): prerequisites for GPU and MPI execution.

## Evaluation task

Ask learners to estimate state-vector memory before executing a quantum simulation. Compare the estimate with available memory, then explain why real memory consumption may be higher. Record simulator type, precision, qubit count, circuit size, process configuration and measurement method.

Avoid attributing a speedup to hardware or parallelisation unless the workload, precision, software and baseline are comparable. A local execution time alone does not demonstrate HPC scalability.
