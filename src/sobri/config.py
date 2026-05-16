"""Project configuration models."""

from __future__ import annotations

from pathlib import Path
from typing import Union

import yaml
from pydantic import BaseModel, Field

from sobri.utils import RESEARCH_DISCLAIMER


class SobriConfig(BaseModel):
    """SOBRI project configuration."""

    project_name: str
    patient_id: str = "patient_id"
    research_only: bool = True
    disclaimer: str = Field(default=RESEARCH_DISCLAIMER)


def write_default_config(project_dir: Union[str, Path], *, project_name: str) -> Path:
    """Write a default SOBRI YAML config into a project directory."""
    output_path = Path(project_dir) / "sobri_config.yaml"
    config = SobriConfig(project_name=project_name)
    output_path.write_text(
        yaml.safe_dump(config.model_dump(), sort_keys=False),
        encoding="utf-8",
    )
    return output_path


def load_config(path: Union[str, Path]) -> SobriConfig:
    """Load a SOBRI YAML config file."""
    with Path(path).open(encoding="utf-8") as handle:
        payload = yaml.safe_load(handle) or {}
    return SobriConfig.model_validate(payload)
