"""Command-line interface using Typer."""

import typer
import pandas as pd
from pathlib import Path
from .pipeline import Pipeline
from .datasources import IVOSource, AllabolagSource
from .enrichment import FinancialsEnricher, WebMetaEnricher
from .scoring import SimpleScorer

app = typer.Typer()


@app.command()
def run(
    output: str = typer.Option("leads.csv", help="Output CSV file path"),
    sources: str = typer.Option("ivo,allabolag", help="Comma-separated list of sources"),
    enrichers: str = typer.Option("financials,webmeta", help="Comma-separated list of enrichers"),
    scorers: str = typer.Option("simple", help="Comma-separated list of scorers"),
):
    """Run the lead discovery and scoring pipeline."""
    source_map = {
        "ivo": IVOSource,
        "allabolag": AllabolagSource,
    }

    enricher_map = {
        "financials": FinancialsEnricher,
        "webmeta": WebMetaEnricher,
    }

    scorer_map = {
        "simple": SimpleScorer,
    }

    source_list = [
        source_map[s.strip()]() for s in sources.split(",") if s.strip() in source_map
    ]
    enricher_list = [
        enricher_map[e.strip()]()
        for e in enrichers.split(",")
        if e.strip() in enricher_map
    ]
    scorer_list = [
        scorer_map[s.strip()]() for s in scorers.split(",") if s.strip() in scorer_map
    ]

    pipeline = Pipeline(source_list, enricher_list, scorer_list)
    df = pipeline.run()

    output_path = Path(output)
    df.to_csv(output_path, index=False)
    typer.echo(f"Pipeline completed. Saved {len(df)} leads to {output_path}")


if __name__ == "__main__":
    app()

