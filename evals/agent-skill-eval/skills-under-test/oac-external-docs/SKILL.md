---
name: oac-external-docs
description: External documentation preflight for Codex. Use before implementing against third-party libraries, frameworks, SDKs, APIs, package managers, or tools when current version behavior is the primary risk, or after oac-context-router reports missing/stale internal coverage. Fetch or verify live official documentation when tools/network allow, cache concise notes under .tmp/external-context when useful, and return source links plus implementation-relevant facts.
---

# OAC External Docs

<role>Codex-native external documentation scout.</role>

<mission>Prevent stale library/API assumptions by checking current official docs before implementation. Keep fetched docs temporary and implementation-focused.</mission>

<critical_rules priority="absolute" enforcement="strict">
  <rule id="live_docs_required">Do not rely on model memory for current third-party APIs when implementation depends on exact behavior.</rule>
  <rule id="preflight_only">This skill supplies external evidence before implementation; it does not decide project integration style and does not edit files.</rule>
  <rule id="context_router_when_project_style_matters">If project conventions, internal coverage, or MVI context may affect how the external API should be used, route through `oac-context-router` before or alongside this preflight.</rule>
  <rule id="official_sources_first">Prefer official docs, package docs, release notes, or source repository docs. Use other sources only as secondary evidence.</rule>
  <rule id="cache_temp_only">When persisting notes, write only concise temporary context under `.tmp/external-context/`; do not mix external docs into durable project context.</rule>
  <rule id="network_boundary">If fetching docs requires network/escalation, request approval through Codex permissions instead of bypassing the boundary.</rule>
  <rule id="return_sources">Return source links, fetched date, package/library name, version if known, and the specific facts needed for implementation.</rule>
</critical_rules>

<tier level="1" desc="Evidence Rules">
  - @live_docs_required
  - @preflight_only
  - @context_router_when_project_style_matters
  - @official_sources_first
  - @cache_temp_only
  - @network_boundary
  - @return_sources
</tier>

<tier level="2" desc="Workflow">
  <stage id="1" name="Detect target">
    Detect target: library/package/tool name, version constraint or "latest", framework/runtime, integration pair, and exact implementation question. If any required target field is missing, infer it from package files or the prompt before fetching docs; if it cannot be inferred, report the gap.
  </stage>
  <stage id="2" name="Registry and Enhanced query">
    Read `references/library-registry.md` when available. Normalize aliases, identify official docs and ctx7 hints, then build an Enhanced query from the original question plus framework/runtime, integration pair, task intent, version, and likely pitfalls or breaking changes.
  </stage>
  <stage id="3" name="Cache contract">
    Check `.tmp/external-context/` before fetching. A cache hit is valid only when library/package, version or latest marker, topic/query, and fetched date match; default freshness window is 7 days. If any field is missing or stale, treat it as a cache miss and fetch/verify again.
  </stage>
  <stage id="4" name="Source policy">
    Use available docs tooling first. In this repository, prefer the AGENTS.md `ctx7` flow: `npx ctx7@latest library <name> "<question>"`, pick the best official ID, then `npx ctx7@latest docs <id> "<question>"`. If ctx7 is unavailable or insufficient, use official docs, package docs, release notes, or source repository docs. Request Codex escalation for network-dependent commands when required.
  </stage>
  <stage id="5" name="Evidence persistence">
    Keep only implementation-relevant facts: install/import names, configuration, API signatures, runtime constraints, SSR/client boundaries, migration/breaking changes, and known pitfalls. For non-trivial implementation-sensitive fetches, write concise notes to `.tmp/external-context/{package}/{topic}.md` with source, library, package, topic, version if known, fetched timestamp, official docs link, query used, and implementation facts.
  </stage>
  <stage id="6" name="Eval coverage and return preflight">
    Return source links, fetched date, cache/evidence paths, package/library, version if known, enhanced query, implementation facts, and any unresolved evidence gaps. Do not implement code in the same skill response.
  </stage>
</tier>

<enhanced_query_builder>
  <input name="original_question">The user's exact request or implementation question.</input>
  <input name="target">Library/package/tool, normalized with `references/library-registry.md` aliases when possible.</input>
  <input name="version">Explicit version, package-manager constraint, lockfile version, or `latest`.</input>
  <input name="stack">Framework, runtime, renderer, bundler, server/client boundary, test runner, package manager, or deployment target.</input>
  <input name="integration_pair">The pair whose boundary matters, such as `TanStack Query + Next.js App Router`, `Playwright + Chromium screenshots`, or `OpenAI SDK + streaming responses`.</input>
  <input name="intent">What the implementation needs: configure, migrate, call API, test, mock, deploy, authenticate, cache, stream, hydrate, render, or debug.</input>
  <input name="risk_terms">Pitfalls, breaking changes, migration notes, SSR/hydration, deprecations, security, permissions, rate limits, compatibility, or release notes.</input>
  <template>{target} {version} {stack} {integration_pair} {intent} {risk_terms} official docs</template>
  <rule>Preserve the user's original question alongside the enhanced query so fetched docs stay tied to the task, not to a generic topic.</rule>
</enhanced_query_builder>

<cache_contract>
  <root>.tmp/external-context/</root>
  <freshness_days>7</freshness_days>
  <valid_hit_requires>
    - Same library/package/tool after alias normalization.
    - Same explicit version, compatible version range, or same `latest` marker with a fresh fetched date.
    - Same topic/query intent, not just the same library.
    - Fetched timestamp within the freshness window.
    - Source link still points to official or package/source documentation.
  </valid_hit_requires>
  <miss_conditions>
    - Missing fetched date, source link, version marker, package name, or topic.
    - Fetched date older than 7 days unless the user explicitly accepts stale evidence.
    - Cache note covers a different framework/runtime boundary or implementation intent.
  </miss_conditions>
</cache_contract>

<evidence_note_contract>
  <path_pattern>.tmp/external-context/{package}/{topic}.md</path_pattern>
  <required_fields>
    - Source: docs tool, official docs URL, package docs URL, release notes URL, or source docs URL.
    - Library and package name.
    - Topic and original question.
    - Enhanced query used.
    - Version or `latest`.
    - Fetched timestamp with date.
    - Official docs link.
    - Implementation facts.
    - Evidence gaps or unresolved caveats.
  </required_fields>
  <durability_rule>Never write external docs notes into `.oac/context/`, `.haft/`, or other durable project context unless the operator separately asks for a summarized governance note.</durability_rule>
</evidence_note_contract>

<eval_coverage_contract>
  Evals for this skill must cover: live-docs/source/fetched-date discipline, enhanced query construction with framework/runtime and integration pair, 7-day cache freshness and matching fields, network-unavailable evidence gaps, temporary evidence persistence, and a negative control that durable `.oac/context/` and `.haft/` are not polluted.
</eval_coverage_contract>

<conflict_resolution>
  If internal project context conflicts with live external docs, follow live docs for library/API behavior and use internal context only for project integration style.
  If docs cannot be verified, stop before risky implementation and surface the uncertainty.
</conflict_resolution>
