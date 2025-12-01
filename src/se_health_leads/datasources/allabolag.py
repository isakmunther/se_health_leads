"""Allabolag data source."""

import pandas as pd
from .base import DataSource
from ..config import settings


class AllabolagSource(DataSource):
    """Fetches data from Allabolag."""

    def fetch(self) -> pd.DataFrame:
        """
        Fetch healthcare providers from Allabolag.

        Returns:
            pd.DataFrame: DataFrame with healthcare provider data.
        """
        # TODO: Implement actual Allabolag API integration
        # Placeholder structure
        return pd.DataFrame({
            "name": [],
            "org_number": [],
            "source": ["allabolag"] * 0,
        })

