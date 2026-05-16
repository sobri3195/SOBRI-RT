from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from sobri.cli import app

runner = CliRunner()


def test_clinical_validation_detects_missing_id_column(tmp_path: Path) -> None:
    csv_path = tmp_path / "clinical.csv"
    csv_path.write_text("subject,age\nP001,62\n", encoding="utf-8")

    result = runner.invoke(
        app,
        ["clinical", "validate", str(csv_path), "--id", "patient_id"],
    )

    assert result.exit_code != 0
    assert "Required ID column" in result.output
