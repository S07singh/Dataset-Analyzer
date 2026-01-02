from __future__ import annotations
from typing import Dict
import pandas as pd

from .utils import get_numeric_columns


def summary_statistics(df: pd.DataFrame) -> pd.DataFrame:
    return df.describe(include="all").transpose()


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    num_cols = get_numeric_columns(df)
    if not num_cols:
        return pd.DataFrame()
    return df[num_cols].corr(numeric_only=True)


def distributions(df: pd.DataFrame) -> Dict[str, pd.Series]:
    dists: Dict[str, pd.Series] = {}
    for col in df.columns:
        dists[col] = df[col].value_counts(dropna=False)
    return dists