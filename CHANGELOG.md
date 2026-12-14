# Changelog

All notable changes to the ESRA specification and conformance tooling are
documented here. The project follows semantic versioning for published data
contracts; the overall specification remains pre-1.0.

## Unreleased

### Added

- `benchmark-scenario@1.0.0` and `benchmark-result@1.0.0` contracts.
- A deterministic cross-implementation exporter benchmark with JSON and
  Markdown reports.
- Synthetic scenarios for success, `not-run`, missing IDs, privacy filtering,
  empty input, malformed records, and invalid timestamps.
- A separate host behavior pilot protocol for ChatGPT/Codex, Claude Code, and
  Hermes Agent.
- A sanitized preliminary Codex pilot record; it remains outside the release
  gate because the installed plugin version was older than the current source.

### Changed

- Reconciled `README.md`, `ESRA_Technical_Specification.md`, `ESRA_Loop_Execution_Protocol.md`, `ESRA_Autonomous_Agent_Profile.md`, `ESRA_Data_Contracts.md`, and `CURRENT_STATE.md` with privacy-bounded observability, three-loop cadence/authority separation (manual/selective, task-time observer, opt-in tactical Joker R1/R2/R3, and guarded strategic controller), mandatory Stage 3 alignment in fast cycles, and host+mode+revision integration evidence semantics (`VERIFIED`, `PARTIAL`, `MISSING`, `UNKNOWN`, `NOT_APPLICABLE`).
- Added non-normative crosslinks to the ESRA website Playground and Integration Navigator while preserving ESRA 1.2 compatibility and `1.0.0` schemas.
- The technical roadmap now reports evidence-backed maturity instead of
  labeling the historical foundation phase as current.

### Removed

- Removed redundant `docs/images/ESRA_Loop_Diagram.png`, `docs/images/ESRA_Loop_Diagram_Dark.png`, and unreferenced `assets/logo.png` while retaining the theme-aware SVG brand logos.

### Release gate

- No stable tag is created until the nine host-pilot cases are completed,
  sanitized evidence is reviewed, and capability manifests are reconciled.
