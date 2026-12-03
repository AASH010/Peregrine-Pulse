# Post-sprint backlog — not tracked

Ideas that appeared in earlier drafts of the plan or in discussion but are **outside the 30-day sprint**. They do not count in progress and must not be started before the end-to-end workflow is stable and the qualifier feedback has been reviewed (`PROJECT_PLAN.md`, Section 13).

| Idea | Why it is not in the sprint |
|---|---|
| Android app (thin native client with a platform-independent core) | The MVP is demonstrated through the web UI and the backend |
| Connectivity ladder (Wi-Fi → mobile network → satellite), offline queue, satellite gateway and simulated satellite link | Not part of the roadmap's workflow; adds a second large subsystem |
| ESP32 satellite-module emulator | Depends on the satellite path |
| Notification of registered personal contacts; direct contact with designated entities | No real responder or entity network in this sprint |
| Human-capability estimation and interaction adaptation | Not in the roadmap's workflow |
| Interface languages English, Arabic and Chinese with right-to-left layout | The sprint UI is English only |
| AI development-assistant skills and workflows (`dev-assistants/`) | A development convenience, not a deliverable |
| Optional free-text context extraction beyond the P2 task DEC-05, learned detection or ranking models | Rules first; no claim without evidence |
| IMU-based positioning | Mentioned only as a distinct evidence type |
| Huawei DCS (Redis) | Optional (CLD-05) until a real transient-state or timeout use case exists |
| Real pilots, real responders, official integrations | Out of scope; report only what really happened |

The earlier concept-based plan (version 0.2, 130 core tasks) is superseded by `PROJECT_PLAN.md` version 1.0; see [ADR 0002](adr/0002-rescope-to-30-day-mvp.md).
