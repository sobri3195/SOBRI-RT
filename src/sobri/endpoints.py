"""Radiation oncology endpoint templates."""

from __future__ import annotations

from pathlib import Path
from typing import Union

import yaml

from sobri.utils import RESEARCH_DISCLAIMER, ensure_parent_dir

ENDPOINT_TEMPLATES: dict[str, list[str]] = {
    "lung": [
        "radiation_pneumonitis",
        "esophagitis",
        "local_control",
        "progression_free_survival",
        "overall_survival",
    ],
    "head-neck": [
        "xerostomia",
        "mucositis",
        "dysphagia",
        "feeding_tube_dependence",
        "locoregional_control",
        "overall_survival",
    ],
    "breast": [
        "dermatitis",
        "fibrosis",
        "cardiac_event",
        "local_recurrence",
        "overall_survival",
    ],
    "pelvis": [
        "proctitis",
        "cystitis",
        "bowel_toxicity",
        "local_control",
        "overall_survival",
    ],
}


def list_endpoint_templates() -> dict[str, list[str]]:
    """Return supported endpoint templates."""
    return ENDPOINT_TEMPLATES.copy()


def write_endpoint_template(*, disease: str, out: Union[str, Path]) -> Path:
    """Write a disease endpoint template to YAML."""
    if disease not in ENDPOINT_TEMPLATES:
        valid = ", ".join(sorted(ENDPOINT_TEMPLATES))
        raise ValueError(f"Unknown disease template '{disease}'. Choose from: {valid}.")

    output_path = ensure_parent_dir(out)
    payload = {
        "disease": disease,
        "research_only": True,
        "disclaimer": RESEARCH_DISCLAIMER,
        "endpoints": ENDPOINT_TEMPLATES[disease],
    }
    output_path.write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")
    return output_path
