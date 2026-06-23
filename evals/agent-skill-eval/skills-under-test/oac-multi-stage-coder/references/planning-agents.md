# Planning Agents Reference

Planning agents are optional lenses for multi-stage delivery. They are not
mandatory dependencies of `oac-complex-coder`, and they do not replace the main
orchestrator's responsibility for stage gates.

Read `planning-artifacts.md` before relying on any role output. The artifact
contract is the stable interface; the role template is only guidance for how to
produce it.

## Codex Workflow Rules

- Use Markdown role templates plus shared artifact contracts, not XML.
- Use `oac-context-router` by context risk, not as a mandatory per-role tax.
- File writes are optional. Produce inline structured output unless `.tmp`
  artifacts materially improve handoff or resumability.
- Do not assume framework-specific task-tool calls, prompt-level permission
  schemas, or fixed runtime-specific paths in role templates.
- Keep outputs JSON-ready: stable ids, arrays, explicit unknowns, gate verdicts.
- If a role output is missing, produce a compact main-agent equivalent or mark
  the stage blocked. Do not fake the artifact.

## Stage-To-Artifact Map

| Stage | Lens | Produces | Consumes | Gate focus |
| --- | --- | --- | --- | --- |
| 1 Architecture Decomposition | Architecture Analyzer | `architecture.analysis.v1` | request, context/reference files, existing decisions | boundaries, integration points, architecture questions |
| 2 Story Mapping | Story Mapper | `story.map.v1` | `architecture.analysis.v1` when present | testable slices, acceptance criteria, dependency visibility |
| 3 Prioritization | Prioritization Engine | `prioritization.plan.v1` | `story.map.v1`, business/context signals | current scope, deferred scope, critical path |
| 4 Enhanced Task Breakdown | Task Manager | `task.breakdown.v1` | Stage 1-3 artifacts, contracts if known | atomic tasks, acyclic dependencies, safe batches |
| 5 Contract Definition | Contract Manager | `contract.definition.v1` | architecture, stories, task/batch needs | stable integration boundaries before parallel work |
| 1 or 5 Decision Gate | Architecture Decision Gate | `architecture.decision-gate.v1` | architecture/contracts/existing decisions | continue, defer, use project reasoning, or stop for explicit decision |
| 6 Handoff | Multi-stage orchestrator | `implementation.handoff.v1` | Stage 1-5 artifacts | sufficient input for `oac-complex-coder` |

## Architecture Analyzer

Use in Architecture Decomposition when boundaries, components, or integration
points are not already clear.

Produces `architecture.analysis.v1`:

- components or bounded contexts
- ownership boundaries
- data/control flow
- integration points
- architectural constraints
- risks, assumptions, and open questions
- architecture decision gate result when needed

## Story Mapper

Use in Story Mapping when user journeys, operational flows, vertical slices, or
acceptance criteria need explicit mapping.

Produces `story.map.v1`:

- actors/personas or operational roles
- user journeys or system flows
- vertical slices
- acceptance criteria
- story dependencies and edge cases

## Prioritization Engine

Use in Prioritization when sequencing tradeoffs matter.

Produces `prioritization.plan.v1`:

- current scope and deferred scope
- dependency order
- critical path
- parallel candidates
- risk/value notes
- optional RICE/WSJF/simple scores only when useful and justified

## Contract Manager

Use in Contract Definition when implementation-critical boundaries need to be
stable before parallel work.

Produces `contract.definition.v1`:

- native project interfaces, API/data/event contracts, or schemas
- producer/consumer map
- compatibility and migration constraints
- validation strategy
- parallel implementation boundaries

## Architecture Decision Gate

Use when the workflow creates or depends on architecture-binding decisions. This
is a gate, not a planning subagent. Binding decisions remain in the project's
explicit decision process.

Produces `architecture.decision-gate.v1`:

- existing decision/ADR coverage
- decision pressure trigger
- decision question and known alternatives
- reversibility and consequence if unresolved
- recommendation to continue, defer, run the project's reasoning workflow, or
  stop for an explicit operator decision
