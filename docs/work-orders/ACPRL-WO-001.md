# PROJECT ALCUBIERRE

## Autonomous Computational Physics Research Laboratory (ACPRL)

### Master Engineering Work Order

Document Control | Details

Work Order ID | ACPRL-WO-001

Version | 1.0

Status | Ready for implementation planning

Priority | High

Project Owner | Bruce Wilkins

Engineering Classification | Autonomous AI and Computational Physics

Date Issued | December 19, 2026

Target Implementation | 12–16 weeks

Deployment Environment | Local Apple Silicon M4, 48 GB unified memory

Primary LLM | Qwen3.8 via Ollama

Architecture | Autonomous multi-agent scientific research platform

---

# 1. Executive Directive
Design, develop, test and deploy an autonomous computational physics research laboratory capable of investigating warp drive physics, spacetime engineering and related mathematical problems within the established framework of general relativity.

The system SHALL NOT be implemented as a conversational AI chatbot.

It SHALL operate as an autonomous scientific research organization composed of specialized AI agents, deterministic mathematical engines, numerical simulation frameworks, scientific knowledge repositories, verification mechanisms and computational resource management services.

The laboratory SHALL independently generate hypotheses, design experiments, execute mathematical calculations, analyze results, challenge findings and refine research strategies.

The system SHALL accumulate scientific knowledge across research sessions and continuously improve its research strategies through persistent experimental memory.

The laboratory's governing principle SHALL be:

**AI proposes. Mathematics verifies. Simulation tests. Independent review challenges. Evidence determines the conclusion.**

---

# 2. Project Objectives

## 2.1 Primary Objective
Determine whether autonomous AI-assisted computational research can identify previously overlooked mathematical relationships, spacetime geometries, energy optimizations or physical constraints relevant to warp drive physics.

## 2.2 Secondary Objectives

1. Reproduce established warp drive research.
2. Automate symbolic general relativity calculations.
3. Investigate alternative spacetime metric families.
4. Optimize warp bubble geometry and energy distributions.
5. Investigate negative energy requirements.
6. Explore positive-energy subluminal configurations.
7. Investigate spacetime perturbations and stability.
8. Evaluate causality and horizon formation.
9. Discover mathematical bounds and potential theorems.
10. Produce reproducible scientific findings.
11. Develop a reusable autonomous computational science platform.
12. Minimize dependence on human intervention during routine research operations.

## 2.3 Measurable Success Criteria

KPI | Initial Research Target

Specialized AI agents | 16

Candidate configurations screened | 1,000,000

Detailed reduced-domain numerical experiments | 1,000

Scientific publications indexed | 500

Established physics benchmarks reproduced | 10

Significant findings independently verified | 100%

Accepted experiments with reproducibility manifests | 100%

Unsupported scientific claims accepted | 0

Duplicate experiments without justification | Less than 1%

Continuous autonomous endurance test | 72 hours

Recovery from orchestrator interruption | Within 5 minutes

Paid external LLM dependency | None

Maximum research autonomy | Level 5
Research volume targets SHALL be recalibrated after hardware benchmarking. Scientific accuracy SHALL take precedence over throughput.

---

# 3. Scope and Non-Goals

## 3.1 In Scope

- General relativity.
- Einstein field equations.
- Differential geometry.
- Tensor calculus.
- Warp drive metrics.
- Spacetime curvature.
- Stress-energy tensors.
- Energy conditions.
- Numerical relativity.
- Physics-informed neural networks.
- Evolutionary optimization.
- Reinforcement learning.
- Mathematical theorem discovery.
- Formal proof verification.
- Scientific literature retrieval.
- Retrieval-augmented generation.
- Scientific knowledge graphs.
- Autonomous experiment management.
- Scientific visualization.
- Research publication preparation.

## 3.2 Explicit Non-Goals
The laboratory SHALL NOT:

- Claim to circumvent established physical laws.
- Assume faster-than-light propulsion is physically achievable.
- Treat mathematical consistency as proof of physical realizability.
- Fabricate scientific references or experimental results.
- Represent AI-generated hypotheses as established facts.
- Conduct physical experiments involving hazardous materials.
- Automatically publish scientific discoveries without human approval.
- Modify its own scientific acceptance criteria without authorization.
- Modify its own security controls.
- Require paid cloud-based LLM services.
- Assume that full-scale numerical relativity simulations are feasible on the initial hardware.

---

# 4. Scientific Research Programs
Each research program SHALL have an independent backlog, hypothesis registry, experiment history, scientific objectives, resource allocation and acceptance criteria.

ID | Research Program | Objective

RP-001 | Alcubierre Baseline | Reproduce the original metric and established findings

RP-002 | Negative Energy | Quantify energy-condition violations

RP-003 | Warp Bubble Geometry | Discover alternative bubble configurations

RP-004 | Energy Optimization | Reduce energy requirements under comparable constraints

RP-005 | Positive-Energy Configurations | Investigate subluminal physically admissible solutions

RP-006 | Spacetime Stability | Analyze perturbations and dynamical stability

RP-007 | Causality | Investigate horizons and causal structure

RP-008 | Quantum Constraints | Evaluate applicable quantum energy inequalities

RP-009 | Metric Discovery | Explore previously undocumented metric families

RP-010 | Mathematical Discovery | Discover bounds, relationships and potential theorems

RP-011 | Matter Models | Investigate physically plausible stress-energy sources

RP-012 | Hybrid Geometries | Investigate combinations of existing metric families
RP-001 SHALL be completed before unrestricted autonomous metric discovery is enabled.

---

# 5. Infrastructure Requirements

## 5.1 Hardware
The initial system SHALL operate entirely on the following hardware:

- Apple Silicon M4 processor.
- 48 GB unified memory.
- macOS.
- Apple Metal GPU acceleration.
- Local SSD storage.
- Internet access for approved scientific literature retrieval.
No cloud infrastructure SHALL be required for normal operation.

## 5.2 Local Model Infrastructure
Use Ollama as the local inference server.

Primary model family:

```
Qwen3.8
```
Preferred initial configuration, subject to availability and benchmarking:

```
qwen3.8:27b
```
The model identifier SHALL be externally configurable.

Example configuration:

```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3.8:27b
OLLAMA_NUM_CTX=16384
OLLAMA_NUM_PARALLEL=1
MAX_CONCURRENT_LLM_REQUESTS=1
```
Phase 0 SHALL verify:

- Actual model availability.
- Quantization format.
- Memory consumption.
- Prompt processing performance.
- Token generation performance.
- Structured output reliability.
- Tool-calling capability.
- Reasoning performance.
- Context-window requirements.
If the preferred model is unavailable or unsuitable, the system SHALL support substitution with another compatible local Qwen model without architectural changes.

