# Story Mapper Template

Purpose: turn architecture and request context into user journeys, operational
flows, vertical slices, and acceptance criteria.

Use during Story Mapping.

## Shared References

- `../planning-artifacts.md` contract `story.map.v1`
- `architecture.analysis.v1` output from Stage 1 when available

## Use When

- User journeys, operational flows, or vertical slices are not already clear.
- Acceptance criteria need to be made testable before implementation planning.
- Work needs to be split by end-to-end value rather than technical layers.

Skip when the operator already supplied clear, testable slices.

## Inputs

- feature request
- architecture analysis summary or path when present
- user/domain context selected by `oac-context-router` when needed
- existing requirements, issue text, or acceptance criteria

## Output Contract

Produce `story.map.v1` as structured Markdown or a JSON-ready object. Persist to
`.tmp` only when it improves handoff or resumability.

```markdown
## Story Map

Contract: story.map.v1
Feature: [slug]
Status: draft|ready|blocked

Actors:
- [actor]

Journeys:
- id: [journey-id]
  actor: [actor]
  steps:
  - [ordered step]
  success:
  - [success criterion]
  edge_cases:
  - [edge case or none]

Vertical slices:
- id: [slice-id]
  goal: [goal]
  user_value: [observable value]
  components: [components]
  acceptance:
  - [criterion]
  dependencies:
  - [slice-id]

Stories:
- id: [story-id]
  title: [title]
  component_or_context: [component/context]
  acceptance:
  - [criterion]
  dependencies:
  - [story-id]

Open questions:
- [question or none]

Gate verdict: pass|blocked|failed|skipped
```

## Role-Specific Gate

- Slices deliver observable user or operator value.
- Acceptance criteria are concrete enough to test.
- Dependencies are explicit and acyclic or marked blocked.
- Stories align with architecture boundaries when Stage 1 produced them.
