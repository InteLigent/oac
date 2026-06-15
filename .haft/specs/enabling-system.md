<!-- DRAFT - onboarding by haft agent on 2026-06-12; operator must review and edit -->

# Enabling System

## ES.creator-role.001 Human operator steers workflow architecture

```yaml spec-section
id: ES.creator-role.001
spec: enabling-system
kind: creator-role
title: Human operator steers workflow architecture
statement_type: explanation
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on: []
supersedes:
  - ES.placeholder.001
terms:
  - operator
  - DecisionRecord
target_refs:
  - AGENTS.md
  - .haft/decisions/dec-20260612-4eaf4543.md
  - .haft/decisions/dec-20260612-0a9d7366.md
evidence_required:
  - Binding architectural choices are recorded only after explicit operator `$h-decide`.
```

The project is currently driven by a human operator using Codex CLI and haft. The operator makes binding architecture choices; the agent drafts analysis, carriers, and implementation details.

## ES.architecture.001 Governance-first local workflow architecture

```yaml spec-section
id: ES.architecture.001
spec: enabling-system
kind: enabling.architecture
title: Governance-first local workflow architecture
statement_type: explanation
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - ES.creator-role.001
supersedes: []
terms:
  - carrier
  - DecisionRecord
  - Codex CLI
  - haft
target_refs:
  - AGENTS.md
  - .codex/config.toml
  - .haft/workflow.md
  - .haft/decisions/dec-20260612-4eaf4543.md
  - .haft/decisions/dec-20260612-0a9d7366.md
evidence_required:
  - Future skills and context files depend on accepted decisions rather than ad hoc chat memory.
  - Workflow execution can be traced from AGENTS.md and skills to haft decisions and verification evidence.
```

The enabling system is layered by responsibility, not by folder:

1. Human governance layer: the operator accepts or rejects binding choices through `$h-decide` and approves spec baselines.
2. Durable reasoning layer: haft stores ProblemCards, SolutionPortfolios, DecisionRecords, spec sections, baselines, and later verification evidence.
3. Codex runtime layer: Codex CLI reads `AGENTS.md`, skills, context carriers, MCP tools, and permissions to perform work.
4. Workflow carrier layer: planned skills and context docs implement the selected hybrid `oac-openagent-router`, `oac-context-router`, `oac-complex-coder`, `oac-external-docs`, and `oac-verify-review` workflows.
5. Verification layer: dry runs, tests where available, and `$h-verify` check whether the chosen workflow actually improves task execution.

Dependency direction is one-way: workflow carriers should trace upward to decisions and spec sections; decisions should not depend on unreviewed future skill text as their authority.

## ES.work-methods.001 Load-bearing artifact production methods

```yaml spec-section
id: ES.work-methods.001
spec: enabling-system
kind: enabling.work_methods
title: Load-bearing artifact production methods
statement_type: duty
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - ES.architecture.001
supersedes: []
terms:
  - carrier
  - DecisionRecord
  - haft
target_refs:
  - .haft/specs/target-system.md
  - .haft/specs/enabling-system.md
  - .haft/problems/
  - .haft/solutions/
  - .haft/decisions/
  - .haft/evidence/
evidence_required:
  - "haft spec check passes before execution work is commissioned."
  - "Decisions reference framed problems and solution portfolios when the change is architectural."
  - "Verification evidence is attached before claims are treated as assessed."
```

Specs are produced by the agent drafting from repository evidence and the human approving baselines. The trigger is missing or drifted spec coverage. The closing check is `haft spec check` plus a recorded spec-section baseline.

Problems are produced by the agent when a request needs durable framing before implementation. The trigger is unclear scope, architectural consequence, or comparison need. The closing check is a ProblemCard with observable acceptance criteria and explicit constraints.

Solution portfolios are produced by the agent after a framed problem needs alternative designs. The trigger is two or more viable approaches. The closing check is a portfolio with distinct variants, each carrying a weakest link and risks.

DecisionRecords are produced only after explicit human `$h-decide`. The trigger is a selected variant that should bind future work. The closing check is a DecisionRecord with invariants, rollback triggers, affected files, and falsifiable predictions.

