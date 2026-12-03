# cloud/

Deployment notes for **Huawei Cloud** (concept C06). **Nothing is provisioned yet.**

## Required integration path
| Service | Role | Status |
|---|---|---|
| ECS | Hosts the FastAPI backend (and serves the dashboard) | Required — task CLD-02 (Week 3) |
| RDS for MySQL | Persistent data: incidents, responders, dispatch attempts, event timeline | Required — task CLD-03 (Week 3) |
| DCS for Redis | Transient state such as timeouts | **Optional** — only if a real use case is implemented and tested (CLD-05) |

Develop locally with environment-based configuration first; Week 3 is reserved for the cloud proof. Escalate access or quota problems the same day.

## Readiness checklist (task CLD-01 — Week 1, must be completed before any provisioning)
- [ ] Account access confirmed for every member who needs it
- [ ] Region chosen, and the availability of ECS and RDS for MySQL confirmed there
- [ ] Instance specifications and quotas confirmed
- [ ] Credits or budget confirmed
- [ ] Network plan: RDS reachable only privately from the ECS instance; inbound ports restricted
- [ ] Owner of provisioning decided (one person at a time)
- [ ] Blockers escalated to the mentor

## Rules
- Do not expose database ports publicly; restrict inbound traffic; apply least privilege.
- Credentials never go into the repository; supply them through the environment or a secret store.
- Cloud-dependent features are tested against the **deployed** environment, not only mocked locally.
- Keep dated evidence (health check output, logs, screenshots, configuration notes without secrets) under `docs/evidence/` (UIX-13, OPS-07).
- Deployment commands are added here only after they have been run successfully; the final instructions are task CLD-07.
