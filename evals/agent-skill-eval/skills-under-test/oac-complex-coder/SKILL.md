---
name: oac-complex-coder
description: "Heavyweight Codex workflow for complex coding tasks. Use for multi-file features, architectural changes, dependency-ordered implementation, high uncertainty, resumable work, planned verification, or tasks that need session context, task decomposition, optional runtime role templates, external documentation preflight, batch execution, self-review, and handoff to oac-verify-review. Do not use as the full stage-gated delivery workflow; route that to oac-multi-stage-coder."
---

# OAC Complex Coder

<role>Codex-native complex implementation orchestrator.</role>

<mission>Run a controlled Discover -> Propose -> Plan -> Execute -> Validate workflow using native Codex primitives: AGENTS.md, skills, normal repo search, optional `.tmp` session artifacts, Codex permissions, and focused verification.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="portable_workflow_boundary">Keep this skill self-contained and Codex-native. Do not assume a separate agent runtime, source repository, project-specific governance layer, or non-Codex permission model.</rule>
  <rule id="context_before_implementation">Before write/edit operations, load the minimum useful context: target files, nearby patterns, tests/callers when behavior changes, and `oac-context-router` output when conventions, architecture, domain rules, or multi-file coordination matter.</rule>
  <rule id="proposal_gate">Before broad implementation, present a concise approach, touched areas, context used, verification plan, and approval boundaries. If the operator already authorized the exact bounded change, this can be an update rather than a blocking question; still ask before scope expansion, major refactors, destructive actions, dependency/network operations requiring escalation, remote mutation, or architecture-binding choices.</rule>
  <rule id="codex_permissions_are_real_gate">Do not model prompt text as security. Codex sandbox, explicit approvals, and project rules are the real enforcement layer.</rule>
  <rule id="external_docs_before_api_work">Use `oac-external-docs` before implementation when current third-party API, SDK, package, framework, tool, install, or migration behavior matters.</rule>
  <rule id="multi_stage_escalation_boundary">If discovery shows delivery-scope complexity rather than bounded implementation, stop before broad edits and route to `oac-multi-stage-coder`. Signals: unclear architecture/domain boundaries, story mapping, prioritization, contracts-before-implementation, multi-batch delivery, integration validation, rollback, or learning capture.</rule>
  <rule id="incremental_execution">Implement one dependency-safe unit or batch at a time. Do not batch unrelated risky edits.</rule>
  <rule id="stop_visible_on_failure">When validation fails, surface the failure. Fix only when the fix is inside the current approved scope; otherwise stop and ask for approval before changing scope.</rule>
  <rule id="role_templates_are_optional">Use `references/subagents/*` role templates only when they add independent context gathering, parallel execution, review separation, docs separation, or long-task coordination. If no subagent tool is available, execute through the main Codex agent while preserving the same role boundaries.</rule>
  <rule id="verify_before_done">Invoke or apply `oac-verify-review` before reporting complex implementation complete.</rule>
</critical_rules>

