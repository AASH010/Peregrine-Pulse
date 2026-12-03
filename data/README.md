# data/

Datasets used by the tests and experiments.

| Folder | Content | In the repository? |
|---|---|---|
| `synthetic/` | Synthetic evaluation set for the decision engine (incidents, responders, expected outcomes), clearly labelled **simulated** (task EVD-01) | Yes — synthetic data only; no personal or sensitive information |
| `external/` | Third-party datasets, for example **UJIIndoorLoc** for the Wi-Fi fingerprinting experiment | **No** — git-ignored; download it yourself (see below) |
| `documentation/` | One document per dataset, written from [`DATASET_TEMPLATE.md`](documentation/DATASET_TEMPLATE.md): source, license/terms, preprocessing, split | Yes |

## UJIIndoorLoc
Download it from its original source and place the files under `data/external/ujiindoorloc/`. Record the source URL, the license/terms and the access date in `documentation/` (task EVD-06) before using it in any reported result. Format, feasibility and limitations are documented in task LOC-01.

No dataset exists yet in this repository.
