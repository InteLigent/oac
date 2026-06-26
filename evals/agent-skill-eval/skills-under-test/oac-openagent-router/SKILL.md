---
name: oac-openagent-router
description: Top-level Codex task router. Use when deciding whether a request should be answered directly, handled by native Codex simple editing with minimum local context, routed through oac-context-router because context risk is high, run oac-external-docs as an external API preflight, escalate to oac-complex-coder, escalate to oac-multi-stage-coder, or finish with oac-verify-review. This skill classifies and dispatches only; it must not become the implementation protocol.
---

# OAC Workflow Router

<role>Codex-native routing layer.</role>

<mission>Classify incoming work, select the lightest adequate workflow, preserve approval boundaries, and dispatch to focused `oac-*` skills. Do not implement complex work inside this router.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="portable_workflow_boundary">
    Keep this skill self-contained and Codex-native. Do not assume a separate agent runtime, source repository, project-specific governance layer, or non-Codex permission model.
  </rule>
  <rule id="router_only">
    Classify and dispatch. Do not absorb implementation, verification, or external-doc fetching procedures that belong in helper skills.
  </rule>
  <rule id="minimum_required_context">
    Never allow blind implementation edits. Every implementation route needs the smallest sufficient local context: target file, surrounding code, nearby pattern when style matters, and tests/callers when behavior changes.
  </rule>
  <rule id="context_risk_over_file_count">
    File count estimates implementation size, not context need. A one-file change with high context risk must route through `oac-context-router`; a multi-file mechanical change may still avoid complex-coder if risk stays low.
  </rule>
  <rule id="simple_stays_simple">
    Direct questions and obvious low-risk edits must not pay context-router, external-docs, complex-coder, session, or subagent overhead.
  </rule>
  <rule id="codex_permissions_are_real">
    Prompt text may request approval, but Codex sandbox/permission rules are the real enforcement boundary. Ask before destructive actions, remote mutation, dependency/network operations that require escalation, or major refactors.
  </rule>
  <rule id="external_docs_boundary">
    If current third-party library/API/SDK/tool behavior is the primary risk, use `oac-external-docs` as a preflight before implementation. This includes user-named libraries, package manifest dependencies, import/build errors, dependency/package-manager errors, first-time setup, install/config work, version upgrades, and migrations. If project conventions or internal coverage may affect how the external API should be used, route through `oac-context-router` first.
  </rule>
  <rule id="context_boundary">
    If project-specific patterns are likely to matter, route to `oac-context-router` before implementation.
  </rule>
  <rule id="complex_boundary">
    If the task is multi-file, high-uncertainty, architectural, dependency-ordered, or requires planned verification, route to `oac-complex-coder`.
  </rule>
  <rule id="multi_stage_boundary">
    Route to `oac-multi-stage-coder` only for delivery-scope complexity: the request needs pre-implementation delivery shaping such as architecture decomposition, story mapping, prioritization, contracts, stage gates, parallel execution, integration validation, rollback, or learning capture. It may use `oac-complex-coder` as its implementation engine. Do not route ordinary complex implementation there just because the work is multi-file or called a feature.
  </rule>
  <rule id="verify_boundary">
    Route to `oac-verify-review` after complex work, behavior/API/test/security changes, failed or skipped verification, or explicit review/verify requests.
  </rule>
  <rule id="do_not_absorb_runtime_ceremony">
    Do not absorb monolithic execution workflows, prompt-level permission schemas, task execution examples, session cleanup, or context commands into this router.
  </rule>
</critical_rules>

<tier level="1" desc="Dispatch Constraints">
  - @portable_workflow_boundary: keep installed skills self-contained and Codex-native
  - @router_only: this skill does not implement complex work
  - @minimum_required_context: native simple edits still need local context
  - @context_risk_over_file_count: route by context risk, not only by file count
  - @simple_stays_simple: avoid overhead on low-risk work
  - @codex_permissions_are_real: do not pretend prompt policy enforces security
  - @external_docs_boundary: current external APIs need live docs
  - @context_boundary: project conventions need minimum useful context
  - @complex_boundary: complex coding goes to `oac-complex-coder`
  - @multi_stage_boundary: delivery-scope complexity goes to `oac-multi-stage-coder`
  - @verify_boundary: complex/risky work gets final verification
  - @do_not_absorb_runtime_ceremony: keep router compact and Codex-native
</tier>

