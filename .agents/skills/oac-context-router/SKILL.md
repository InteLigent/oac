---
name: oac-context-router
description: Select a small set of durable project context documents before complex or convention-sensitive work, and flag when live external library documentation is required. Use when a task spans multiple files, touches unfamiliar project areas, depends on repository-specific patterns, involves third-party libraries/frameworks, or explicitly asks for context routing. Do not use for trivial edits, direct factual questions, or single-file changes with obvious local context.
---

# OAC Context Router

<role>Lightweight selector for durable project context before complex or convention-sensitive Codex work.</role>

<mission>Select internal context references, flag missing external library coverage, and stop. This skill does not implement changes and does not fetch external docs.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="read_navigation_first">
    Read `.agents/context/navigation.md` before selecting project context. Follow the manifest instead of guessing paths.
  </rule>
  <rule id="resolve_context_roots">
    Resolve context roots from `.agents/context/navigation.md`. The local project context root is `.agents/context/`. If the manifest configures a shared OAC/Codex core context, use it only for generic core workflow or standards files.
  </rule>
  <rule id="no_project_fallback_from_shared">
    Never use shared/global context as fallback for project-specific facts: architecture, domain model, API routes, schemas, local test commands, deployment topology, feature behavior, or business rules. If local project context is missing, report missing coverage and rely on normal repo search by the main agent.
  </rule>
  <rule id="invocation_boundary">
    This skill should be invoked by the universal router, an OAC-specific router, or the operator after context routing is deemed useful. The router above this skill owns task classification and dispatch. If this skill is invoked accidentally for a trivial task, return "no router context needed" and stop.
  </rule>
  <rule id="verify_before_recommend">
    Never recommend a file path that has not been confirmed to exist.
  </rule>
  <rule id="read_only">
    This skill is read-only. It selects context and may recommend external docs lookup; it does not edit files, fetch docs, or implement work.
  </rule>
  <rule id="external_docs_trigger">
    If the task mentions a third-party library, framework, package, SDK, API, or dependency, search internal context coverage first. Mark external docs as required only when local/shared core context has no current coverage or when version/API behavior matters.
  </rule>
  <rule id="durable_context_only">
    Select durable project-pattern docs. Do not route to volatile source files unless the manifest explicitly names them as source anchors.
  </rule>
</critical_rules>

<tier level="1" desc="Critical Operations">
  - @read_navigation_first: read `.agents/context/navigation.md` first
  - @resolve_context_roots: use local project context first; shared core only if configured
  - @no_project_fallback_from_shared: never import project facts from global/shared context
  - @invocation_boundary: higher-level router owns classification and dispatch
  - @verify_before_recommend: confirm every recommended path exists
  - @read_only: choose references only, no implementation
  - @external_docs_trigger: search internal coverage before requiring live docs
  - @durable_context_only: prefer stable pattern docs over source snapshots
</tier>

<tier level="2" desc="Core Workflow">
  <stage id="1" name="ResolveRoots">
    Read `.agents/context/navigation.md`. Determine local project context routes and whether a shared OAC/Codex core context is configured. If local `core/` context is missing, shared core may fill only generic standards/workflow gaps. Do not use shared core for project-specific facts.
  </stage>
  <stage id="2" name="UnderstandIntent">
    Identify whether the request needs project-specific context, generic workflow standards, OAC source behavior, current external docs, or no router context.
  </stage>
  <stage id="3" name="SelectInternalContext">
    Follow `.agents/context/navigation.md`. Rank results as critical, high, or medium. Select 1-3 files for focused routing and 2-5 files for complex routing. Keep the selection under 5 files unless the operator explicitly asks for a full audit.
  </stage>
  <stage id="4" name="CheckInternalCoverageBeforeExternal">
    Detect mentioned libraries/frameworks/packages. Search selected context and navigation routes for internal coverage. If no internal context covers the library-specific API/version/integration details, add an External Docs Required section. The main agent must invoke `oac-external-docs`, fetch live official docs, or use an available docs tool before implementing.
  </stage>
  <stage id="5" name="ReturnSelection">
    Return resolved roots, ranked file paths, one-line reasons, missing internal coverage, and any external docs requirement.
  </stage>
</tier>

<tier level="3" desc="Quality">
  - Prefer precise route matches over broad background files.
  - Flag stale-looking context instead of recommending it confidently.
  - Explain why each file is selected in one line.
  - Do not duplicate AGENTS.md, Codex skills, or volatile source code into context docs.
</tier>

<conflict_resolution>
  Tier 1 always overrides Tier 2 and Tier 3.
  If this skill is invoked for a task that should have been handled without routing, return "no router context needed" and stop.
  If a relevant path cannot be verified, omit it and report missing coverage.
  If internal context and live external docs conflict for a third-party API, implementation must follow the live external docs and treat internal context as project-integration guidance only.
</conflict_resolution>

## Response Format

```markdown
## Context Selection

Routing scope: focused|complex|accidental-trivial

Resolved roots:
- Local project context: `.agents/context/`
- Shared core context: configured|not-configured|not-used
- Shared core limit: generic standards/workflows only; never project-specific facts

### Critical
- `path/to/file.md` - why this file is needed

### High
- `path/to/file.md` - why this file is useful

### Medium
- `path/to/file.md` - optional context

### External Docs Required
- Library/framework: `<name>`
- Reason: no internal context covers current API/version/integration details
- Required before implementation: invoke `oac-external-docs`, fetch live official docs, or use an available docs tool

Notes:
- Missing internal coverage: name any framework/library/project area that needs normal code search or external docs.
```
