<p align="center">
  <img src="assets/peregrinepulse-lockup.gif" alt="PeregrinePulse" width="560">
</p>

<p align="center"><b>Emergency-response coordination MVP</b></p>

<p align="center">
  Team <b>FalcoPeregrinus</b> · Huawei ICT Competition 2026–2027 · Innovation Track
</p>

> **Prototype.** PeregrinePulse is a simulated emergency-response coordination system. It is **not** a certified emergency dispatch system, it makes no claim of life-safety reliability or of integration with real emergency services, and everything simulated is labelled *SIMULATED*. The repository is in a **30-day implementation sprint (2–29 December 2026)**: no feature is complete until it is implemented, tested and documented.

---

## Project Overview

PeregrinePulse demonstrates one integrated, reproducible workflow:

**incident intake → context and risk assessment → responder ranking → dispatch → acknowledgment → escalation.**

A user submits an incident; the backend stores it and the operator dashboard shows it. A transparent, rule-based decision engine produces a priority and ranks the **eligible** responders with explainable reasons. A dispatch request is sent to a (simulated) responder and tracked through *sent → delivered → acknowledged → accepted or declined*; if nothing arrives in time, a bounded retry and an escalation follow. A bounded **Wi-Fi fingerprinting experiment** shows a position estimate without GPS, with its uncertainty displayed. The backend runs on **Huawei Cloud (ECS + RDS)**.

The core submission and the project proposal were already submitted; this sprint is about implementation, integration, validation and demo readiness.

## Principles

- **AI recommends, policy decides.** AI modules recommend and score; deterministic policy validates eligibility and dispatch constraints; a human operator can override.
- **Evidence over assumption.** SENT is not DELIVERED; DELIVERED is not ACKNOWLEDGED; ACKNOWLEDGED is not ACCEPTED.
- **Never hide uncertainty.** Location is evidence with method, estimate, confidence and timestamp.
- **Say what is simulated.** There is no real responder network; simulated responders and outcomes are labelled.

## Definition of Success (29 December)

| Area | Minimum acceptance criteria |
|---|---|
| Incident workflow | A user submits an incident; it is stored and appears in the operator dashboard |
| Decision engine | Risk/priority output and ranked eligible responders, each with an explainable reason |
| Dispatch lifecycle | Send, acknowledge, accept or time out; a timeout triggers a controlled retry or escalation |
| Non-GPS proof | One bounded Wi-Fi fingerprinting experiment, run and evaluated; uncertainty displayed |
| Huawei Cloud | Backend on ECS, persistent data in RDS; DCS only if implemented and tested |
| Reproducibility | Repository, setup, environment details, test commands and demo scenario documented |
| Evidence | Screenshots, logs and test outputs support every claim; simulated results labelled |

## Team and Ownership

Each task has one accountable owner.

| Code | Role | Owns |
|---|---|---|
| `AI` | Member 1 — AI & Data Lead | Context extraction, risk baseline, responder ranking, non-GPS experiment, evaluation |
| `BE` | Member 2 — Backend & Cloud Lead | FastAPI, database, APIs, dispatch/ACK/escalation, ECS/RDS |
| `FE` | Member 3 — Frontend & Product Lead | User flow, operator and responder dashboards, timeline, demo script and user guide |
| `MENTOR` | Mentor — Advisor | Architecture and scope review, risk review, mock judging |

## Scope

**In scope:** incident intake and operator dashboard · rule-based risk baseline and weighted responder ranking · dispatch, ACK, timeout, retry and escalation with simulated responders · one Wi-Fi fingerprinting experiment on UJIIndoorLoc · Huawei ECS + RDS deployment · tests, evidence and reproduction instructions.

**Out of scope:** real-world dispatch or certified reliability claims · universal indoor positioning · training a large custom foundation model or an unrestricted autonomous agent · optional features before the end-to-end workflow is stable.

Earlier ideas (Android app, satellite path, ESP32, and others) are in [`docs/backlog.md`](docs/backlog.md) and are not tracked. Known limitations: [`docs/limitations.md`](docs/limitations.md).

## Tech Stack

| Area | Technology | State |
|---|---|---|
| Backend | Python, FastAPI | Skeleton |
| Database | Huawei Cloud RDS for MySQL | Planned (required) |
| Hosting | Huawei Cloud ECS | Planned (required) |
| Cache | Huawei Cloud DCS for Redis | Optional, only with a real use case |
| Decision engine | Python modules; rules and a weighted baseline | Planned |
| Localization | Wi-Fi fingerprinting on UJIIndoorLoc | Planned |
| Dashboard | React (Vite) | Skeleton |
| Contracts | JSON Schema, draft v0.2.0 | Drafted |
| Testing | pytest; dashboard build check | Partly in place |
| Automation | GitHub Actions, Python tracking scripts | Generated |

## Project Progress