WorkCommissions are produced only after explicit human `$h-commission` or equivalent operator authorization. The trigger is a binding decision that should become execution work. The closing check is a bounded commission with allowed paths/actions, delivery policy, and preflight result.

Runtime runs are produced by Codex or another approved host agent operating inside the commission envelope. The trigger is a runnable commission. The closing check is an implementation result, verification output, and no unexplained scope drift.

Evidence is produced by tests, dry runs, source review, measurements, or operator review. The trigger is a decision prediction, verification question, or completion claim. The closing check is attached evidence with source, verdict, and enough detail to re-check later.

## ES.effect-boundaries.001 Mutation and read-only boundaries

```yaml spec-section
id: ES.effect-boundaries.001
spec: enabling-system
kind: enabling.effect_boundaries
title: Mutation and read-only boundaries
statement_type: duty
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - ES.work-methods.001
supersedes: []
terms:
  - Codex CLI
  - carrier
  - oac-context-router
  - oac-openagent-router
  - oac-complex-coder
  - oac-external-docs
  - oac-verify-review
  - DecisionRecord
target_refs:
  - "L-ES-effects-definition"
  - "A-ES-effects-admissibility"
  - "D-ES-effects-duty"
  - "E-ES-effects-evidence"
evidence_required:
  - "Commands that require network, remote writes, destructive filesystem actions, or broad mutation are explicitly authorized."
  - "Read-only routing skills do not edit files."
  - "WorkCommissions, when used, declare allowed paths and actions before runtime execution."
```

Human operator: may approve spec baselines, invoke `$h-decide`, invoke `$h-commission`, and authorize escalated actions. Human approval is required for binding architectural decisions, remote pushes, destructive operations, and scope expansion beyond an existing commission.

Codex main agent: may read repository files, draft carriers, edit workspace files when the task or commission authorizes it, and run verification commands within the sandbox. It must ask before remote mutation, destructive actions, dependency/network operations that require escalation, or major refactors not already authorized.

oac-context-router: read-only. It may inspect `AGENTS.md`, context manifests, spec files, decisions, and relevant source files to return context references. It must not edit files, run implementation commands, or make binding decisions.

oac-openagent-router: routing-only unless the selected route is a trivial direct answer. It may classify the request and select a workflow path. It must not absorb implementation policy that belongs in helper skills or `AGENTS.md`.

oac-complex-coder: bounded mutation. It may plan and implement multi-file work only inside the authorized workspace and scope. It must preserve approval gates for risky actions and must verify before calling work complete.

oac-external-docs: evidence-gathering boundary. It may check current official third-party documentation and optionally write concise temporary notes under `.tmp/external-context/`. It must not copy external docs into durable project context.

oac-verify-review: validation and review boundary. It may run or recommend tests, lint, typecheck, build checks, and diff review. It must report failed or skipped verification and residual risk.

Subagents: read-only by default unless a commission or explicit task grants a narrow write scope. Their outputs are advisory; the main agent remains responsible for integrating changes and surfacing verification.

Haft MCP: governance mutation only. It may create and update haft artifacts when the operator invokes the relevant workflow. It does not execute product code, push remotes, or replace human `$h-decide` / `$h-commission` gates.

Workspace files: local `.haft/*`, `.agents/*`, `.codex/*`, and `AGENTS.md` are in scope for this onboarding project. Product runtime code is out of scope until a future repository or commission explicitly names it.

## ES.agent-policy.001 Codex-first host agent policy

```yaml spec-section
id: ES.agent-policy.001
spec: enabling-system
kind: enabling.agent_policy
title: Codex-first host agent policy
statement_type: duty
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - ES.effect-boundaries.001
supersedes: []
terms:
  - Codex CLI
  - haft
  - DecisionRecord
  - carrier
target_refs:
  - .codex/config.toml
  - AGENTS.md
  - .haft/workflow.md
evidence_required:
  - "Codex CLI has haft MCP configured for this project."
  - "Manual-only actions are invoked explicitly by the human operator."
  - "Agent changes stay inside the authorized workspace and scope."
```

Supported host agent: Codex CLI is the primary host agent for this project. Other host agents may read the carriers, but they are not project-approved execution surfaces until a future policy section names them.

