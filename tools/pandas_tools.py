from langchain_core.tools import tool

def make_pandas_tools(df):
    @tool
    def group_by_count(group_column: str, count_column: str = "") -> dict:
        """Count records grouped by a dataset column. Use count_column empty for row counts."""
        if group_column not in df.columns:
            raise ValueError(f"Unknown group column: {group_column}")
        if count_column and count_column not in df.columns:
            raise ValueError(f"Unknown count column: {count_column}")
        if count_column:
            result = df.groupby(group_column, dropna=False)[count_column].count()
        else:
            result = df.groupby(group_column, dropna=False).size()
        return {str(k): int(v) for k, v in result.to_dict().items()}

    @tool
    def group_by_mean(group_column: str, value_column: str) -> dict:
        """Calculate the mean of a numeric column grouped by another column."""
        if group_column not in df.columns or value_column not in df.columns:
            raise ValueError("One or more requested columns do not exist.")
        numeric = df[value_column]
        if not __import__("pandas").api.types.is_numeric_dtype(numeric):
            raise ValueError(f"{value_column} is not numeric.")
        result = df.groupby(group_column, dropna=False)[value_column].mean()
        return {str(k): float(v) for k, v in result.to_dict().items() if v == v}

    @tool
    def calculate_attrition_rate(group_column: str, attrition_column: str, positive_value: str = "Yes") -> dict:
        """Calculate percentage of rows with positive attrition value by group."""
        if group_column not in df.columns or attrition_column not in df.columns:
            raise ValueError("One or more requested columns do not exist.")
        grouped = df.assign(_positive=df[attrition_column].astype(str).str.lower() == positive_value.lower())
        result = grouped.groupby(group_column, dropna=False)["_positive"].mean() * 100
        return {str(k): round(float(v), 2) for k, v in result.to_dict().items() if v == v}

    return [group_by_count, group_by_mean, calculate_attrition_rate]
