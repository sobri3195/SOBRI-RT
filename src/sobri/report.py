"""Report helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Union

from sobri.qc import generate_qc_report


def write_qc_report(
    path: Union[str, Path],
    *,
    patient_id: str,
    out: Union[str, Path],
) -> Path:
    """Compatibility wrapper around QC report generation."""
    return generate_qc_report(path, patient_id=patient_id, out=out)
