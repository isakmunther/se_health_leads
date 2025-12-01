"""Base class for enrichers."""

from abc import ABC, abstractmethod
import pandas as pd


class Enricher(ABC):
    """Abstract base class for data enrichers."""

    @abstractmethod
    def enrich(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Enrich a DataFrame with additional data.

        Args:
            df: Input DataFrame with lead data.

        Returns:
            pd.DataFrame: Enriched DataFrame with additional columns.
        """
        pass

