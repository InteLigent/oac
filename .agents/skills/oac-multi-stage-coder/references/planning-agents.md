# Planning Agents Reference

Planning agents are optional lenses for multi-stage delivery. They are not
mandatory dependencies of `oac-complex-coder`.

## ArchitectureAnalyzer

Use in Architecture Decomposition.

Outputs:

- bounded contexts
- modules/components
- integration points
- architectural constraints
- risks and assumptions

## StoryMapper

Use in Story Mapping.

Outputs:

- actors/personas
- user journeys or operational flows
- vertical slices
- acceptance criteria
- story dependencies

## PrioritizationEngine

Use in Prioritization.

Outputs:

- current scope and deferred scope
- dependency order
- critical path
- risk/value notes
- optional RICE/WSJF-like scores only when useful

## ContractManager

Use in Contract Definition.

Outputs:

- interfaces
- API/data/event contracts
- producer/consumer map
- compatibility constraints

## ADRManager

Use when the workflow creates or depends on architecture-binding decisions.

Outputs:

- related ADRs
- proposed ADR need
- decision constraints
- downstream implications

## Rule

If planning-agent output is missing, do not fake it. Either produce a compact
main-agent equivalent or mark the stage blocked.
