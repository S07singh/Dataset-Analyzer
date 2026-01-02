from __future__ import annotations
import streamlit as st
import pandas as pd

from src.config import AppConfig, CleaningConfig, OutlierConfig
from src.utils import read_dataframe, convert_dtypes_safe, dataframe_to_csv_bytes, text_to_bytes
from src.schema import detect_schema, fix_dtypes
from src.cleaning import remove_duplicates, handle_missing_values
from src.outliers import detect_outliers
from src.eda import summary_statistics, correlation_matrix
from src.visualize import (
    plot_histograms,
    plot_boxplots,
    plot_bar_categoricals,
    plot_correlation_heatmap,
)
from src.report import generate_text_report


def main():
    st.set_page_config(page_title="Dataset Analyzer", layout="wide")
    st.title("Automated Data Cleaning, Analysis, and Visualization Platform")

    st.sidebar.header("Configuration")
    cleaning_cfg = CleaningConfig(
        missing_strategy_numeric=st.sidebar.selectbox("Numeric missing strategy", ["mean", "median"], index=0),
        missing_strategy_categorical=st.sidebar.selectbox("Categorical missing strategy", ["mode", "constant"], index=0),
        constant_fill_value=st.sidebar.text_input("Constant fill value", value="Unknown"),
    )
    outlier_cfg = OutlierConfig(
        method=st.sidebar.selectbox("Outlier method", ["zscore", "iqr"], index=0),
        zscore_threshold=st.sidebar.slider("Z-score threshold", 1.0, 5.0, 3.0, 0.1),
        iqr_multiplier=st.sidebar.slider("IQR multiplier", 0.5, 3.0, 1.5, 0.1),
    )
    app_cfg = AppConfig(cleaning=cleaning_cfg, outliers=outlier_cfg)

    uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx", "xls"])

    if not uploaded_file:
        st.info("Please upload a dataset to begin.")
        st.stop()

    # Read Data
    df = read_dataframe(uploaded_file.getvalue(), uploaded_file.name)

    st.subheader("Raw Dataset Preview")
    st.dataframe(df.head(100))

    # Schema Detection
    with st.expander("Schema and Dtypes"):
        st.write(detect_schema(df))

    # Cleaning
    st.subheader("Cleaning")
    col1, col2 = st.columns(2)
    with col1:
        st.write("Removing duplicates...")
        df = remove_duplicates(df)
        st.write(f"Rows after removing duplicates: {len(df)}")
    with col2:
        st.write("Handling missing values...")
        df, actions = handle_missing_values(df, app_cfg.cleaning)
        st.write("Fill actions:")
        st.json(actions)

    # Fix incorrect datatypes
    st.subheader("Fix Incorrect Datatypes")
    df = fix_dtypes(df)
    df = convert_dtypes_safe(df)
    st.write("Dtypes after fixing:")
    st.write(df.dtypes.astype(str))

    # Outliers
    st.subheader("Outlier Detection")
    outliers = detect_outliers(df, app_cfg.outliers)
    st.json(outliers)

    # EDA
    st.subheader("Exploratory Data Analysis")
    stats = summary_statistics(df)
    st.write(stats)

    corr = correlation_matrix(df)
    if corr.empty:
        st.info("No numeric columns for correlation analysis.")
    else:
        st.write(corr)

    # Visualizations
    st.subheader("Visualizations")
    tabs = st.tabs(["Histograms", "Boxplots", "Categoricals", "Correlation Heatmap"]) 
    with tabs[0]:
        hfigs = plot_histograms(df)
        for col, fig in hfigs.items():
            st.pyplot(fig)
    with tabs[1]:
        bfigs = plot_boxplots(df)
        for col, fig in bfigs.items():
            st.pyplot(fig)
    with tabs[2]:
        cfigs = plot_bar_categoricals(df)
        for col, fig in cfigs.items():
            st.pyplot(fig)
    with tabs[3]:
        heat = plot_correlation_heatmap(df)
        if heat is not None:
            st.pyplot(heat)
        else:
            st.info("No numeric columns to compute heatmap.")

    # Insights
    st.subheader("Rule-based Insights")
    from src.insights import strong_correlations, high_variance_columns, skewed_distributions
    sc = strong_correlations(corr)
    hv = high_variance_columns(df)
    sk = skewed_distributions(df)

    st.write("Strong correlations (> 0.8):")
    if sc:
        for a, b, v in sc:
            st.write(f"- {a} vs {b}: corr={v:.3f}")
    else:
        st.write("None")

    st.write("High variance columns:")
    if hv:
        for c, cv in hv:
            st.write(f"- {c}: CV={cv:.3f}")
    else:
        st.write("None")

    st.write("Skewed distributions:")
    if sk:
        for c, v in sk:
            st.write(f"- {c}: skew={v:.3f}")
    else:
        st.write("None")

    # Downloads
    st.subheader("Downloads")
    cleaned_bytes = dataframe_to_csv_bytes(df)
    st.download_button("Download Cleaned Dataset (CSV)", data=cleaned_bytes, file_name="cleaned_dataset.csv", mime="text/csv")

    report_text = generate_text_report(df)
    st.download_button("Download Summary Report (TXT)", data=text_to_bytes(report_text), file_name="summary_report.txt", mime="text/plain")


if __name__ == "__main__":
    main()