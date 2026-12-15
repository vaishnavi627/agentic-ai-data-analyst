from io import BytesIO
import pandas as pd

def load_dataset(content: bytes, filename: str, max_rows: int = 200000):
    name = filename.lower()
    if name.endswith(".csv"):
        df = pd.read_csv(BytesIO(content))
    elif name.endswith((".xlsx", ".xls")):
        df = pd.read_excel(BytesIO(content))
    else:
        raise ValueError("Unsupported file type. Upload CSV or Excel.")
    if df.empty:
        raise ValueError("The uploaded dataset is empty.")
    if len(df) > max_rows:
        raise ValueError(f"Dataset exceeds the current limit of {max_rows} rows.")
    if len(df.columns) > 200:
        raise ValueError("Dataset exceeds the current limit of 200 columns.")
    return df

def profile_dataset(df):
    return {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "columns": [{"name": str(c), "dtype": str(df[c].dtype)} for c in df.columns],
        "missing_values": {str(k): int(v) for k, v in df.isna().sum().items()},
        "duplicate_rows": int(df.duplicated().sum()),
    }
