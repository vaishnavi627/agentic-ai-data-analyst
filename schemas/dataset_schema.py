from pydantic import BaseModel

class DatasetProfile(BaseModel):
    row_count: int
    column_count: int
    columns: list[dict]
    missing_values: dict[str, int]
    duplicate_rows: int
