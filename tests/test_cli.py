from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from sobri.cli import app

runner = CliRunner()


def test_cli_help_works() -> None:
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "SOBRI" in result.output


def test_project_init_creates_directories() -> None:
    with runner.isolated_filesystem():
        result = runner.invoke(app, ["init", "my_rt_project"])

        assert result.exit_code == 0
        project = Path("my_rt_project")
        assert (project / "data" / "clinical").is_dir()
        assert (project / "data" / "omics").is_dir()
        assert (project / "data" / "radiomics").is_dir()
        assert (project / "data" / "dosiomics").is_dir()
        assert (project / "results").is_dir()
        assert (project / "reports").is_dir()
        assert (project / "sobri_config.yaml").is_file()
