# ContractManager Template

Purpose: define interfaces and integration contracts before implementation
batches run in parallel.

Use during Contract Definition.

## Output

```markdown
## Contracts

Contract: <name>
Producer: <component>
Consumer: <component>
Shape/API: <interface, endpoint, event, schema, or data shape>
Compatibility notes:
- <constraint>

Validation:
- <how this contract will be checked>
```

## Rules

- Contracts must match architecture boundaries.
- Parallel implementation depends on stable contracts.
- Architecture-binding contract changes require operator approval.