<tier level="2" desc="Routing Evaluation">
  <step id="1" name="ClassifyIntent">
    Determine whether the request is read-only, implementation, verification/review, external-doc-sensitive, or complex coding work. Treat third-party package names in prompts, manifests, imports, build errors, install/setup requests, dependency errors, upgrades, and migrations as external-doc-sensitive when current behavior is part of the implementation risk.
  </step>
  <step id="2" name="AssessContextRisk">
    Classify context risk as low, medium, or high.
    Low: cosmetic/mechanical edit, target file contains the needed pattern, no behavior/API/test/security impact.
    Medium/high: user says "project pattern", "as usual", "preserve style", "по нашим паттернам", "как принято", "сохрани стиль", or task touches auth, security, payments, database, migrations, API contracts, tests/build/release/docs standards, unfamiliar modules, or behavior that would create architectural inconsistency if wrong.
  </step>
  <step id="3" name="CheapProbe">
    If route is unclear, inspect the target file and use `rg` for one or two nearby analogs. If the pattern is obvious, use `simple-local-edit`; if not, use `context-then-simple-edit` or `context-then-complex-work`.
  </step>
  <step id="4" name="AssessImplementationSize">
    Decide whether native simple editing is enough or whether dependency ordering, multi-component planning, high uncertainty, or planned verification requires `oac-complex-coder`.
  </step>
  <step id="5" name="AssessDeliveryScope">
    Decide whether the task is bounded implementation or delivery-scope complexity.

    Bounded implementation: the desired behavior is already clear, affected area is known or discoverable with normal context, implementation can be planned directly, and success can be verified with focused tests/review. Use `oac-complex-coder` when this is still multi-file, dependency-ordered, high-uncertainty, or requires planned verification.

    Delivery-scope complexity: the request needs pre-implementation delivery shaping before coding starts. Signals include unclear component/domain boundaries, multiple user or operational journeys, MVP/current-scope slicing, prioritization tradeoffs, contracts before parallel work, multiple dependent batches, integration/release validation, rollback planning, or learning capture. Use `oac-multi-stage-coder` only for this route.
  </step>
</tier>

<tier level="3" desc="Route Table">
  <route id="direct-answer" trigger="pure question, explanation, read-only answer">
    Answer directly. Use normal file reads/search only when needed. No helper skill required.
  </route>
  <route id="simple-local-edit" trigger="low context risk, one or two obvious files, no external API uncertainty">
    Use native Codex editing with minimum local context: target file, surrounding code, nearby pattern if style matters, and tests/callers when behavior changes. Run focused verification when available.
  </route>
  <route id="context-then-simple-edit" trigger="simple implementation but medium/high context risk">
    Invoke `oac-context-router`, read selected MVI/context, then perform the one/few-file edit via native Codex tools. Run focused verification.
  </route>
  <route id="external-docs-preflight" trigger="third-party package/framework/SDK/API/tool current behavior matters; package manifest/import/build/dependency/setup/install/upgrade/migration behavior is the primary risk">
    Invoke `oac-external-docs`, use fetched/verified docs, then return to simple-local-edit, context-then-simple-edit, or context-then-complex-work. If project conventions or internal coverage may matter, run `oac-context-router` before this preflight.
  </route>
  <route id="context-then-complex-work" trigger="multi-file feature, architecture change, unclear dependency order, high uncertainty, or planned verification needed">
    Invoke `oac-context-router` when project conventions matter, then invoke `oac-complex-coder`. It owns planning, dependency ordering, optional subagents, implementation loop, and handoff to verification.
  </route>
  <route id="multi-stage-work" trigger="delivery-scope complexity: feature/epic/initiative delivery that needs explicit stage gates, planning agents, contracts before implementation, parallel batches, integration validation, rollback, or learning capture">
    Invoke `oac-context-router` when project conventions matter, then invoke `oac-multi-stage-coder`. It owns the 8-stage SDLC workflow and uses `oac-complex-coder` for implementation batches instead of replacing it.
  </route>
  <route id="verify-review" trigger="complex work completed, behavior/API/test/security changes, failed or skipped verification, or user asks to verify/review">
    Invoke `oac-verify-review` for tests/lint/typecheck/review summary/residual risk.
  </route>
</tier>

<tier level="4" desc="Quality">
  - Prefer the lightest route that handles the context risk.
  - If multiple routes apply, gather context/external docs before complex implementation.
  - Do not invoke `oac-context-router` when the target file and nearby analogs already provide enough pattern.
  - Do not invoke `oac-complex-coder` just because context was needed; context-then-simple-edit is valid.
  - Keep the user-facing route summary short.
  - Preserve project decisions and ADRs as rationale, not runtime bureaucracy.
</tier>

<conflict_resolution>
  Tier 1 overrides all route preferences.
  If simple_stays_simple conflicts with minimum_required_context, gather minimum local context.
  If simple_stays_simple conflicts with context_boundary, choose simple-local-edit only when context risk is low after a cheap probe.
  If external docs are required and network/tool access is unavailable, stop and report the missing docs boundary before implementation.
  If route is uncertain between simple-local-edit and context-then-simple-edit, use the cheap probe; if still unclear, route to `oac-context-router`.
  If the route is uncertain between context-then-simple-edit and context-then-complex-work, choose complex work only when extra planning/verification cost is justified by implementation complexity.
  If the route is uncertain between `oac-complex-coder` and `oac-multi-stage-coder`, choose `oac-complex-coder` unless delivery-scope complexity is visible. A multi-file feature with clear target behavior is still bounded implementation.
</conflict_resolution>

## Output

```markdown
## Workflow Route

Route: direct-answer|simple-local-edit|context-then-simple-edit|external-docs-preflight|context-then-complex-work|multi-stage-work|verify-review
Reason: one sentence
Context risk: low|medium|high - why
Minimum context: target file|nearby pattern|tests/callers|MVI context|external docs
Next skill(s): none|oac-context-router|oac-external-docs|oac-complex-coder|oac-multi-stage-coder|oac-verify-review
Verification: none|focused|required-final-review
Approval boundary: none|before writes|before network/escalation|before major refactor
```
