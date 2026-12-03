# experiments/

Reproducible evaluation. Methodology: [`docs/methodology`](../docs/methodology/README.md).

| Folder | Content |
|---|---|
| `baselines/` | Baseline implementations to compare against (for example the first ranking baseline and the Wi-Fi fingerprinting baseline) |
| `scenarios/` | Scenario definitions: incidents, responder availability, dispatch outcomes (acknowledge, accept, decline, no answer) |
| `configs/` | Fixed configurations with documented random seeds |
| `results/` | Recorded outputs and reports — measured values only, with the command that produced them |

Every experiment needs a defined scenario or dataset split, a fixed configuration, a documented seed, a metric definition, recorded outputs and one reproducible command. Results are labelled **simulated** where the data is synthetic. No result exists yet.
