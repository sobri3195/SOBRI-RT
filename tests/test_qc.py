from __future__ import annotations

from pathlib import Path

from sobri.qc import generate_qc_report


def test_qc_report_file_is_generated(tmp_path: Path) -> None:
    dataset = tmp_path / "sobri_dataset.csv"
    report = tmp_path / "qc_report.md"
    dataset.write_text(
        "patient_id,clinical__age,omics__TP53\nP001,62,8.2\n",
        encoding="utf-8",
    )

    output = generate_qc_report(dataset, patient_id="patient_id", out=report)

    assert output == report
    text = report.read_text(encoding="utf-8")
    assert "SOBRI QC Report" in text
    assert "clinical: 1" in text
    assert "omics: 1" in text
