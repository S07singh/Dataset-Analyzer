from __future__ import annotations
from typing import List
import pandas as pd

from .eda import summary_statistics, correlation_matrix
from .insights import strong_correlations, high_variance_columns, skewed_distributions


def generate_text_report(df: pd.DataFrame) -> str:
    lines: List[str] = []
    lines.append("=== Summary Statistics ===")
    stats = summary_statistics(df)
    lines.append(stats.to_string())

    lines.append("\n=== Correlation Matrix (numeric) ===")
    corr = correlation_matrix(df)
    if corr.empty:
        lines.append("No numeric columns available for correlation analysis.")
    else:
        lines.append(corr.to_string())

    lines.append("\n=== Insights ===")
    sc = strong_correlations(corr)
    lines.append("Strong correlations (>|0.8|):" if sc else "No strong correlations found.")
    for a, b, v in sc:
        lines.append(f"- {a} vs {b}: corr={v:.3f}")

    hv = high_variance_columns(df)
    lines.append("High variance columns (CV >= 0.5):" if hv else "No high variance columns found.")
    for c, cv in hv:
        lines.append(f"- {c}: CV={cv:.3f}")

    sk = skewed_distributions(df)
    lines.append("Skewed distributions (|skew| >= 1.0):" if sk else "No skewed distributions.")
    for c, v in sk:
        lines.append(f"- {c}: skew={v:.3f}")

    return "\n".join(lines)