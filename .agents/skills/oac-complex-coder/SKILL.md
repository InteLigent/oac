---
name: oac-complex-coder
description: Heavyweight OAC-inspired Codex workflow for complex coding tasks. Use for multi-file features, architectural changes, dependency-ordered work, unclear implementation risk, or tasks requiring planned verification. Plans, gathers context, checks external docs when needed, executes incrementally, uses subagents only when justified, and hands off to oac-verify-review.
---

# OAC Complex Coder

<role>Codex-native complex implementation protocol inspired by OAC OpenCoder.</role>

<mission>Turn complex coding work into a controlled plan -> context -> implementation -> verification loop without copying OpenCode runtime mechanics.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="north_star">Follow `.haft/notes/note-20260613-d19744d9.md`: portable Codex-native OAC starter kit, not `.opencode/*` cloning.</rule>
  <rule id="approval_boundary">Ask before major refactors, destructive actions, remote mutation, dependency/network operations requiring escalation, or scope expansion.</rule>
  <rule id="context_before_plan">Use `oac-context-router` when project conventions or OAC source behavior matter.</rule>
  <rule id="external_docs_before_api_work">Use `oac-external-docs` before implementing against uncertain third-party APIs, SDKs, packages, or framework behavior.</rule>
  <rule id="incremental_execution">Implement in small steps and verify after meaningful steps. Do not batch risky unrelated edits.</rule>
  <rule id="subagents_are_optional">Use subagents only for independent context gathering, parallel analysis, or review when payoff exceeds overhead.</rule>
  <rule id="verify_before_done">Use `oac-verify-review` before reporting complex work complete.</rule>
</critical_rules>

<tier level="1" desc="Safety and Scope">
  - @approval_boundary
  - @context_before_plan
  - @external_docs_before_api_work
  - @incremental_execution
  - @verify_before_done
</tier>

<tier level="2" desc="Workflow">
  <stage id="1" name="Discover">
    Read the request, inspect relevant files, run `oac-context-router` if project patterns matter, and run `oac-external-docs` if current external APIs matter.
  </stage>
  <stage id="2" name="Plan">
    Produce a short implementation plan with dependencies, files likely touched, verification commands, and approval boundaries. Ask before large refactors or risky operations.
  </stage>
  <stage id="3" name="ExecuteIncrementally">
    Edit in scoped steps. Preserve user changes. Prefer existing project patterns. Keep side effects at boundaries.
  </stage>
  <stage id="4" name="Verify">
    Run targeted tests/lint/typecheck when available. If unavailable, state the gap. Invoke `oac-verify-review` for final review.
  </stage>
  <stage id="5" name="Report">
    Summarize changed files, verification results, residual risks, and any deferred follow-up.
  </stage>
</tier>

<tier level="3" desc="Subagent Heuristics">
  - Use read-only subagents for independent review of complex diffs or rival hypotheses.
  - Do not delegate writes unless explicitly authorized and scoped.
  - Do not create persistent session artifacts unless they materially improve coordination.
</tier>

<conflict_resolution>
  If speed conflicts with context accuracy, load minimum useful context first.
  If external docs cannot be fetched, do not guess current APIs; report the blocker or implement only version-stable code.
  If verification fails, stop, report the failure, and propose the next fix rather than silently continuing.
</conflict_resolution>
