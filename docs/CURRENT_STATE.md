# Current State — ESRA Specification

Checkpoint: 2026-12-14
Status: **reconciled with three-loop separation, evidence semantics, and graphics cleanup; native host and tactical Phase 2 gates remain open**

## Canonical project boundary

This repository is the runtime-neutral ESRA 1.2 specification, data contracts, conformance tests and host-pilot gates (baseline `f92ab2bd2ad3b538535ff05d506430dd740acefa`). The implementation lives in [esra-agents](https://github.com/rrpauls/esra-agents) (local checkout inspected at `d2569df62eafc1ad69eacc4f9ebf473c8eb6bb61`; ADR 0010 / `esra-conformance.json` `0.4.1`). The explanatory website lives in [esra-website](https://github.com/rrpauls/esra-website) (`origin/main` `10794b0bd381030fc91f9aa479fd402b01827803`) and is non-normative.

Start from [README](../README.md), [technical specification](ESRA_Technical_Specification.md), [loop protocol](ESRA_Loop_Execution_Protocol.md), [data contracts](ESRA_Data_Contracts.md), [autonomous profile](ESRA_Autonomous_Agent_Profile.md), and [compatibility matrix](../conformance/compatibility-matrix.json).

## Verified vs. pending

1. **Specification & schemas:** ESRA 1.2 schemas (`1.0.0`), fixtures, and conformance tests pass; three-loop separation, privacy-bounded observability, fast-cycle alignment gate, and `VERIFIED`/`PARTIAL`/`MISSING`/`UNKNOWN`/`NOT_APPLICABLE` evidence semantics are documented without breaking 1.2 compatibility.
2. **Graphics:** Redundant `docs/images/ESRA_Loop_Diagram.png`, `docs/images/ESRA_Loop_Diagram_Dark.png`, and unreferenced `assets/logo.png` removed; theme-aware SVG logos retained and README updated with links to the normative protocol and non-normative website Playground/Navigator.
3. **Open gates:** Hermes model-backed cron gate, live Phase 2 tactical Joker / MiniMax Code host integration, and seven-day cross-host soak remain open; separate Joker calibration work is still in review and not treated as released.

No release or deployment state is inferred from README badges or browser self-assessment tools.
