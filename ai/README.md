# ai/

Python modules of the **AI & Data lead**: the decision engine and the non-GPS localization experiment. The backend calls them **behind service interfaces** (task API-05), so the rules can change without changing the API.

| Folder | Content | Tasks |
|---|---|---|
| `decision/` | Context extraction from structured fields, rule-based risk/priority baseline, responder eligibility filters and weighted ranking with explainable score components | DEC-01 … DEC-08 |
| `localization/` | Wi-Fi fingerprinting baseline on UJIIndoorLoc, confidence/uncertainty output, behaviour with no usable signal | LOC-01 … LOC-04 |
| `tests/` | Tests for both areas | — |

## Rules
- **AI recommends and scores; deterministic policy validates eligibility and dispatch constraints; the operator can override.**
- Rules first. No complex model, and no claim of improvement without evidence from the documented evaluation set.
- Inputs and outputs follow `contracts/` (incident, responder, decision). Missing data is reported, never hidden.
- Ineligible or unavailable responders are excluded **before** ranking, with the reason recorded.
- Location is evidence with method, estimate, confidence and timestamp. Never hide uncertainty.
- Datasets other than synthetic ones are not committed (see `data/README.md`).

## Status
Nothing is implemented yet. How the backend imports these modules (Python import path) is an open item (O4 in `PROJECT_PLAN.md`) and is settled when the first module exists. Add `ai/tests` to `testpaths` in `pytest.ini` together with the first test.
