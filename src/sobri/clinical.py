"""Clinical CSV validation."""

from __future__ import annotations

from pathlib import Path
from typing import Union

import pandas as pd
from pydantic import BaseModel, Field

from sobri.utils import read_csv, require_column


class ClinicalValidationSummary(BaseModel):
    """Validation summary for a clinical outcomes table."""

    path: str
    rows: int = Field(ge=0)
    columns: int = Field(ge=0)
    patient_id: str
    duplicate_patient_ids: int = Field(ge=0)
    missing_values: int = Field(ge=0)


def validate_clinical_csv(
    path: Union[str, Path],
    *,
    patient_id: str,
) -> ClinicalValidationSummary:
    """Validate a clinical CSV file and return a structured summary."""
    data = read_csv(path)
    require_column(data, patient_id)
    return summarize_clinical_data(data, path=path, patient_id=patient_id)


def summarize_clinical_data(
    data: pd.DataFrame,
    *,
    path: Union[str, Path],
    patient_id: str,
) -> ClinicalValidationSummary:
    """Build a clinical validation summary for an already loaded dataframe."""
    require_column(data, patient_id)
    return ClinicalValidationSummary(
        path=str(path),
        rows=len(data),
        columns=len(data.columns),
        patient_id=patient_id,
        duplicate_patient_ids=int(data[patient_id].duplicated().sum()),
        missing_values=int(data.isna().sum().sum()),
    )
