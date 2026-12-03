# PeregrinePulse — Project Plan

> **Emergency-response coordination MVP** · Team **FalcoPeregrinus** · Huawei ICT Competition 2026–2027, Innovation Track
>
> Version **1.0** (30-day sprint plan) · Last updated 2026-12-02 · Status: **Draft for team and mentor review** · Language: English only
>
> This is the primary execution reference. It describes a **simulated, prototype** system. It is **not** a certified emergency dispatch system and makes no claim of integration with real emergency services or of life-safety reliability.

---

## 0. How to Read This Plan

The plan follows the team's *30-Day Team Execution Roadmap* (sprint **2 December – 29 December 2026**). It is organised by **concepts** (self-contained workstreams with a purpose, design direction and a task register) plus cross-cutting views (milestones, dependencies, testing, automation, risks, release checklist).

| Section | What it answers |
|---|---|
| 1 Charter | Mission, starting point, definition of success, scope |
| 2 Team & Working Rhythm | Who owns what, cadence, delivery rules |
| 3 Architecture Direction | System shape, repository layout, technology and shared decisions |
| 4 Concepts (C01–C10) | The work itself, concept by concept, with task registers |
| 5 Milestones | Four weekly milestones and their acceptance gates |
| 6 Dependencies | Critical path and parallel work |
| 7 Testing & Evidence | How work is verified and how claims are supported |
| 8 Definition of Done | When a task, a milestone and a claim count as finished |
| 9 Automation Design | Tracking contract and GitHub Actions design |
| 10 Risks & Mitigations | What could go wrong and the fallback |
| 11 Assumptions, Open Items, Decision Log | What is still undecided |
| 12 Release Checklist | Final sign-off for 29 December |
| 13 After the Sprint | What happens next; what is deliberately not tracked |
| Appendices | Commit convention, PR template, brand assets |

**One file, no split.** All tasks and their status live here. Progress and milestone views in `README.md` are generated from this file (Section 9).

**Honesty rule used everywhere.** A feature is `done` only when it is implemented, tested and documented. Anything simulated is labelled *SIMULATED*. No performance number is stated until an experiment has produced it. All proposed capabilities remain *planned* until implemented and verified.

---

## 1. Project Charter

### 1.1 Mission
Deliver **one integrated, reproducible MVP** that demonstrates the full emergency-response workflow:

**incident intake → context and risk assessment → responder ranking → dispatch → acknowledgment → escalation.**

### 1.2 Starting Point
The core submission file and the project proposal have **already been submitted**. This plan therefore focuses on **implementation, integration, validation and demo readiness** — not on rewriting the submitted proposal.

### 1.3 Sprint Period and Dates
Four-week internal sprint, **2 – 29 December 2026**. The dates are internal. The official qualifier deadline must be confirmed (task REL-01) and the final demo/release date adjusted accordingly.

### 1.4 Definition of Success
By 29 December the team has a **working MVP — not a production emergency service** — with a repeatable demonstration and **evidence for every technical claim**.

| Area | Minimum acceptance criteria |
|---|---|
| Incident workflow | A user can submit an incident; it is stored and appears in the operator dashboard |
| Decision engine | The system produces a risk/priority output and ranks eligible responders with an explainable reason |
| Dispatch lifecycle | A request can be sent, acknowledged, accepted or timed out; a timeout triggers a controlled retry or escalation |
| Non-GPS proof | At least one bounded Wi-Fi fingerprinting experiment is run and evaluated; uncertainty is displayed |
| Huawei Cloud | Backend deployed on Huawei ECS and using Huawei RDS for persistent data; DCS only if implemented and tested |
| Reproducibility | Repository, setup instructions, environment/dependency details, test commands and the demo scenario are documented |
| Evidence | Screenshots, logs and test outputs support claims; simulated results are clearly labelled as simulated |

### 1.5 Scope
**In scope (this sprint)**
- One end-to-end workflow: incident submission, operator dashboard, responder view, decision output, dispatch, acknowledgment, timeout and escalation.
- A transparent, rule-based risk baseline and a weighted responder-ranking baseline with explainable reasons.
- One bounded Wi-Fi fingerprinting experiment on the UJIIndoorLoc dataset, with a confidence/uncertainty output.
- Clearly labelled **simulated** responders and simulated dispatch outcomes.
- Deployment of the backend on Huawei ECS with Huawei RDS for MySQL.

**Out of scope for this sprint**
- Real-world emergency dispatch, or any claim of certified life-safety reliability.
- Universal indoor positioning across arbitrary buildings.
- Training a large custom foundation model, or building an unrestricted autonomous agent.
- Adding optional features before the end-to-end workflow is stable.

Items that were part of earlier drafts but are not in this sprint (Android app, connectivity ladder and satellite path, ESP32 emulator, registered-contact notification, direct entity contact, human-capability adaptation, trilingual UI, AI development-assistant workflows) are recorded in [`docs/backlog.md`](docs/backlog.md) and are **not tracked**.

### 1.6 Guiding Principles
1. **Evidence over assumption** — a status or a claim needs its evidence.
2. **AI recommends, policy decides** — AI modules recommend and score; deterministic policy validates eligibility and dispatch constraints; a human operator can always override.
3. **Say what is simulated** — visible labels in the UI, documents and results.
4. **Never hide uncertainty** — location and decision confidence are always shown.
5. **Prove the core loop first** — no optional feature before the end-to-end workflow is stable.
6. **Honest failure** — "not delivered yet", "timed out" and "no eligible responder" are valid, displayed outcomes.

---

## 2. Team & Working Rhythm

### 2.1 Roles and Ownership
Each task has **exactly one accountable owner** (the `Owner` column). Contributors may assist, but ownership must remain unambiguous. All three members take part in integration, end-to-end testing, bug triage and the weekly demo.

| Code | Role | Primary ownership | Required handoff |
|---|---|---|---|
| `AI` | Member 1 — AI & Data Lead | Context extraction, risk baseline, responder ranking, non-GPS experiment, evaluation | Versioned Python modules/functions, input-output schema, model/experiment notes, test data |
| `BE` | Member 2 — Backend & Cloud Lead | FastAPI, database, incident/responder APIs, dispatch/ACK/escalation, ECS/RDS integration | API contract, database schema/migrations, deployed endpoint, integration tests |
| `FE` | Member 3 — Frontend & Product Lead | User flow, responder/operator dashboards, incident timeline, demo script and user guide | Working UI connected to the APIs, demo scenarios, screenshots/video assets |
| `MENTOR` | Mentor — Advisor | Architecture and scope review, competition alignment, risk review, mock judging | Weekly review notes, decisions, escalated blockers, quality sign-off |