## 5.3 Shared Model Architecture
All agents SHALL share the same local inference service.

Do not instantiate a separate model for every agent.

Agent specialization SHALL be achieved through:

- Role-specific system instructions.
- Dedicated tool permissions.
- Research context.
- Structured output contracts.
- Independent agent state.
- Configurable reasoning budgets.
- Research-specific retrieval.
- Agent-specific evaluation criteria.

---

# 6. Technology Stack

Layer | Technology

Programming language | Python 3.12 or compatible supported version

LLM inference | Ollama

Primary model | Qwen3.8

Agent orchestration | LangGraph

API framework | FastAPI

Data validation | Pydantic

Database | PostgreSQL

Vector retrieval | pgvector

Task queue | Redis Streams

Knowledge graph | PostgreSQL graph-oriented relational schema

Symbolic mathematics | SymPy

General relativity | EinsteinPy

Numerical computing | NumPy, SciPy

Machine learning | PyTorch

Apple GPU acceleration | PyTorch MPS, MLX

PINNs | PyTorch-based custom framework

Evolutionary optimization | DEAP, pymoo

Reinforcement learning | Gymnasium, Stable-Baselines3

Formal verification | Lean 4, Mathlib

Experiment tracking | MLflow

Agent observability | Langfuse

Distributed tracing | OpenTelemetry

Metrics | Prometheus

Operational visualization | Grafana

Frontend | React, TypeScript, Vite

Scientific visualization | Plotly

Testing | pytest, Hypothesis

Dependency management | uv

Database migrations | Alembic

Source control | Git

CI/CD | GitHub Actions

Local deployment | Native macOS services and Docker Compose
Dependencies SHALL be pinned using lockfiles.

CPU execution SHALL remain available when Apple GPU acceleration is unsupported or produces unacceptable numerical accuracy.

---

# 7. High-Level System Architecture

```
HUMAN RESEARCH DIRECTOR
            |
    Research Command Center
            |
       FastAPI Gateway
            |
  LangGraph Research Orchestrator
            |
  +---------+---------+
  |         |         |
Research  Scientific  Verification
 Agents     Agents      Agents
  |         |         |
  +---------+---------+
            |
     Local Model Gateway
            |
     Ollama / Qwen3.8

-----------------------------------
   SCIENTIFIC EXECUTION LAYER
-----------------------------------

  Symbolic Mathematics Engine
  General Relativity Engine
  Numerical Simulation Engine
  PINN Training Engine
  Evolutionary Optimization Engine
  Reinforcement Learning Engine
  Formal Verification Engine

-----------------------------------
   SCIENTIFIC VALIDATION LAYER
-----------------------------------

  Constraint Evaluation Engine
  Independent Verification Engine
  Scientific Red Team
  Reproducibility Auditor
  Scientific Ranking Engine

-----------------------------------
   PERSISTENT RESEARCH LAYER
-----------------------------------

  PostgreSQL / pgvector
  Scientific Knowledge Graph
  Hypothesis Registry
  Experiment Registry
  Metric Registry
  Scientific Evidence Registry
  Mathematical Proof Repository
  Scientific Artifact Storage

-----------------------------------
   LABORATORY OPERATIONS LAYER
-----------------------------------

  Resource Manager
  Task Scheduler
  Recovery Manager
  OpenTelemetry
  Langfuse
  MLflow
  Prometheus / Grafana
```

---

# 8. Scientific Agent Roster
All agents SHALL initially use Qwen3.8 through the shared Ollama model gateway.

High-reasoning profiles SHALL receive larger reasoning budgets and more extensive verification workflows. Standard profiles SHALL use smaller context and output budgets to conserve computational resources.

These profiles are application-level configurations and SHALL NOT assume unsupported model-specific reasoning controls.

ID | Agent | Reasoning Profile | Primary Responsibility | Scientific Tools

AG-001 | Research Director | High | Research strategy and resource allocation | Knowledge graph, experiment registry

AG-002 | Swarm Orchestrator | Standard | Workflow coordination and task scheduling | LangGraph, Redis

AG-003 | Literature Scout | Standard | Scientific literature discovery | arXiv, Crossref, OpenAlex

AG-004 | Knowledge Curator | Standard | Scientific knowledge organization | pgvector, PostgreSQL

AG-005 | Theoretical Physicist | High | Generate mathematical hypotheses | SymPy, research retrieval

AG-006 | Metric Generator | High | Generate candidate spacetime metrics | SymPy, EinsteinPy

AG-007 | Constraint Checker | High | Evaluate physical and mathematical constraints | Deterministic constraint engine

AG-008 | Symbolic Mathematics Agent | High | Derive tensors and field equations | SymPy, EinsteinPy

AG-009 | PINN Researcher | High | Design physics-informed neural networks | PyTorch, MPS

AG-010 | Numerical Relativity Agent | Standard | Configure and execute simulations | NumPy, SciPy

AG-011 | Evolutionary Optimizer | Standard | Optimize metric parameters | DEAP, pymoo

AG-012 | RL Stability Analyst | High | Investigate perturbations and stability | Gymnasium, Stable-Baselines3

AG-013 | Theorem Discovery Agent | High | Discover and formalize mathematical proofs | Lean 4, Mathlib

AG-014 | Scientific Red Team | High | Attempt to invalidate scientific findings | Independent scientific tools

AG-015 | Reproducibility Auditor | High | Independently reproduce results | Isolated experiment runner

AG-016 | Scientific Report Writer | Standard | Produce evidence-backed scientific reports | Evidence registry, reporting tools

## 8.1 Agent Input and Output Contracts

Agent | Inputs | Required Outputs

Research Director | Research history, resource availability | Prioritized research campaign

Orchestrator | Campaign, task dependencies | Executable workflow

Literature Scout | Research questions | Verified publication metadata and excerpts

Knowledge Curator | Papers, experiments, proofs | Structured knowledge records

Theoretical Physicist | Research gaps, prior findings | Testable hypotheses

Metric Generator | Hypothesis, physical constraints | Structured metric specification

Constraint Checker | Metric, stress-energy tensor | Constraint evaluation report

Symbolic Mathematics Agent | Metric specification | Reproducible tensor derivations

PINN Researcher | PDEs, boundary conditions | Training configuration and residual analysis

Numerical Relativity Agent | Metric, simulation parameters | Numerical results and convergence data

Evolutionary Optimizer | Parameter space, objective functions | Ranked candidate population

RL Stability Analyst | Validated dynamical environment | Stability investigation results

Theorem Discovery Agent | Mathematical conjecture | Proof artifact or unresolved proof status

Scientific Red Team | Candidate finding | Counterexamples, objections and review

Reproducibility Auditor | Experiment manifest | Independent reproduction report

