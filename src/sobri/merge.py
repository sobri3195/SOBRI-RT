"""Dataset merging for multimodal radiation oncology research tables."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Union

import pandas as pd

from sobri.utils import ensure_parent_dir, missingness_summary, prefixed_frame, read_csv


@dataclass
class ResearchDataset:
    """Merged multimodal research dataset."""

    data: pd.DataFrame
    patient_id: str = "patient_id"

    @classmethod
    def from_files(
        cls,
        *,
        clinical: Optional[Union[str, Path]] = None,
        omics: Optional[Union[str, Path]] = None,
        radiomics: Optional[Union[str, Path]] = None,
        dosiomics: Optional[Union[str, Path]] = None,
        patient_id: str = "patient_id",
    ) -> ResearchDataset:
        """Load and merge one or more CSV files using patient ID."""
        sources = {
            "clinical": clinical,
            "omics": omics,
            "radiomics": radiomics,
            "dosiomics": dosiomics,
        }
        frames = [
            prefixed_frame(read_csv(path), patient_id=patient_id, prefix=name)
            for name, path in sources.items()
            if path is not None
        ]
        if not frames:
            raise ValueError("At least one input CSV file is required.")

        merged = frames[0]
        for frame in frames[1:]:
            merged = merged.merge(frame, on=patient_id, how="outer")
        return cls(data=merged, patient_id=patient_id)

    def to_csv(self, path: Union[str, Path]) -> Path:
        """Write the dataset to CSV and return the output path."""
        output_path = ensure_parent_dir(path)
        self.data.to_csv(output_path, index=False)
        return output_path

    @property
    def shape(self) -> tuple[int, int]:
        """Return dataframe shape."""
        return self.data.shape

    def missingness(self) -> pd.Series:
        """Return missing value counts per column."""
        return missingness_summary(self.data)


def merge_research_dataset(
    *,
    clinical: Optional[Union[str, Path]] = None,
    omics: Optional[Union[str, Path]] = None,
    radiomics: Optional[Union[str, Path]] = None,
    dosiomics: Optional[Union[str, Path]] = None,
    patient_id: str = "patient_id",
    out: Union[str, Path],
) -> ResearchDataset:
    """Merge CSV files and write the resulting research dataset."""
    dataset = ResearchDataset.from_files(
        clinical=clinical,
        omics=omics,
        radiomics=radiomics,
        dosiomics=dosiomics,
        patient_id=patient_id,
    )
    dataset.to_csv(out)
    return dataset
