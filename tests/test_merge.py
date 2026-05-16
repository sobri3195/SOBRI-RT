from __future__ import annotations

from pathlib import Path

import pandas as pd

from sobri.merge import merge_research_dataset


def test_merge_creates_expected_prefixed_columns(tmp_path: Path) -> None:
    clinical = tmp_path / "clinical.csv"
    omics = tmp_path / "omics.csv"
    out = tmp_path / "sobri_dataset.csv"
    clinical.write_text("patient_id,age\nP001,62\n", encoding="utf-8")
    omics.write_text("patient_id,TP53\nP001,8.2\n", encoding="utf-8")

    dataset = merge_research_dataset(
        clinical=clinical,
        omics=omics,
        patient_id="patient_id",
        out=out,
    )

    merged = pd.read_csv(out)
    assert dataset.shape == (1, 3)
    assert "patient_id" in merged.columns
    assert "clinical__age" in merged.columns
    assert "omics__TP53" in merged.columns