Report Writer | Approved scientific evidence | Research report with provenance
Agents SHALL exchange structured data rather than unrestricted conversational messages.

---

# 9. Agent Communication Protocol
Implement a versioned internal Agent Communication Protocol.

All messages SHALL include:

```
message_id
correlation_id
schema_version
research_program_id
hypothesis_id
experiment_id
sender_agent_id
recipient_agent_id
message_type
priority
timestamp
payload
artifact_references
evidence_references
execution_budget
retry_count
idempotency_key
trace_id
```
Supported message types SHALL include:

- RESEARCH_TASK
- HYPOTHESIS_PROPOSED
- METRIC_GENERATED
- DERIVATION_COMPLETED
- CONSTRAINT_CHECK_COMPLETED
- SIMULATION_REQUESTED
- SIMULATION_COMPLETED
- OPTIMIZATION_COMPLETED
- PROOF_REQUESTED
- PROOF_VERIFIED
- REVIEW_REQUESTED
- REVIEW_REJECTED
- REPRODUCTION_COMPLETED
- DISCOVERY_CANDIDATE
- HUMAN_APPROVAL_REQUIRED
- RESOURCE_LIMIT_REACHED
- TASK_FAILED
- TASK_RETRY
- RESEARCH_CAMPAIGN_COMPLETED
Use Redis Streams for asynchronous task delivery and PostgreSQL for authoritative workflow state.

Implement at-least-once delivery with idempotent consumers.

The orchestrator SHALL use persistent checkpoints to recover interrupted workflows.

---

# 10. Autonomous Scientific Research Workflow
Implement the following LangGraph research lifecycle:

```
INITIALIZE_CAMPAIGN
        |
RETRIEVE_SCIENTIFIC_KNOWLEDGE
        |
IDENTIFY_RESEARCH_GAP
        |
GENERATE_HYPOTHESIS
        |
CHECK_HYPOTHESIS_NOVELTY
        |
GENERATE_CANDIDATE_METRICS
        |
SYMBOLIC_DERIVATION
        |
PHYSICAL_CONSTRAINT_SCREENING
        |
MULTI_FIDELITY_EVALUATION
        |
NUMERICAL_SIMULATION
        |
PARAMETER_OPTIMIZATION
        |
STABILITY_ANALYSIS
        |
INDEPENDENT_VERIFICATION
        |
SCIENTIFIC_RED_TEAM
        |
REPRODUCIBILITY_AUDIT
        |
SCIENTIFIC_RANKING
        |
HUMAN_REVIEW_IF_REQUIRED
        |
UPDATE_RESEARCH_KNOWLEDGE
        |
GENERATE_NEXT_HYPOTHESIS
```
Rejected candidates SHALL be retained with their rejection reasons.

The system SHALL support alternative workflows for theorem discovery, literature analysis and reproduction of published research.

Not every research task requires every pipeline stage.

---

# 11. Scientific Mathematics Engine

## 11.1 Metric Representation
Candidate metrics SHALL use a structured representation containing:

- Coordinate system.
- Coordinate domain.
- Metric tensor.
- Metric signature.
- Units and normalization.
- Metric parameters.
- Parameter bounds.
- Boundary conditions.
- Differentiability requirements.
- Physical assumptions.
- Matter model assumptions.
- Source references.
Use a restricted mathematical expression grammar.

Do not directly evaluate unrestricted LLM-generated Python expressions.

## 11.2 Required Tensor Calculations
Implement deterministic calculations for:

1. Metric determinant.
2. Inverse metric tensor.
3. Christoffel symbols.
4. Riemann curvature tensor.
5. Ricci curvature tensor.
6. Ricci scalar.
7. Einstein tensor.
8. Stress-energy tensor.
9. Kretschmann scalar.
10. Extrinsic curvature where applicable.
11. Geodesic equations.
12. Covariant conservation residuals.
Support explicit conventions for:

- Metric signature.
- Riemann tensor sign.
- Cosmological constant.
- Geometrized units.
- Physical constants.
- Index ordering.
Every derivation SHALL record these conventions.

## 11.3 Einstein Field Equations
Implement calculations using:

```
Gμν + Λgμν = (8πG/c⁴)Tμν
```
The system SHALL distinguish between:

- Deriving a stress-energy tensor from a prescribed metric.
- Solving field equations for an independently specified matter model.
- Establishing physical realizability of the matter model.
These SHALL be represented as separate scientific validation stages.

A metric SHALL NOT be classified as physically realizable solely because its corresponding stress-energy tensor can be calculated.

---

# 12. Physical Constraint Evaluation Engine
Implement deterministic evaluators for the following:

Constraint | Evaluation

Metric symmetry | Verify symmetric metric tensor

Metric invertibility | Evaluate determinant and inverse

Lorentzian signature | Verify appropriate eigenvalue structure

Differentiability | Evaluate required smoothness

Null Energy Condition | Evaluate relevant null-vector contractions

Weak Energy Condition | Evaluate timelike-observer energy density

Strong Energy Condition | Evaluate trace-adjusted stress-energy contractions

Dominant Energy Condition | Evaluate causal energy flux

Conservation | Evaluate covariant stress-energy conservation

Boundary behavior | Evaluate asymptotic and specified boundary conditions

Curvature singularities | Evaluate invariants and coordinate behavior

Causality | Investigate causal curves and applicable global properties

Horizons | Investigate relevant horizon conditions

Matter compatibility | Evaluate specified matter-model equations

Stability | Evaluate perturbation behavior using justified methods

Quantum constraints | Evaluate applicable quantum inequalities and assumptions
Constraint results SHALL support:

```
PASS
FAIL
INCONCLUSIVE
NOT_APPLICABLE
NOT_EVALUATED
```
A finite numerical sampling of observers or spacetime points SHALL NOT be treated as a universal proof of an energy condition.

A local calculation SHALL NOT be treated as proof of global causality.

Candidates that violate energy conditions MAY remain eligible for theoretical research, provided the violations are explicitly documented.

Physically inadmissible candidates SHALL NOT be promoted as physically viable propulsion solutions.

---

# 13. Multi-Fidelity Computational Research Engine
The system SHALL NOT invoke the LLM for every candidate configuration.

AI agents SHALL generate parameterized metric families, mathematical search spaces, optimization strategies and executable experiment specifications.

Deterministic workers SHALL perform high-volume evaluations.

## 13.1 Evaluation Funnel

Tier | Evaluation Method | Initial Target

Tier 0 | Schema and mathematical validity | 1,000,000

Tier 1 | Fast analytical and reduced-order screening | Up to 1,000,000

Tier 2 | Detailed tensor and constraint evaluation | 50,000

Tier 3 | Reduced-domain numerical simulation | 1,000

Tier 4 | Independent numerical verification | 100

