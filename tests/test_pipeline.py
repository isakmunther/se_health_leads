"""Tests for the pipeline module."""

import pandas as pd
import pytest
from src.se_health_leads.pipeline import Pipeline
from src.se_health_leads.datasources.base import DataSource
from src.se_health_leads.enrichment.base import Enricher
from src.se_health_leads.scoring.base import Scorer


class MockSource(DataSource):
    """Mock data source for testing."""

    def fetch(self) -> pd.DataFrame:
        return pd.DataFrame({
            "name": ["Test Clinic", "Test Hospital"],
            "org_number": ["123456-7890", "098765-4321"],
            "source": ["test", "test"],
        })


class MockEnricher(Enricher):
    """Mock enricher for testing."""

    def enrich(self, df: pd.DataFrame) -> pd.DataFrame:
        result = df.copy()
        result["enriched"] = True
        return result


class MockScorer(Scorer):
    """Mock scorer for testing."""

    def score(self, df: pd.DataFrame) -> pd.DataFrame:
        result = df.copy()
        result["score"] = 1.0
        return result


def test_pipeline_run():
    """Test that pipeline runs end-to-end."""
    pipeline = Pipeline(
        sources=[MockSource()],
        enrichers=[MockEnricher()],
        scorers=[MockScorer()],
    )
    result = pipeline.run()

    assert not result.empty
    assert "score" in result.columns
    assert "enriched" in result.columns
    assert len(result) == 2


def test_pipeline_empty_sources():
    """Test pipeline with no data sources."""
    pipeline = Pipeline(sources=[], enrichers=[], scorers=[])
    result = pipeline.run()
    assert result.empty

