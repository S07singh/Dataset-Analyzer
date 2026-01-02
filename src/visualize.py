from __future__ import annotations
from typing import Dict, List
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

from .utils import get_numeric_columns, get_categorical_columns


# Matplotlib/Seaborn figures for Streamlit rendering

def plot_histograms(df: pd.DataFrame) -> Dict[str, plt.Figure]:
    figs: Dict[str, plt.Figure] = {}
    for col in get_numeric_columns(df):
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(df[col], kde=True, ax=ax)
        ax.set_title(f"Histogram - {col}")
        figs[col] = fig
    return figs


def plot_boxplots(df: pd.DataFrame) -> Dict[str, plt.Figure]:
    figs: Dict[str, plt.Figure] = {}
    for col in get_numeric_columns(df):
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.boxplot(x=df[col], ax=ax)
        ax.set_title(f"Boxplot - {col}")
        figs[col] = fig
    return figs


def plot_bar_categoricals(df: pd.DataFrame) -> Dict[str, plt.Figure]:
    figs: Dict[str, plt.Figure] = {}
    for col in get_categorical_columns(df):
        fig, ax = plt.subplots(figsize=(6, 4))
        df[col].value_counts(dropna=False).plot(kind="bar", ax=ax)
        ax.set_title(f"Bar Chart - {col}")
        figs[col] = fig
    return figs


def plot_correlation_heatmap(df: pd.DataFrame) -> plt.Figure | None:
    num_cols = get_numeric_columns(df)
    if not num_cols:
        return None
    corr = df[num_cols].corr(numeric_only=True)
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=False, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Heatmap")
    return fig


# Plotly examples (optional interactive)

def plotly_histogram(df: pd.DataFrame, col: str):
    return px.histogram(df, x=col, marginal="box", nbins=30, title=f"Histogram - {col}")