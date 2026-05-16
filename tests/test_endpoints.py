from __future__ import annotations

from pathlib import Path

import yaml

from sobri.endpoints import list_endpoint_templates, write_endpoint_template


def test_endpoint_templates_are_generated(tmp_path: Path) -> None:
    out = tmp_path / "lung_endpoints.yaml"

    output = write_endpoint_template(disease="lung", out=out)

    payload = yaml.safe_load(output.read_text(encoding="utf-8"))
    assert payload["disease"] == "lung"
    assert "radiation_pneumonitis" in payload["endpoints"]
    assert "lung" in list_endpoint_templates()