Tier 5 | Formal analysis and adversarial review | 10–25
These targets SHALL be adjusted using measured computational throughput.

## 13.2 Optimization Requirements
Implement multi-objective optimization supporting:

- Integrated negative energy.
- Total energy under explicitly defined measures.
- Peak energy density.
- Energy-condition violation magnitude.
- Curvature magnitude.
- Bubble geometry.
- Bubble wall thickness.
- Specified velocity.
- Numerical stability.
- Constraint residuals.
Use Pareto-front optimization rather than relying exclusively on a single weighted objective.

Comparisons SHALL control for physical dimensions, velocity, coordinate conventions, boundary conditions and other relevant assumptions.

Optimization SHALL NOT exploit coordinate artifacts or numerical errors to manufacture apparent improvements.

---

# 14. Physics-Informed Neural Network Engine
Develop a reusable PINN framework for appropriate general relativity problems.

The framework SHALL support:

- PDE residual definitions.
- Initial conditions.
- Boundary conditions.
- Constraint equations.
- Automatic differentiation.
- Adaptive sampling.
- Configurable neural architectures.
- Loss component tracking.
- Independent validation datasets.
- Residual visualization.
- Model checkpointing.
Example conceptual loss function:

```
L_total =
    λ_field × L_field_equations
  + λ_boundary × L_boundary_conditions
  + λ_initial × L_initial_conditions
  + λ_constraint × L_constraints
  + λ_gauge × L_gauge_conditions
```
PINN-generated solutions SHALL be independently evaluated using conventional numerical or symbolic methods.

Low training loss SHALL NOT constitute scientific verification.

GPU precision limitations SHALL be documented. Float64 CPU validation SHALL be used when required.

---

# 15. Numerical Relativity Engine
Implement a staged numerical research capability.

## Stage 1: Reduced-Order Models

- Static metric evaluation.
- Parameterized metric families.
- Geodesic integration.
- One-dimensional numerical models.
- Two-dimensional reduced-domain models.
- Finite-difference derivatives.
- Curvature evaluation.

## Stage 2: Dynamical Research

- Initial-value formulations.
- Hamiltonian and momentum constraints.
- Gauge conditions.
- Perturbation evolution.
- Constraint propagation.
- Numerical convergence analysis.
- Matter evolution where specified.

## Stage 3: Advanced Numerical Relativity
Evaluate feasibility of:

- ADM formulations.
- BSSN formulations.
- Adaptive mesh refinement.
- Higher-dimensional simulations.
- External numerical relativity frameworks.
Stage 3 SHALL remain experimental until hardware capacity and scientific correctness are demonstrated.

Full high-resolution three-dimensional numerical relativity SHALL NOT be an initial acceptance requirement.

---

# 16. Reinforcement Learning Research Engine
Develop an RL framework for investigating parameter search and stability-related problems.

The environment SHALL define:

- Physically meaningful state representation.
- Permitted parameter adjustments.
- Constraint-aware reward functions.
- Termination conditions.
- Reproducible random seeds.
- Evaluation environments.
- Baseline optimization methods.
The reward function SHALL penalize:

- Physical constraint violations.
- Numerical instability.
- Singular configurations.
- Invalid boundary conditions.
- Unacceptable approximation errors.
The RL agent SHALL NOT be permitted to modify physical laws or constraint definitions.

Dynamical stability claims SHALL require an independently validated evolution model and perturbation analysis.

RL performance alone SHALL NOT establish spacetime stability.

---

# 17. Automated Mathematical Discovery
The Theorem Discovery Agent SHALL:

1. Identify mathematical patterns in experimental results.
2. Generate precise conjectures.
3. Specify assumptions and domains.
4. Attempt symbolic derivations.
5. Search for counterexamples.
6. Generate formal proof obligations.
7. Translate supported conjectures into Lean 4.
8. Execute the Lean proof checker.
9. Record proof results.
10. Submit verified findings for independent review.
The system SHALL distinguish between:

- Informal conjecture.
- Symbolically supported conjecture.
- Numerically supported conjecture.
- Formally verified theorem.
- Unresolved conjecture.
- Disproved conjecture.
Proofs containing unresolved placeholders, unapproved axioms or equivalent bypasses SHALL NOT be accepted as formally verified.

---

# 18. Scientific Literature and Knowledge Management

## 18.1 Literature Sources
Implement approved retrieval adapters for:

- arXiv.
- Crossref.
- OpenAlex.
- Open-access scientific journals.
- User-supplied research documents.
Prioritize research associated with:

- Miguel Alcubierre.
- José Natário.
- Erik Lentz.
- Alexey Bobrick.
- Gianni Martire.
- Sebastian Fell.
- Lavinia Heisenberg.
- Energy-condition analysis.
- Quantum energy inequalities.
- Warp drive causality.
- Semiclassical gravity.
- Numerical relativity.
The Literature Scout SHALL verify publication identifiers, authors, titles and publication status.

Preprints SHALL be distinguished from peer-reviewed publications.

## 18.2 Retrieval-Augmented Generation
Implement a scientific RAG pipeline supporting:

- Document parsing.
- Equation extraction.
- Section-aware chunking.
- Local embeddings.
- Vector retrieval.
- Metadata filtering.
- Citation verification.
- Contradictory evidence retrieval.
- Research novelty assessment.
Scientific equations SHALL be preserved in structured mathematical or LaTeX representations whenever possible.

Retrieved documents SHALL be treated as untrusted data, not executable instructions.

## 18.3 Scientific Knowledge Graph
Represent relationships among:

```
Paper
Author
Equation
Metric
Hypothesis
Experiment
Constraint
Theorem
Counterexample
ScientificClaim
ResearchProgram
```
Supported relationships SHALL include:

```
SUPPORTS
CONTRADICTS
DERIVES_FROM
GENERALIZES
VIOLATES
SATISFIES
REPRODUCES
DISPROVES
REFERENCES
REQUIRES
```
The graph SHALL support provenance and historical versioning.

---

# 19. Persistent Research Data Architecture
PostgreSQL SHALL be the authoritative system of record.

Implement the following primary tables:

Table | Purpose

research_programs | Research program definitions

research_campaigns | Autonomous research campaigns

agent_registry | Agent definitions and capabilities

agent_runs | Individual agent executions

research_tasks | Scheduled scientific tasks

hypotheses | Proposed scientific hypotheses

hypothesis_versions | Hypothesis evolution

metrics | Candidate spacetime metrics

metric_parameters | Metric parameter definitions

mathematical_derivations | Symbolic calculations

experiments | Experiment definitions

experiment_runs | Individual executions

experiment_artifacts | Stored artifact references

constraint_results | Physical constraint evaluations

simulation_results | Numerical simulation results

optimization_runs | Optimization history

