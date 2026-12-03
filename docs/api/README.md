# API documentation

The API contract (task CON-03) will list every endpoint, request, response and the error model, consistent with the schemas in [`contracts/`](../../contracts/README.md), with mock responses so the UI and the AI modules can be built in parallel with the backend.

## What exists today (skeleton, task API-01)
| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Liveness check |
| GET | `/api/v1/meta` | Name, version, environment and the simulation notice |

While the server runs, FastAPI serves interactive documentation at `/docs` and the OpenAPI document at `/openapi.json`.

## Planned (not implemented)
| Area | Endpoints (names to be fixed in CON-03) | Tasks |
|---|---|---|
| Incidents | create, list, get | API-03 |
| Responders | create, update, availability, candidates for an incident | API-06 |
| Decisions | run and persist a decision for an incident | API-05, API-07 |
| Dispatch | request, acknowledge, accept/decline, timeout and escalation, operator override | DSP-01 … DSP-04 |
| Timeline | ordered events for an incident | DSP-05 |

The server currently allows only `GET` in its CORS settings; the backend owner widens it together with the first `POST` endpoint (API-03).
