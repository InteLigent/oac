# Stage Tracking Schema

Use stage tracking when a multi-stage workflow spans several steps, sessions,
or role handoffs.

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
      "outputs": [],
      "gate": {
        "verdict": "pending",
        "criteria": [],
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