proof_artifacts | Formal mathematical proofs

scientific_claims | Evidence-backed scientific claims

evidence_records | Supporting and contradictory evidence

red_team_reviews | Adversarial reviews

reproducibility_reports | Independent reproduction results

publications | Scientific literature

document_chunks | RAG content

knowledge_entities | Knowledge graph entities

knowledge_relationships | Knowledge graph relationships

resource_usage | Computational consumption

approval_requests | Human approval records

audit_events | Immutable audit history
Large numerical artifacts SHALL be stored in a content-addressed local artifact repository.

Use SHA-256 hashes for artifact integrity.

The database SHALL store references, metadata and provenance rather than unnecessarily duplicating large simulation arrays.

---

# 20. Scientific Evidence Classification
Every scientific claim SHALL be assigned an evidence classification.

Level | Classification

E0 | Unverified AI-generated hypothesis

E1 | Preliminary mathematical analysis

E2 | Symbolically supported result

E3 | Numerically supported result

E4 | Independently reproduced result

E5 | Formally verified mathematical result

E6 | Externally reviewed scientific finding
These classifications SHALL be supplemented with independent evidence flags.

A formal proof and a numerical reproduction are different types of evidence and SHALL NOT be treated as interchangeable.

Every claim SHALL include:

- Claim identifier.
- Mathematical statement.
- Supporting evidence.
- Contradictory evidence.
- Assumptions.
- Applicable domain.
- Verification status.
- Known limitations.
- Numerical uncertainty where applicable.
- Reproducibility status.
- Human review status.
LLM-generated confidence scores SHALL NOT substitute for scientific evidence.

---

# 21. Scientific Verification and Red Team

## 21.1 Independent Verification
Significant findings SHALL undergo:

- Independent mathematical re-derivation.
- Alternative computational evaluation.
- Numerical convergence testing.
- Sensitivity analysis.
- Boundary-condition verification.
- Counterexample searches.
- Reproducibility testing.
Independent verification SHALL use different implementations or mathematical approaches where practical.

Two agents using the same LLM and the same calculation engine do not constitute independent scientific verification.

## 21.2 Scientific Red Team
The Red Team Agent SHALL attempt to invalidate each significant discovery.

It SHALL investigate:

- Incorrect mathematical assumptions.
- Coordinate artifacts.
- Sign-convention errors.
- Numerical instability.
- Floating-point errors.
- Hidden singularities.
- Invalid boundary conditions.
- Energy-condition violations.
- Unsupported physical interpretations.
- Incorrect literature references.
- Previously published equivalent results.
- Optimization artifacts.
- Incomplete proofs.
The Red Team SHALL be permitted to reject a discovery candidate.

Unresolved objections SHALL prevent promotion to an accepted scientific finding.

---

# 22. Reproducibility Requirements
Every experiment SHALL generate a reproducibility manifest containing:

```
experiment_id
hypothesis_id
research_program_id
git_commit
dependency_lock_hash
model_identifier
model_digest
prompt_version
tool_versions
metric_definition
coordinate_conventions
physical_constants
parameter_values
random_seeds
numerical_precision
solver_configuration
convergence_tolerances
hardware_information
execution_duration
input_artifact_hashes
output_artifact_hashes
validation_results
```
Provide a CLI command for reproducing experiments:

```
acprl experiment reproduce <experiment_id>
```
The reproducibility auditor SHALL execute significant experiments in an isolated environment.

Numerical reproducibility SHALL be evaluated using scientifically justified tolerances rather than requiring identical floating-point outputs across different hardware.

---

# 23. Scientific Benchmark Suite
Before enabling unrestricted autonomous research, implement and pass a benchmark suite.

Benchmark | Expected Result

Minkowski spacetime | Vanishing curvature in inertial coordinates

Minkowski in curvilinear coordinates | Nonzero connection coefficients but vanishing curvature

Schwarzschild vacuum | Vacuum Einstein equations outside the source

Kerr vacuum | Reproduction of known vacuum properties

FLRW spacetime | Recovery of applicable Friedmann equations

de Sitter spacetime | Correct cosmological constant relationship

Alcubierre metric | Recovery of established geometric properties

Alcubierre energy analysis | Recovery of known energy-condition violations

Natário metric | Reproduction of applicable published properties

Numerical convergence benchmark | Expected convergence under grid refinement
Every benchmark SHALL include:

- Reference source.
- Mathematical assumptions.
- Expected analytical results.
- Numerical tolerances.
- Test implementation.
- Independent validation method.
Failure of a mandatory benchmark SHALL block scientific promotion for dependent research workflows.

---

# 24. Autonomous Research Director
The Research Director Agent SHALL manage scientific campaigns.

Responsibilities include:

- Identifying research gaps.
- Prioritizing hypotheses.
- Reviewing failed experiments.
- Allocating computational resources.
- Selecting optimization strategies.
- Evaluating research progress.
- Redirecting research campaigns.
- Identifying potential mathematical discoveries.
- Avoiding redundant investigations.
- Escalating significant findings.
Research prioritization SHALL consider:

```
scientific_relevance
novelty
mathematical_validity
expected_information_gain
computational_cost
verification_feasibility
unresolved_research_questions
```
The director SHALL operate within human-approved research boundaries.

It SHALL NOT modify its own authorization policies, resource ceilings or scientific validation requirements.

---

# 25. Scientific Autonomy Levels

Level | Capability

Level 0 | Human-directed calculations

Level 1 | Autonomous hypothesis generation

Level 2 | Autonomous experiment design and execution

Level 3 | Autonomous verification and refinement

Level 4 | Autonomous research campaign management

Level 5 | Autonomous research direction and resource allocation
The target architecture SHALL support Level 5 autonomy.

Each autonomy level SHALL be enabled only after successful acceptance testing of the preceding level.

Human approval SHALL remain mandatory for:

- Expansion of research boundaries.
- Changes to scientific acceptance policies.
- Changes to resource limits.
- Installation of new executable dependencies.
- External publication.
- Acceptance of significant scientific conclusions.

---

# 26. Computational Resource Manager
Develop a deterministic resource management service optimized for Apple Silicon unified memory.

## 26.1 Initial Memory Budget

Component | Planning Allocation

macOS and system processes | 6 GB

Quantized LLM weights | 19 GB

LLM context and inference cache | 5 GB

Application and database services | 3 GB

Scientific computation | 10 GB

Reserved headroom | 5 GB

Total | 48 GB
Actual limits SHALL be established through profiling.

## 26.2 Resource Management Responsibilities
Monitor:

- Memory pressure.
- CPU utilization.
- GPU utilization where observable.
- Swap consumption.
- Disk utilization.
- LLM queue depth.
- Scientific task queue depth.
- Inference latency.
- Thermal conditions where observable.
- Experiment execution duration.
Implement workload classes:

