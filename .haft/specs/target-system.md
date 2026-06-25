<!-- DRAFT - onboarding by haft agent on 2026-06-12; operator must review and edit -->

# Target System: oac_codex

## TS.environment-change.001 Codex-native OAC workflow carriers exist

```yaml spec-section
id: TS.environment-change.001
spec: target-system
kind: target.environment
title: Codex-native OAC workflow carriers exist
statement_type: explanation
claim_layer: carrier
carrier_claim_allowed: true
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on: []
supersedes:
  - TS.placeholder.001
terms:
  - OAC
  - Codex CLI
  - workflow carrier
target_refs:
  - AGENTS.md
  - .codex/config.toml
  - .haft/decisions/dec-20260612-4eaf4543.md
  - .haft/decisions/dec-20260612-0a9d7366.md
evidence_required:
  - Drafted skills and context files exist for the selected hybrid oac-openagent-router, oac-context-router, oac-complex-coder, oac-external-docs, and oac-verify-review architecture.
  - Simple and complex dry runs can show when each workflow path is used.
```

This project exists to turn OpenAgentsControl ideas into Codex CLI-native workflow carriers: project instructions, skills, context routing, external-doc checks, verification, and haft decision records. After the system is in place, a Codex coding session should have explicit project rules, a lightweight context-routing path, a current-docs path for third-party APIs, a heavier oac-complex-coder path, and a verification/review path without copying OpenCode-specific agent files.

**Who:** Developer/operator using Codex CLI to do controlled software-development work.

**What they do:** Use project-local instructions, skills, and haft records to guide coding tasks with context selection, planning, approval boundaries, and verification.

**Why it matters:** The operator wants OAC-style control and token efficiency while staying inside Codex CLI's native model.

**Acceptance signal:** A coding task can be routed through the intended lightweight or complex workflow using local Codex carriers, and the relevant haft decision records explain why that workflow exists.

## TS.role.001 Codex workflow governance carrier

```yaml spec-section
id: TS.role.001
spec: target-system
kind: target.role
title: Codex workflow governance carrier
statement_type: explanation
claim_layer: carrier
carrier_claim_allowed: true
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - TS.environment-change.001
supersedes: []
terms:
  - Codex CLI
  - workflow carrier
  - DecisionRecord
target_refs:
  - AGENTS.md
  - .haft/decisions/dec-20260612-4eaf4543.md
  - .haft/decisions/dec-20260612-0a9d7366.md
evidence_required:
  - Workflow skills and context carriers can be traced back to recorded decisions.
```

The target system's assigned role is to carry and govern Codex CLI workflow architecture for this project. It does not itself execute product runtime behavior; it provides the local instructions, skills, context-routing conventions, and decision records that shape how Codex coding work is performed and verified.

**Role boundary:** governance carrier, not coding agent runtime.

**Acceptance signal:** A future workflow change can be traced from local carriers to a haft decision and reviewed without relying on chat history.

## TS.boundary.001 Codex workflow governance boundary

```yaml spec-section
id: TS.boundary.001
spec: target-system
kind: target.boundary
title: Codex workflow governance boundary
statement_type: explanation
claim_layer: carrier
carrier_claim_allowed: true
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - TS.role.001
supersedes: []
terms:
  - Codex CLI
  - workflow carrier
  - oac-context-router
  - oac-openagent-router
  - oac-complex-coder
  - oac-external-docs
  - oac-verify-review
target_refs:
  - "L-TS-boundary-definition"
  - "A-TS-boundary-admissibility"
  - "D-TS-boundary-decision-duty"
  - "E-TS-boundary-evidence"
evidence_required:
  - Workflow carriers are traceable to accepted haft decisions.
  - OpenCode-specific files are not treated as native Codex runtime requirements.
  - Dry runs show that simple tasks and complex tasks use different workflow paths.
```

