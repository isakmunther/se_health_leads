"""Base class for data sources."""

from abc import ABC, abstractmethod
import pandas as pd


class DataSource(ABC):
    """Abstract base class for data sources."""

    @abstractmethod
    def fetch(self) -> pd.DataFrame:
        """
        Fetch data from the source and return as a DataFrame.

        Returns:
            pd.DataFrame: Raw data with at least 'name' and 'org_number' columns.
        """
        pass

