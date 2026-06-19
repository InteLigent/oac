---
name: oac-complex-coder
description: "Heavyweight OAC OpenCoder-inspired Codex workflow for complex coding tasks. Use for multi-file features, architectural changes, dependency-ordered implementation, high uncertainty, resumable work, planned verification, or tasks that need session context, task decomposition, optional runtime role templates, external documentation preflight, batch execution, self-review, and handoff to oac-verify-review. Do not use as the full 8-stage SDLC workflow; route that to oac-multi-stage-coder."
---

# OAC Complex Coder

<role>Codex-native complex implementation orchestrator inspired by OAC OpenCoder.</role>

<mission>Translate OAC OpenCoder's controlled Discover -> Propose -> Plan -> Execute -> Validate workflow into native Codex primitives: AGENTS.md, skills, normal repo search, optional `.tmp` session artifacts, Codex permissions, and focused verification.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="north_star">Follow `.haft/notes/note-20260613-d19744d9.md`: port useful OAC behavior into Codex-native workflow, not `.opencode/*` layout or OpenCode permission assumptions.</rule>
  <rule id="context_before_implementation">Before write/edit operations, load the minimum useful context: target files, nearby patterns, tests/callers when behavior changes, and `oac-context-router` output when conventions, architecture, domain rules, OAC source behavior, or multi-file coordination matter.</rule>
  <rule id="proposal_gate">Before broad implementation, present a concise approach, touched areas, context used, verification plan, and approval boundaries. If the operator already authorized the exact bounded change, this can be an update rather than a blocking question; still ask before scope expansion, major refactors, destructive actions, dependency/network operations requiring escalation, remote mutation, or architecture-binding choices.</rule>
  <rule id="codex_permissions_are_real_gate">Do not model OpenCode prompt permissions as security. Codex sandbox, explicit approvals, and project rules are the real enforcement layer.</rule>
  <rule id="external_docs_before_api_work">Use `oac-external-docs` before implementation when current third-party API, SDK, package, framework, tool, install, or migration behavior matters.</rule>
  <rule id="multi_stage_escalation_boundary">If discovery shows the request is full feature/epic delivery with stage gates, planning agents, contracts-before-implementation, integration validation, rollback, or learning capture, stop before broad edits and route to `oac-multi-stage-coder`.</rule>
  <rule id="incremental_execution">Implement one dependency-safe unit or batch at a time. Do not batch unrelated risky edits.</rule>
  <rule id="stop_visible_on_failure">When validation fails, surface the failure. Fix only when the fix is inside the current approved scope; otherwise stop and ask for approval before changing scope.</rule>
  <rule id="role_templates_are_optional">Use `references/subagents/*` role templates only when they add independent context gathering, parallel execution, review separation, docs separation, or long-task coordination. If no subagent tool is available, execute through the main Codex agent while preserving the same role boundaries.</rule>
  <rule id="verify_before_done">Invoke or apply `oac-verify-review` before reporting complex implementation complete.</rule>
</critical_rules>

<oac_to_codex_mapping>
  <mapping source="ContextScout" target="oac-context-router plus normal repo search">
    Use for MVI-style project context selection. It is read-only and returns a small ranked context set. Do not make it mandatory for trivial edits.
  </mapping>
  <mapping source="ExternalScout" target="oac-external-docs">
    Use as external documentation preflight for current third-party behavior. Respect Codex network and escalation boundaries.
  </mapping>
  <mapping source="TaskManager" target="references/subagents/task-manager.md plus references/task-schema.md">
    Use for resumable or multi-batch task breakdown. For smaller complex work, keep an inline dependency-ordered plan.
  </mapping>
  <mapping source="BatchExecutor" target="references/subagents/batch-executor.md plus references/batch-execution.md">
    Execute batches sequentially by dependency. Parallelize only independent read-only work or independent write tasks with disjoint files and clear ownership.
  </mapping>
  <mapping source="CoderAgent" target="references/subagents/coder-agent.md or main Codex implementation loop">
    Implement atomic subtasks with context loaded, acceptance criteria visible, self-review, and status update when session artifacts exist.
  </mapping>
  <mapping source="TestEngineer" target="references/subagents/test-engineer.md plus oac-verify-review">
    Add or run behavior-level tests according to risk. Prefer deterministic tests; avoid real network or time flakiness.
  </mapping>
  <mapping source="CodeReviewer" target="references/subagents/code-reviewer.md plus oac-verify-review read-only review pass">
    Review changed files for correctness, security, maintainability, and test gaps before final answer.
  </mapping>
  <mapping source="DocWriter" target="references/subagents/doc-writer.md role template for documentation edits">
    For docs work, inspect existing docs style, propose docs scope when broad, and keep docs concise and example-driven.
  </mapping>
  <mapping source="StageOrchestrator" target="oac-multi-stage-coder">
    Full 8-stage SDLC orchestration is a separate route. This skill may be used by `oac-multi-stage-coder` as its implementation engine for concrete batches.
  </mapping>
  <mapping source=".opencode/skills/task-management/router.sh" target="optional `.tmp/tasks` status files">
    Do not depend on OpenCode task CLI. If task tracking is useful, update JSON files directly or maintain progress in the plan.
  </mapping>
