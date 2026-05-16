# SOBRI-RT

[![CI](https://github.com/your-org/sobri-rt/actions/workflows/ci.yml/badge.svg)](https://github.com/your-org/sobri-rt/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/sobri-rt.svg)](https://pypi.org/project/sobri-rt/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**SOBRI: Simple Omics Batch Runner Interface for Radiation Oncology**

Batch radiomics, dosiomics, omics, and clinical outcome workflows for radiation oncology research.

SOBRI is intended for research and workflow automation only. It is not intended for diagnosis, treatment planning, clinical decision-making, or patient care.

## Installation

```bash
python -m pip install sobri-rt
```

For local development:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Optional future extras keep heavy dependencies out of the core install:

```bash
pip install sobri-rt[dicom]
pip install sobri-rt[radiomics]
pip install sobri-rt[all]
```

DICOM-RT and radiomics extraction functions are placeholders in v0.1.0 and do not perform medical-grade dose calculation, treatment planning, diagnosis, or clinical decision support.

## Quickstart

```bash
sobri init my_rt_project
sobri clinical validate examples/clinical_outcomes.csv --id patient_id
sobri omics validate examples/omics_expression.csv --id patient_id
sobri merge dataset \
  --clinical examples/clinical_outcomes.csv \
  --omics examples/omics_expression.csv \
  --radiomics examples/radiomics_features.csv \
  --dosiomics examples/dosiomics_features.csv \
  --id patient_id \
  --out results/sobri_dataset.csv
sobri qc summarize results/sobri_dataset.csv --id patient_id --out reports/qc_report.md
```

## CLI Examples

```bash
sobri --help
sobri endpoint list
sobri endpoint init --disease lung --out lung_endpoints.yaml
sobri endpoint init --disease head-neck --out head_neck_endpoints.yaml
sobri endpoint init --disease breast --out breast_endpoints.yaml
sobri endpoint init --disease pelvis --out pelvis_endpoints.yaml
```

## Python API

```python
from sobri import ResearchDataset

dataset = ResearchDataset.from_files(
    clinical="clinical.csv",
    omics="omics.csv",
    radiomics="radiomics.csv",
    dosiomics="dosiomics.csv",
    patient_id="patient_id",
)
dataset.to_csv("sobri_dataset.csv")
```

## Example Workflow

1. Initialize a project with `sobri init my_rt_project`.
2. Validate clinical data with `sobri clinical validate`.
3. Validate omics data with `sobri omics validate`.
4. Merge clinical, omics, radiomics, and dosiomics CSV files with `sobri merge dataset`.
5. Generate a Markdown QC report with `sobri qc summarize`.

## Radiation Oncology Research Use Cases

- Radiogenomics research
- Radiation toxicity prediction research
- Treatment response research
- Multimodal research dataset assembly

## Explicit Non-Goals

- SOBRI is not a treatment planning system.
- SOBRI is not a diagnostic system.
- SOBRI is not intended for clinical decision support.
- SOBRI is not for patient care.

## Development

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m build
twine check dist/*
```

## Publishing

Publishing is designed for GitHub Actions with PyPI Trusted Publishing. Do not add PyPI API tokens or repository secrets for publishing.

Configure pending trusted publishers:

- PyPI project name: `sobri-rt`; repository owner: your GitHub owner; repository name: `sobri-rt`; workflow file: `publish.yml`; environment: `pypi`.
- TestPyPI project name: `sobri-rt`; repository owner: your GitHub owner; repository name: `sobri-rt`; workflow file: `publish.yml`; environment: `testpypi`.

Release commands:

```bash
git add .
git commit -m "Initial SOBRI-RT package"
git tag v0.1.0
git push origin main --tags
```

TestPyPI publishing can be triggered manually from the GitHub Actions `workflow_dispatch` control for the publish workflow.

## Citation

Please cite SOBRI-RT using the metadata in [CITATION.cff](CITATION.cff).

## License

MIT License. See [LICENSE](LICENSE).
