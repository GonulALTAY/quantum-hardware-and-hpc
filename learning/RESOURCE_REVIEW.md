# Pedagogical and Technical Evaluation of Quantum–HPC Resources

## Scope

This is a preliminary desk-based selection and review. It evaluates the relevance of the published learning objectives, documentation structure and stated prerequisites. It is not a certification, a claim of having delivered external courses, or a formal EVITA review.

| Resource | Pedagogical relevance | Technical review focus |
| --- | --- | --- |
| IBM Quantum–HPC Integration course | Bridges quantum and HPC learner backgrounds. | Prior knowledge of resource management, parallel models and Qiskit; workflow structure; separation of classical and quantum execution. |
| EuroHPC quantum computer overview | Provides real infrastructure context and device comparisons. | Device modality, connectivity, availability and the need to confirm current specifications with the hosting entity. |
| IBM transpilation and backend guides | Moves learners from abstract algorithms toward device-aware experiments. | Native instructions, routing, calibration context and reproducibility of compilation. |
| NERSC job-scheduling documentation | Introduces practical batch computing and resource requests. | Site-specific scheduler configuration, resource limits and job monitoring. |
| PennyLane Lightning documentation | Connects familiar quantum programming with accelerated and distributed simulation. | Dependencies, device requirements, numerical precision, memory costs and MPI communication conditions. |

## Suggested review rubric

Before recommending a technical learning resource for a classroom or training programme, document the following:

| Dimension | Evidence and reviewer questions |
| --- | --- |
| Learning outcomes | Are the intended outcomes concrete and measurable? |
| Prior knowledge | Are both the quantum and classical computing prerequisites explicit? |
| Learning progression | Are theoretical concepts connected to a reproducible practical task? |
| Technical correctness | Are the distinctions between ideal simulation, sampling, noise and physical hardware accurate? |
| Resource feasibility | Does the activity disclose device, memory, software and account requirements? Can a low-resource alternative be used? |
| Reproducibility | Are versions, parameters, seeds, circuit details and expected results recorded? |
| Assessment | Does the assessment require explanation, comparison and interpretation, rather than completion alone? |
| Scientific claims | Are speedup and hardware-performance claims limited to the evidence provided? |
| Usability | Are instructions understandable and consistent with the target audience and platform? |
| Improvement | Are specific gaps, proposed corrections and subsequent validation separately recorded? |

## Applied example: distinguishing simulation and hardware

The independent [measurement exercise](../exercises/README.md) uses an analytically specified two-bit distribution and a classical model of independent readout flips. It deliberately separates sampling variation from a simplified error mechanism. No hardware output is generated.

A learner should be able to predict the expected parity, explain the changes observed with a larger shot count, and state why the model cannot substitute for real QPU calibration or characterize decoherence and gate errors.

The resource-budget exercise requires learners to estimate dense state-vector memory without attempting to allocate it. This is a safe, accessible way to assess whether learners understand why simulation becomes memory intensive.

## Relevance to the EVITA CQF

The materials complement topics in quantum algorithms, quantum–HPC integration and overview of HPC system technologies. The [official CQF](https://www.evitahpc.eu/cqf/) remains the authoritative source for formal learning outcomes and course classification. This portfolio does not claim accredited alignment or expert review approval.
