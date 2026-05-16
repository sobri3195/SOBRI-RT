"""Radiomics helpers and research-safe placeholders."""

from __future__ import annotations


def extract_radiomics_features(*args: object, **kwargs: object) -> None:
    """Placeholder for future optional radiomics extraction support."""
    raise NotImplementedError(
        "Radiomics extraction is not implemented in SOBRI v0.1.0. "
        "SOBRI is research workflow software only and does not perform "
        "clinical-grade image analysis."
    )