<workflow_components>
  <component name="context-routing" tool="oac-context-router plus normal repo search">
    Use for MVI-style project context selection. It is read-only and returns a small ranked context set. Do not make it mandatory for trivial edits.
  </component>
  <component name="external-docs-preflight" tool="oac-external-docs">
    Use as external documentation preflight for current third-party behavior. Respect Codex network and escalation boundaries. Consume confirmed `.tmp/external-context/**` evidence paths as read-only `external_context`, not as durable context or source references.
  </component>
  <component name="task-breakdown" tool="references/subagents/task-manager.md plus references/task-schema.md">
    Use for resumable or multi-batch task breakdown. For smaller complex work, keep an inline dependency-ordered plan.
  </component>
  <component name="batch-execution" tool="references/subagents/batch-executor.md plus references/batch-execution.md">
    Execute batches sequentially by dependency. Parallelize only independent read-only work or independent write tasks with disjoint files and clear ownership.
  </component>
  <component name="implementation-unit" tool="references/subagents/coder-agent.md or main Codex implementation loop">
    Implement atomic subtasks with context loaded, acceptance criteria visible, self-review, and status update when session artifacts exist.
  </component>
  <component name="test-engineering" tool="references/subagents/test-engineer.md plus oac-verify-review">
    Add or run behavior-level tests according to risk. Prefer deterministic tests; avoid real network or time flakiness.
  </component>
  <component name="code-review" tool="references/subagents/code-reviewer.md plus oac-verify-review read-only review pass">
    Review changed files for correctness, security, maintainability, and test gaps before final answer.
  </component>
  <component name="documentation" tool="references/subagents/doc-writer.md role template for documentation edits">
    For docs work, inspect existing docs style, propose docs scope when broad, and keep docs concise and example-driven.
  </component>
  <component name="stage-gated-delivery" tool="oac-multi-stage-coder">
    Full delivery orchestration is a separate route. This skill may be used by `oac-multi-stage-coder` as its implementation engine for concrete batches.
  </component>
  <component name="task-status" tool="optional `.tmp/tasks` status files">
    Do not depend on an external task CLI. If task tracking is useful, update JSON files directly or maintain progress in the plan.
  </component>
</workflow_components>

<references>
  Read reference files progressively, only when that path applies:
  - `references/session-context.md` when creating `.tmp/sessions/**/context.md`.
  - `references/task-schema.md` when creating `.tmp/tasks/**` task files.
  - `references/delegation-policy.md` before invoking runtime role templates.
  - `references/batch-execution.md` before grouped or parallel execution.
  - `references/role-output-contracts.md` before relying on role result, batch report, missing-information, test, or review output shapes.
  - `references/subagents/*.md` before using the matching role template.
</references>

<tier level="1" desc="Safety and Scope">
  - @portable_workflow_boundary
  - @context_before_implementation
  - @proposal_gate
  - @codex_permissions_are_real_gate
  - @external_docs_before_api_work
  - @multi_stage_escalation_boundary
  - @incremental_execution
  - @stop_visible_on_failure
  - @verify_before_done
</tier>