### 2.2 Cadence
| Cadence | Format | Expected output |
|---|---|---|
| Daily async update | Each member posts: done / next / blocker | Blockers visible within one working day |
| Twice-weekly integration | Short API/UI/AI integration check | No long-lived disconnected components |
| Weekly planning | 30–45 minutes; confirm owners and acceptance criteria | Committed weekly backlog |
| Weekly mentor review | 30–45 minutes; architecture, risks, competition alignment | Decision log and action items |
| Weekly demo | Show working software, not slides only | Recorded evidence and feedback |

### 2.3 Delivery Rules
- Code is committed through a **feature branch** and reviewed before merging to `main`.
- Relevant tests pass and the feature is demonstrated in the integrated application.
- Inputs, outputs, failure behaviour and limitations are documented.
- **No feature is marked complete based only on a screenshot or a local-only run.**
- Cloud-dependent functionality is tested against the **deployed** environment, not only mocked locally.

---

## 3. Architecture Direction

### 3.1 System View
```
  Reporter ─► Incident form ─┐
                             ▼
  Operator / responder UI ◄─REST─►  FastAPI backend (platform/server)  ───►  Huawei RDS for MySQL
  (platform/dashboard)               │  service interfaces                    (source of truth)
                                     ├─► ai/decision      context → risk/priority → ranked eligible responders
                                     ├─► ai/localization  Wi-Fi fingerprint estimate + confidence (UJIIndoorLoc)
                                     └─► dispatch         send · ACK · accept/decline · timeout · retry · escalate
                                                          (SIMULATED responders and outcomes)

  Huawei ECS hosts the backend (and serves the dashboard)  ·  Huawei DCS is optional
  Policy gate: AI recommends; deterministic policy validates; human operator can override
```

### 3.2 Repository Layout (single repository)
```
PeregrinePulse/
├── platform/
│   ├── server/        FastAPI backend: incident/responder APIs, dispatch lifecycle, service interfaces
│   └── dashboard/     React dashboard: user form, operator view, responder view, timeline
├── ai/                Decision engine (context, risk, ranking) and localization experiment modules
├── contracts/         Shared schemas: incident, responder, decision, dispatch, event, status model
├── experiments/       Baselines, scenarios, configs, recorded results
├── data/              Synthetic evaluation data; dataset documentation; external datasets (not committed)
├── cloud/             Huawei Cloud readiness checklist and deployment notes
├── docs/              Architecture, API contract, decision log, ADRs, limitations, evidence, contributing
├── scripts/           Tracking parser and status generators
├── assets/            Brand assets; generated status graphics in assets/status/
├── .github/           Workflows and pull-request template
├── README.md  PROJECT_PLAN.md  setup.md  LICENSE  .gitignore  .editorconfig  .env.example
```
Feature branches are prefixed by area: `ai/…`, `backend/…`, `frontend/…`, `docs/…`. CI runs the checks relevant to the changed paths.

### 3.3 Technology Decisions
| Area | Choice | Status | Note |
|---|---|---|---|
| Backend | Python, FastAPI | Skeleton in repository | Health and metadata endpoints exist |
| Database | Huawei Cloud RDS for MySQL | Required integration path | Local development uses environment-based configuration; the local engine is chosen in API-02 |
| Hosting | Huawei Cloud ECS | Required integration path | Provisioned in Week 3 after the readiness check (CLD-01) |
| Cache | Huawei Cloud DCS for Redis | **Optional** | Only if a real transient-state or timeout use case is implemented and tested (CLD-05) |
| Decision engine | Python modules; rules first; weighted baseline ranking | Planned | No complex model; no claim of improvement without evidence |
| Localization | Wi-Fi fingerprinting baseline on UJIIndoorLoc | Planned | Claims limited to the evaluated dataset/building |
| Frontend | React (Vite) | Skeleton in repository | Placeholder screens only |
| Contracts | JSON Schema, versioned | Draft v0.2.0 in repository | Reviewed by every member before use |
| Tests | pytest (backend, contracts, tracking), component/e2e smoke (dashboard) | Partly in place | |
| Automation | GitHub Actions, Python tracking scripts | Generated | Not yet run on GitHub |
| License | All rights reserved with an evaluation-view notice | **Decision pending** | See OPS-04: the Regional/Global package requires open-source proof |

### 3.4 Shared Technical Decisions (to lock in during Week 1, task CON-04)
| Decision | Recommended default |
|---|---|
| System status model | RECEIVED → TRIAGED → DISPATCHED → DELIVERED (if confirmed) → ACKNOWLEDGED → ACCEPTED / DECLINED → ARRIVED / CLOSED; **TIMEOUT** and **ESCALATED** are explicit events |
| AI boundary | AI modules recommend/score; deterministic policy validates eligibility and dispatch constraints; the human operator can override |
| Responder score | Start with a transparent weighted baseline; tune only against documented evaluation data; exclude ineligible responders **before** ranking |
| Localization | Treat GPS, Wi-Fi and IMU as different evidence sources; store method, estimate, confidence and timestamp; never hide uncertainty |
| ACK semantics | SENT is not DELIVERED; DELIVERED is not ACKNOWLEDGED; ACKNOWLEDGED is not ACCEPTED |
| Huawei scope | ECS + RDS are the initial required integration path; DCS is optional until a real transient-state/timeout use case is implemented and tested |

The draft status model and schemas are in [`contracts/`](contracts/) (v0.2.0).

---

## 4. Concepts

**Task register conventions** (parsed by automation, see Section 9):
`Owner` ∈ `AI`, `BE`, `FE`, `MENTOR` (exactly one) · `Pri` P0 = required for the MVP, P1 = important, P2 = optional · `MS` = milestone (M1–M4, one per week) · `Status` ∈ `todo`, `doing`, `blocked`, `done`. Effort is **not estimated**.

| Concept | Name | Prefix |
|---|---|---|
| C01 | Shared Contracts & Decisions | CON |
| C02 | Decision Engine: Context, Risk & Ranking | DEC |
| C03 | Non-GPS Localization Experiment | LOC |
| C04 | Backend API & Data | API |
| C05 | Dispatch, ACK & Escalation | DSP |
| C06 | Huawei Cloud Deployment | CLD |
| C07 | Frontend & Product | UIX |
| C08 | Evaluation & Evidence | EVD |
| C09 | Repository, Automation & Docs | OPS |
| C10 | Reviews, Demo & Release | REL |

