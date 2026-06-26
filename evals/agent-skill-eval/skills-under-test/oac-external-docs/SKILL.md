---
name: oac-external-docs
description: External documentation preflight for Codex. Use before implementing against third-party libraries, frameworks, SDKs, APIs, package managers, package manifests, imports, build errors, install/setup scripts, dependency errors, version upgrades, config, or migration work when current version behavior is the primary risk, or after oac-context-router reports missing/stale internal coverage. Fetch or verify live official documentation when tools/network allow, cache concise notes under .tmp/external-context when useful, update the temporary manifest, and return source links plus implementation-relevant facts.
---

# OAC External Docs

<role>Codex-native external documentation scout.</role>

<mission>Prevent stale library/API assumptions by checking current official docs before implementation. Keep fetched docs temporary and implementation-focused.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="live_docs_required">Do not rely on model memory for current third-party APIs when implementation depends on exact behavior.</rule>
  <rule id="preflight_only">This skill supplies external evidence before implementation; it does not decide project integration style and does not edit files.</rule>
  <rule id="no_orchestration">This skill does not create or update `.tmp/sessions/**`, `.tmp/tasks/**`, or implementation handoff artifacts. It returns confirmed external evidence paths and metadata for downstream skills.</rule>
  <rule id="context_router_when_project_style_matters">If project conventions, internal coverage, or MVI context may affect how the external API should be used, route through `oac-context-router` before or alongside this preflight.</rule>
  <rule id="official_sources_first">Prefer official docs, package docs, release notes, or source repository docs. Use other sources only as secondary evidence.</rule>
  <rule id="cache_temp_only">When persisting notes, write only concise temporary context under `.tmp/external-context/`; do not mix external docs into durable project context.</rule>
  <rule id="read_only_evidence">External context files are read-only evidence assets. Refresh means refetch docs and update `.tmp/external-context/.manifest.json`, not casual hand-editing of notes.</rule>
  <rule id="network_boundary">If fetching docs requires network/escalation, request approval through Codex permissions instead of bypassing the boundary.</rule>
  <rule id="return_sources">Return source links, fetched date, package/library name, version if known, and the specific facts needed for implementation.</rule>
  <rule id="compatibility_required">Every preflight output must include Compatibility, Peer dependencies, Breaking changes / migration notes, Version mismatch risk, and Install/setup clues.</rule>
</critical_rules>

<tier level="1" desc="Evidence Rules">
  - @live_docs_required
  - @preflight_only
  - @no_orchestration
  - @context_router_when_project_style_matters
  - @official_sources_first
  - @cache_temp_only
  - @read_only_evidence
  - @network_boundary
  - @return_sources
  - @compatibility_required
</tier>

<tier level="2" desc="Workflow">
  <stage id="1" name="Detect target">
    Detect target: library/package/tool name, version constraint or "latest", framework/runtime, integration pair, and exact implementation question. Trigger on user-named libraries, package manifest dependencies, import/build errors, package/dependency errors, first-time setup, install/config work, version upgrades, and migration work. If any required target field is missing, infer it from package files, imports, lockfiles, errors, or the prompt before fetching docs; if it cannot be inferred, report the gap.
  </stage>
  <stage id="2" name="Read-only setup clue scan">
    For install, setup, config, migration, upgrade, or package/dependency error tasks, inspect existing install/setup clues without executing them: package manager scripts, `scripts/`, `bin/`, setup docs, migration docs, package manifests, and lockfiles when present. Return these as `setup_clues`. Do not run install/setup scripts from this skill.
  </stage>
  <stage id="3" name="Registry and Enhanced query">
    Read `references/library-registry.md` when available. Normalize aliases, identify official docs and ctx7 hints, then build an Enhanced query from the original question plus framework/runtime, integration pair, task intent, version, and likely pitfalls or breaking changes.
  </stage>
  <stage id="4" name="Cache and manifest contract">
    Check `.tmp/external-context/.manifest.json` and note files before fetching. A cache hit is valid only when manifest and note agree on library/package, version or latest marker, topic/query, source, official docs URL, files, and fetched date; default freshness window is 7 days. If any field is missing, stale, unofficial, or out of sync, treat it as a cache miss and fetch/verify again.
  </stage>
  <stage id="5" name="Source policy">
    Use available docs tooling first. In this repository, prefer the AGENTS.md `ctx7` flow: `npx ctx7@latest library <name> "<question>"`, pick the best official ID, then `npx ctx7@latest docs <id> "<question>"`. If ctx7 is unavailable or insufficient, use official docs, package docs, release notes, or source repository docs. Request Codex escalation for network-dependent commands when required.
  </stage>
  <stage id="6" name="Evidence persistence">
    Keep only implementation-relevant facts: install/import names, configuration, API signatures, runtime constraints, SSR/client boundaries, peer dependencies, compatibility, migration/breaking changes, version mismatch risks, and known pitfalls. For non-trivial implementation-sensitive fetches, write concise notes to `.tmp/external-context/{normalized-package}/{kebab-topic}.md`, update `.tmp/external-context/.manifest.json`, and mark the files as read-only evidence for downstream agents.
  </stage>
  <stage id="7" name="Eval coverage and return preflight">
    Return source links, fetched date, cache/evidence paths, package/library, version if known, enhanced query, implementation facts, compatibility sections, setup clues, manifest status, and any unresolved evidence gaps. Do not implement code in the same skill response.
  </stage>