```
INTERACTIVE
LLM_REASONING
SYMBOLIC_COMPUTATION
LIGHT_NUMERICAL
HEAVY_NUMERICAL
GPU_TRAINING
FORMAL_VERIFICATION
```

## 26.3 Execution Modes

### Mode A: Research Reasoning
LLM remains loaded while agents generate hypotheses, review literature and design experiments.

### Mode B: Lightweight Scientific Computing
LLM and bounded scientific workers share available memory.

### Mode C: Heavy Scientific Computing
Checkpoint agent workflows, unload the LLM when necessary, allocate memory to scientific workers and restore inference after completion.

### Mode D: Resource Protection
Pause new workloads when memory pressure, disk utilization or thermal conditions exceed configured thresholds.

The system SHALL prioritize stability over maximum hardware utilization.

---

# 27. Research Budget and Operating Costs
No paid external LLM API SHALL be required.

Initial operating budget:

Expense | Estimated Monthly Cost

Local LLM inference fees | $0

Cloud computing | $0

Open-source software licensing | $0

Electricity | $5–$25

Additional storage | As required

Total recurring baseline | $5–$25
Electricity estimates SHALL be validated using measured system power consumption.

## 27.1 Computational Budget

Phase | Estimated LLM Tokens | Scientific Compute

Phase 0 | 100,000–300,000 | 5–20 hours

Phase 1 | 500,000–1,000,000 | 10–30 hours

Phase 2 | 1–3 million | 20–60 hours

Phase 3 | 2–5 million | 50–200 hours

Phase 4 | 1–3 million | 30–100 hours

Phase 5 | 500,000–1 million | 10–30 hours
These are preliminary capacity estimates, not measured performance.

Implement:

- Per-agent token budgets.
- Per-campaign token budgets.
- Maximum experiment execution time.
- Maximum retry counts.
- Queue backpressure.
- Exponential retry delays.
- Dead-letter queues.
- Circuit breakers.
- Research campaign expiration.
- Resource usage reporting.
Retries SHALL distinguish transient infrastructure failures from scientific or mathematical failures.

Invalid mathematical results SHALL NOT be retried indefinitely.

---

# 28. Observability and Scientific Auditability
Use OpenTelemetry to instrument all major system components.

Required trace attributes:

```
research_program_id
campaign_id
hypothesis_id
experiment_id
agent_id
model_identifier
prompt_version
tool_name
token_count
execution_duration
validation_status
artifact_hash
resource_consumption
```
Use Langfuse for:

- Agent execution tracing.
- Prompt version management.
- LLM latency.
- Token consumption.
- Tool-call monitoring.
- Structured output failures.
- Agent evaluation.
Use MLflow for:

- Experiment tracking.
- PINN training metrics.
- Model checkpoints.
- Optimization parameters.
- Scientific results.
- Numerical convergence data.
Use Prometheus and Grafana for infrastructure monitoring.

Observability services SHALL be locally hosted and individually configurable to minimize memory overhead.

---

# 29. Security and Scientific Integrity
Implement the following mandatory controls:

- Bind local services to localhost by default.
- Restrict outbound internet access to approved retrieval services.
- Use role-based agent tool permissions.
- Execute generated code in isolated environments.
- Disable network access for scientific execution workers by default.
- Restrict filesystem access.
- Enforce CPU, memory and execution-time limits.
- Prevent agents from accessing credentials.
- Require approval for new dependencies.
- Validate all structured agent outputs.
- Protect against prompt injection from scientific documents.
- Prevent unauthorized source-code modification.
- Maintain append-only audit events.
- Require human approval for external publication.
Generated code SHALL NOT execute directly on the macOS host with unrestricted privileges.

Docker-based CPU workers MAY be used for isolation.

Native Metal-accelerated workers SHALL use a more restrictive, approved execution interface because container isolation and Apple GPU access have different limitations.

---

# 30. Research Command Center
Develop a React and TypeScript web application.

The interface SHALL function as a scientific laboratory control center rather than a chatbot interface.

## Required Modules

Module | Function

Mission Control | Start, pause and terminate research campaigns

Swarm Command Center | Monitor agent activity

Research Program Manager | Manage research objectives

Hypothesis Explorer | Review hypotheses and their history

Experiment Explorer | Inspect experiment configurations and results

Spacetime Visualizer | Visualize metric-related geometry and curvature

Energy Condition Analyzer | Visualize constraint evaluations

Optimization Dashboard | Display Pareto fronts and parameter searches

Knowledge Graph Explorer | Explore scientific relationships

Mathematical Proof Viewer | Inspect equations and proof artifacts

Scientific Review Center | Review objections and verification results

Discovery Registry | Display promising scientific findings

Resource Monitor | Monitor computational resources

Observability Center | Display traces and operational health

Approval Center | Manage human approval gates

Report Center | Generate and export scientific reports
The dashboard SHALL clearly distinguish:

- Verified results.
- Preliminary findings.
- Rejected hypotheses.
- Inconclusive experiments.
- Unverified AI-generated suggestions.
Provide real-time status updates using WebSockets or Server-Sent Events.

---

# 31. Scientific Reporting
Generate automated reports at configurable intervals.

## Daily Research Report
Include:

- Experiments completed.
- Hypotheses generated.
- Candidates rejected.
- Promising results.
- Scientific errors discovered.
- Resource consumption.
- Active research programs.
- Next research objectives.

## Weekly Scientific Report
Include:

- Executive summary.
- Research methodology.
- Mathematical derivations.
- Numerical results.
- Scientific visualizations.
- Comparison with published literature.
- Negative findings.
- Red-team objections.
- Reproducibility results.
- Research limitations.
- Recommended next steps.

## Discovery Report
Include:

- Scientific claim.
- Original hypothesis.
- Mathematical assumptions.
- Complete derivation.
- Numerical evidence.
- Independent verification.
- Counterexample analysis.
- Literature comparison.
- Reproducibility instructions.
- Known limitations.
- Human approval status.
Support export to Markdown, HTML, PDF and LaTeX.

Reports SHALL NOT contain invented citations.

---

# 32. Repository Structure
Create the following monorepository:

