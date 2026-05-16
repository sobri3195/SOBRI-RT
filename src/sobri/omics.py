"""Omics CSV validation."""

from __future__ import annotations

from pathlib import Path
from typing import Union

import pandas as pd
from pydantic import BaseModel, Field

from sobri.utils import read_csv, require_column


class OmicsValidationSummary(BaseModel):
    """Validation summary for an omics feature table."""

    path: str
    rows: int = Field(ge=0)
    columns: int = Field(ge=0)
    patient_id: str
    numeric_feature_columns: int = Field(ge=0)
    duplicate_patient_ids: int = Field(ge=0)
    missing_values: int = Field(ge=0)


def validate_omics_csv(
    path: Union[str, Path],
    *,
    patient_id: str,
) -> OmicsValidationSummary:
    """Validate an omics CSV file and return a structured summary."""
    data = read_csv(path)
    require_column(data, patient_id)
    return summarize_omics_data(data, path=path, patient_id=patient_id)


def summarize_omics_data(
    data: pd.DataFrame,
    *,
    path: Union[str, Path],
    patient_id: str,
) -> OmicsValidationSummary:
    """Build an omics validation summary for an already loaded dataframe."""
    require_column(data, patient_id)
    feature_data = data.drop(columns=[patient_id])
    return OmicsValidationSummary(
        path=str(path),
        rows=len(data),
        columns=len(data.columns),
        patient_id=patient_id,
        numeric_feature_columns=int(
            feature_data.select_dtypes(include="number").shape[1]
        ),
        duplicate_patient_ids=int(data[patient_id].duplicated().sum()),
        missing_values=int(data.isna().sum().sum()),
    )
