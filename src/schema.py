from __future__ import annotations
from typing import Dict, List
import pandas as pd


def detect_schema(df: pd.DataFrame) -> Dict[str, str]:
    schema: Dict[str, str] = {}
    for col in df.columns:
        dtype = str(df[col].dtype)
        schema[col] = dtype
    return schema


def fix_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    # Attempt to fix incorrect datatypes by coercing numeric-like and datetime-like columns
    df = df.copy()
    for col in df.columns:
        s = df[col]
        if s.dtype == object:
            # try numeric
            numeric_try = pd.to_numeric(s, errors="coerce")
            # if many non-NA after conversion, keep numeric
            non_na_ratio = numeric_try.notna().mean()
            if non_na_ratio > 0.7:
                df[col] = numeric_try
                continue
            # try datetime
            datetime_try = pd.to_datetime(s, errors="coerce")
            non_na_ratio_dt = datetime_try.notna().mean()
            if non_na_ratio_dt > 0.7:
                df[col] = datetime_try
                continue
            # otherwise keep as object/string
    return df