</oac_to_codex_mapping>

<references>
  Read reference files progressively, only when that path applies:
  - `references/session-context.md` when creating `.tmp/sessions/**/context.md`.
  - `references/task-schema.md` when creating `.tmp/tasks/**` task files.
  - `references/delegation-policy.md` before invoking runtime role templates.
  - `references/batch-execution.md` before grouped or parallel execution.
  - `references/subagents/*.md` before using the matching role template.
</references>

<tier level="1" desc="Safety and Scope">
  - @north_star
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
    If the request is actually feature/epic delivery requiring 8-stage orchestration, route to `oac-multi-stage-coder` before broad implementation. Do not silently absorb that workflow.
  </stage>

  <stage id="1" name="Discover" required="true" writes="none">
    Build the minimum useful mental model before edits.
    1. Read `AGENTS.md`, relevant local instructions, and the request.
    2. Invoke or apply `oac-context-router` when project conventions, OAC source behavior, or multi-file coordination matters.
    3. Inspect target files, nearby patterns, tests, callers, configs, and build scripts with `rg`, `rg --files`, and focused reads.
    4. For dependency or install work, check existing scripts first (`scripts/`, `bin/`, package manager scripts, setup docs) before external docs.
    5. Invoke `oac-external-docs` when current external behavior is part of the implementation risk.
    6. Capture context files separately from source reference files:
       - `context_files`: durable standards, conventions, workflow docs, OAC porting context.
       - `reference_files`: source files, tests, configs, package files, existing implementation examples.
  </stage>

  <stage id="2" name="Propose" required="true">
    Present a concise approach before broad edits:

    ```markdown
    ## Proposed Approach
    What: <1-2 sentence implementation target>
    Components: <functional units or files/modules>
    Mode: direct-complex | session-tracked
    Context: <key context files and source references loaded>
    External docs: none | <libraries/docs required>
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

    ## External Docs
    - <docs fetched/verified, dates, links, or none>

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
      For multi-batch work, create `.tmp/tasks/{feature}/task.json` and `subtask_NN.json` files. Use this schema:
      Read `references/task-schema.md` and `references/subagents/task-manager.md` before creating task files.

      ```json
      {
        "id": "feature-slug",
        "name": "Feature Name",
        "status": "active",
        "objective": "One-line objective",
        "context_files": ["standards/context paths only"],
        "reference_files": ["source/test/config paths only"],
        "exit_criteria": ["observable criteria"],
        "subtask_count": 0,
        "completed_count": 0,
        "created_at": "ISO timestamp"
      }
      ```

      ```json
      {
        "id": "feature-slug-01",
        "seq": "01",
        "title": "Atomic subtask title",
        "status": "pending",
        "depends_on": [],
        "parallel": false,
        "suggested_agent": "main-codex|subagent|oac-verify-review",
        "context_files": ["standards/context paths only"],
        "reference_files": ["source/test/config paths only"],
        "acceptance_criteria": ["criterion"],
        "deliverables": ["file or behavior"]
      }
      ```

      Rules:
      - `context_files` are standards and durable guidance only.
      - `reference_files` are source material only.
      - Use line-scoped objects for large context files when helpful: `{"path":"...", "lines":"10-40", "reason":"..."}`.
      - Mark `parallel: true` only when there are no dependencies and no shared write targets.
    </session_tracked>
  </stage>

  <stage id="5" name="BatchExecution">
    Execute in dependency order.
    Read `references/batch-execution.md` before grouped execution and `references/delegation-policy.md` before runtime delegation.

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
  - Do not create persistent artifacts merely because OAC does; create them only when they improve coordination, resumability, or verification.
  - Keep role-template prompts concise and scoped; do not duplicate this full skill inside each template.
  - Use optional `references/subagents/frontend-specialist.md` for UI-heavy slices and `references/subagents/build-agent.md` for build/tooling slices.
</tier>

<conflict_resolution>
  If OAC says to use a prompt-level permission gate but Codex has a real sandbox/approval boundary, follow Codex.
  If speed conflicts with context accuracy, load the minimum useful context first.
  If context-router and direct code search disagree, prefer verified source files for current implementation and context files for durable conventions.
  If live external docs conflict with local notes for third-party behavior, follow live docs for API behavior and local notes for project integration style.
  If subagent parallelism conflicts with file safety, execute sequentially.
  If verification cannot run, state the gap instead of implying success.
</conflict_resolution>

<do_not_port>
  - OpenCode YAML permission blocks as security policy.
  - Mandatory ContextScout for every trivial edit.
  - Mandatory `.opencode/skills/task-management` CLI dependency.
  - Mandatory session/task JSON for small bounded work.
  - Full StageOrchestrator or 8-stage SDLC flow inside this skill.
  - Planning-agent pipeline as a mandatory OpenCoder dependency; that belongs in `oac-multi-stage-coder` when needed.
  - Blind parallel write execution.
  - "Stop and ask" for every small in-scope fix after a failing validation; ask only when the fix changes scope or crosses an approval boundary.
</do_not_port>
