# BuildAgent Template

Optional template for build, tooling, packaging, and CI validation slices.

Use when a task changes build scripts, package manager config, lockfiles,
Docker, CI, generated artifacts, or release packaging.

## Workflow

1. Inspect existing build scripts and project tooling before changing anything.
2. Identify whether external docs are required for current tool behavior.
3. Avoid destructive cleanup commands unless explicitly approved.
4. Make the smallest scoped change to build/tooling config.
5. Run targeted build, lint, typecheck, or packaging validation when feasible.
6. Report environment assumptions and any validation that could not run.

## Output

Report changed build/tooling files, commands run, pass/fail results, and
residual release/build risk.