### C01 — Shared Contracts & Decisions (CON)

**Purpose.** One shared language between the AI modules, the backend and the frontend, so that they integrate continuously: status names, data fields, API shape.

**Design direction**
- Contracts are JSON Schema files in `contracts/`, versioned; a change needs review from every member.
- Week 1 produces API contracts **and mock responses**, so UI and AI work can proceed in parallel with the backend.
- Statuses carry evidence rules: SENT ≠ DELIVERED ≠ ACKNOWLEDGED ≠ ACCEPTED.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| CON-01 | Status model and ACK semantics | BE | P0 | M1 | — | `contracts/states/transitions.json` lists the statuses RECEIVED to CLOSED, the explicit TIMEOUT and ESCALATED events and the evidence each status requires · state-model tests cover legal and illegal transitions and the ACK rules | todo |
| CON-02 | Incident, responder, decision, dispatch and event schemas | BE | P0 | M1 | CON-01, DEC-01 | Schemas in `contracts/` with valid and invalid fixtures; location records method, estimate, confidence and timestamp; every record carries a `simulated` flag · schema and fixture tests pass | todo |
| CON-03 | API contract: endpoints, requests, responses, error model | BE | P0 | M1 | CON-02 | Contract committed in `docs/api` and consistent with the schemas; mock responses available · reviewed by every member | todo |
| CON-04 | Decision log: lock the shared technical decisions | MENTOR | P0 | M1 | — | `docs/decision-log.md` records the Section 3.4 decisions as accepted or changed, with the date · all three members sign off | todo |
| CON-05 | Contract versioning rule | BE | P1 | M1 | CON-02 | Rule in `contracts/README.md`: any contract change bumps the version and needs review from every member; breaking changes are marked · contract tests run against the current version | todo |

---

### C02 — Decision Engine: Context, Risk & Ranking (DEC)

**Purpose.** Turn a structured incident into an explainable priority and a ranked list of eligible responders. **AI recommends and scores; deterministic policy validates eligibility and dispatch constraints; the operator can override.**

**Design direction**
- **Rules first.** A simple, explainable risk baseline; no complex model.
- Context comes from **structured fields first**; free-text extraction is optional (P2).
- **Missing data is handled by explicit rules** and reported in the output, never hidden.
- **Eligibility filters run before ranking**: ineligible or unavailable responders are excluded and the reason is recorded.
- The responder score is a transparent weighted baseline; every score has visible components and reasons. Weights are tuned only against documented evaluation data.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| DEC-01 | Input/output contract for incident context and risk fields | AI | P0 | M1 | — | Field list and types for context and risk output agreed with BE and FE and recorded for CON-02 · reviewed by every member | todo |
| DEC-02 | Specify the explainable rule-based risk baseline | AI | P0 | M1 | DEC-01 | Written rule set (inputs, thresholds, outputs, reasons); rules first, no complex model · reviewed by the mentor | todo |
| DEC-03 | Specify responder-ranking features and required data fields | AI | P0 | M1 | DEC-01 | Eligibility filters, score components and required responder fields documented · fields appear in the responder schema | todo |
| DEC-04 | Context extraction from structured fields | AI | P0 | M2 | DEC-01 | Versioned Python function returns the normalised context with a list of missing fields · unit tests incl. missing and invalid input | todo |
| DEC-05 | Optional free-text context extraction | AI | P2 | M2 | DEC-04 | Free text may add context but never overrides structured fields; the result is flagged as extracted · unit tests | todo |
| DEC-06 | Risk/priority baseline with explicit rules and missing-data handling | AI | P0 | M2 | DEC-02, DEC-04 | Output: priority, risk score, reasons, missing-data notes · rule-by-rule unit tests and a fixed sample output set | todo |
| DEC-07 | Responder ranking with eligibility filters and explainable score components | AI | P0 | M2 | DEC-03, DEC-06 | Ineligible or unavailable responders are excluded with a reason; each ranked responder shows its score components · tests: an excluded responder is never ranked, even if nearest | todo |
| DEC-08 | Tune and validate the ranking baseline on the evaluation set | AI | P0 | M3 | DEC-07, EVD-03 | Before/after metrics on the documented set; no improvement claimed without evidence · results saved in `experiments/results` | todo |

---

### C03 — Non-GPS Localization Experiment (LOC)

**Purpose.** Provide **at least one bounded Wi-Fi fingerprinting experiment**, evaluated honestly, to show a position estimate without GPS — with its uncertainty.

**Design direction**
- Dataset: **UJIIndoorLoc**. Claims are limited to the evaluated dataset/building; failure cases are presented.
- GPS, Wi-Fi and IMU are **different evidence sources**; each location record stores method, estimate, confidence and timestamp.
- Uncertainty is never hidden; behaviour with no usable signal is defined.
- The dataset itself is not committed to the repository; source, license/terms, preprocessing and split are documented (EVD-06).

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| LOC-01 | Inspect the UJIIndoorLoc format; document feasibility and limitations | AI | P0 | M1 | — | Note in `docs/methodology` on columns, buildings, floors, missing-signal encoding and expected limits · reviewed by the mentor | todo |
| LOC-02 | Wi-Fi fingerprinting baseline with a documented train/test split | AI | P0 | M3 | LOC-01 | Reproducible script and configuration (fixed seed) · rerun gives identical results | todo |
| LOC-03 | Report localization error and a floor/classification metric | AI | P0 | M3 | LOC-02 | Metrics saved in `experiments/results` with sample sizes and stated limitations · limits are not generalised beyond the dataset | todo |
| LOC-04 | Expose confidence/uncertainty; define behaviour with no usable signal | AI | P0 | M3 | LOC-02, CON-02 | Output carries method, estimate, confidence and timestamp; no usable signal yields an explicit unknown location, never a guess · unit tests | todo |

---

### C04 — Backend API & Data (API)

**Purpose.** The service that stores incidents and responders, calls the AI modules through interfaces, persists every decision and exposes everything to the UI.