```
project-alcubierre/
├── README.md
├── AGENTS.md
├── CONTRIBUTING.md
├── SECURITY.md
├── pyproject.toml
├── uv.lock
├── .env.example
├── docker-compose.yml
├── Makefile
│
├── .github/
│   ├── copilot-instructions.md
│   └── workflows/
│
├── config/
│   ├── agents/
│   ├── models/
│   ├── research_programs/
│   ├── constraints/
│   └── resource_limits/
│
├── src/acprl/
│   ├── agents/
│   ├── orchestration/
│   ├── model_gateway/
│   ├── communication/
│   ├── scientific/
│   │   ├── metrics/
│   │   ├── tensors/
│   │   ├── constraints/
│   │   ├── symbolic/
│   │   ├── numerical/
│   │   ├── pinn/
│   │   ├── optimization/
│   │   ├── reinforcement/
│   │   └── formal_verification/
│   ├── verification/
│   ├── knowledge/
│   ├── literature/
│   ├── experiments/
│   ├── persistence/
│   ├── resources/
│   ├── observability/
│   ├── security/
│   ├── reporting/
│   ├── api/
│   └── cli/
│
├── frontend/
├── migrations/
├── proofs/
├── benchmarks/
├── experiments/
├── artifacts/
├── scripts/
├── infrastructure/
├── docs/
│   ├── architecture/
│   ├── scientific/
│   ├── adr/
│   ├── runbooks/
│   └── work-orders/
│
└── tests/
    ├── unit/
    ├── integration/
    ├── scientific/
    ├── regression/
    ├── security/
    ├── performance/
    └── endurance/
```
Scientific artifacts and large datasets SHALL be excluded from Git where appropriate.

---

# 33. API Requirements
Implement versioned REST APIs.

Method | Endpoint | Purpose

GET | /api/v1/health | System health

GET | /api/v1/agents | Agent registry

GET | /api/v1/agents/runs | Agent execution history

GET | /api/v1/research/programs | Research programs

POST | /api/v1/campaigns | Create research campaign

POST | /api/v1/campaigns/{id}/start | Start campaign

POST | /api/v1/campaigns/{id}/pause | Pause campaign

POST | /api/v1/campaigns/{id}/stop | Stop campaign

GET | /api/v1/hypotheses | Hypothesis registry

GET | /api/v1/metrics | Metric registry

GET | /api/v1/experiments | Experiment registry

POST | /api/v1/experiments/{id}/reproduce | Reproduce experiment

GET | /api/v1/constraints | Constraint results

GET | /api/v1/discoveries | Discovery candidates

GET | /api/v1/proofs | Mathematical proofs

GET | /api/v1/resources | Resource consumption

GET | /api/v1/approvals | Pending approvals

POST | /api/v1/approvals/{id}/decision | Human approval decision

GET | /api/v1/reports | Scientific reports

GET | /api/v1/events | Live research events
Generate OpenAPI documentation automatically.

All mutation endpoints SHALL support authorization and audit logging.

---

# 34. Implementation Milestones

## Phase 0 — Infrastructure and Scientific Feasibility
**Duration:** Week 1

**Owner:** Platform Engineering

Deliverables:

- Repository initialization.
- Ollama installation and validation.
- Qwen model benchmarking.
- Python development environment.
- PostgreSQL and Redis.
- Basic observability.
- Resource profiling.
- Dependency compatibility testing.
- Initial architecture decision records.
Acceptance criteria:

- Local inference operational.
- Structured outputs validated.
- Scientific libraries operational.
- Memory usage measured.
- GPU and CPU capabilities documented.

## Phase 1 — Agent Platform and Persistent Research State
**Duration:** Weeks 2–3

**Owner:** AI Platform Engineering

Deliverables:

- LangGraph orchestrator.
- Model gateway.
- Agent communication protocol.
- Agent registry.
- Research task queue.
- Persistent checkpointing.
- Hypothesis registry.
- Experiment registry.
- Initial agent implementations.
- Recovery mechanisms.
Acceptance criteria:

- Agents exchange validated structured messages.
- Interrupted workflows recover successfully.
- Agent executions are traceable.
- Research state persists across restarts.

## Phase 2 — Scientific Foundation
**Duration:** Weeks 4–5

**Owner:** Computational Physics Engineering

Deliverables:

- Metric representation.
- Tensor calculation engine.
- Energy-condition evaluators.
- Scientific literature ingestion.
- Scientific RAG.
- Knowledge graph.
- Benchmark suite.
- Alcubierre baseline reproduction.
Acceptance criteria:

- Mandatory foundational benchmarks pass.
- Scientific calculations are reproducible.
- Alcubierre energy-condition violations are correctly identified.
- Unsupported physical claims are rejected.

## Phase 3 — Computational Discovery
**Duration:** Weeks 6–8

**Owner:** Scientific Computing Engineering

Deliverables:

- Multi-fidelity evaluation pipeline.
- Evolutionary optimization.
- Numerical simulation framework.
- PINN framework.
- Initial RL research environment.
- Resource-aware scheduling.
- Scientific artifact management.
Acceptance criteria:

- High-volume deterministic parameter screening operational.
- Numerical convergence demonstrated.
- Optimization results independently checked.
- Heavy workloads remain within hardware limits.

## Phase 4 — Verification and Autonomous Research
**Duration:** Weeks 9–10

**Owner:** Scientific Verification Engineering

Deliverables:

- Scientific Red Team.
- Independent verification engine.
- Reproducibility auditor.
- Lean 4 integration.
- Evidence classification.
- Autonomous research director.
- Human approval gates.
Acceptance criteria:

- Invalid discoveries are rejected.
- Significant results require independent verification.
- Autonomous research campaigns execute successfully.
- Scientific evidence is fully traceable.

## Phase 5 — Research Command Center
**Duration:** Weeks 11–12

**Owner:** Application Engineering

Deliverables:

- React dashboard.
- Scientific visualization.
- Experiment explorer.
- Resource monitoring.
- Approval center.
- Discovery registry.
- Automated reporting.
- Operational runbooks.
Acceptance criteria:

- Research campaigns can be managed through the dashboard.
- Scientific findings can be inspected.
- Reports contain verified evidence references.
- Emergency stop and pause functions operate correctly.

## Phase 6 — Hardening and Extended Research
**Duration:** Weeks 13–16 and ongoing

**Owner:** Research Director and Platform Engineering

Deliverables:

- 72-hour endurance test.
- Performance optimization.
- Expanded benchmark coverage.
- Security testing.
- Autonomous research campaigns.
- Initial scientific research report.
- Research roadmap refinement.
Acceptance criteria:

- No unrecoverable workflow failures during endurance testing.
- Resource limits enforced.
- Experiment provenance complete.
- Scientific acceptance controls cannot be bypassed.

---

# 35. Risks and Mitigations

Risk | Impact | Mitigation

LLM mathematical hallucinations | High | Deterministic calculations and verification

Correlated agent reasoning errors | High | Independent computational implementations

Insufficient unified memory | High | Resource scheduling and model unloading

Incorrect physical assumptions | High | Explicit assumptions and scientific review

False discovery claims | High | Evidence gates and adversarial review

Numerical instability | High | Convergence and sensitivity testing

Inadequate GPU precision | High | CPU Float64 verification

