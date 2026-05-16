# CLI Reference

SOBRI is intended for research and workflow automation only. It is not intended for diagnosis, treatment planning, clinical decision-making, or patient care.

## Project Initialization

```bash
sobri init PROJECT_NAME
```

## Validation

```bash
sobri clinical validate FILE --id patient_id
sobri omics validate FILE --id patient_id
```

## Dataset Merge

```bash
sobri merge dataset --clinical FILE --omics FILE --radiomics FILE --dosiomics FILE --id patient_id --out FILE
```

## QC Report

```bash
sobri qc summarize FILE --id patient_id --out FILE
```

## Endpoint Templates

```bash
sobri endpoint list
sobri endpoint init --disease lung --out lung_endpoints.yaml
sobri endpoint init --disease head-neck --out head_neck_endpoints.yaml
sobri endpoint init --disease breast --out breast_endpoints.yaml
sobri endpoint init --disease pelvis --out pelvis_endpoints.yaml
```
