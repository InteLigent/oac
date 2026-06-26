# Planning Artifact Contracts

Use these contracts to make Stage 1-5 outputs stable without turning planning
roles into large runtime-specific prompt clones. A contract describes the shape of
the output. It does not require a file write.

## Rules

- Produce an artifact only when it improves planning, handoff, verification, or
  resumability.
- Inline output is valid for short runs. `.tmp` files are optional for long or
  delegated runs.
- Keep outputs structured Markdown with JSON-ready fields: stable ids, arrays,
  explicit `none` values, and short rationale.
- Do not fabricate precision. Mark unknown data as `unknown` with a reason.
- Link existing decision records, notes, or ADRs when they govern the artifact.
- Architecture-binding choices go through `architecture.decision-gate.v1`, then
  the project's reasoning/decision process when binding is required.

## Common Envelope

Every planning artifact should include this envelope, inline or as metadata:

```yaml
contract_id: [contract-id]
feature: [feature-slug]
stage: [stage-id]
status: draft|ready|blocked|skipped
inputs:
  context_files: []
  reference_files: []
  external_context: []
  prior_artifacts: []
assumptions: []
risks: []
open_questions: []
gate_verdict: pass|blocked|failed|skipped
next_consumers: []
```

## architecture.analysis.v1

Produced by Stage 1 / Architecture Analyzer.

Required fields:

- `components`: component/module name, responsibility, owner path if known.
- `bounded_contexts`: optional domain contexts, type, owned concepts, module.
- `boundaries`: what is inside/outside each component or context.
- `integration_points`: producer, consumer, medium, sync/async, data shape.
- `data_control_flow`: source, transformation, sink, side effects.
- `constraints`: existing decisions, compatibility, security, operational limits.
- `risks`: coupling, hidden dependencies, migration, reversibility concerns.
- `decision_gate`: link or inline `architecture.decision-gate.v1` when needed.

Stage gate:

- Boundaries are clear enough for story/task mapping.
- Integration points are visible.
- Open architecture questions are linked, deferred, or blocked.

## story.map.v1

Produced by Stage 2 / Story Mapper.

Required fields:

- `actors`: persona/role, goal, affected workflow.
- `journeys`: ordered flow steps, touchpoints, success criteria, edge cases.
- `vertical_slices`: id, goal, user value, involved components, dependencies.
- `stories`: id, title, acceptance criteria, bounded context/component, notes.
- `dependency_edges`: from, to, reason.

Stage gate:

- Slices are testable and deliver observable value.
- Acceptance criteria are concrete enough for implementation tasks.
- Dependencies are acyclic or explicitly blocked.

## prioritization.plan.v1

Produced by Stage 3 / Prioritization Engine.

Required fields:

- `current_scope`: selected slices/stories and why they are in scope.
- `deferred_scope`: excluded slices/stories and why they are deferred.
- `sequence`: ordered delivery list with dependency reasons.
- `critical_path`: blockers that determine delivery order.
- `parallel_candidates`: items that can run independently and why.
- `scoring`: optional RICE/WSJF/simple score fields with justification.

Stage gate:

- Current delivery scope is explicit.
- Deferred scope is visible.
- Critical path and parallel candidates are justified.
- Scores are omitted when evidence is too weak for numeric ranking.

## task.breakdown.v1

Produced by Stage 4 / Task Manager.

This contract extends `oac-complex-coder/references/task-schema.md`; do not
duplicate the full task schema here.

Required fields:

- `tasks`: id, title, acceptance criteria, deliverables, context/reference files,
  and external context paths when third-party behavior is critical.
- `dependencies`: task id edges with reasons.
- `batches`: dependency-safe execution groups.
- `shared_write_targets`: files or modules that prevent parallel writes.
- `validation_points`: checks required before downstream work starts.
- `stage_context`: related architecture, story, priority, and contract ids.

Stage gate:

- Tasks are atomic enough for `oac-complex-coder`.
- Dependencies are acyclic.
- Parallel batches have disjoint write targets or are marked sequential.

## contract.definition.v1

Produced by Stage 5 / Contract Manager.

Required fields:

- `contracts`: id, type, producer, consumer, purpose.
- `shape`: interface/API/event/schema/data shape in the project's native form.
- `compatibility`: versioning, migration, backward compatibility constraints.
- `validation`: contract tests, typecheck, integration tests, or manual checks.
- `parallel_boundaries`: which tasks can implement independently under contract.
- `decision_gate`: link or inline `architecture.decision-gate.v1` when needed.

Stage gate:

- All implementation-critical integration points have a contract or explicit
  no-contract reason.
- Parallel work has stable boundaries.
- Architecture-binding contract changes are linked to existing decisions or blocked.

## architecture.decision-gate.v1

Produced by the architecture decision gate when a stage introduces or depends on
architecture-binding choices.

Required fields:

- `existing_decision_coverage`: decision record, note, or project ADR references.
- `decision_pressure`: yes/no plus trigger.
- `decision_question`: the choice that would bind architecture.
- `alternatives_known`: options and visible tradeoffs.
- `reversibility`: low/medium/high with rationale.
- `consequence_if_unresolved`: implementation or integration impact.
- `recommendation`: continue, defer, run the project's reasoning workflow, or stop for explicit operator decision.

Gate:

- Continue only when existing decision coverage is sufficient or no binding
  decision is needed.
- Stop for explicit reasoning/decision handling when alternatives materially
  affect architecture, public API, data model, security model, deployment
  boundary, or compatibility.

## implementation.handoff.v1

Produced before Stage 6 hands work to `oac-complex-coder`.

Required fields:

- `selected_tasks`: tasks or batch ids entering implementation.
- `context_files`: durable standards and workflow references.
- `reference_files`: source/test/config files to inspect.
- `external_context`: confirmed `.tmp/external-context/**` evidence paths,
  fetched dates, source links, package/version, and read-only/no-refetch
  instruction from `oac-external-docs`.
- `planning_artifacts`: Stage 1-5 artifact ids and paths or inline summaries.
- `contracts`: contract ids required for the batch.
- `acceptance_criteria`: observable completion criteria.
- `approval_boundaries`: destructive, network, architecture, or scope gates.
- `verification_plan`: checks to run before batch completion.