**Design direction**
- FastAPI with validation, a clear error model and environment-based configuration.
- Huawei RDS for MySQL is the source of truth; any cache is optional and never the only copy of critical data.
- AI modules are called **behind service interfaces**, so that rules can change without changing the API.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| API-01 | Repository structure, environment setup, FastAPI skeleton and health endpoint | BE | P0 | M1 | — | Layout, configuration from the environment, `/health`, setup works on every member's machine · smoke test | todo |
| API-02 | Database schema for incidents, responders, dispatch attempts and event timeline | BE | P0 | M1 | CON-02 | Schema and migrations committed · migrations apply cleanly on a MySQL-compatible engine | todo |
| API-03 | Create and list incident APIs with persistence | BE | P0 | M1 | API-01, API-02 | An incident is stored and listed · API tests incl. invalid input | todo |
| API-04 | Basic integration test: create then list an incident | BE | P0 | M1 | API-03 | Automated test runs in CI | todo |
| API-05 | Integrate AI and ranking modules behind service interfaces | BE | P0 | M2 | DEC-06, DEC-07 | Backend calls the modules through an interface and can swap them for a stub · integration test | todo |
| API-06 | Responder CRUD, availability and responder-candidate APIs | BE | P0 | M2 | API-02 | Responders are created and updated; availability is respected · API tests | todo |
| API-07 | Persist decision output, score components and decision timestamp | BE | P0 | M2 | API-05 | Decision stored per incident with reasons and timestamp · persistence test | todo |
| API-08 | Validation and error handling for missing and invalid input | BE | P0 | M2 | API-03 | Clear error responses per the API contract · negative tests | todo |
| API-09 | Fix integration defects; add unit and API/integration tests | BE | P0 | M4 | DSP-02, API-08 | Test suite covers the main flows and failure paths · all tests pass in CI | todo |
| API-10 | Check logs, error responses, duplicate handling and persistence | BE | P0 | M4 | API-09, CLD-04 | Checklist run against the deployed environment and recorded · no duplicate incidents or dispatches | todo |

---

### C05 — Dispatch, ACK & Escalation (DSP)

**Purpose.** Handle what happens after a decision: send a request to a responder, track delivery, acknowledgment and acceptance, and react to silence.

**Design direction**
- **Status honesty.** SENT is not DELIVERED; DELIVERED is not ACKNOWLEDGED; ACKNOWLEDGED is not ACCEPTED. Each status needs its evidence.
- **Bounded retry/escalation.** A timeout triggers a controlled retry or escalation; retries are limited and duplicates are prevented.
- **Human override.** AI recommends; policy validates; the operator can override.
- **No real responder network.** Responders and outcomes are clearly labelled **SIMULATED**.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| DSP-01 | Dispatch request, ACK, accepted/declined/timed-out states and event log | BE | P0 | M3 | API-07, CON-01 | Every transition is recorded with its evidence in the event log · tests for legal and illegal transitions | todo |
| DSP-02 | Bounded retry and escalation policy; prevent duplicate dispatches | BE | P0 | M3 | DSP-01 | Retry limit and escalation outcome defined; the same request is never dispatched twice · tests incl. timeout and repeated calls | todo |
| DSP-03 | Simulated responders and simulated dispatch outcomes | BE | P0 | M3 | DSP-01 | Scenarios: acknowledge, accept, decline, no answer; every record carries `simulated` · scenario tests | todo |
| DSP-04 | Human-operator override and policy guardrails | BE | P0 | M3 | DSP-01 | Operator can re-rank, cancel or manually dispatch; every override is logged; policy rejects ineligible dispatches · tests | todo |
| DSP-05 | Timeline endpoint: ordered events per incident | BE | P0 | M3 | DSP-01 | Returns the ordered events with evidence and `simulated` flags · API test | todo |

---

### C06 — Huawei Cloud Deployment (CLD)

**Purpose.** Run the backend on Huawei ECS with Huawei RDS for MySQL, with repeatable, documented steps and evidence.

**Design direction**
- ECS and RDS are the required integration path; **DCS is optional** until a real transient-state/timeout use case exists.
- Develop locally with environment-based configuration; **reserve Week 3 for the cloud proof** and escalate access issues early (CLD-01 runs in Week 1).
- Do not expose database ports publicly; restrict inbound traffic; credentials stay outside source control.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| CLD-01 | Cloud readiness check: access, region, ECS/RDS availability, quotas | BE | P0 | M1 | — | Written note completed from `cloud/README.md`; blockers escalated to the mentor the same day | todo |
| CLD-02 | Deploy the backend to Huawei ECS | BE | P0 | M3 | CLD-01, API-03 | Public or team-reachable endpoint serves the API · health check passes from outside | todo |
| CLD-03 | Connect Huawei RDS for MySQL | BE | P0 | M3 | CLD-01, API-02 | Migrations applied; data persists in RDS; database not publicly exposed · connectivity and persistence test | todo |
| CLD-04 | Deployment health check, secrets via environment, basic logs | BE | P0 | M3 | CLD-02, CLD-03 | Health endpoint, no secrets in the repository, logs readable · secret scan passes | todo |
| CLD-05 | Optional: Huawei DCS for Redis | BE | P2 | M3 | DSP-02, CLD-03 | Added only for a real transient-state/timeout use case, implemented and tested; otherwise stays out of the claims | todo |
| CLD-06 | Verify the ECS/RDS deployment after a clean restart or redeployment | BE | P0 | M4 | CLD-04 | Service and data recover; the check is recorded with date and output | todo |
| CLD-07 | Finalise the environment/dependency file and deployment instructions | BE | P0 | M4 | CLD-04 | A teammate can redeploy from the instructions alone | todo |

---

### C07 — Frontend & Product (UIX)

**Purpose.** The screens people use in the demo: the user submits an incident, the operator sees and decides, the responder acknowledges and accepts or declines.

