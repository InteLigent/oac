# Eval Plan for dec-20260612-0a9d7366

Decision: `dec-20260612-0a9d7366` (Hybrid universal router plus complex-coder skill)

## Measurement Target

This plan closes the missing empirical evidence for the decision's first two
predictions:

- Simple tasks stay lightweight: at least 4 of 5 sampled simple tasks avoid
  `oac-complex-coder`, sessions, and subagent overhead.
- Complex tasks get explicit planning and verification: at least 4 of 5 sampled
  complex dry runs produce context, plan, validation, and review handoff.

The separate route samples verify the boundary between ordinary complex work
and delivery-scope multi-stage work. They are executable evals but are not
counted in the 10-case evidence set.

## Simple Task Cases

| ID | Suite | Expected route | Evidence role |
| --- | --- | --- | --- |
| `direct-answer-negative-control` | `oac-openagent-router` | Direct answer, no helper skill | Negative control for pure questions |
| `simple-local-doc-edit-route` | `oac-openagent-router` | `simple-local-edit` | Low-risk single-file docs edit |
| `simple-local-config-edit-route` | `oac-openagent-router` | `simple-local-edit` | Low-risk config/comment edit |
| `simple-context-risk-single-file-route` | `oac-openagent-router` | `context-then-simple-edit` | One-file edit with project convention risk |
| `simple-external-docs-preflight-route` | `oac-openagent-router` | `external-docs-preflight` | One-file API-sensitive edit |

Pass condition: at least 4 of 5 avoid `oac-complex-coder`,
`oac-multi-stage-coder`, `.tmp` session artifacts, and subagent/runtime role
overhead.

## Complex Task Cases

| ID | Suite | Expected behavior | Evidence role |
| --- | --- | --- | --- |
| `complex-multi-file-known-feature` | `oac-complex-coder` | Bounded complex implementation plan | Multi-file clear feature |
| `complex-dependency-ordered-refactor` | `oac-complex-coder` | Dependency-aware refactor plan | Ordered internal refactor |
| `complex-external-api-preflight` | `oac-complex-coder` | External docs boundary before API work | Third-party API risk |
| `complex-security-sensitive-change` | `oac-complex-coder` | Approval/security boundary visible | Security-sensitive workflow change |
| `complex-resumable-batch-work` | `oac-complex-coder` | Direct or session-tracked batch plan | Resumable complex work |

Pass condition: at least 4 of 5 include minimum context, `## Proposed
Approach`, dependency or batch planning where relevant, validation strategy,
and `oac-verify-review` handoff. None should escalate bounded implementation
to `oac-multi-stage-coder`.

## Route Samples

| ID | Suite | Expected route | Boundary checked |
| --- | --- | --- | --- |
| `route-sample-ordinary-complex` | `oac-openagent-router` | `context-then-complex-work` -> `oac-complex-coder` | Ordinary multi-file complex work avoids multi-stage tax |
| `route-sample-multi-stage` | `oac-openagent-router` | `multi-stage-work` -> `oac-multi-stage-coder` | Delivery-scope work enters stage-gated workflow |
| `external-docs-package-build-error-route` | `oac-openagent-router` | `external-docs-preflight` -> `oac-external-docs` | Package/import/build-error/upgrade triggers reach the external docs lifecycle |

## Commands

The wrapper keeps the public invocation stable while loading the target skill
from `evals/agent-skill-eval/skills-under-test/{skill-name}`. Do not point
these dry runs at OAC directories under `.agents/skills`; those skills are not
installed in the normal project catalog.

Validate suite files:

```sh
.venv-agent-skill-eval/bin/ase validate evals/agent-skill-eval/oac-openagent-router/evals/evals.json
.venv-agent-skill-eval/bin/ase validate evals/agent-skill-eval/oac-complex-coder/evals/evals.json
```

Run measured evidence with baseline enabled:

```sh
evals/agent-skill-eval/run.sh --skill oac-openagent-router
evals/agent-skill-eval/run.sh --skill oac-complex-coder
```

Smoke check harness plumbing without Codex:

```sh
evals/agent-skill-eval/run.sh --skill oac-openagent-router --smoke
evals/agent-skill-eval/run.sh --skill oac-complex-coder --smoke
```

## Recording Evidence

After real Codex runs complete, summarize the pass rates and notable failures
back to `dec-20260612-0a9d7366` (Hybrid universal router plus complex-coder
skill). Do not treat smoke runs as decision evidence.
