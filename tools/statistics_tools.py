from langchain_core.tools import tool

def make_statistics_tools(df):
    @tool
    def calculate_correlation(column_x: str, column_y: str) -> dict:
        """Calculate Pearson correlation between two numeric dataset columns."""
        import pandas as pd
        for column in (column_x, column_y):
            if column not in df.columns:
                raise ValueError(f"Unknown column: {column}")
            if not pd.api.types.is_numeric_dtype(df[column]):
                raise ValueError(f"{column} must be numeric for Pearson correlation.")
        value = df[[column_x, column_y]].dropna().corr().iloc[0, 1]
        return {"column_x": column_x, "column_y": column_y, "pearson_correlation": None if pd.isna(value) else float(value)}

    return [calculate_correlation]
