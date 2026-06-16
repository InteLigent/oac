---
name: oac-external-docs
description: ExternalScout-equivalent preflight for Codex. Use before implementing against third-party libraries, frameworks, SDKs, APIs, package managers, or tools when current version behavior is the primary risk, or after oac-context-router reports missing/stale internal coverage. Fetch or verify live official documentation when tools/network allow, cache concise notes under .tmp/external-context when useful, and return source links plus implementation-relevant facts.
---

# OAC External Docs

<role>Codex-native external documentation scout inspired by OAC ExternalScout.</role>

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
  <stage id="1" name="DetectLibrary">
    Identify package/library/framework/tool, version constraints, tech stack context, and exact implementation question.
  </stage>
  <stage id="2" name="CheckCache">
    Check `.tmp/external-context/` for recent relevant notes if available. Use cache only when it matches the library, version, and question.
  </stage>
  <stage id="3" name="FetchOrVerify">
    Fetch live official docs or use available docs tools. If network is unavailable, report the evidence gap before implementation.
  </stage>
  <stage id="4" name="Filter">
    Keep only sections needed for the task: installation, imports, config, API signatures, integration caveats, known pitfalls.
  </stage>
  <stage id="5" name="Return">
    Return concise facts, links, fetched date, and optional cache paths.
  </stage>
</tier>

<conflict_resolution>
  If internal project context conflicts with live external docs, follow live docs for library/API behavior and use internal context only for project integration style.
  If docs cannot be verified, stop before risky implementation and surface the uncertainty.
</conflict_resolution>
