# Stage Tracking Schema

Use stage tracking when a multi-stage workflow spans several steps, sessions,
or role handoffs.

Read `planning-artifacts.md` before populating `outputs`. Each output should
name the artifact contract it satisfies.

Default path:

`.tmp/sessions/{session-id}/stage-tracking.json`

```json
{
  "feature": "feature-slug",
  "session_id": "YYYY-MM-DD-feature-slug",
  "status": "active",
  "current_stage": "architecture-decomposition",
  "stages": [
    {
      "id": "architecture-decomposition",
      "name": "Architecture Decomposition",
      "status": "pending",
      "started_at": null,
      "completed_at": null,
      "outputs": [
        {
          "artifact_id": "architecture-analysis",
          "contract_id": "architecture.analysis.v1",
          "path": null,
          "summary": "component and boundary summary",
          "status": "ready"
        }
      ],
      "gate": {
        "verdict": "pending",
        "criteria": [
          {
            "name": "boundaries-clear",
            "status": "pending",
            "evidence": []
          }
        ],
        "notes": []
      },
      "errors": []
    }
  ],
  "created_at": "ISO timestamp",
  "updated_at": "ISO timestamp"
}
```

## Status Values

- `pending`
- `in_progress`
- `completed`
- `blocked`
- `failed`
- `skipped`

## Gate Verdicts

- `pass`
- `blocked`
- `failed`
- `skipped`

Every skipped stage needs a reason. Every failed gate stops progression.

## Output Contracts By Stage

- `architecture-decomposition`: `architecture.analysis.v1` plus optional
  `architecture.decision-gate.v1`.
- `story-mapping`: `story.map.v1`.
- `prioritization`: `prioritization.plan.v1`.
- `enhanced-task-breakdown`: `task.breakdown.v1`.
- `contract-definition`: `contract.definition.v1` plus optional
  `architecture.decision-gate.v1`.
- `implementation-batches`: `implementation.handoff.v1` and batch validation
  summaries returned by `oac-complex-coder`.

## Gate Criteria

Gate criteria should be small, observable checks. Use `status: pass`, `blocked`,
`failed`, or `skipped`; add a reason for anything except `pass`.
