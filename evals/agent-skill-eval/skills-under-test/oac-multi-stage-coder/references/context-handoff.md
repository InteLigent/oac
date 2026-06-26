# Context Handoff Reference

Use context handoff to keep multi-agent planning token-efficient. Store paths
and compact metadata, not copied source.

Read `planning-artifacts.md` before adding stage outputs. Store artifact ids,
contract ids, paths, summaries, and gate verdicts. Do not embed full artifact
content in the index.

## Context Index

Default path:

`.tmp/context-index/{feature}.json`

Use for automated agent handoff.

```json
{
  "feature": "feature-slug",
  "request": "operator request summary",
  "context_files": ["durable standards/workflow docs"],
  "reference_files": ["source/test/config/docs"],
  "external_context": [
    {
      "path": ".tmp/external-context/package/topic.md",
      "package": "package-name",
      "version": "latest|x.y.z|range",
      "fetched": "ISO timestamp",
      "source": "ctx7|official-docs|package-docs|release-notes|source-docs",
      "official_docs": "https://...",
      "read_only": true,
      "no_refetch": "Reuse unless task scope, package version, topic, or freshness changes."
    }
  ],
  "artifact_contracts": [
    "architecture.analysis.v1",
    "story.map.v1",
    "prioritization.plan.v1",
    "task.breakdown.v1",
    "contract.definition.v1",
    "architecture.decision-gate.v1",
    "implementation.handoff.v1"
  ],
  "stage_outputs": {
    "architecture": [
      {
        "artifact_id": "architecture-analysis",
        "contract_id": "architecture.analysis.v1",
        "path": null,
        "summary": "component and boundary summary",
        "gate_verdict": "pass"
      }
    ],
    "stories": [],
    "priorities": [],
    "tasks": [],
    "contracts": [],
    "decision_gates": [],
    "implementation_handoffs": []
  },
  "role_outputs": {
    "architecture-analyzer": ["architecture-analysis"],
    "story-mapper": [],
    "prioritization-engine": [],
    "task-manager": [],
    "contract-manager": []
  },
  "updated_at": "ISO timestamp"
}
```

## Session Context

Default path:

`.tmp/sessions/{session-id}/context.md`

Use when human-readable traceability matters.

Required sections:

- current request
- context files
- reference files
- external context fetched, including confirmed `.tmp/external-context/**` paths,
  fetched dates, source links, package/version, and read-only/no-refetch
  instruction
- stage outputs by artifact contract id
- gate verdicts and blocked/skipped reasons
- constraints
- exit criteria

## Role Context Slices

When delegating or emulating a planning role, pass the minimum useful slice:

- Architecture Analyzer: request, existing architecture/context files, relevant
  source references, known decisions.
- Story Mapper: request, `architecture.analysis.v1` summary/path, user/domain
  context, acceptance constraints.
- Prioritization Engine: `story.map.v1`, business/context signals, dependency
  constraints, effort confidence.
- Task Manager: Stage 1-3 artifacts, contract references if present,
  implementation context, external context paths when third-party behavior is
  critical, verification needs.
- Contract Manager: architecture boundaries, task/batch needs, existing API/data
  patterns, external compatibility evidence when relevant,
  security/compatibility constraints.

## Rules

- Local project context wins for project-specific facts.
- Shared/global context may only fill generic workflow/standards gaps.
- Do not paste full source files into handoff artifacts.
- Do not persist external docs into durable context or edit external evidence as
  implementation state.
- Refresh stale or mismatched external evidence through `oac-external-docs`, not
  by hand-editing `.tmp/external-context/**`.
- If an artifact is inline-only, store `path: null` and a compact summary.
