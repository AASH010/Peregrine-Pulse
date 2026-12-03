# Decision log

Authoritative record of shared technical and process decisions (task CON-04, owner: mentor). Add a row when a decision is taken or changed; link the ADR if there is one. A decision marked **Proposed** is a recommended default from the roadmap that the team confirms or changes in Week 1.

| # | Date | Decision | Status | Source / ADR |
|---|---|---|---|---|
| L-01 | 2026-12-02 | System status model: RECEIVED → TRIAGED → DISPATCHED → DELIVERED (if confirmed) → ACKNOWLEDGED → ACCEPTED / DECLINED → ARRIVED / CLOSED; TIMEOUT and ESCALATED are explicit events | Proposed (draft in `contracts/states/transitions.json`) | Roadmap §5 |
| L-02 | 2026-12-02 | AI boundary: AI modules recommend and score; deterministic policy validates eligibility and dispatch constraints; the human operator can override | Proposed | Roadmap §5 |
| L-03 | 2026-12-02 | Responder score: transparent weighted baseline, tuned only against documented evaluation data; ineligible responders are excluded before ranking | Proposed | Roadmap §5 |
| L-04 | 2026-12-02 | Localization: GPS, Wi-Fi and IMU are different evidence sources; store method, estimate, confidence and timestamp; never hide uncertainty | Proposed | Roadmap §5 |
| L-05 | 2026-12-02 | ACK semantics: SENT ≠ DELIVERED; DELIVERED ≠ ACKNOWLEDGED; ACKNOWLEDGED ≠ ACCEPTED | Proposed | Roadmap §5 |
| L-06 | 2026-12-02 | Huawei scope: ECS + RDS are the required path; DCS is optional until a real transient-state or timeout use case is implemented and tested | Proposed | Roadmap §5 |
| L-07 | 2026-12-02 | Re-scope the repository to the 30-day MVP; earlier concepts move to the untracked backlog | Accepted | [ADR 0002](adr/0002-rescope-to-30-day-mvp.md) |
| L-08 | — | Official qualifier deadline and submission requirements | Open (REL-01) | Roadmap planning note |
| L-09 | — | License for the final release (current notice: all rights reserved) | Open (OPS-04) | Roadmap §8 |

## Sign-off (Week 1)
Each member records agreement with L-01 … L-06 here, or the change they require.

| Member | Agreed (date) | Changes requested |
|---|---|---|
| AI & Data lead | | |
| Backend & Cloud lead | | |
| Frontend & Product lead | | |
| Mentor | | |
