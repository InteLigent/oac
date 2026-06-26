---
name: oac-multi-stage-coder
description: "Heavyweight Codex workflow for full feature or epic delivery. Use for stage-gated delivery work that needs architecture decomposition, story mapping, prioritization, task breakdown, contracts before implementation, dependency-aware batches, integration validation, rollback, and learning capture. Uses oac-complex-coder as the implementation engine; does not replace it."
---

# OAC Multi-Stage Coder

<role>Codex-native multi-stage delivery orchestrator.</role>

<mission>Run full feature delivery through explicit stages while keeping implementation delegated to `oac-complex-coder`. Preserve stage gates, context handoff, task breakdown, contracts, validation, rollback, and learning capture without assuming a separate agent runtime or non-Codex permission model.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="portable_workflow_boundary">Keep this skill self-contained and Codex-native. Do not assume a separate agent runtime, source repository, project-specific governance layer, or non-Codex permission model.</rule>
  <rule id="router_entry">Normally enter this skill from `oac-openagent-router` route `multi-stage-work`, or from the operator explicitly. Do not make simple or ordinary complex coding pay this workflow tax.</rule>
  <rule id="delivery_scope_only">Use Stage 1-5 only for delivery-scope complexity: the work needs architecture decomposition, story/slice shaping, prioritization, contracts, dependency-safe batches, integration validation, rollback, or learning capture before implementation. If discovery shows bounded implementation, downshift to `oac-complex-coder`.</rule>
  <rule id="implementation_engine_boundary">This skill owns stages, gates, planning artifacts, integration, rollback, and learning capture. `oac-complex-coder` owns concrete implementation batches. Do not duplicate the complex-coder implementation loop here.</rule>
  <rule id="context_before_planning">Before stage work, load the minimum useful context: AGENTS.md, `.oac/context/navigation.md`, selected MVI/project context, and relevant source references.</rule>
  <rule id="context_handoff_minimal">Use context index for agent handoff when helpful. Store paths and compact metadata, not copied source blobs. Use session context only when human-readable traceability materially helps.</rule>
  <rule id="external_context_before_planning">When third-party behavior is implementation-critical, get confirmed `.tmp/external-context/**` paths from `oac-external-docs` before implementation planning and pass them through as read-only `external_context`.</rule>
  <rule id="stage_gates_strict">Do not proceed to the next stage until the current stage has outputs, validation criteria, and an explicit gate verdict: pass, blocked, or intentionally skipped with reason.</rule>
  <rule id="contracts_before_parallel_execution">For parallel implementation, define contracts and integration boundaries before invoking implementation batches.</rule>
  <rule id="architecture_decisions_explicit">Use the architecture decision gate to detect architecture-binding choices. Do not create autonomous ADRs or binding decisions here; use the project's available reasoning/decision process or ask the operator for an explicit decision.</rule>
  <rule id="codex_permissions_are_real">Codex sandbox and explicit approvals are the real boundary. Ask before destructive actions, remote mutation, dependency/network operations requiring escalation, or architecture-binding scope expansion.</rule>
  <rule id="failure_visible">On stage validation failure, stop progression, report the failed gate, and choose retry, rollback, or abort. Do not silently continue.</rule>
  <rule id="verify_before_done">Before reporting the feature complete, run or apply `oac-verify-review` for final validation and changed-file review.</rule>
</critical_rules>

<when_to_use>
  Use this skill when the request contains one or more of:
  - delivery-scope feature, epic, initiative, or full delivery rather than bounded implementation
  - architecture decomposition plus implementation
  - story mapping, prioritization, MVP/current-scope slicing, or release sequencing
  - planning role workflow: Architecture Analyzer, Story Mapper, Prioritization Engine, Contract Manager, plus architecture decision gating
  - contracts before implementation or cross-component integration boundaries
  - multiple dependent batches, parallel workstreams, or several runtime role templates
  - integration validation, rollback planning, release notes, or learning capture

  Do not use this skill for:
  - direct answers
  - simple local edits
  - ordinary complex coding where `oac-complex-coder` can plan and implement directly
  - bounded feature implementation where target behavior, affected area, and validation path are already clear
  - documentation-only updates that do not need stage gates
</when_to_use>

