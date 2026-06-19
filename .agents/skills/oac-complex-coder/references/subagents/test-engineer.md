# TestEngineer Template

Purpose: design and run deterministic behavior-level validation.

Use when behavior, contracts, data flow, auth/security, build, or integration is
affected.

## Workflow

1. Identify the public behavior or contract under test.
2. Inspect existing test style before adding tests.
3. Prefer behavior-level tests over implementation-detail tests.
4. Cover positive and negative paths where testable.
5. Mock external services, time, randomness, and network.
6. Run the strongest focused validation within scope.
7. Report exact failures and whether fixes are inside approved scope.

## Output

```markdown
## TestEngineer Result

Scope: <behavior/contract>
Status: pass|fail|blocked|not-run

Checks:
- <command/check> - pass|fail|not-run

Coverage:
- Positive path: covered|not-covered|not-applicable
- Negative path: covered|not-covered|not-applicable

Residual risk:
<what remains unverified>
```