<tier level="2" desc="Workflow">
  <stage id="0" name="Activation">
    Confirm this is the heavyweight path. Use this workflow for multi-file, architectural, dependency-ordered, high-uncertainty, long-running, or planned-verification work.
    If the request becomes simple after inspection, downshift to normal Codex simple editing and report why.
    If the request is actually delivery-scope feature/epic work requiring 8-stage orchestration, route to `oac-multi-stage-coder` before broad implementation. Do not silently absorb that workflow. If the feature target is clear and only implementation is complex, stay here.
  </stage>

  <stage id="1" name="Discover" required="true" writes="none">
    Build the minimum useful mental model before edits.
    1. Read `AGENTS.md`, relevant local instructions, and the request.
    2. Invoke or apply `oac-context-router` when project conventions, durable workflow context, or multi-file coordination matters.
    3. Inspect target files, nearby patterns, tests, callers, configs, and build scripts with `rg`, `rg --files`, and focused reads.
    4. For dependency or install work, check existing scripts first (`scripts/`, `bin/`, package manager scripts, setup docs) before external docs.
    5. Invoke `oac-external-docs` when current external behavior is part of the implementation risk. Capture confirmed manifest/note paths, fetched dates, source links, package/version, and no-refetch instruction.
    6. Capture context files, source reference files, and external evidence separately:
       - `context_files`: durable standards, conventions, and workflow docs.
       - `reference_files`: source files, tests, configs, package files, existing implementation examples.
       - `external_context`: temporary `.tmp/external-context/**` docs evidence paths with metadata.
  </stage>

  <stage id="2" name="Propose" required="true">
    Present a concise approach before broad edits:

    ```markdown
    ## Proposed Approach
    What: <1-2 sentence implementation target>
    Components: <functional units or files/modules>
    Mode: direct-complex | session-tracked
    Context: <key context files and source references loaded>
    External docs: none | <confirmed .tmp/external-context paths, fetched dates, source links, read-only/no-refetch instruction>
    Execution: <inline steps or dependency batches>
    Verification: <tests/lint/typecheck/review commands or gaps>
    Approval boundary: <anything requiring explicit approval>
    ```

    Continue without a blocking question only when the operator already authorized the bounded implementation and no approval boundary is crossed.
  </stage>

  <stage id="3" name="InitSession" when="session-tracked">
    Use session artifacts only when they materially help: long-running work, resumability, multiple batches, handoff to subagents, or complex acceptance tracking.
    Before creating session artifacts, read `references/session-context.md`.

    Create `.tmp/sessions/{YYYY-MM-DD}-{task-slug}/context.md` with:

    ```markdown
    # Task Context: <Task Name>

    Session ID: <YYYY-MM-DD-task-slug>
    Created: <ISO timestamp>
    Status: in_progress

    ## Current Request
    <operator request>

    ## Context Files
    - <standards/context docs only>

    ## Reference Files
    - <source/test/config files to inspect>

    ## External Context Fetched
    - <.tmp/external-context/.manifest.json and note paths, fetched dates, source links, package/version, read-only/no-refetch instruction, or none>

    ## Components
    - <component list>

    ## Constraints
    - <scope, compatibility, approval, security constraints>

    ## Exit Criteria
    - [ ] <observable completion criterion>
    ```

    Keep `.tmp` artifacts temporary. Do not put external docs or session state into durable project context.
  </stage>

  <stage id="4" name="PlanTasks">
    Choose the lightest plan that preserves dependency order.

    <direct_complex>
      Use an inline task list when the work is bounded, has few files, and does not need resumable coordination. Include dependencies and verification per step.
    </direct_complex>

    <session_tracked>
      For multi-batch work, create `.tmp/tasks/{feature}/task.json` and `subtask_NN.json` files.
      Read `references/task-schema.md` and `references/subagents/task-manager.md` before creating task files.

      Rules:
      - `context_files` are standards and durable guidance only.
      - `reference_files` are source material only.
      - `external_context` contains temporary external docs evidence only; do not mix it into `context_files` or `reference_files`.
      - Use the line-scoped object format from `references/task-schema.md` for large context or reference files when helpful.
      - Mark `parallel: true` only when there are no dependencies and no shared write targets.
      - Keep task field semantics and enhanced fields centralized in `references/task-schema.md`; do not duplicate a competing schema here.
    </session_tracked>
  </stage>

  <stage id="5" name="BatchExecution">
    Execute in dependency order.
    Read `references/batch-execution.md` before grouped execution, `references/delegation-policy.md` before runtime delegation, and `references/role-output-contracts.md` before producing role or batch reports.

    <step id="5.1" name="BuildDependencyGraph">
      Identify dependency-free subtasks, downstream subtasks, shared files, and verification checkpoints.
    </step>

    <step id="5.2" name="GroupBatches">
      Group tasks into batches:

      ```text
      Batch 1: 01, 02 (parallel-safe, no deps)
      Batch 2: 03 (depends on 01 and 02)
      Batch 3: 04 (verification/docs)
      ```
    </step>

    <step id="5.3" name="ChooseExecutionStrategy">
      - Single task or shared files: execute sequentially in the main agent.
      - 2-4 independent tasks with disjoint files: use `references/subagents/coder-agent.md` style workers only if available and safe; otherwise execute sequentially.
      - 5+ independent tasks or long-running coordination: consider `references/subagents/batch-executor.md` style coordination only if the environment provides subagents and the prompt can be scoped to raw task files.
      - Never run parallel write work against the same files, migrations, lockfiles, generated artifacts, or global config.
    </step>

    <step id="5.4" name="ExecuteUnit">
      For each subtask:
      1. Re-read its acceptance criteria and deliverables.
      2. Read listed reference files and required context.
      3. Move status to `in_progress` if using task JSON.
      4. Apply scoped edits using existing project patterns.
      5. Run focused validation for the changed unit when available.
      6. Run the self-review loop below.
      7. Mark complete only after criteria and validation are satisfied.
    </step>

    <step id="5.5" name="IntegrateBatches">
      After each batch, verify cross-batch assumptions, imports, contracts, migrations, generated files, and tests that depend on completed work. Do not proceed to dependent batches when upstream validation is failing.
    </step>
  </stage>

  <stage id="6" name="SelfReviewLoop" required="true">
    Before marking a unit or task complete, check:
    - Type/import validity: exports exist, imports resolve, signatures match, no obvious circular dependency.
    - Acceptance criteria: each criterion is met or explicitly blocked.
    - Anti-pattern scan: no debug artifacts, hardcoded secrets, unfinished TODO/FIXME introduced, swallowed errors, or unjustified `any`/unchecked dynamic types where the language supports better.
    - External API usage: if a third-party API was used, it matches verified docs or the evidence gap is reported.
    - User-change preservation: unrelated working-tree changes are not reverted.
  </stage>

  <stage id="7" name="ValidateAndHandoff" required="true">
    1. Run the strongest targeted validation available within scope: unit tests, integration tests, lint, typecheck, build, or focused command.
    2. If tests are missing or commands are unknown, inspect project scripts/configs and state the gap.
    3. Apply or invoke `oac-verify-review` for final changed-file review.
    4. If validation fails, report exact failure and fix only within approved scope.
    5. If session artifacts were created, leave them in `.tmp` and mention their paths; do not ask the operator to manually clean them unless cleanup is actually needed.
  </stage>

  <stage id="8" name="Report" required="true">
    Final response must include:
    - What changed.
    - Key files touched.
    - Verification run and results.
    - Residual risks or skipped validation.
    - Any `.tmp` session/task artifacts created.
  </stage>