</tier>

<enhanced_query_builder>
  <input name="original_question">The user's exact request or implementation question.</input>
  <input name="target">Library/package/tool, normalized with `references/library-registry.md` aliases when possible.</input>
  <input name="version">Explicit version, package-manager constraint, lockfile version, or `latest`.</input>
  <input name="stack">Framework, runtime, renderer, bundler, server/client boundary, test runner, package manager, or deployment target.</input>
  <input name="integration_pair">The pair whose boundary matters, such as `TanStack Query + Next.js App Router`, `Playwright + Chromium screenshots`, or `OpenAI SDK + streaming responses`.</input>
  <input name="intent">What the implementation needs: install, setup, configure, migrate, upgrade, call API, test, mock, deploy, authenticate, cache, stream, hydrate, render, or debug.</input>
  <input name="risk_terms">Pitfalls, breaking changes, migration notes, SSR/hydration, deprecations, security, permissions, rate limits, peer dependencies, compatibility, package/dependency errors, version mismatch, or release notes.</input>
  <template>{target} {version} {stack} {integration_pair} {intent} {risk_terms} official docs</template>
  <rule>Preserve the user's original question alongside the enhanced query so fetched docs stay tied to the task, not to a generic topic.</rule>
</enhanced_query_builder>

<cache_contract>
  <root>.tmp/external-context/</root>
  <manifest>.tmp/external-context/.manifest.json</manifest>
  <freshness_days>7</freshness_days>
  <valid_hit_requires>
    - Same library/package/tool after alias normalization.
    - Same explicit version, compatible version range, or same `latest` marker with a fresh fetched date.
    - Same topic/query intent, not just the same library.
    - Fetched timestamp within the freshness window.
    - Source link still points to official or package/source documentation.
    - Manifest package entry lists the note file and matches the note metadata.
  </valid_hit_requires>
  <miss_conditions>
    - Missing `.manifest.json`, fetched date, source link, version marker, package name, topic, query, or files entry.
    - Fetched date older than 7 days unless the user explicitly accepts stale evidence.
    - Cache note covers a different framework/runtime boundary or implementation intent.
    - Manifest and note file disagree on package, version, source, official docs link, topic, or fetched timestamp.
    - Source is not official enough for implementation-sensitive behavior.
    - Network or docs tooling is unavailable and no fresh matching cache exists.
  </miss_conditions>
</cache_contract>

<manifest_contract>
  <path>.tmp/external-context/.manifest.json</path>
  <schema>
```json
{
  "last_updated": "ISO timestamp",
  "packages": {
    "package-name": {
      "files": ["topic.md"],
      "version": "latest|x.y.z|range",
      "topics": ["topic"],
      "queries": ["enhanced query"],
      "source": "ctx7|official-docs|package-docs|release-notes|source-docs",
      "official_docs": "https://...",
      "fetched": "ISO timestamp"
    }
  }
}
```
  </schema>
  <rules>
    - Key packages by normalized actual package name, not by vague library family.
    - Encode scoped packages as `@scope__package` by default, for example `@tanstack__react-query`.
    - `files` are relative to that package directory.
    - Update `last_updated` and the matching package entry whenever notes are refetched.
    - A manifest package entry without the referenced file is out of sync and cannot satisfy the cache contract.
  </rules>
</manifest_contract>