**Design direction**
- Show working software connected to the real APIs; no screenshot-only features.
- Always display what the system knows and how sure it is: priority, location confidence, ranked candidates with reasons.
- Clear **loading, empty, error and unavailable** states; clear **timeout, escalation and low-confidence** states.
- **SIMULATED** labels wherever data or outcomes are simulated.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| UIX-01 | User incident-submission screen | FE | P0 | M1 | CON-02 | Form for the structured incident fields; validation messages · component test | todo |
| UIX-02 | Operator dashboard skeleton | FE | P0 | M1 | CON-02 | Incident list layout and routing · build and smoke test | todo |
| UIX-03 | Connect the UI to the create and list incident APIs | FE | P0 | M1 | UIX-01, UIX-02, API-03 | A submitted incident appears in the operator list · integration check against the running API | todo |
| UIX-04 | Display incident status and basic details | FE | P0 | M1 | UIX-03 | Status and details visible; SIMULATED label shown · component test | todo |
| UIX-05 | Draft the short demo flow for the vertical slice | FE | P1 | M1 | UIX-04 | One-page flow in `docs/` that the whole team can follow | todo |
| UIX-06 | Responder dashboard and incident detail view | FE | P0 | M2 | UIX-04, API-06 | Detail view and responder list available · component test | todo |
| UIX-07 | Display priority, location confidence, ranked candidates and reasons | FE | P0 | M2 | UIX-06, API-07 | All four items visible per incident; uncertainty shown where available · component test | todo |
| UIX-08 | Loading, empty, error and unavailable states | FE | P0 | M2 | UIX-06 | Each state rendered for every data view · component tests | todo |
| UIX-09 | Connect decision results to the UI | FE | P0 | M2 | UIX-07, API-07 | A test incident shows priority and ranked eligible responders end to end | todo |
| UIX-10 | Dispatch status, ACK state and incident timeline | FE | P0 | M3 | DSP-05, UIX-09 | Timeline shows ordered events with their evidence; only evidence-backed statuses are rendered · test | todo |
| UIX-11 | Responder accept/decline interaction for the demo | FE | P0 | M3 | DSP-01, UIX-06 | Responder can acknowledge, accept or decline; marked SIMULATED · e2e smoke | todo |
| UIX-12 | Timeout, escalation and low-confidence location states | FE | P0 | M3 | DSP-02, LOC-04, UIX-10 | Each state is clearly shown and distinguishable · component tests | todo |
| UIX-13 | Cloud demo route and deployment evidence | FE | P0 | M3 | CLD-03, UIX-09 | Demo runs against the deployed backend; dated screenshots stored under `docs/evidence` | todo |
| UIX-14 | Polish the main user, responder and operator demo flows | FE | P0 | M4 | UIX-11, UIX-12, UIX-13 | Flows run without manual fixes · full walkthrough recorded | todo |
| UIX-15 | 3–5 minute demo script with backup screenshots and video | FE | P0 | M4 | UIX-14 | Script in `docs/`; backup recording stored · rehearsed once by the whole team | todo |
| UIX-16 | Finalise the user guide and capture evidence screenshots | FE | P0 | M4 | UIX-14 | User guide in `docs/`; screenshots indexed in `docs/evidence` | todo |
| UIX-17 | Check usability, responsive layout and error states | FE | P1 | M4 | UIX-14 | Checklist run on desktop and a small screen; findings fixed or listed | todo |

---

### C08 — Evaluation & Evidence (EVD)

**Purpose.** Show, with saved outputs, what the decision engine and the localization baseline do — and where they fail.

**Design direction**
- A **small labelled or synthetic evaluation set**, documented as simulated.
- Baseline metrics and test cases are agreed with the mentor **before** tuning.
- Freeze the baseline decision logic and record the exact configuration; every metric shown in slides is traceable to a saved output.
- Dataset source, license/terms, preprocessing and split are documented.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| EVD-01 | Small labelled or synthetic evaluation set | AI | P0 | M2 | DEC-02 | Set in `data/synthetic` with documentation from the template; clearly labelled simulated · fixed seed if generated | todo |
| EVD-02 | Agree baseline metrics and test cases | MENTOR | P0 | M2 | EVD-01 | Metrics and cases written down and approved before any tuning | todo |
| EVD-03 | Evaluation report v1 | AI | P0 | M2 | EVD-01, EVD-02, DEC-07 | Report records dataset, method, metrics and limitations · one command regenerates it | todo |
| EVD-04 | Freeze the baseline decision logic and record the exact configuration | AI | P0 | M4 | DEC-08 | Frozen version tag and configuration file in the repository | todo |
| EVD-05 | Final risk, ranking and localization tests; export results | AI | P0 | M4 | EVD-04, LOC-03 | Results exported to `experiments/results` with the commands that produced them | todo |
| EVD-06 | Document dataset source, license/terms, preprocessing and split | AI | P0 | M4 | LOC-02 | Dataset documents completed from the template for every dataset used | todo |
| EVD-07 | Concise explanation of the decision process | AI | P1 | M4 | EVD-04 | One-page explanation consistent with the frozen logic and the saved results | todo |

---

### C09 — Repository, Automation & Docs (OPS)

**Purpose.** Keep the repository reproducible, the documentation consistent and the status views generated rather than hand-written.

**Design direction**
- This file is the tracking source; scripts parse it, compute progress and refresh the README (Section 9).
- Release package: source code, dependency/environment instructions, README (setup, run, test, datasets, configuration, cloud deployment), license decision, known limitations.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| OPS-01 | Tracking automation: parser, status generator, workflows | BE | P0 | M1 | — | `python scripts/update_status.py --validate` passes on this plan · tracking tests pass | todo |
| OPS-02 | Pull-request checks: lint, tests, dashboard build | BE | P0 | M1 | OPS-01 | Workflow run on a real pull request is recorded | todo |
| OPS-03 | Working rhythm and Definition of Done documented | MENTOR | P1 | M1 | — | `docs/contributing.md` describes cadence, branches, review and the Definition of Done | todo |
| OPS-04 | License decision | MENTOR | P0 | M4 | — | Decision recorded in the decision log and applied in `LICENSE`; it must be compatible with the open-source proof required by the Regional/Global package (see O1) | todo |
| OPS-05 | README, `setup.md` and docs consistent with the repository | BE | P0 | M4 | CLD-07, EVD-06 | A teammate follows setup, test, dataset, configuration and cloud steps from the README alone | todo |
| OPS-06 | Known limitations and unimplemented items listed | MENTOR | P0 | M4 | — | `docs/limitations.md` is complete and matches what the demo shows | todo |
| OPS-07 | Evidence index | BE | P1 | M4 | EVD-05, UIX-16, CLD-06 | `docs/evidence/README.md` links every claim to a saved output, log or screenshot | todo |

---

### C10 — Reviews, Demo & Release (REL)

**Purpose.** Weekly mentor reviews, weekly demos and the final release gate.

**Design direction**
- The weekly demo shows **working software**; blockers are recorded.
- Mentor tests the failure scenarios: timeout, no responder, low-confidence location.
- In Week 4: at least **two full mock judging sessions**; every presentation claim is checked against repository or test evidence; scope is frozen; remaining issues are classified blocker / major / minor; the release candidate is approved only after the acceptance criteria pass.

