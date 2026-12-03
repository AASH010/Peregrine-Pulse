# contracts/

Shared, versioned schemas used by the backend, the dashboard, the AI modules and the experiments. **Draft v0.2.0** — a starting proposal for tasks CON-01 to CON-05 (and DEC-01, DEC-03). Every contract change is reviewed by all three members before any task is marked done.

| Path | Purpose | Task |
|---|---|---|
| `states/transitions.json` | Status model: statuses, legal transitions, evidence per status, the TIMEOUT and ESCALATED events | CON-01 |
| `incident/incident.schema.json` | Incident record: structured fields, status, location evidence (method, estimate, confidence, timestamp) | CON-02, DEC-01 |
| `responder/responder.schema.json` | Responder record: capabilities, availability, location | CON-02, DEC-03 |
| `decision/decision.schema.json` | Decision output: priority, risk score, reasons, missing data, ranked candidates with score components, excluded responders with reasons | CON-02, DEC-06, DEC-07 |
| `dispatch/dispatch.schema.json` | One dispatch attempt: attempt number, idempotency key, status, timestamps | CON-02, DSP-01, DSP-02 |
| `event/event.schema.json` | Timeline event: status change, TIMEOUT, ESCALATED, operator override and others | CON-02, DSP-05 |
| `fixtures/` | Valid and invalid examples. Names: `valid_<kind>[_note].json`, `invalid_<kind>[_note].json` | — |
| `tests/test_contracts.py` | Schema validity, fixture behaviour, agreement between schemas and the status model | — |

## Status model in one line
`RECEIVED → TRIAGED → DISPATCHED → DELIVERED (if confirmed) → ACKNOWLEDGED → ACCEPTED / DECLINED → ARRIVED / CLOSED`, with **TIMEOUT** and **ESCALATED** as explicit events. SENT is not DELIVERED; DELIVERED is not ACKNOWLEDGED; ACKNOWLEDGED is not ACCEPTED.

## Rules
- A status may only be shown when its evidence exists (`evidence_required` in `states/transitions.json`).
- Every record carries a `simulated` flag; simulated data must never be presented as real.
- A location always records **method, estimate, confidence and timestamp**. With no usable signal the method is `unknown` and the estimate is `null`; a position is never guessed.
- Versioning (CON-05): a contract change bumps the version in every schema and in `transitions.json`, and needs review from every member. Breaking changes are marked with `!` in the commit and a `BREAKING CHANGE:` footer.

Run the tests from the repository root: `python -m pytest contracts/tests` (see `setup.md`).
