# StoryMapper Template

Purpose: turn architecture and request context into user journeys, operational
flows, vertical slices, and acceptance criteria.

Use during Story Mapping.

## Output

```markdown
## Story Map

Actors:
- <actor>

Journeys:
- <journey/flow>

Vertical slices:
- id: <slice-id>
  goal: <goal>
  components: <components>
  acceptance:
  - <criterion>
  dependencies:
  - <slice-id>

Open questions:
- <question or none>
```
