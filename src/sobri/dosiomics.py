"""Dosiomics helpers and research-safe placeholders."""

from __future__ import annotations


def extract_dosiomics_features(*args: object, **kwargs: object) -> None:
    """Placeholder for future optional dosiomics extraction support."""
    raise NotImplementedError(
        "Dosiomics extraction is not implemented in SOBRI v0.1.0. "
        "SOBRI does not calculate dose, alter treatment plans, or support "
        "clinical decision-making."
    )
