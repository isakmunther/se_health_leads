"""Simple scoring implementation."""

import pandas as pd
from .base import Scorer


class SimpleScorer(Scorer):
    """Simple lead scoring based on basic heuristics."""

    def score(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate simple lead scores.

        Args:
            df: Input DataFrame with lead data.

        Returns:
            pd.DataFrame: DataFrame with added 'score' column.
        """
        result = df.copy()
        # TODO: Implement actual scoring logic
        result["score"] = 0.0
        return result