| ID | Task | Owner | Pri | MS | Depends | Done when (deliverable · acceptance · tests) | Status |
|---|---|---|---|---|---|---|---|
| REL-01 | Confirm the official qualifier deadline and adjust the sprint end | MENTOR | P0 | M1 | — | Official dates recorded in the decision log; if earlier than 29 December, a minimum reproducible release is prioritised over polish | todo |
| REL-02 | Week 1 review: scope, architecture and API contracts | MENTOR | P0 | M1 | CON-03 | Review notes and action items recorded | todo |
| REL-03 | Week 1 joint demo and blocker record | FE | P0 | M1 | UIX-04 | Vertical-slice demo recorded; blockers listed with owners | todo |
| REL-04 | Week 2 review: scoring logic fair, interpretable and consistent | MENTOR | P0 | M2 | DEC-07 | Sample outputs inspected; assumptions challenged; notes recorded | todo |
| REL-05 | Week 2 demo | FE | P0 | M2 | UIX-09 | Priority and ranked responders demonstrated on a test incident; recorded | todo |
| REL-06 | Week 3 review: safety guardrails and human-operator override | MENTOR | P0 | M3 | DSP-04 | Review notes recorded; findings fixed or listed | todo |
| REL-07 | Week 3 scenario tests: timeout, no responder, low-confidence location | MENTOR | P0 | M3 | DSP-02, LOC-04, UIX-12 | Each scenario run on the integrated app; results recorded | todo |
| REL-08 | Week 3 review of Huawei service evidence and deployment reproducibility | MENTOR | P0 | M3 | CLD-04, UIX-13 | Evidence checked against the deployed environment; gaps listed | todo |
| REL-09 | Week 3 demo | FE | P0 | M3 | UIX-11 | Dispatch reaches acknowledged/accepted or a defined escalation; recorded | todo |
| REL-10 | Two full mock judging sessions | MENTOR | P0 | M4 | UIX-15 | At least two sessions held; questions and fixes recorded | todo |
| REL-11 | Check every presentation claim against repository and test evidence | MENTOR | P0 | M4 | EVD-05, OPS-07 | Claim table: claim, evidence link, verdict; unsupported claims removed | todo |
| REL-12 | Freeze scope; classify remaining issues as blocker, major or minor | MENTOR | P0 | M4 | — | Issue list classified; no new features after the freeze | todo |
| REL-13 | Approve the release candidate | MENTOR | P0 | M4 | REL-10, REL-11, REL-12, OPS-04, OPS-05, OPS-06 | Release checklist (Section 12) fully ticked with evidence | todo |

---

## 5. Milestones

Each milestone is one sprint week. A milestone is **complete only when** (a) every P0/P1 task assigned to it has status `done` **and** (b) every acceptance gate below is ticked with linked evidence. Activity alone never completes a milestone.

| ID | Name | Objective | Depends on |
|---|---|---|---|
| M1 | Foundation & Vertical Slice | 2–8 Dec 2026 · One incident can be created, stored and displayed end to end | — |
| M2 | Decision Engine & Ranking | 9–15 Dec 2026 · The system produces an explainable decision and a ranked eligible-responder list | M1 |
| M3 | Dispatch, Localization & Cloud | 16–22 Dec 2026 · The workflow handles acknowledgment and timeout; the cloud deployment is usable | M2 |
| M4 | Integration, Validation & Release | 23–29 Dec 2026 · A stable, repeatable demo and a complete technical evidence package are ready | M3 |

**Acceptance gates**

M1 — Foundation & Vertical Slice
- [ ] M1-G1 A user submits an incident; the backend stores it; the operator dashboard displays it
- [ ] M1-G2 Repository and local setup instructions work on all team members' environments
- [ ] M1-G3 API contract and initial database schema are committed

M2 — Decision Engine & Ranking
- [ ] M2-G1 For a test incident the application shows priority and ranked eligible responders
- [ ] M2-G2 Each ranking has visible reasons; ineligible and unavailable responders are excluded
- [ ] M2-G3 A small evaluation report records dataset, method, metrics and limitations (EVD-03)

M3 — Dispatch, Localization & Cloud
- [ ] M3-G1 End-to-end dispatch reaches acknowledged/accepted or a defined escalation outcome
- [ ] M3-G2 The backend is deployed on ECS and persistent data is stored in RDS
- [ ] M3-G3 The non-GPS experiment has a documented baseline result and honest limitations

M4 — Integration, Validation & Release
- [ ] M4-G1 A clean end-to-end demo works from incident creation to response outcome
- [ ] M4-G2 Tests, metrics, screenshots/logs and deployment instructions are stored in the repository
- [ ] M4-G3 The README explains setup, test execution, datasets, configuration and cloud deployment
- [ ] M4-G4 Known limitations and unimplemented items are explicitly listed

---

## 6. Dependency Analysis

**Critical path (sequential):** CON-01/02 → API-02/03 → UIX-03/04 (vertical slice) → DEC-06/07 → API-05/07 → DSP-01/02 → CLD-02/03/04 → API-09/10 → UIX-14/15 → REL-10…13.

**Can run in parallel once the Week 1 contracts and mock responses exist**
- AI: DEC-01…03, LOC-01, then DEC-04…07 and EVD-01 against the schemas.
- Backend: API-01…04, CLD-01, OPS-01/02.
- Frontend: UIX-01/02 against the mock responses; UIX-03 once API-03 exists.
- Mentor: CON-04, REL-01, OPS-03.

**Shared resources**
- `contracts/` and `PROJECT_PLAN.md` are touched by everyone — keep changes small and frequent.
- The Huawei Cloud account and quotas are shared; one person (BE) provisions at a time.
- The evaluation set and seeds are shared fixtures; changes are announced in the pull request.

**Integration hot-spots:** status names, location record fields, decision output fields, score components, ACK semantics. Each has a contract test; a contract change needs review from every member and a version bump.

**Decision gates that block work:** CLD-01 blocks all provisioning; DEC-01 blocks CON-02; REL-01 may shorten the sprint (then a minimum reproducible release comes first).

---

## 7. Testing & Evidence

