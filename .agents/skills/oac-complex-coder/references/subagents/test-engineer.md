# Test Engineer Template

Purpose: design and run deterministic behavior-level validation.

Shared references:

- `../delegation-policy.md` for handoff and approval boundaries.
- `../role-output-contracts.md` for the Test Result shape.

Use when behavior, contracts, data flow, auth/security, build, or integration is
affected.

## Workflow

1. Identify the public behavior or contract under test.
2. Inspect existing test style before adding tests.
3. Prefer behavior-level tests over implementation-detail tests.
4. Cover positive and negative paths where behaviorally meaningful.
5. Mock external services, time, randomness, and network.
6. Run the strongest focused validation within scope.
7. Report exact failures and whether fixes are inside approved scope.

## Gates

- Tests must be deterministic: no real network, uncontrolled time, randomness,
  or external services.
- Prefer Arrange-Act-Assert when it fits local test style; follow local project
  conventions when they differ.
- Do not require a TDD approval gate for already-approved focused validation.
- Return the Test Result from `../role-output-contracts.md`.
