# Quickstart

SOBRI is intended for research and workflow automation only. It is not intended for diagnosis, treatment planning, clinical decision-making, or patient care.

```bash
python -m pip install sobri-rt
sobri init my_rt_project
sobri clinical validate examples/clinical_outcomes.csv --id patient_id
sobri omics validate examples/omics_expression.csv --id patient_id
sobri merge dataset --clinical examples/clinical_outcomes.csv --omics examples/omics_expression.csv --radiomics examples/radiomics_features.csv --dosiomics examples/dosiomics_features.csv --id patient_id --out results/sobri_dataset.csv
sobri qc summarize results/sobri_dataset.csv --id patient_id --out reports/qc_report.md
```

The generated dataset is intended for downstream research analysis and quality-control review.
