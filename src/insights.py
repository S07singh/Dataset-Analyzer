from __future__ import annotations
from typing import Dict, List, Tuple
import numpy as np
import pandas as pd

from .utils import get_numeric_columns


def strong_correlations(corr: pd.DataFrame, threshold: float = 0.8) -> List[Tuple[str, str, float]]:
    insights: List[Tuple[str, str, float]] = []
    if corr.empty:
        return insights
    cols = corr.columns.tolist()
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            v = corr.iloc[i, j]
            if abs(v) >= threshold:
                insights.append((cols[i], cols[j], float(v)))
    return insights


def high_variance_columns(df: pd.DataFrame, threshold: float = 0.5) -> List[Tuple[str, float]]:
    # threshold is coefficient of variation (std/mean) for numeric cols
    res: List[Tuple[str, float]] = []
    num_cols = get_numeric_columns(df)
    for col in num_cols:
        s = df[col].astype(float)
        mean = s.mean()
        std = s.std()
        if mean == 0:
            continue
        cv = abs(std / mean)
        if cv >= threshold:
            res.append((col, float(cv)))
    return res


def skewed_distributions(df: pd.DataFrame, threshold: float = 1.0) -> List[Tuple[str, float]]:
    # using pandas skewness: absolute skewness over threshold
    res: List[Tuple[str, float]] = []
    num_cols = get_numeric_columns(df)
    for col in num_cols:
        s = df[col].astype(float)
        sk = s.skew()
        if abs(sk) >= threshold:
            res.append((col, float(sk)))
    return res