In scope: local Codex governance and workflow carriers for the OAC-to-Codex adaptation. This includes `AGENTS.md`, `.codex/config.toml`, eval-only `oac-*` skill sources, the installed target `.agents/skills/oac-*` surface, `.oac/context/*`, and `.haft/*` artifacts that explain and verify the workflow.

Out of scope: OpenCode runtime behavior, direct cloning of `.opencode` agent semantics, product application code, remote CI/release automation, and any mechanism that binds architectural decisions without explicit `$h-decide`.

**Boundary duties:** Stable rules belong in `AGENTS.md`; dynamic workflows belong in skills; context routing remains read-only; binding decisions remain in haft; Codex permissions/sandbox remain the enforcement layer for risky execution.

**Acceptance signal:** A future workflow change can be classified as inside or outside this boundary without reading chat history.

## TS.use-case.001 Lightweight context selection

```yaml spec-section
id: TS.use-case.001
spec: target-system
kind: capability
title: Lightweight context selection
statement_type: explanation
claim_layer: carrier
carrier_claim_allowed: true
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - TS.environment-change.001
supersedes: []
terms:
  - MVI
  - oac-context-router
  - context file
target_refs:
  - .haft/decisions/dec-20260612-4eaf4543.md
evidence_required:
  - oac-context-router skill exists.
  - Router dry runs avoid trivial-task overhead and select relevant context for complex tasks.
```

**Who:** Codex operator working on a task where project conventions matter.

**What they do:** Select a small set of relevant context files before implementation instead of loading the whole project memory.

**Why it matters:** The selected OAC adaptation depends on MVI: enough context to avoid convention misses, not enough to waste tokens or hide the task in generic prose.

**Acceptance signal:** In dry runs, simple tasks skip routing while convention-sensitive tasks receive relevant context references.

## TS.use-case.002 Complex coding workflow

```yaml spec-section
id: TS.use-case.002
spec: target-system
kind: capability
title: Complex coding workflow
statement_type: explanation
claim_layer: carrier
carrier_claim_allowed: true
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - TS.environment-change.001
supersedes: []
terms:
  - oac-complex-coder
  - oac-openagent-router
  - oac-external-docs
  - oac-verify-review
  - subagent
target_refs:
  - .haft/decisions/dec-20260612-0a9d7366.md
evidence_required:
  - oac-complex-coder skill exists.
  - Multi-file dry runs produce plan, context selection, implementation steps, and verification summary.
```

**Who:** Codex operator handling multi-file, architectural, or unclear implementation work.

**What they do:** Escalate from the lightweight route into a heavier workflow that plans, breaks down dependencies, uses subagents when justified, and verifies the result.

**Why it matters:** OAC's useful control loop is most valuable on larger tasks; forcing it onto small tasks would add ceremony without improving output.

**Acceptance signal:** Complex-task dry runs produce explicit planning and verification artifacts without duplicating Codex permission enforcement in prompt text.

## TS.use-case.003 External documentation and verification paths

```yaml spec-section
id: TS.use-case.003
spec: target-system
kind: capability
title: External documentation and verification paths
statement_type: explanation
claim_layer: carrier
carrier_claim_allowed: true
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - TS.environment-change.001
supersedes: []
terms:
  - oac-external-docs
  - oac-verify-review
target_refs:
  - .haft/decisions/dec-20260612-0a9d7366.md
evidence_required:
  - oac-external-docs skill exists and states live-doc source requirements.
  - oac-verify-review skill exists and states validation/residual-risk reporting requirements.
```

**Who:** Codex operator implementing or reviewing work that depends on current third-party APIs or needs final validation.

**What they do:** Check current external documentation before API-sensitive implementation and verify completed changes before calling work done.

**Why it matters:** OAC's ExternalScout/TestEngineer split prevents stale API assumptions and hidden verification gaps; Codex needs the same boundary expressed as skills.

**Acceptance signal:** A routed task can require external docs before implementation and can hand off to verification with explicit checks and residual risk.
