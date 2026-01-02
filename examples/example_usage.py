import pandas as pd
from pathlib import Path

# Create a small example dataset

def create_example_dataset() -> pd.DataFrame:
    df = pd.DataFrame({
        "A": [1, 2, 2, 3, None, 100],
        "B": ["x", "y", "y", None, "z", "x"],
        "C": [10.0, 11.5, None, 9.2, 8.8, 50.0],
    })
    return df


if __name__ == "__main__":
    df = create_example_dataset()
    out_path = Path(__file__).parent / "example.csv"
    df.to_csv(out_path, index=False)
    print(f"Example dataset written to: {out_path}")
    print("Run the Streamlit app and upload this file: streamlit run app.py")