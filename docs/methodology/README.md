# Methodology

How the decision engine and the localization experiment are evaluated. The task list is in [`PROJECT_PLAN.md`](../../PROJECT_PLAN.md) (concepts C02, C03, C08).

## Decision engine (risk/priority and responder ranking)
- **Baseline first.** Explicit rules for risk/priority and a transparent weighted score for ranking; eligibility filters run before ranking.
- **Evaluation set.** A small labelled or synthetic set, documented as simulated (EVD-01). Metrics and test cases are agreed with the mentor **before** any tuning (EVD-02).
- **Report.** Dataset, method, metrics and limitations are recorded (EVD-03). Tuning (DEC-08) reports before/after values; improvement is not claimed without evidence.
- **Freeze.** In Week 4 the baseline logic is frozen and its exact configuration recorded (EVD-04).

## Non-GPS localization (Wi-Fi fingerprinting)
- **Dataset.** UJIIndoorLoc. Format, feasibility and limitations are documented first (LOC-01).
- **Baseline.** One documented train/test split with a fixed seed (LOC-02). Report localization error and a floor/classification metric appropriate to the dataset (LOC-03).
- **Uncertainty.** The output carries method, estimate, confidence and timestamp; with no usable signal the location is `unknown` (LOC-04).
- **Claims.** Limited to the evaluated dataset and building. Failure cases are shown. Universal indoor positioning is out of scope.

## Reproducibility and honesty
- Each experiment has a defined scenario or split, fixed configuration, documented seed, metric definition, recorded outputs and one command.
- Datasets are documented with `data/documentation/DATASET_TEMPLATE.md`; only synthetic data is committed.
- No result is stated before it has been produced. Simulated results are labelled and are never reported as field results.
- Every metric in slides must be traceable to a saved output (REL-11).
