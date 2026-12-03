# Contributing

Standards for every change: the **working rhythm**, the **Definition of Done**, the **commit convention** and the **pull request template**. Work happens through forks and **feature branches**; code is reviewed by another member before it is merged to `main`. Branches are prefixed by area: `ai/…`, `backend/…`, `frontend/…`, `docs/…`.

## Ownership
Each task in `PROJECT_PLAN.md` has exactly one accountable owner (`AI`, `BE`, `FE` or `MENTOR`). Others may help, but ownership stays unambiguous. Changes to `contracts/` need review from every member.

## Working rhythm
| Cadence | Format | Expected output |
|---|---|---|
| Daily async update | Each member posts: done / next / blocker | Blockers visible within one working day |
| Twice-weekly integration | Short API/UI/AI integration check | No long-lived disconnected components |
| Weekly planning | 30–45 minutes; confirm owners and acceptance criteria | Committed weekly backlog |
| Weekly mentor review | 30–45 minutes; architecture, risks, competition alignment | Decision log (`decision-log.md`) and action items |
| Weekly demo | Show working software, not slides only | Recorded evidence and feedback |

## Definition of Done
A task is `done` when:
1. it is implemented as described in its *Done when* cell;
2. the relevant tests pass (locally and in CI);
3. it was committed through a feature branch and reviewed by another member;
4. it is demonstrated in the **integrated** application — a screenshot or a local-only run is not enough;
5. inputs, outputs, failure behaviour and limitations are documented;
6. cloud-dependent functionality is tested against the **deployed** environment, not only mocked locally;
7. no secrets or personal data were committed;
8. its status is set to `done` in `PROJECT_PLAN.md` in the same pull request.

Simulated behaviour is always labelled. Simulated results are never reported as field results.

## Commit convention

Format: `type(scope): short imperative summary`, with an optional body and footer.

```
feat(platform): add create and list incident endpoints
fix(ai): exclude unavailable responders before ranking

Refs: API-03
```

**Types:** `feat` new capability · `fix` bug fix · `docs` documentation · `style` formatting only · `refactor` no behaviour change · `test` tests only · `perf` performance · `build` build or dependencies · `ci` workflows · `chore` maintenance.

**Scopes:** `platform`, `dashboard`, `ai`, `contracts`, `experiments`, `data`, `cloud`, `docs`, `plan`, `ops`.

**Rules**
- Imperative mood; summary up to about 72 characters.
- Explain *why* in the body when it is not obvious.
- One logical change per commit.
- Mention task IDs in a `Refs:` footer.
- Mark breaking contract changes with `!` (for example `feat(contracts)!: rename status`) and a `BREAKING CHANGE:` footer.
- A task is finished by editing its status in `PROJECT_PLAN.md` in the same pull request (`docs(plan): mark CON-01 done`), not by the commit message alone.
- `chore(status): …` commits are reserved for the automation (see `workflows.md`).

| Correct | Incorrect |
|---|---|
| `fix(platform): ignore duplicate dispatch requests` | `fixed stuff` |
| `feat(dashboard): show low-confidence location state` | `Added the feature of location.` |
| `docs(plan): mark CLD-01 done` | `update` |
| `test(contracts): cover illegal status transitions` | `tests and some refactoring and docs` |

## Pull request template

The template lives in [`.github/pull_request_template.md`](../.github/pull_request_template.md) and is applied automatically. It covers: title, description, purpose, related tasks, implemented changes, testing (including a demonstration in the integrated or deployed application), documentation updates, potential breaking changes, integration considerations and the completion checklist.
