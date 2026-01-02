from __future__ import annotations
from typing import Dict, List, Tuple
import numpy as np
import pandas as pd
from scipy import stats

from .config import OutlierConfig
from .utils import get_numeric_columns


def detect_outliers_zscore(df: pd.DataFrame, threshold: float = 3.0) -> Dict[str, List[int]]:
    result: Dict[str, List[int]] = {}
    num_cols = get_numeric_columns(df)
    for col in num_cols:
        s = df[col].astype(float)
        z = np.abs(stats.zscore(s, nan_policy="omit"))
        idx = np.where(z > threshold)[0].tolist()
        result[col] = idx
    return result


def detect_outliers_iqr(df: pd.DataFrame, multiplier: float = 1.5) -> Dict[str, List[int]]:
    result: Dict[str, List[int]] = {}
    num_cols = get_numeric_columns(df)
    for col in num_cols:
        s = df[col].dropna().astype(float)
        if s.empty:
            result[col] = []
            continue
        q1 = s.quantile(0.25)
        q3 = s.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - multiplier * iqr
        upper = q3 + multiplier * iqr
        idx = df.index[(df[col] < lower) | (df[col] > upper)].tolist()
        result[col] = idx
    return result


def detect_outliers(df: pd.DataFrame, config: OutlierConfig) -> Dict[str, List[int]]:
    if config.method == "zscore":
        return detect_outliers_zscore(df, threshold=config.zscore_threshold)
    else:
        return detect_outliers_iqr(df, multiplier=config.iqr_multiplier)