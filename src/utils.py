from __future__ import annotations
import io
from typing import Optional
import pandas as pd


def infer_file_type(file_name: str) -> str:
    lower = file_name.lower()
    if lower.endswith(".csv"):
        return "csv"
    if lower.endswith(".xlsx") or lower.endswith(".xls"):
        return "excel"
    raise ValueError("Unsupported file type. Please upload CSV or Excel.")


def read_dataframe(file_bytes: bytes, file_name: str) -> pd.DataFrame:
    file_type = infer_file_type(file_name)
    if file_type == "csv":
        return pd.read_csv(io.BytesIO(file_bytes))
    elif file_type == "excel":
        return pd.read_excel(io.BytesIO(file_bytes))
    else:
        raise ValueError("Unsupported file type.")


def convert_dtypes_safe(df: pd.DataFrame) -> pd.DataFrame:
    # Use pandas convert_dtypes but handle errors conservatively
    try:
        return df.convert_dtypes()
    except Exception:
        return df


def safe_to_numeric(series: pd.Series) -> pd.Series:
    try:
        return pd.to_numeric(series, errors="coerce")
    except Exception:
        return series


def get_numeric_columns(df: pd.DataFrame) -> list[str]:
    return df.select_dtypes(include=["number"]).columns.tolist()


def get_categorical_columns(df: pd.DataFrame) -> list[str]:
    return df.select_dtypes(include=["object", "string", "category"]).columns.tolist()


def dataframe_to_csv_bytes(df: pd.DataFrame) -> bytes:
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    return buf.getvalue().encode("utf-8")


def text_to_bytes(text: str) -> bytes:
    return text.encode("utf-8")