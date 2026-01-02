from __future__ import annotations
from typing import Tuple
import pandas as pd

from .config import CleaningConfig
from .utils import get_numeric_columns, get_categorical_columns


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates()


def handle_missing_values(df: pd.DataFrame, config: CleaningConfig) -> Tuple[pd.DataFrame, dict]:
    df = df.copy()
    actions = {"numeric": {}, "categorical": {}}
    num_cols = get_numeric_columns(df)
    cat_cols = get_categorical_columns(df)

    # Numeric
    if config.missing_strategy_numeric == "mean":
        fill_values = {c: df[c].mean() for c in num_cols}
    else:  # median
        fill_values = {c: df[c].median() for c in num_cols}
    for c, v in fill_values.items():
        actions["numeric"][c] = v
    df[num_cols] = df[num_cols].fillna(fill_values)

    # Categorical
    if config.missing_strategy_categorical == "mode":
        fill_values_cat = {}
        for c in cat_cols:
            mode_series = df[c].mode(dropna=True)
            fill_values_cat[c] = mode_series.iloc[0] if not mode_series.empty else config.constant_fill_value
    else:
        fill_values_cat = {c: config.constant_fill_value for c in cat_cols}
    for c, v in fill_values_cat.items():
        actions["categorical"][c] = v
    df[cat_cols] = df[cat_cols].fillna(fill_values_cat)

    return df, actions