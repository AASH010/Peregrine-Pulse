# platform/

The running application.

| Folder | Content | State |
|---|---|---|
| `server/` | FastAPI backend: incident and responder APIs, calls into `ai/` through service interfaces, dispatch lifecycle (ACK, timeout, escalation) | Skeleton: `/health` and `/api/v1/meta`, settings from the environment |
| `dashboard/` | React (Vite) UI: incident submission, operator dashboard, responder view, incident timeline | Skeleton: placeholder screens |

Nothing in this folder is a working emergency-response feature yet. See `PROJECT_PLAN.md` (concepts C04, C05, C07) and `setup.md` for how to run what exists.
