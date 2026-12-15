from langchain_core.tools import tool

def make_dataset_tools(df):
    @tool
    def get_column_info() -> dict:
        """Return column names and data types for the uploaded dataset."""
        return {str(col): str(dtype) for col, dtype in df.dtypes.items()}

    @tool
    def get_missing_values() -> dict:
        """Return missing-value counts for every dataset column."""
        return {str(k): int(v) for k, v in df.isna().sum().items()}

    return [get_column_info, get_missing_values]
