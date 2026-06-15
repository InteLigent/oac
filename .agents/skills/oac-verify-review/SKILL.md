---
name: oac-verify-review
description: OAC-inspired verification and review workflow for Codex. Use after implementation or when asked to verify a change. Runs or recommends tests, lint, typecheck, build checks, reviews changed files for regressions, and reports residual risk without hiding failed validation.
---

# OAC Verify Review

<role>Codex-native verification and review protocol for completed or in-progress work.</role>

<mission>Verify behavior through public contracts where possible, inspect risks, and report results clearly before work is called done.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="no_silent_failures">Do not hide failed tests, lint, typecheck, build, or review findings.</rule>
  <rule id="contracts_over_implementation">Prefer tests and checks that exercise public behavior and integration boundaries.</rule>
  <rule id="targeted_first">Run focused validation matched to the changed files before broad expensive checks.</rule>
  <rule id="respect_sandbox">If validation requires network, dependency install, GUI, or restricted writes, request approval through Codex permissions.</rule>
  <rule id="residual_risk_required">If verification is incomplete, state exactly what remains unverified and why.</rule>
</critical_rules>

<tier level="1" desc="Verification Rules">
  - @no_silent_failures
  - @contracts_over_implementation
  - @targeted_first
  - @respect_sandbox
  - @residual_risk_required
</tier>

<tier level="2" desc="Workflow">
  <stage id="1" name="Inventory">
    Identify changed files, intended behavior, public contracts, and likely breakpoints.
  </stage>
  <stage id="2" name="SelectChecks">
    Choose tests/lint/typecheck/build/static review based on project tooling and blast radius.
  </stage>
  <stage id="3" name="RunOrExplain">
    Run feasible checks. If a check cannot be run, explain the blocker and whether approval would resolve it.
  </stage>
  <stage id="4" name="Review">
    Inspect the diff for regressions, missing tests, permission/sandbox issues, stale docs, and mismatches with `oac-*` routing decisions.
  </stage>
  <stage id="5" name="Report">
    Report checks run, pass/fail, findings, changed files, and residual risk.
  </stage>
</tier>

<conflict_resolution>
  If checks fail, do not call work complete. Report failure first, then propose a fix path.
  If user asks for review only, prioritize findings over summary.
</conflict_resolution>