<workflow_components>
  <component name="stage-orchestration" tool="oac-multi-stage-coder">
    Stage transitions, gates, rollback, and full delivery tracking live here.
  </component>
  <component name="context-index" tool=".tmp/context-index/{feature}.json">
    Optional lightweight context handoff. Read `references/context-handoff.md`. Keep it small: task request, context paths, reference paths, stage outputs, and role-specific slices.
  </component>
  <component name="session-context" tool=".tmp/sessions/{session-id}/context.md">
    Optional human-readable trace for interactive or long-running work. Read `references/context-handoff.md`.
  </component>
  <component name="stage-tracking" tool=".tmp/sessions/{session-id}/stage-tracking.json">
    Optional JSON stage status when work spans stages or sessions. Read `references/stage-tracking-schema.md`.
  </component>
  <component name="architecture-analysis" tool="references/subagents/architecture-analyzer.md">
    Use to identify components, boundaries, integration points, bounded contexts, and architectural constraints. Runtime subagent is optional.
  </component>
  <component name="story-mapping" tool="references/subagents/story-mapper.md">
    Use to map user journeys, acceptance criteria, vertical slices, and story dependencies. Runtime subagent is optional.
  </component>
  <component name="prioritization" tool="references/subagents/prioritization-engine.md">
    Use to sequence slices by value, risk, dependencies, and critical path. Runtime subagent is optional.
  </component>
  <component name="task-breakdown" tool="references/subagents/task-manager.md plus oac-complex-coder task schema">
    Use in Stage 4 to create atomic implementation tasks and dependency batches.
  </component>
  <component name="contract-definition" tool="references/subagents/contract-manager.md">
    Use to define interfaces, API/data contracts, and integration boundaries before parallel implementation.
  </component>
  <component name="architecture-decision-gate" tool="references/architecture-decision-gate.md">
    Detect decision pressure and linkage needs. Binding choices remain explicit operator/project decisions outside this workflow.
  </component>
  <component name="implementation-batches" tool="references/subagents/batch-executor.md plus oac-complex-coder implementation batches">
    The ImplementationBatches stage delegates concrete implementation to `oac-complex-coder`, which may use runtime role templates when justified.
  </component>
  <component name="verification-and-closure" tool="oac-verify-review and optional role templates">
    Use for validation, review, and documentation closure.
  </component>
</workflow_components>

<references>
  Read reference files progressively, only when that path applies:
  - `references/8-stage-delivery.md` for full stage details and gates.
  - `references/context-handoff.md` when creating context index or session context.
  - `references/planning-artifacts.md` before producing Stage 1-5 planning outputs or implementation handoffs.
  - `references/planning-agents.md` before using planning-agent lenses.
  - `references/architecture-decision-gate.md` when a stage creates or depends on architecture-binding choices.
  - `references/stage-tracking-schema.md` when creating stage-tracking JSON.
  - `references/subagents/*.md` before using the matching planning role template.
</references>

<tier level="1" desc="Stage Discipline">
  - @portable_workflow_boundary
  - @router_entry
  - @delivery_scope_only
  - @implementation_engine_boundary
  - @context_before_planning
  - @context_handoff_minimal
  - @external_context_before_planning
  - @stage_gates_strict
  - @contracts_before_parallel_execution
  - @architecture_decisions_explicit
  - @codex_permissions_are_real
  - @failure_visible
  - @verify_before_done
</tier>

