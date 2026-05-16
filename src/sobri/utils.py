"""Shared utility helpers for SOBRI."""

from __future__ import annotations

from pathlib import Path
from typing import Union

import pandas as pd

RESEARCH_DISCLAIMER = (
    "SOBRI is intended for research and workflow automation only. It is not "
    "intended for diagnosis, treatment planning, clinical decision-making, or "
    "patient care."
)


def ensure_parent_dir(path: Union[str, Path]) -> Path:
    """Create a file's parent directory when needed and return the path."""
    output_path = Path(path)
    if output_path.parent != Path("."):
        output_path.parent.mkdir(parents=True, exist_ok=True)
    return output_path


def read_csv(path: Union[str, Path]) -> pd.DataFrame:
    """Read a CSV file with a clear error when the path is invalid."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file does not exist: {csv_path}")
    return pd.read_csv(csv_path)


def require_column(data: pd.DataFrame, column: str) -> None:
    """Raise ValueError when a required column is missing."""
    if column not in data.columns:
        raise ValueError(f"Required ID column '{column}' was not found.")


def prefixed_frame(data: pd.DataFrame, *, patient_id: str, prefix: str) -> pd.DataFrame:
    """Return a copy with non-ID columns prefixed for multimodal merging."""
    require_column(data, patient_id)
    renamed = {
        column: f"{prefix}__{column}"
        for column in data.columns
        if column != patient_id
    }
    return data.rename(columns=renamed)


def missingness_summary(data: pd.DataFrame) -> pd.Series:
    """Return missing value counts per column."""
    return data.isna().sum().sort_values(ascending=False)
