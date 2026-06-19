# PrioritizationEngine Template

Purpose: sequence vertical slices by value, risk, dependency order, and critical
path.

Use during Prioritization.

## Output

```markdown
## Prioritized Scope

Current scope:
- <slice/task> - <why now>

Deferred scope:
- <slice/task> - <why deferred>

Critical path:
- <dependency chain>

Parallel candidates:
- <slice/task> - <why safe>

Risks:
- <risk and mitigation>
```

Scores such as RICE or WSJF are optional. Do not invent precision when simple
ordering is enough.