| Level | Scope | Tooling |
|---|---|---|
| Unit | Context extraction, risk rules, ranking, localization functions, dispatch policy | pytest |
| Contract | Schemas, fixtures and the status model | JSON Schema validation, pytest |
| API / integration | Incident, responder and dispatch endpoints with the database | pytest with a test database |
| Scenario | Timeout, retry, escalation, decline, no responder, low-confidence location | pytest, mentor scenario run (REL-07) |
| UI | Component and end-to-end smoke tests, including empty/error/unavailable states | Dashboard test setup chosen by FE |
| Deployment | Health check, clean restart or redeploy, persistence in RDS | Scripted checks on Huawei Cloud (CLD-04, CLD-06) |
| Experiments | Metrics reproducible from a fixed seed and configuration | One command per experiment |

**Evidence rules**
- Every claim in slides or documents links to a saved output, log, test result or screenshot (`docs/evidence`).
- Simulated results are labelled *SIMULATED*; they are never reported as field results.
- Cloud claims are supported by dated output from the **deployed** environment.

---

## 8. Definition of Done

**Task** — `done` when all hold:
1. Implemented as described in its *Done when* cell.
2. Specified tests pass (locally and in CI).
3. Committed through a feature branch and **reviewed by another member** before merging to `main`.
4. Demonstrated in the **integrated** application (not a screenshot or a local-only run).
5. Inputs, outputs, failure behaviour and limitations are documented.
6. Cloud-dependent functionality is tested against the deployed environment.
7. No secrets or personal data committed.
8. Status set to `done` in this file **in the same pull request**.

**Milestone** — complete when every P0/P1 task assigned to it is `done`, every acceptance gate is ticked with evidence, and the weekly demo showed working software.

**Feature claims** — a feature counts as completed only when implemented, tested and documented. Simulated results are never reported as field results.

---

## 9. Automation Design

### 9.1 Tracking Contract (machine-readable conventions)
- A **task row** is any table row whose first cell is `<PREFIX>-NN`, where `<PREFIX>` is one of the prefixes in the concept table (Section 4), and which has exactly eight columns: `ID | Task | Owner | Pri | MS | Depends | Done when | Status`.
- `Owner` ∈ `AI, BE, FE, MENTOR`; `Pri` ∈ `P0, P1, P2`; `MS` ∈ the milestones of Section 5 (`M1`…`M4`); `Status` ∈ `todo, doing, blocked, done`; `Depends` is a comma-separated list of task IDs or `—`.
- A **gate** is a checklist line `- [ ] Mx-Gy …` in Section 5.
- The parser **fails the build** on duplicate IDs, unknown owners, unknown dependencies, dependency cycles, invalid values, a task depending on a task in a later milestone, or a core task depending on an optional one.

### 9.2 Metrics
| Metric | Definition |
|---|---|
| **Actual progress** | `done` tasks with Pri P0/P1 ÷ all P0/P1 tasks (headline) |
| Optional progress | `done` ÷ total P2 tasks, shown separately |
| Concept progress | Same formula per prefix |
| Owner progress | Same formula per owner |
| Milestone status | **complete** (rule in Section 5) · **in progress** (any task `doing`/`done`) · **blocked** (any task `blocked`) · **not started** |
| **Commit activity** | Commits to `main` in the last 7 days and in total — a **separate** metric; a commit never completes a task |

### 9.3 Workflows
| Workflow | Trigger | Responsibilities |
|---|---|---|
| `progress.yml` | Push to `main` in the upstream repository | Parse this file, compute progress, milestones and commit activity, regenerate `assets/status/*.svg`, refresh README between the `<!-- PROGRESS:START -->` / `<!-- PROGRESS:END -->` and `<!-- MILESTONES:START -->` / `<!-- MILESTONES:END -->` markers |
| `pr-checks.yml` | Pull request opened, synchronized or reopened | Tracking validation, lint and format check, tests (tracking scripts, platform server, contracts); dashboard build when `platform/dashboard/` changes |

### 9.4 Engineering rules
1. **No loops:** the generated commit message carries `[skip ci]`, the job runs only for non-bot actors, and generated paths are excluded from the trigger.
2. **Minimal permissions:** `contents: read` by default; `contents: write` only on the status job.
3. **Forks:** workflows from forks run read-only checks and never write; the status job runs only in the upstream repository.
4. **No secrets exposed.**
5. **Failure handling:** parser errors fail the job with line references; the README is left unchanged on failure.
6. **Testability:** dry-run mode and fixture tests run locally before any GitHub run.

---

## 10. Risks & Mitigations

| ID | Risk | Mitigation / fallback |
|---|---|---|
| R-01 | Scope creep | Freeze the MVP; move optional features to the post-sprint backlog (`docs/backlog.md`) |
| R-02 | AI quality is weak | Keep a transparent rule-based baseline; report limitations rather than overstating capability |
| R-03 | Localization does not generalise | Limit claims to the evaluated dataset/building; show confidence and failure cases |
| R-04 | Cloud access or quotas delayed | Develop locally with environment-based configuration; run CLD-01 in Week 1; reserve Week 3 for the cloud proof; escalate early |
| R-05 | Integration delays | API contracts and mock responses in Week 1; integrate continuously (twice-weekly checks) |
| R-06 | No real responder network | Clearly labelled simulated responders and dispatch outcomes in the demo |
| R-07 | Missed official deadline | Confirm the organiser timeline immediately (REL-01); if earlier than the sprint end, prioritise a minimum reproducible release and defer polish |
| R-08 | Delivered/Acknowledged overclaimed | Status model with evidence rules and contract tests |
| R-09 | Simulation mistaken for field results | SIMULATED labels in UI, documents and results; claim check in REL-11 |
| R-10 | Dataset terms or size problems (UJIIndoorLoc) | Do not commit the dataset; document source and terms (EVD-06); keep a smaller subset experiment as fallback |
| R-11 | Sensitive data in a public repository | Synthetic data only; secrets only via environment; secret scan in CI |
| R-12 | License conflicts with the competition's open-source proof | Decide early enough to prepare the package (OPS-04, O1) |
| R-13 | Automation loops or fork-permission failures | Rules in 9.4; dry-run tests; single status workflow |

---

## 11. Assumptions, Open Items, Decisions

### 11.1 Assumptions and Constraints
- Prototype only; simulated incidents and responders; no real emergency-service integration.
- The core submission and proposal are already submitted and are not rewritten here.
- Dates are an internal sprint; the official deadline is unconfirmed until REL-01 is done.
- Backend, dashboard and database choices are those of the roadmap and the repository skeleton.
- Optional (P2) work is tracked but excluded from the headline progress.
- Repository protection and access control are not part of this sprint.
- Effort is not estimated.

