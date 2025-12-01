"""Base class for scorers."""

from abc import ABC, abstractmethod
import pandas as pd


class Scorer(ABC):
    """Abstract base class for lead scorers."""

    @abstractmethod
    def score(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate scores for leads.

        Args:
            df: Input DataFrame with lead data.

        Returns:
            pd.DataFrame: DataFrame with added 'score' column.
        """
        pass

