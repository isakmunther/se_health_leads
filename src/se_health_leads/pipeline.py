"""Pipeline orchestrator for lead discovery and scoring."""

import pandas as pd
from typing import List
from .datasources.base import DataSource
from .enrichment.base import Enricher
from .scoring.base import Scorer


class Pipeline:
    """Orchestrates data sources, enrichers, and scorers."""

    def __init__(
        self,
        sources: List[DataSource],
        enrichers: List[Enricher],
        scorers: List[Scorer],
    ):
        """
        Initialize pipeline with components.

        Args:
            sources: List of data sources to fetch from.
            enrichers: List of enrichers to apply.
            scorers: List of scorers to apply.
        """
        self.sources = sources
        self.enrichers = enrichers
        self.scorers = scorers

    def run(self) -> pd.DataFrame:
        """
        Execute the full pipeline: fetch, enrich, score.

        Returns:
            pd.DataFrame: Final DataFrame with scored leads.
        """
        df = pd.DataFrame()

        for source in self.sources:
            source_df = source.fetch()
            df = pd.concat([df, source_df], ignore_index=True)

        if df.empty:
            return df

        df = df.drop_duplicates(subset=["org_number"], keep="first")

        for enricher in self.enrichers:
            df = enricher.enrich(df)

        for scorer in self.scorers:
            df = scorer.score(df)

        if "score" in df.columns:
            df = df.sort_values("score", ascending=False)

        return df

