"""IVO registry data source."""

import pandas as pd
from .base import DataSource
from ..config import settings


class IVOSource(DataSource):
    """Fetches data from the IVO (Inspektionen för vård och omsorg) registry."""

    def fetch(self) -> pd.DataFrame:
        """
        Fetch healthcare providers from IVO registry.

        Returns:
            pd.DataFrame: DataFrame with healthcare provider data.
        """
        # TODO: Implement actual IVO API integration
        # Placeholder structure
        return pd.DataFrame({
            "name": [],
            "org_number": [],
            "source": ["ivo"] * 0,
        })