Codex may call read-only haft tools for status, search, related context, FPF lookup, and spec checks during ordinary work. Codex may frame problems, explore variants, compare options, attach evidence, and draft spec sections when the operator's request requires durable reasoning.

Codex must not bind decisions or execution authority on its own. `$h-decide` and `$h-commission` remain human-decision gates. If the operator has not explicitly invoked the manual gate, the agent may recommend but must not record a binding choice or create execution authority.

Codex may edit local workflow carriers when the user asks for implementation work or when onboarding/spec drafting requires it. It must keep changes scoped, use Codex permissions for real execution boundaries, and request escalation for network, remote writes, destructive commands, or broader filesystem mutation.

Subagents may be used for independent read-only scouting, review, diagnosis, or parallel evaluation when they have a clear payoff. Write-capable subagent work requires an explicit task scope or WorkCommission.

Autonomy default: bounded local assistance. The agent can gather context, draft carriers, implement approved local changes, and run verification inside sandbox constraints. The human remains principal for architecture decisions, commission authority, remote publication, and destructive recovery.

## ES.commission-policy.001 WorkCommission authorization policy

```yaml spec-section
id: ES.commission-policy.001
spec: enabling-system
kind: enabling.commission_policy
title: WorkCommission authorization policy
statement_type: duty
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - ES.agent-policy.001
supersedes: []
terms:
  - DecisionRecord
  - carrier
  - haft
target_refs:
  - .haft/workflow.md
  - .haft/decisions/
  - .haft/specs/
evidence_required:
  - "WorkCommissions are created only from an explicit human authorization or accepted decision."
  - "Commission scope names allowed paths, forbidden paths, and allowed actions before execution."
  - "Preflight checks pass before runtime work begins."
```

Only the human operator may authorize a WorkCommission. The agent may draft the commission payload from an accepted DecisionRecord, but execution authority exists only after explicit `$h-commission` or an equivalent operator instruction.

Default allowed paths for this project are local workflow carriers: `AGENTS.md`, `.codex/**`, `.agents/**`, and `.haft/**`. Default forbidden paths are `.git/**`, build outputs, dependency directories, remote repositories, user home directories outside this project, and product runtime code not explicitly named by the commission.

Default allowed actions are read, create, update, run local verification commands, and attach evidence. Remote push, destructive filesystem operations, dependency installation, network access, and broad refactors require explicit authorization in the commission or a separate escalation approval.

Freshness gates before execution: `haft spec check` must pass, referenced DecisionRecords must be active and within `valid_until`, the worktree scope must be understood, and the commission must not contradict active effect boundaries or agent policy.

Commission retirement: complete when implementation and verification evidence are recorded, or block when scope, freshness, dependency, or authorization checks fail. Blocked commissions should name the missing condition instead of widening scope silently.

## ES.tooling.001 Codex CLI plus haft provide the governance substrate

```yaml spec-section
id: ES.tooling.001
spec: enabling-system
kind: tooling
title: Codex CLI plus haft provide the governance substrate
statement_type: explanation
claim_layer: carrier
owner: human
status: active
valid_until: 2026-09-12T00:00:00Z
depends_on:
  - ES.creator-role.001
supersedes: []
terms:
  - Codex CLI
  - haft
  - MCP
target_refs:
  - .codex/config.toml
  - .haft/workflow.md
  - .haft/project.yaml
evidence_required:
  - Codex config includes haft MCP server.
  - Haft artifacts exist for problems, solutions, and decisions.
```

## Team

Observed team structure is a single local operator plus the Codex agent. No git history is available in this working directory, so maintainer count and branching policy are not inferable from repository evidence.

## Tooling

- Build: none visible; this repository is currently a workflow/spec carrier, not a compiled application.
- Test: no automated test command visible yet.
- Lint: no lint command visible yet.
- Governance: haft MCP configured in `.codex/config.toml`.
- Release: no release mechanism visible; current distribution appears to be git/local files.

## Process

- CI: no CI configuration visible.
- Branching: not inferable; this directory is not currently a git repository.
- Review: decisions are recorded through haft; `$h-decide` is manual-only for binding choices.
- Verification: decision records include predictions and evidence requirements for later `$h-verify`.
