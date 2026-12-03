# 0002 — Re-scope the repository to the 30-day MVP

- **Status:** Accepted
- **Date:** 2026-12-02
- **Related tasks:** all (plan version 1.0), CON-04
- **Amends:** [0001](0001-single-repository-layout.md) (folder list)

## Context
The core submission and project proposal are already submitted. The team adopted a *30-Day Team Execution Roadmap* (2–29 December 2026) with one goal: one integrated, reproducible MVP showing incident intake → context and risk assessment → responder ranking → dispatch → acknowledgment → escalation, with a bounded non-GPS experiment and a Huawei ECS + RDS deployment. The earlier repository plan (version 0.2) was broader: an Android app, a connectivity ladder with a satellite path, an ESP32 emulator, registered-contact notification, human-capability adaptation and a trilingual UI, with 130 core tasks and no owners.

## Options considered
1. **Keep the broad plan and add the roadmap on top** — two competing plans; progress numbers would show a project that cannot finish in four weeks.
2. **Re-scope the plan and repository to the roadmap** — one plan, weekly milestones, one accountable owner per task; earlier ideas move to an untracked backlog.

## Decision
Option 2.
- `PROJECT_PLAN.md` version 1.0 replaces version 0.2: 4 weekly milestones (M1–M4), 10 concepts, one owner per task (`AI`, `BE`, `FE`, `MENTOR`).
- Folders `mobile/`, `hardware/` and `dev-assistants/` (README placeholders only) are removed; their ideas are listed in `docs/backlog.md`. A folder `ai/` is added for the decision-engine and localization modules.
- Contracts move to v0.2.0: a new status model, and schemas for incident, responder, decision, dispatch and event. The Tier-1 satellite payload schema is removed.
- The tracking scripts take the task prefixes from the concept table, require an owner per task and accept the milestones listed in the plan.
- Branch prefixes become `ai/…`, `backend/…`, `frontend/…`, `docs/…`.

## Consequences
One plan and one set of progress numbers that match the sprint. Anything removed can be restored from the earlier archive or from version control history if the post-sprint review decides to bring it back. The license question (all rights reserved versus the open-source proof required later) remains open (OPS-04).