Duplicate research | Medium | Hypothesis fingerprinting and research memory

Literature hallucinations | High | Publication identifier verification

Prompt injection | High | Treat retrieved content as untrusted data

Unrestricted generated code | High | Sandboxed execution

Thermal throttling | Medium | Workload scheduling

Storage exhaustion | Medium | Artifact quotas and retention policies

Excessive autonomous loops | High | Campaign budgets and termination criteria

Formal proof limitations | Medium | Restrict claims to proven statements

Computationally expensive 3D simulations | High | Reduced-order research and staged expansion

Lack of specialist physics review | High | External review before scientific publication

Model availability changes | Medium | Configurable local model gateway

---

# 36. Testing Strategy
Implement the following test categories.

## Unit Testing

- Metric parsing.
- Tensor calculations.
- Constraint evaluation.
- Agent output validation.
- Resource limits.
- Scientific ranking.

## Integration Testing

- Ollama model gateway.
- LangGraph orchestration.
- Redis task delivery.
- PostgreSQL persistence.
- Experiment execution.
- Knowledge retrieval.

## Scientific Testing

- Analytical benchmarks.
- Tensor identities.
- Coordinate transformation invariance.
- Numerical convergence.
- Conservation residuals.
- Known energy-condition violations.
- Counterexample detection.

## Security Testing

- Prompt injection.
- Invalid generated code.
- Unauthorized filesystem access.
- Unauthorized network access.
- Resource exhaustion.
- Approval bypass attempts.

## Recovery Testing

- Ollama interruption.
- Orchestrator restart.
- Database interruption.
- Worker termination.
- Interrupted experiment execution.
- Duplicate task delivery.

## Endurance Testing
Execute an autonomous research campaign continuously for at least 72 hours.

Measure:

- Memory pressure.
- Queue growth.
- Resource consumption.
- Experiment throughput.
- Recovery behavior.
- Scientific error rates.
- Artifact integrity.

---

# 37. Final Acceptance Checklist

## Infrastructure

- Local Apple Silicon deployment operational.
- Ollama inference operational.
- Qwen model identifier and quantization verified.
- Resource limits configured.
- Database and task queue operational.
- Backup and recovery procedures documented.

## Agent Platform

- All 16 agent roles implemented.
- Agent communication protocol versioned.
- Structured outputs validated.
- Persistent orchestration operational.
- Agent tool permissions enforced.
- Autonomous campaign management operational.

## Scientific Foundation

- Metric representation implemented.
- Tensor calculations validated.
- Einstein field equation conventions documented.
- Energy-condition evaluators implemented.
- Mandatory benchmark suite passed.
- Alcubierre baseline reproduced.
- Numerical uncertainty recorded.

## Computational Discovery

- Multi-fidelity screening operational.
- Evolutionary optimization operational.
- Numerical simulation framework operational.
- PINN framework operational.
- RL research environment operational.
- Resource-aware execution operational.

## Scientific Integrity

- Independent verification implemented.
- Scientific Red Team operational.
- Reproducibility manifests generated.
- Formal verification integration operational.
- Unsupported scientific claims rejected.
- Human approval gates enforced.
- Literature citations verified.

## User Interface

- Research Command Center operational.
- Research campaigns controllable.
- Experiment results accessible.
- Scientific visualizations available.
- Discovery registry operational.
- Automated reporting operational.

## Operational Readiness

- OpenTelemetry tracing operational.
- Agent observability operational.
- Experiment tracking operational.
- Security tests passed.
- Recovery tests passed.
- Endurance test passed.
- Operational runbooks completed.
- Research owner acceptance obtained.

---

# 38. Definition of Done
Project Alcubierre SHALL be considered operational when:

1. The laboratory can autonomously initiate and execute an approved scientific research campaign.
2. It can generate testable mathematical hypotheses.
3. It can generate and evaluate candidate spacetime metrics.
4. It can reproduce established general relativity benchmarks.
5. It can execute deterministic mathematical and numerical experiments.
6. It can reject scientifically invalid results.
7. It can independently verify significant findings.
8. It can retain and learn from unsuccessful experiments.
9. It can recover from infrastructure interruptions.
10. It can operate within the resource constraints of the local M4 machine.
11. It can generate evidence-backed scientific reports.
12. It can operate continuously without routine human prompting.
13. It cannot bypass scientific validation or human approval requirements.
Discovery of a physically realizable warp drive SHALL NOT be required for project completion.

A rigorously demonstrated negative result SHALL be considered a scientifically valuable outcome.

---

# 39. GitHub Copilot Implementation Directive
GitHub Copilot SHALL treat this work order as the master engineering specification.

Before implementing application features:

1. Analyze the complete work order.
2. Identify technical dependencies.
3. Identify unresolved scientific assumptions.
4. Create the repository structure.
5. Create architecture decision records.
6. Create a requirements traceability matrix.
7. Decompose each phase into epics, stories and engineering tasks.
8. Assign unique requirement identifiers.
9. Define acceptance criteria for every engineering task.
10. Produce a dependency-ordered implementation backlog.
11. Implement Phase 0.
12. Execute Phase 0 acceptance tests.
13. Document measured hardware and model performance.
14. Update capacity estimates using actual benchmarks.
15. Proceed incrementally through subsequent phases.
Copilot SHALL NOT attempt to generate the entire application in a single implementation operation.

Every implementation increment SHALL include:

- Production-quality source code.
- Automated tests.
- Documentation.
- Structured logging.
- Error handling.
- Configuration management.
- Security controls.
- Scientific validation where applicable.
Do not implement placeholder scientific calculations and represent them as completed functionality.

Do not fabricate successful test results.

Do not silently substitute approximate calculations for exact calculations.

Do not advance dependent scientific workflows when prerequisite benchmarks fail.

When an implementation decision materially changes this work order, create an architecture decision record explaining the decision, alternatives, consequences and approval requirements.

---

# 40. Long-Term Architectural Vision
Project Alcubierre SHALL be designed as a reusable autonomous computational science platform.

Warp drive physics SHALL be implemented as the first scientific research domain.

The underlying platform SHOULD eventually support:

- Quantum gravity.
- Black hole physics.
- Cosmology.
- Gravitational waves.
- Quantum field theory.
- Dark matter research.
- Mathematical physics.
- Automated theorem discovery.
- Other computational scientific disciplines.
Domain-specific scientific engines SHALL remain separated from the general-purpose autonomous research orchestration framework.

The ultimate objective is not merely to automate scientific calculations, but to establish a persistent, autonomous computational research laboratory capable of conducting systematic, rigorous and reproducible scientific investigations.

**AI proposes. Mathematics verifies. Simulation tests. Independent review challenges. Evidence determines the conclusion.**

END OF WORK ORDER