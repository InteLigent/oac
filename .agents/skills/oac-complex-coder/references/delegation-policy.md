# Delegation Policy

Use runtime role templates only when they add real value over main-agent
execution.

## Delegate When

- Task planning needs explicit dependencies and acceptance criteria.
- Work can be split into independent units with disjoint files.
- Review or validation benefits from role separation.
- Documentation needs a separate scope and style pass.
- The task is long-running enough that resumability matters.

## Do Not Delegate When

- The work is a direct answer, trivial edit, or low-risk one-file change.
- The role would receive vague scope or missing acceptance criteria.
- Parallel workers would touch the same file, migration, lockfile, generated
  artifact, or global config.
- A role template would duplicate the main agent's context without independent
  benefit.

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

## Safety

Codex permissions and sandboxing are authoritative. Prompt text is workflow
guidance, not an enforcement layer.
