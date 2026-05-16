"""Quality-control reporting."""

from __future__ import annotations

from pathlib import Path
from typing import Union

from sobri.utils import RESEARCH_DISCLAIMER, ensure_parent_dir, read_csv, require_column

MODALITY_PREFIXES = ("clinical__", "omics__", "radiomics__", "dosiomics__")


def count_modality_features(columns: list[str]) -> dict[str, int]:
    """Count features by SOBRI modality prefix."""
    return {
        prefix.removesuffix("__"): sum(column.startswith(prefix) for column in columns)
        for prefix in MODALITY_PREFIXES
    }


def generate_qc_report(
    path: Union[str, Path],
    *,
    patient_id: str,
    out: Union[str, Path],
) -> Path:
    """Generate a Markdown QC report for a merged SOBRI dataset."""
    data = read_csv(path)
    require_column(data, patient_id)
    output_path = ensure_parent_dir(out)
    missing_counts = data.isna().sum().sort_values(ascending=False)
    feature_counts = count_modality_features(list(data.columns))
    duplicated = int(data[patient_id].duplicated().sum())

    missing_lines = "\n".join(
        f"- `{column}`: {count}" for column, count in missing_counts.items()
    )
    feature_lines = "\n".join(
        f"- {name}: {count}" for name, count in feature_counts.items()
    )

    report = f"""# SOBRI QC Report

{RESEARCH_DISCLAIMER}

## Dataset Shape

- Rows: {len(data)}
- Columns: {len(data.columns)}

## Patient IDs

- ID column: `{patient_id}`
- Duplicated patient IDs: {duplicated}

## Feature Counts

{feature_lines}

## Missing Values Per Column

{missing_lines}
"""
    output_path.write_text(report, encoding="utf-8")
    return output_path