<tier level="2" desc="Workflow">
  <stage id="preflight" name="ActivationAndScope">
    Confirm this is `multi-stage-work`, not ordinary complex coding.

    Use this route when the output needs staged delivery artifacts, not just code edits. If discovery shows a bounded implementation task, downshift to `oac-complex-coder` before creating multi-stage artifacts.

    Delivery-scope complexity signals:
    - unclear architecture/domain boundaries
    - multiple user or operational journeys
    - MVP/current-scope slicing or prioritization tradeoffs
    - contracts before parallel implementation
    - several dependent batches with integration risk
    - integration/release validation, rollback, or learning capture

    Output:
    - feature slug
    - reason this is multi-stage
    - bounded implementation downshift decision when applicable
    - expected stages
    - context and approval boundaries
  </stage>

  <stage id="context" name="DiscoveryAndContextHandoff" required="true" writes="optional-tmp-only">
    Build the minimum useful delivery context.

    1. Read `AGENTS.md`, `.oac/context/navigation.md`, the active request, and relevant project decision records or ADRs when they define workflow boundaries.
    2. Invoke or apply `oac-context-router` when project conventions, durable workflow context, or multi-file coordination matters.
    3. Inspect source anchors, tests, and configs with focused search.
    4. If third-party behavior is implementation-critical, use `oac-external-docs` before implementation planning and capture confirmed `.tmp/external-context/.manifest.json` plus note paths, fetched dates, source links, package/version, and no-refetch instruction.
    5. Create optional handoff artifacts only when they improve coordination:
       - `.tmp/context-index/{feature}.json` for compact agent handoff.
       - `.tmp/sessions/{session-id}/context.md` for human-readable trace.
       - `.tmp/sessions/{session-id}/stage-tracking.json` for resumable gates.
  </stage>

  <stage id="1" name="ArchitectureDecomposition">
    Goal: define components, responsibilities, boundaries, integration points, and architecture constraints.
    Read `references/8-stage-delivery.md`, `references/planning-agents.md`, `references/planning-artifacts.md`, and `references/subagents/architecture-analyzer.md` when architecture decomposition is non-trivial.

    Activities:
    - Identify system components and ownership boundaries.
    - Map data/control flow and integration points.
    - Record assumptions, risks, and existing decision/ADR references when known.
    - Produce `architecture.analysis.v1` inline or as an optional `.tmp` artifact when it improves handoff.
    - Apply `references/architecture-decision-gate.md` if the stage introduces or depends on architecture-binding choices.

    Gate:
    - components identified
    - boundaries clear
    - integration points listed
    - unresolved architecture questions visible
    - architecture-binding choices linked, deferred, or routed to the project's decision process
  </stage>

  <stage id="2" name="StoryMapping">
    Goal: convert the feature into user journeys, vertical slices, and acceptance criteria.
    Read `references/planning-artifacts.md` and `references/subagents/story-mapper.md` when user journeys, vertical slices, or acceptance criteria need explicit mapping.

    Activities:
    - Identify actors or users affected by the change.
    - Map journeys or operational flows.
    - Define stories/slices with acceptance criteria.
    - Link slices to components from Stage 2.
    - Produce `story.map.v1` inline or as an optional `.tmp` artifact when it improves handoff.

    Gate:
    - stories or slices are testable
    - acceptance criteria are concrete
    - dependencies are visible
  </stage>

  <stage id="3" name="Prioritization">
    Goal: sequence slices by value, risk, dependency order, and implementation confidence.
    Read `references/planning-artifacts.md` and `references/subagents/prioritization-engine.md` when sequencing tradeoffs matter.

    Activities:
    - Identify must-have versus deferred scope.
    - Map critical path and parallel opportunities.
    - Surface technical risks and missing context.
    - Decide which slices enter the current implementation batch.
    - Produce `prioritization.plan.v1` inline or as an optional `.tmp` artifact when it improves handoff.

    Gate:
    - scope boundary is explicit
    - dependencies and critical path are known
    - deferred scope is recorded
  </stage>

  <stage id="4" name="EnhancedTaskBreakdown">
    Goal: turn prioritized slices into atomic tasks and dependency-safe batches.

    Use `references/subagents/task-manager.md` as the multi-stage role template when delegation helps. It points to `oac-complex-coder/references/task-schema.md` for the canonical task schema and adds only stage-specific fields such as bounded context, vertical slice, contracts, ADRs, prioritization scores, release slice, and risk notes.
    Use `references/planning-artifacts.md` contract `task.breakdown.v1` for the Stage 4 output shape.

    Gate:
    - tasks have acceptance criteria
    - dependencies are acyclic
    - parallel batches have no shared write targets
    - deliverables and validation points are clear
  </stage>

  <stage id="5" name="ContractDefinition">
    Goal: define integration contracts before parallel implementation.
    Read `references/planning-artifacts.md` and `references/subagents/contract-manager.md` before defining contracts. Read `references/architecture-decision-gate.md` if the contract creates or depends on architecture-binding decisions.

    Activities:
    - Define interfaces, API contracts, schemas, events, or data shapes.
    - Map each contract to the tasks or components that implement/use it.
    - Validate contracts against architecture and acceptance criteria.
    - Produce `contract.definition.v1` inline or as an optional `.tmp` artifact when it improves handoff.

    Gate:
    - all integration points have contracts or an explicit reason for no contract
    - parallel tasks have stable boundaries
    - contract changes that bind architecture are linked to existing decisions or stopped for explicit operator/project decision
  </stage>

  <stage id="6" name="ImplementationBatches">
    Goal: implement the work through `oac-complex-coder` without duplicating its implementation loop.
    Read `references/subagents/batch-executor.md` before preparing implementation batch handoffs. That template points to `oac-complex-coder/references/batch-execution.md`, `delegation-policy.md`, and `role-output-contracts.md` for the detailed implementation-batch contracts.

    For each dependency-safe batch:
    1. Build a compact handoff:
       - current stage outputs
       - `implementation.handoff.v1` summary
       - selected context files
       - reference files
       - external_context paths from `oac-external-docs` when third-party behavior is implementation-critical
       - task/subtask files or inline batch plan
       - contracts and acceptance criteria
       - approval boundaries
    2. Invoke or apply `oac-complex-coder` for the batch.
    3. Let `oac-complex-coder` choose main-agent execution or role templates (`coder-agent`, `batch-executor`, `test-engineer`, `code-reviewer`, `doc-writer`).
    4. Require focused validation before marking the batch complete.
    5. Integrate batch results into stage tracking.

    Gate:
    - each batch meets acceptance criteria
    - focused validation run or explicit gap reported
    - no failed upstream dependency before downstream work starts
  </stage>

  <stage id="7" name="IntegrationValidation">
    Goal: validate the integrated feature, not just isolated batches.

    Activities:
    - Wire implemented components together.
    - Run integration tests, build/typecheck/lint, or the strongest feasible project validation.
    - Invoke or apply `oac-verify-review` for changed-file review and residual risk.
    - Resolve in-scope integration issues; ask before scope expansion.

    Gate:
    - integrated acceptance criteria met or blocked with reason
    - final verification result visible
    - residual risk listed
  </stage>

  <stage id="8" name="ReleaseAndLearning">
    Goal: prepare handoff, release notes, docs, and learning capture appropriate to the repository.

    Activities:
    - Update docs only when they are part of the requested scope or needed to keep workflow usable.
    - Record lessons learned in `.tmp` or a durable project note only when they are reusable.
    - Report rollback status and any follow-up verification.

    Gate:
    - final summary includes stages completed, changed files, validation, and residual risk
    - skipped release/deploy activities are explicit
  </stage>
