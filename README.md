# Automated Data Cleaning, Analysis, and Visualization Platform

## Architecture

```
project/
├─ app.py                       # Streamlit dashboard
├─ src/
│  ├─ config.py                 # Dataclasses for configurations
│  ├─ utils.py                  # File IO and helpers
│  ├─ schema.py                 # Schema detection and dtype fixing
│  ├─ cleaning.py               # Duplicate removal and missing value handling
│  ├─ outliers.py               # Z-score / IQR outlier detection
│  ├─ eda.py                    # Summary stats and correlation matrix
│  ├─ visualize.py              # Histograms, boxplots, bar charts, heatmap
│  └─ report.py                 # Text report generation
├─ examples/
│  └─ example_usage.py          # Generates a sample CSV
├─ requirements.txt
└─ .streamlit/config.toml       # Theme
```

- Modular design with reusable functions
- Configuration via `config.py` avoids hard-coding values
- Follows PEP8, uses type hints

## Features

- Upload CSV or Excel files
- Automatic schema detection and dtype fixing
- Cleaning:
  - Remove duplicate rows
  - Handle missing values
    - Numeric → mean or median
    - Categorical → mode or constant
- Outlier detection: Z-score or IQR (configurable)
- EDA: summary statistics, correlation matrix, value distributions
- Visualizations:
  - Histograms for numeric columns
  - Boxplots for outlier visualization
  - Bar charts for categorical columns
  - Correlation heatmap
- Rule-based insights (no AI):
  - Strong correlations (> 0.8)
  - High variance columns (CV >= 0.5)
  - Skewed distributions (|skew| >= 1.0)
- Downloads: cleaned dataset (CSV), summary report (TXT)
- Streamlit interactive dashboard

## How to Run

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Start the Streamlit app:
   ```
   streamlit run app.py
   ```
4. Upload your dataset (CSV/XLSX/XLS) and explore the dashboard.

### Example Dataset

Generate a sample dataset for testing:
```
python examples/example_usage.py
```
Upload `examples/example.csv` in the app.

## Screenshots Description

- Home screen: Title, file uploader, and configuration sidebar with cleaning and outlier options.
- Raw Dataset Preview: First rows of the uploaded dataset.
- Schema and Dtypes: Shows detected schema and post-fix dtypes.
- Cleaning: Duplicate removal and missing value fill actions.
- Outlier Detection: JSON listing indices per column.
- EDA: Summary statistics and correlation matrix.
- Visualizations: Tabs showing histograms, boxplots, categorical bar charts, and correlation heatmap.
- Insights: Lists strong correlations, high variance columns, and skewed distributions.
- Downloads: Buttons to download the cleaned dataset and text report.