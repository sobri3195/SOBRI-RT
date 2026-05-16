"""Command-line interface for SOBRI."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated, Optional, Union

import typer
from rich.console import Console
from rich.table import Table

from sobri.__about__ import __version__
from sobri.clinical import ClinicalValidationSummary, validate_clinical_csv
from sobri.config import write_default_config
from sobri.endpoints import list_endpoint_templates, write_endpoint_template
from sobri.merge import merge_research_dataset
from sobri.omics import OmicsValidationSummary, validate_omics_csv
from sobri.qc import generate_qc_report
from sobri.utils import RESEARCH_DISCLAIMER

console = Console()

app = typer.Typer(
    help="SOBRI: batch omics workflows for radiation oncology research.",
    no_args_is_help=True,
)
clinical_app = typer.Typer(help="Clinical CSV validation commands.")
omics_app = typer.Typer(help="Omics CSV validation commands.")
merge_app = typer.Typer(help="Dataset merge commands.")
qc_app = typer.Typer(help="Quality-control report commands.")
endpoint_app = typer.Typer(help="Radiation oncology endpoint templates.")


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"SOBRI {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Show SOBRI version and exit.",
    ),
) -> None:
    """Run SOBRI research workflow commands."""


@app.command()
def init(project_name: str) -> None:
    """Create a SOBRI research project directory."""
    project_dir = Path(project_name)
    for directory in (
        project_dir / "data" / "clinical",
        project_dir / "data" / "omics",
        project_dir / "data" / "radiomics",
        project_dir / "data" / "dosiomics",
        project_dir / "results",
        project_dir / "reports",
    ):
        directory.mkdir(parents=True, exist_ok=True)
    write_default_config(project_dir, project_name=project_dir.name)
    console.print(f"[green]Created SOBRI project:[/green] {project_dir}")
    console.print(RESEARCH_DISCLAIMER)


def _print_validation_table(
    title: str,
    summary: Union[ClinicalValidationSummary, OmicsValidationSummary],
) -> None:
    table = Table(title=title)
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    for key, value in summary.model_dump().items():
        table.add_row(key, str(value))
    console.print(table)
    console.print(RESEARCH_DISCLAIMER)


@clinical_app.command("validate")
def validate_clinical(
    file: Path,
    patient_id: Annotated[
        str,
        typer.Option("--id", help="Patient ID column."),
    ] = "patient_id",
) -> None:
    """Validate a clinical outcomes CSV file."""
    try:
        summary = validate_clinical_csv(file, patient_id=patient_id)
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(1) from exc
    _print_validation_table("Clinical CSV Validation", summary)


@omics_app.command("validate")
def validate_omics(
    file: Path,
    patient_id: Annotated[
        str,
        typer.Option("--id", help="Patient ID column."),
    ] = "patient_id",
) -> None:
    """Validate an omics expression CSV file."""
    try:
        summary = validate_omics_csv(file, patient_id=patient_id)
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(1) from exc
    _print_validation_table("Omics CSV Validation", summary)


@merge_app.command("dataset")
def merge_dataset(
    clinical: Annotated[
        Optional[Path],
        typer.Option(help="Clinical CSV file."),
    ] = None,
    omics: Annotated[
        Optional[Path],
        typer.Option(help="Omics CSV file."),
    ] = None,
    radiomics: Annotated[
        Optional[Path],
        typer.Option(help="Radiomics CSV file."),
    ] = None,
    dosiomics: Annotated[
        Optional[Path],
        typer.Option(help="Dosiomics CSV file."),
    ] = None,
    patient_id: Annotated[
        str,
        typer.Option("--id", help="Patient ID column."),
    ] = "patient_id",
    out: Annotated[Path, typer.Option(help="Output merged CSV file.")] = ...,
) -> None:
    """Merge modality CSV files into one research dataset."""
    try:
        dataset = merge_research_dataset(
            clinical=clinical,
            omics=omics,
            radiomics=radiomics,
            dosiomics=dosiomics,
            patient_id=patient_id,
            out=out,
        )
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(1) from exc

    rows, columns = dataset.shape
    console.print(f"[green]Wrote merged dataset:[/green] {out}")
    console.print(f"Rows: {rows}")
    console.print(f"Columns: {columns}")
    console.print(f"Total missing values: {int(dataset.data.isna().sum().sum())}")
    console.print(RESEARCH_DISCLAIMER)


@qc_app.command("summarize")
def summarize_qc(
    file: Path,
    patient_id: Annotated[
        str,
        typer.Option("--id", help="Patient ID column."),
    ] = "patient_id",
    out: Annotated[Path, typer.Option(help="Output Markdown report file.")] = ...,
) -> None:
    """Generate a Markdown QC report for a merged dataset."""
    try:
        output_path = generate_qc_report(file, patient_id=patient_id, out=out)
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(1) from exc
    console.print(f"[green]Wrote QC report:[/green] {output_path}")


@endpoint_app.command("list")
def endpoint_list() -> None:
    """List supported radiation oncology endpoint templates."""
    table = Table(title="SOBRI Endpoint Templates")
    table.add_column("Disease")
    table.add_column("Endpoints")
    for disease, endpoints in list_endpoint_templates().items():
        table.add_row(disease, ", ".join(endpoints))
    console.print(table)
    console.print(RESEARCH_DISCLAIMER)


@endpoint_app.command("init")
def endpoint_init(
    disease: Annotated[str, typer.Option(help="Disease template name.")] = ...,
    out: Annotated[Path, typer.Option(help="Output YAML file.")] = ...,
) -> None:
    """Write a radiation oncology endpoint template YAML file."""
    try:
        output_path = write_endpoint_template(disease=disease, out=out)
    except ValueError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(1) from exc
    console.print(f"[green]Wrote endpoint template:[/green] {output_path}")


app.add_typer(clinical_app, name="clinical")
app.add_typer(omics_app, name="omics")
app.add_typer(merge_app, name="merge")
app.add_typer(qc_app, name="qc")
app.add_typer(endpoint_app, name="endpoint")


if __name__ == "__main__":
    app()
