# Known limitations and unimplemented items

Maintained by the mentor (task OPS-06) and checked against the demo before release. Nothing listed as *planned* may be presented as working.

## Always true (by design)
- PeregrinePulse is a **prototype**. It is not a certified emergency dispatch system and makes no claim of life-safety reliability or integration with real emergency services.
- There is **no real responder network**. Responders and dispatch outcomes are simulated and labelled SIMULATED.
- The non-GPS localization is a **bounded experiment** on one public dataset. It does not generalise to arbitrary buildings and must not be described as universal indoor positioning.
- The decision engine is a transparent rule-based and weighted baseline, not a trained model. No improvement is claimed without evidence from the documented evaluation set.
- Evaluation data is synthetic or small; results are indicative, not field results.

## Implementation status (update at every milestone)
| Item | Status |
|---|---|
| Incident intake, storage, operator dashboard | Planned (Week 1) |
| Risk/priority and responder ranking | Planned (Week 2) |
| Dispatch, ACK, timeout, escalation | Planned (Week 3) |
| Wi-Fi fingerprinting baseline | Planned (Week 3) |
| Huawei ECS + RDS deployment | Planned (Week 3) |
| Huawei DCS | Not planned unless a real use case is implemented and tested |
| Mobile app, satellite path, ESP32, multilingual UI | Not in this sprint (see `backlog.md`) |

## Known issues
None recorded yet. Record each issue with its class (blocker, major, minor) once the scope freeze (REL-12) starts.