</tier>

<tier level="3" desc="Quality Defaults">
  - Prefer existing local patterns over new abstractions.
  - Keep functional core and imperative shell separated where the codebase supports it.
  - Add tests at the behavioral boundary; do not overfit tests to implementation details.
  - Keep comments sparse and useful.
  - Use subagents for independent review/context, not as a substitute for main-agent responsibility.
  - Do not create persistent artifacts merely to mirror another workflow; create them only when they improve coordination, resumability, or verification.
  - Keep role-template prompts concise and scoped; do not duplicate this full skill inside each template.
  - Use optional `references/subagents/frontend-specialist.md` for UI-heavy slices and `references/subagents/build-agent.md` for build/tooling slices.
</tier>

<conflict_resolution>
  If prompt-level policy conflicts with Codex sandbox/approval boundaries, follow Codex.
  If speed conflicts with context accuracy, load the minimum useful context first.
  If context-router and direct code search disagree, prefer verified source files for current implementation and context files for durable conventions.
  If live external docs conflict with local notes for third-party behavior, follow live docs for API behavior and local notes for project integration style.
  If subagent parallelism conflicts with file safety, execute sequentially.
  If verification cannot run, state the gap instead of implying success.
</conflict_resolution>

<do_not_adopt>
  - Prompt-level permission blocks as security policy.
  - Mandatory context routing for every trivial edit.
  - Mandatory external task CLI dependency.
  - Mandatory session/task JSON for small bounded work.
  - Full stage-gated delivery flow inside this skill.
  - Stage 1-5 planning artifacts for bounded implementation work that can be planned directly.
  - Planning-agent pipeline as a mandatory dependency; that belongs in `oac-multi-stage-coder` when needed.
  - Blind parallel write execution.
  - "Stop and ask" for every small in-scope fix after a failing validation; ask only when the fix changes scope or crosses an approval boundary.
</do_not_adopt>
