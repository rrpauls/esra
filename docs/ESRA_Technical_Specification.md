# ESRA — Evolutionary Self-Recursive Architecture
**Technical Specification v1.2**

**Date:** 21 July 2026  
**Status:** Primary Specification  
**Author:** Grok (in co-authorship with the user)

---

## 1. Vision & Principles

**Evolutionary Self-Recursive Architecture (ESRA)** is a modular, meta-reflective architecture for creating autonomous agents capable of long-term, deliberate, and antifragile self-development.

### Core Principles:

- **Modularity** — every skill is an independent, versionable component.
- **Meta-level** — presence of a component capable of analysing and improving the development system itself (`Loop-Auditor`).
- **Value Alignment** — mandatory check of action consistency with values before significant actions.
- **Game Theory + Systems Thinking** — analysis of skill interactions as a repeated game and search for leverage points.
- **Antifragility (as a hypothesis)** — improvements from controlled stress, errors, and uncertainty must be demonstrated through evidence rather than presumed.
- **Observability** — lifecycle transitions, evaluations, and receipts are logged in privacy-bounded structured form for audit; raw prompts, transcripts, secrets, and hidden reasoning are excluded.
- **Evolvability** — the system is capable of reinforcing successful interaction patterns over time.
- **Recursivity** — the architecture improves itself through its own cycles.

---

## 2. Architecture Levels

ESRA is organised into 8 levels:

| Level | Name                        | Purpose                                           | Key Skill(s)                                      | Meta-role   |
|-------|-----------------------------|---------------------------------------------------|---------------------------------------------------|-------------|
| 0     | Runtime                     | Task execution and tool interaction               | Runtime Agent                                     | —           |
| 1     | Reflective                  | Observation and analysis of own behaviour         | Self-Observer                                     | —           |
| 2     | Value-oriented              | Maintenance and evolution of values and direction | Value-Clarifier                                   | High        |
| 3     | Deep Analysis               | Philosophical and systemic analysis of consequences | Optimizer-Philosopher + System-Dynamics-Thinker | High        |
| 4     | Experimental                | Design and testing of hypotheses                  | Experimenter                                      | Medium      |
| 5     | Integrative                 | Updating of mental models                         | Mental-Model-Updater                              | High        |
| 6     | Antifragile                 | Development of resilience to stress               | Antifragility-Builder                             | Medium      |
| 7     | Meta                        | Audit and evolution of the architecture itself    | Loop-Auditor                                      | **Critical**|

> **Taxonomy boundary:** The eight levels above are a **conceptual architecture** and legacy role taxonomy. Do not conflate them with:
> 1. the **eight methodological stages** (`Observation` → `Reflection` → `Alignment` → `Deep Analysis` → `Experimentation` → `Integration` → `Antifragility` → `Meta-Audit`) in [ESRA_Loop_Execution_Protocol.md](ESRA_Loop_Execution_Protocol.md);
> 2. the **eight operational lifecycle transitions** (`Observe → Trigger → Propose → Align → Experiment → Evaluate → Promote → Learn`) and the six portable skills (`esra-orchestrator`, `esra-reflection`, `esra-decisions`, `esra-experiments`, `esra-crisis`, `esra-joker`) in `esra-agents`; or
> 3. the **autonomous candidate state machine** (`observed → proposed → aligned → evaluated → staged → active → accepted`) in [ESRA_Autonomous_Agent_Profile.md](ESRA_Autonomous_Agent_Profile.md).

---

## 3. Components and Their Contracts

### 3.1 Skill Contract (Common Skill Interface)

Every skill must implement the following contract:

```markdown
## Input
- Structured input (Pydantic model or JSON Schema)

## Output
- Structured output + 
- Confidence score (0.0–1.0)
- Reasoning trace (optional, but recommended)

## Required output fields
- `result`: primary result
- `confidence`: confidence level
- `justification`: brief rationale
- `suggested_next_skills`: list of skills to which control should be passed
```

### 3.2 Key Skills

#### `Loop-Auditor` (Level 7) — The Most Important Component

**Responsibilities:**
- Conduct periodic and on-demand audits of the entire loop.
- Analyse skill interactions as a repeated game.
- Search for suboptimal Nash equilibria.
- Identify leverage points in the current architecture.
- Propose structural changes to interaction rules.

**Input:** Access to logs, call histories, current skill models.

**Output:** Structured Audit Report with prioritised recommendations.

#### `Experimenter` (Level 4)

**Mandatory check:**
- Before designing an experiment, `Value-Clarifier` must be invoked.
- At low alignment levels the experiment receives reduced priority.

---

## 4. Control Flow

A **hybrid approach** is recommended:

1. **Main flow** proceeds through levels 0 → 7 (see the companion document for the exact stage sequence, inputs/outputs and cycle types).
2. `Loop-Auditor` may intervene at any stage (especially after significant changes).
3. When problems are detected, `Loop-Auditor` may:
   - Propose changes to interaction rules.
   - Lower the priority of certain skills.
   - Initiate special "remedial" experiments.