Actual progress is computed from the task statuses in [`PROJECT_PLAN.md`](PROJECT_PLAN.md). Commit activity is shown separately and never counts as progress. This section is refreshed automatically after every successful push to `main` in the upstream repository.

<!-- PROGRESS:START -->
<p align="center"><img src="assets/status/badges.svg" alt="Status badges"></p>

<p align="center"><img src="assets/status/progress.svg" alt="Project progress bars" width="900"></p>

<p align="center"><img src="assets/status/task-map.svg" alt="Task map: one tile per tracked task" width="900"></p>

**Actual progress:** 0 of 81 core tasks done (0.0%). Optional tasks: 0 of 2.

**Commit activity** (separate metric): 1 commits in the last 7 days, 1 in total. A commit never completes a task.

<details>
<summary>Progress by concept</summary>

| Concept | Done | Total | Core done |
|---|---:|---:|---:|
| CON · Shared Contracts & Decisions | 0 | 5 | 0% |
| DEC · Decision Engine: Context, Risk & Ranking | 0 | 8 | 0% |
| LOC · Non-GPS Localization Experiment | 0 | 4 | 0% |
| API · Backend API & Data | 0 | 10 | 0% |
| DSP · Dispatch, ACK & Escalation | 0 | 5 | 0% |
| CLD · Huawei Cloud Deployment | 0 | 7 | 0% |
| UIX · Frontend & Product | 0 | 17 | 0% |
| EVD · Evaluation & Evidence | 0 | 7 | 0% |
| OPS · Repository, Automation & Docs | 0 | 7 | 0% |
| REL · Reviews, Demo & Release | 0 | 13 | 0% |

</details>

<details>
<summary>Progress by owner</summary>

| Owner | Done | Total | Core done |
|---|---:|---:|---:|
| AI · Member 1 — AI & Data Lead | 0 | 18 | 0% |
| BE · Member 2 — Backend & Cloud Lead | 0 | 30 | 0% |
| FE · Member 3 — Frontend & Product Lead | 0 | 20 | 0% |
| MENTOR · Mentor — Advisor | 0 | 15 | 0% |

</details>
<!-- PROGRESS:END -->

## Milestones (one per sprint week)

Milestone status is computed from the associated tasks and acceptance gates in [`PROJECT_PLAN.md`](PROJECT_PLAN.md).

| Week | Dates | Milestone |
|---|---|---|
| 1 | 2–8 Dec | Foundation and vertical slice: one incident created, stored and displayed |
| 2 | 9–15 Dec | Decision engine and ranking: explainable priority and ranked eligible responders |
| 3 | 16–22 Dec | Dispatch, localization and cloud: ACK and timeout handled; ECS + RDS deployed |
| 4 | 23–29 Dec | Integration, validation and release: stable demo and complete evidence package |

Dates are internal; the official qualifier deadline is to be confirmed (task REL-01).

<!-- MILESTONES:START -->
<p align="center"><img src="assets/status/milestones.svg" alt="Milestone cards" width="900"></p>

A milestone is complete only when all of its core tasks are done **and** every exit gate is ticked.

| Milestone | Name | Status | Tasks | Gates |
|---|---|---|---:|---:|
| M1 | Foundation & Vertical Slice | not started | 0/25 | 0/3 |
| M2 | Decision Engine & Ranking | not started | 0/16 | 0/3 |
| M3 | Dispatch, Localization & Cloud | not started | 0/20 | 0/3 |
| M4 | Integration, Validation & Release | not started | 0/20 | 0/4 |
<!-- MILESTONES:END -->

## Definition of Done

A **task** is done when it is implemented as specified, its tests pass, it was reviewed by another member through a feature branch, it works in the integrated application (and in the deployed environment if it depends on the cloud), limitations are documented, no secrets were added, and its status is `done` in `PROJECT_PLAN.md` in the same pull request. A screenshot or a local-only run never completes a feature. Simulated results are never reported as field results.

## Risks and Assumptions

**Key risks:** scope creep · weak AI quality · localization that does not generalise · delayed cloud access or quotas · integration delays · no real responder network · missed official deadline · license versus the open-source proof required later.

**Assumptions:** prototype only, with simulated incidents and responders · dates are an internal sprint · optional work is tracked but excluded from the headline progress. The full register, with fallbacks, is in [`PROJECT_PLAN.md`](PROJECT_PLAN.md).

## Documentation

[`PROJECT_PLAN.md`](PROJECT_PLAN.md) (execution plan) · [`setup.md`](setup.md) (development setup) · [`docs/`](docs/) (architecture, API, methodology, decision log, ADRs, limitations, evidence, contributing) · [`contracts/`](contracts/) (shared schemas and status model) · [`cloud/`](cloud/) (Huawei Cloud checklist)

## License

All rights reserved. Source is viewable for evaluation only; see [`LICENSE`](LICENSE). The license decision for the final release is open (task OPS-04).