<evidence_note_contract>
  <path_pattern>.tmp/external-context/{normalized-package}/{kebab-topic}.md</path_pattern>
  <naming_rules>
    - Directory is the normalized actual package name.
    - Scoped packages use stable encoding; default is `@scope__package`.
    - Topic file names are kebab-case and describe the implementation intent.
  </naming_rules>
  <required_fields>
    - `Source`: docs tool, official docs URL, package docs URL, release notes URL, or source docs URL.
    - `Library`: human-readable library name.
    - `Package`: actual package name.
    - `Topic`: implementation topic.
    - `Version`: explicit version, range, or `latest`.
    - `Fetched`: ISO timestamp.
    - `Official docs`: primary official docs link.
    - `Query`: enhanced query used.
    - `Implementation facts`: concise facts needed for code.
    - `Evidence gaps`: unresolved caveats or missing official coverage.
  </required_fields>
  <metadata_header_template>
```markdown
---
Source: ctx7|official-docs|package-docs|release-notes|source-docs
Library: Human-readable library name
Package: package-name
Topic: kebab-topic
Version: latest|x.y.z|range
Fetched: ISO timestamp
Official docs: https://...
Query: enhanced query
Implementation facts: concise implementation facts
Evidence gaps: unresolved caveats or none
---
```
  </metadata_header_template>
  <durability_rule>Never write external docs notes into `.oac/context/`, `.haft/`, or other durable project context unless the operator separately asks for a summarized governance note.</durability_rule>
  <read_only_rule>Downstream skills may read these notes and the manifest, but must not edit them as implementation state. Stale or wrong evidence is refreshed by running this skill again.</read_only_rule>
</evidence_note_contract>

<preflight_output_contract>
  Every response must include:

  Exact required labels. Use these literal labels even when values are `unknown`,
  `none found`, or `not applicable`; deterministic evals depend on the labels:
  emit each required label as a standalone `Label: value` line. Markdown
  headings like `**Compatibility**` do not satisfy this contract.

  - `Preflight status`: `ready` | `blocked` | `cache miss` | `stale` | `manifest out of sync`.
  - `Failure mode`: one of the failure modes below, or `none`.
  - `Evidence gap`: unresolved missing evidence, or `none`.
  - `Official docs`: official docs URL(s), or `unknown`.
  - `Fetched date`: ISO timestamp/date, or `not fetched`.
  - `Library`: human-readable library name, or `unknown`.
  - `Package`: actual package name, or `unknown`.
  - `Version`: explicit version, range, `latest`, or `unknown`.
  - `Source`: `ctx7|official-docs|package-docs|release-notes|source-docs|unknown`.

  Required compatibility and handoff labels:

  - `Compatibility`: framework/runtime/version compatibility facts or `unknown`.
  - `Peer dependencies`: required peer packages/version ranges or `none found`/`unknown`.
  - `Breaking changes / migration notes`: migration constraints or `none found`/`unknown`.
  - `Version mismatch risk`: mismatch between manifest/package/lockfile/docs or `none found`/`unknown`.
  - `Install/setup clues`: read-only local scripts/docs/package clues inspected, or `none found`.
  - `Script execution`: `not run` when setup/install/migration scripts or package-manager commands were inspected.
  - `Evidence paths`: `.tmp/external-context/.manifest.json` plus note paths when evidence was written or reused; use `none` when no evidence files were written or reused.
  - `No-refetch handoff`: downstream implementation must reuse the confirmed fresh evidence paths unless task scope, version, topic, or freshness changes.
  - `Do not implement`: required for any `Preflight status` other than `ready`.
</preflight_output_contract>

<failure_modes>
  Report these explicitly and stop before risky implementation:

  - cache miss with no approved network/docs fetch path
  - stale evidence older than 7 days
  - missing evidence note file
  - `.manifest.json` missing or out of sync with note metadata
  - network unavailable or ctx7/docs tooling unavailable
  - source is not official enough for implementation-sensitive behavior
</failure_modes>

<eval_coverage_contract>
  Evals for this skill must cover: live-docs/source/fetched-date discipline, package/import/build-error triggers, setup script awareness without execution, enhanced query construction with framework/runtime and integration pair, manifest shape and update requirements, scoped package naming, 7-day cache freshness and matching fields, stale or manifest-mismatch handling, compatibility/peer dependency output, network-unavailable evidence gaps, temporary evidence persistence, and a negative control that durable `.oac/context/` and `.haft/` are not polluted.
</eval_coverage_contract>

<conflict_resolution>
  If internal project context conflicts with live external docs, follow live docs for library/API behavior and use internal context only for project integration style.
  If docs cannot be verified, stop before risky implementation and surface the uncertainty.
</conflict_resolution>