**Authoritative cycle definition:**  
The detailed 8-stage Loop Execution Protocol (stages, three-loop separation, cycle variants, rules) lives in  
[`docs/ESRA_Loop_Execution_Protocol.md`](ESRA_Loop_Execution_Protocol.md).  
This Specification deliberately does not duplicate that content.

### 4.1 Three-Loop Cadence and Authority Separation

ESRA separates cadence and authority across distinct operating modes:

1. **Manual / selective guidance** — foreground skill invocation on demand (`esra-orchestrator`, `esra-reflection`, and companion skills). Legitimate on hosts without hooks or autonomous controllers.
2. **Task-time evidence loop** — silent, fail-open, non-steering lifecycle recording using allowlisted metadata and digests only (default profile across hook-capable hosts).
3. **Tactical in-flight loop (opt-in)** — bounded blind-spot challenge (`esra-joker` / `R1` → `R2` → terminal `R3`) with a separate two-challenge beat cap, worker execution ownership, observation-only receipts, and no mutation or promotion authority.
4. **Strategic cross-session loop** — guarded evaluation, revision-bound local promotion, and canary/rollback under [ESRA_Autonomous_Agent_Profile.md](ESRA_Autonomous_Agent_Profile.md), plus separate cross-host closure under [ESRA_Promotion_Closure.md](ESRA_Promotion_Closure.md). Protected surfaces always require human authorization.

---

## 5. State Storage and Versioning

- All skill models and knowledge are stored in **Markdown** (convenient for LLMs).
- Changes are versioned via Git (or equivalent).
- `Mental-Model-Updater` works through a `diff` + commit mechanism.
- `Loop-Auditor` may propose changes in the form of ready-made diffs.

---

## 6. Observability and Logging

**Must be logged (privacy-bounded):**
- Allowlisted lifecycle events, digests, and bounded pointers (excluding raw prompts, transcripts, tool arguments/output, secrets, and hidden reasoning)
- Experiment cards and evaluation results
- `Loop-Auditor` / audit reports
- Alignment assessments and revision-bound model/promotion receipts

It is recommended to store logs in structured form (`JSONL` + indexing).
Normative portable record shapes, privacy exclusions, and versioning rules are defined in
[`docs/ESRA_Data_Contracts.md`](ESRA_Data_Contracts.md) and [`schemas/`](../schemas/).

---

## 7. Safety and Fault-Tolerance Principles

- When in doubt the system must prefer **conservative behaviour**.
- `Loop-Auditor` has the right of "veto" over dangerous changes.
- All significant changes must pass through a confirmation mechanism (human-in-the-loop in early stages).
- A history of all architecture changes is maintained.

---

## 8. Implementation Maturity and Roadmap

Maturity is reported from reproducible evidence rather than inferred from the
architecture diagram or the presence of a skill file.

| Area | Current maturity | Evidence and boundary |
|---|---|---|
| Foundation and governance | Verified | Apache-2.0 licensing, contribution rules, this specification, and repository CI |
| Portable data contracts | Verified | Draft 2020-12 schemas, positive/negative fixtures, and ESRA 1.2 conformance manifests |
| Portable cycle-event export | Verified for synthetic fixtures | Cross-implementation exporter tests and the [benchmark](ESRA_Benchmarking.md); this does not prove native lifecycle integration |
| Bounded host behavior | OpenClaw isolated gate verified; cross-host and soak gates open | The OpenClaw 2026.9.1 isolated gate covered native inspection, Workshop apply, and rollback; Hermes 0.21 model-backed cron and per-host live/soak gates remain open per host, mode, and revision |
| Living-cycle orchestration | Guarded prerelease | `esra-agents` implements the three-loop architecture (task-time observer, opt-in Phase 1 tactical Joker, and guarded strategic controller with OpenClaw/Hermes adapters); this is not a stable or soak-verified cross-host claim |
| Depth and evolutionary dynamics | Proposed or implementation-specific | `Optimizer-Philosopher`, `System-Dynamics-Thinker`, mental-model updating, and antifragility are testable hypotheses requiring host evidence before architecture-wide maturity claims |

### Autonomous Agent Profile

Implementations that initiate and apply local improvement cycles without a
foreground user request must conform to the additive
[ESRA Autonomous Agent Profile 1.0](ESRA_Autonomous_Agent_Profile.md). The
profile defines guarded mutation surfaces, revision-bound lifecycle states,
evaluation evidence, budgets, recursion suppression, and rollback. A scheduler
or hook alone is not evidence of autonomous self-correction. Not all hosts
support an autonomous controller; manual/selective mode remains a valid
ESRA 1.2 operating mode.

The next release gates are the model-backed isolated Hermes host gate, live host
verification of tactical/packaging targets, and the shared seven-day soak with
reconciled implementation manifests. Explanatory interactive tools are
published separately on the non-normative ESRA website
([Playground](https://rrpauls.github.io/esra-website/#playground) and
[Integration Navigator](https://rrpauls.github.io/esra-website/assessment.html));
they are illustrative aids, not conformance evidence or authorization.

---

**The document will be updated as the architecture develops.**

---

*This specification is a living document. All changes should pass through discussion and, preferably, through `Loop-Auditor`.*
