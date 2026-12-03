# Architecture overview

Direction only; decisions and tasks live in [`PROJECT_PLAN.md`](../../PROJECT_PLAN.md).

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
```

## Workflow
incident intake → context and risk assessment → responder ranking → dispatch → acknowledgment → escalation.

## Principles
- **AI recommends and scores; deterministic policy validates; the human operator can override.** Eligibility filters run before ranking; ineligible responders are excluded with a recorded reason.
- **Evidence over assumption.** A status is shown only when its evidence exists (`contracts/states/transitions.json`). SENT is not DELIVERED; DELIVERED is not ACKNOWLEDGED; ACKNOWLEDGED is not ACCEPTED.
- **Never hide uncertainty.** Location is evidence with method, estimate, confidence and timestamp. GPS, Wi-Fi and IMU are different evidence sources.
- **Simulated is labelled.** There is no real responder network; responders and dispatch outcomes carry a visible SIMULATED marker.
- **Persist first.** RDS is the source of truth; any cache (DCS) is optional and never the only copy of critical data.

## State model
`RECEIVED → TRIAGED → DISPATCHED → DELIVERED (if confirmed) → ACKNOWLEDGED → ACCEPTED / DECLINED → ARRIVED / CLOSED`. **TIMEOUT** and **ESCALATED** are explicit events: a timeout leads to a bounded retry, and exhausted retries lead to escalation, which returns the incident to triage for the next candidate or an operator decision. Details and tests: `contracts/states/transitions.json`.

## Deployment
Backend on Huawei ECS, data in Huawei RDS for MySQL, configuration and secrets from the environment. Provisioned in Week 3 after the readiness check (`cloud/README.md`). Cloud-dependent features are tested against the deployed environment, not only mocked locally.
