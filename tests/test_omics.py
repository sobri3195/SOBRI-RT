from __future__ import annotations

from pathlib import Path

from sobri.omics import validate_omics_csv


def test_omics_validation_counts_numeric_features(tmp_path: Path) -> None:
    csv_path = tmp_path / "omics.csv"
    csv_path.write_text(
        "patient_id,TP53,EGFR,label\nP001,8.2,6.1,A\nP002,7.9,7.4,B\n",
        encoding="utf-8",
    )

    summary = validate_omics_csv(csv_path, patient_id="patient_id")

    assert summary.numeric_feature_columns == 2
    assert summary.duplicate_patient_ids == 0