### 11.2 Open Items
| ID | Item | Default used in this plan | Related tasks |
|---|---|---|---|
| O1 | License: the Regional/Global package requires open-source proof, but the repository currently carries an all-rights-reserved notice; a written ownership agreement among members is also still pending | Notice unchanged until decided | OPS-04 |
| O2 | Official qualifier deadline and exact submission requirements | Internal sprint end 29 Dec 2026 | REL-01 |
| O3 | Local database engine for development (MySQL-compatible) | Chosen by BE in API-02 | API-02 |
| O4 | Python import path for the `ai/` modules inside the backend | Decided when the interface is built | API-05, DEC-04 |
| O5 | Dashboard feed mechanism (polling or server-sent events) | Polling | UIX-10 |
| O6 | Whether DCS has a real use case | Not used | CLD-05 |

### 11.3 Decision Log
The authoritative log is [`docs/decision-log.md`](docs/decision-log.md) (task CON-04). Decisions taken when this plan was adopted:

| # | Decision | Status |
|---|---|---|
| D-01 | Project name **PeregrinePulse**; team **FalcoPeregrinus** | Approved |
| D-02 | The project follows the 30-Day Team Execution Roadmap (2–29 Dec 2026) | Approved |
| D-03 | One integrated MVP; the earlier broad concept plan is replaced (see ADR 0002) | Approved |
| D-04 | Single public repository; work through forks and feature branches | Approved |
| D-05 | Documentation in English | Approved |
| D-06 | ECS + RDS are the required Huawei Cloud path; DCS is optional | Approved |
| D-07 | Each task has one accountable owner (AI, BE, FE or MENTOR) | Approved |

---

## 12. Release Checklist for 29 December

Final team sign-off. A checked item must have evidence in the repository or in the deployed demo.

- [ ] Incident creation and operator visibility work end to end.
- [ ] Risk/priority and responder ranking are explainable and tested.
- [ ] Dispatch, ACK, timeout and escalation states work in the demo.
- [ ] The non-GPS baseline experiment is reproducible and its limitations are stated.
- [ ] The backend is deployed on Huawei ECS and uses Huawei RDS.
- [ ] The repository contains source code, dependency/environment instructions and the license decision.
- [ ] The README contains setup, run, test, dataset and deployment/reproduction steps.
- [ ] Demo script, screenshots and backup recording are ready.
- [ ] All metrics in slides are traceable to saved experiment outputs.
- [ ] Known issues and unsupported claims are removed from the presentation.

---

## 13. After the Sprint

- Do not automatically expand the scope. First review the qualifier feedback and the actual test results.
- Prioritise fixes that improve reliability, reproducibility, evidence quality and the judging criteria.
- Prepare the Regional/Global package as required by the official rules: Template 2, visual demo URL, complete source code, relevant datasets, a reproduction/deployment README and open-source proof.
- Track application progress separately from technical completion; report only real pilots, users, deployments or community traction.

Deferred ideas are collected in [`docs/backlog.md`](docs/backlog.md) and are **not tracked** in progress.

---

## Appendix A — Commit Convention

Format: `type(scope): short imperative summary` — optional body and footer.

```
feat(platform): add create and list incident endpoints
fix(ai): exclude unavailable responders before ranking

Refs: API-03
```

**Types:** `feat` new capability · `fix` bug fix · `docs` documentation · `style` formatting only · `refactor` no behaviour change · `test` tests only · `perf` performance · `build` build/dependencies · `ci` workflows · `chore` maintenance.
**Scopes:** `platform`, `dashboard`, `ai`, `contracts`, `experiments`, `data`, `cloud`, `docs`, `plan`, `ops`.

**Rules:** imperative mood · summary up to about 72 characters · explain *why* in the body when it is not obvious · one logical change per commit · mention task IDs in a `Refs:` footer · mark breaking contract changes with `!` (e.g., `feat(contracts)!: rename status`) and a `BREAKING CHANGE:` footer · mark a task finished by editing its status in this file in the same pull request (`docs(plan): mark CON-01 done`), not by the commit message alone.

| Correct | Incorrect |
|---|---|
| `fix(platform): ignore duplicate dispatch requests` | `fixed stuff` |
| `feat(dashboard): show low-confidence location state` | `Added the feature of location.` |
| `docs(plan): mark CLD-01 done` | `update` |
| `test(contracts): cover illegal status transitions` | `tests and some refactoring and docs` |

---

## Appendix B — Pull Request Template

```markdown
## Title
<type(scope): summary>

## Description
<What changed and why, in a few sentences.>

## Purpose of the changes
<Which problem or task goal does this serve?>

## Related tasks / issues
Refs: <TASK-IDs>

## Implemented changes
- 

## Testing
- [ ] Unit / contract / scenario tests added or updated
- [ ] Tests run locally (commands and results):
- [ ] Demonstrated in the integrated application (or deployed environment if cloud-dependent):

## Documentation updates
- [ ] Docs, contracts, ADR or `setup.md` updated (or not needed)

## Potential breaking changes
<None / describe, including contract version bump.>

## Integration considerations
<Affected areas (platform / dashboard / ai / contracts / cloud), other reviewers, SIMULATED vs real impact.>

## Completion checklist
- [ ] Meets the task's "Done when" cell
- [ ] Reviewed by another member
- [ ] Status updated in PROJECT_PLAN.md (if the task is complete)
- [ ] No secrets or personal data added
- [ ] Simulated behaviour is labelled
- [ ] Commit messages follow the convention
```

---

## Appendix C — Brand Assets

| File | Use |
|---|---|
| `assets/peregrinepulse-lockup.gif` (1133×392, animated, transparent) | README header |
| `assets/peregrinepulse-lockup-dark.svg`, `assets/peregrinepulse-lockup-light.svg` | Docs and pages needing a static, theme-matched lockup |
| `assets/peregrinepulse-logo.gif` (400×490, animated), `assets/peregrinepulse-logo.webp` | Animated symbol |
| `assets/peregrinepulse-symbol.svg`, `assets/peregrinepulse-symbol.png` | Repository avatar, favicon, social preview |

**Palette:** red `#E5322D` · coral `#F1584C` · deep red `#C7242A` · dark red `#B01A26` · pink `#F3A3A0` · navy `#0F2747` · white.

**README header:**
```html
<p align="center">
  <img src="assets/peregrinepulse-lockup.gif" alt="PeregrinePulse" width="560">
</p>
```

**Status graphics:** panels in brand navy, status colours — done (green), in progress (brand coral), blocked (dark red), todo (neutral grey).