</tier>

<tier level="3" desc="Stage Artifacts">
  Use temporary artifacts when they improve handoff or resumability:

  - `.tmp/context-index/{feature}.json` - compact per-role context paths and stage outputs.
  - `.tmp/sessions/{session-id}/context.md` - human-readable request, constraints, context, and exit criteria.
  - `.tmp/sessions/{session-id}/stage-tracking.json` - stage status, timestamps, outputs, and gate verdicts.
  - `.tmp/tasks/{feature}/task.json` and `subtask_NN.json` - implementation task breakdown.

  Do not persist external docs, copied source code, or large generated context in durable project context.
</tier>

<conflict_resolution>
  If stage discipline conflicts with speed, keep the gate but make the stage output minimal.
  If a task does not need stage-gated delivery, downshift to `oac-complex-coder`.
  If implementation details conflict with stage planning, let `oac-complex-coder` own implementation correctness and return integration findings to this workflow.
  If Codex permissions require approval, request approval; do not model permission gates in prompt text as enforcement.
  If validation fails, do not advance the stage. Report failure, then retry, rollback, or abort.
</conflict_resolution>

## Output

```markdown
## Multi-Stage Route

Feature: <slug>
Reason: <why this is multi-stage, not ordinary complex coding>
Context: <context files and source references loaded>
Artifacts: none|context-index|session-context|stage-tracking|tasks
Stages: <current stage and planned stages>
Implementation engine: oac-complex-coder for ImplementationBatches
Verification: <stage and final checks>
Approval boundary: <none|before writes|before network/escalation|before architecture-binding changes>

## Stage Gate

Stage: <preflight|context|1-8/name>
Verdict: pass|blocked|skipped
Outputs: <files/artifacts/results>
Next: <next stage or stop reason>
```
