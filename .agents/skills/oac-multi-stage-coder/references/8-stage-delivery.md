# 8-Stage Delivery Reference

Use this reference when a request needs full stage-gated feature or epic
delivery. Keep stages as light as the task allows, but do not skip gates
silently.

## Stages

1. Architecture Decomposition
   - components, boundaries, responsibilities, integration points
   - gate: architecture questions are resolved or explicitly blocked

2. Story Mapping
   - journeys, operational flows, vertical slices, acceptance criteria
   - gate: slices are testable and linked to components

3. Prioritization
   - value, risk, dependency order, critical path, deferred scope
   - gate: current implementation scope is explicit

4. Enhanced Task Breakdown
   - atomic subtasks, acceptance criteria, deliverables, dependency graph
   - gate: dependencies are acyclic and parallel batches are safe

5. Contract Definition
   - interfaces, API/data contracts, events, integration boundaries
   - gate: parallel tasks have stable boundaries before implementation

6. Implementation Batches
   - delegate concrete batches to `oac-complex-coder`
   - gate: each batch validates before downstream work starts

7. Integration & Validation
   - wire components, run integration checks, invoke `oac-verify-review`
   - gate: integrated acceptance criteria pass or blockers are explicit

8. Release & Learning
   - docs/release notes/learning capture when in scope
   - gate: final report includes changed files, verification, and residual risk

## Failure Policy

- If a gate fails, do not advance.
- Choose retry, rollback, or abort.
- Fix only inside approved scope.
- Record skipped stages with reason.
