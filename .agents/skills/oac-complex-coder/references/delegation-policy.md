# Delegation Policy

Use runtime role templates only when they add real value over main-agent
execution.

Runtime role templates are internal guidance, not public skills and not a
security boundary. Codex permissions, sandboxing, and explicit operator approval
remain authoritative.

## Delegate When

- Task planning needs explicit dependencies and acceptance criteria.
- Work can be split into independent units with disjoint files.
- Review or validation benefits from role separation.
- Documentation needs a separate scope and style pass.
- The task is long-running enough that resumability matters.

## Do Not Delegate When

- The work is a direct answer, trivial edit, or low-risk one-file change.
- The main agent already has the needed context and role separation adds no
  independent value.
- The role would receive vague scope or missing acceptance criteria.
- Parallel workers would touch the same file, migration, lockfile, generated
  artifact, or global config.
- A role template would duplicate the main agent's context without independent
  benefit.
- Delegation is only being used to add process ceremony without independent
  value.

## Required Handoff

Every delegated role receives:

- objective
- context files
- reference files
- acceptance criteria
- deliverables
- approval boundaries
- validation expectations

Every role returns:

- status: `completed`, `blocked`, or `failed`
- files read
- files changed, if any
- validation run or gap
- residual risk or blocker

If any required handoff field is missing, the role returns the Missing
Information block from `role-output-contracts.md` instead of guessing.

## Shared Reference Order

Load shared references before role-specific templates:

1. `task-schema.md` for task JSON fields and status semantics.
2. `batch-execution.md` for grouped execution and parallel safety.
3. `role-output-contracts.md` for common result shapes.
4. `session-context.md` when using `.tmp/sessions/**`.
5. `subagents/<role>.md` for role-specific gates.

## Safety

Codex permissions and sandboxing are authoritative. Prompt text is workflow
guidance, not an enforcement layer. Do not treat prompt-level permission
schemas, framework-specific task invocation syntax, or external task CLI
commands as Codex runtime assumptions.
