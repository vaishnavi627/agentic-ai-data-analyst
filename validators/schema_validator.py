from pydantic import ValidationError
from schemas.analysis_schema import AnalysisPlan

def validate_plan(payload: dict):
    try:
        return AnalysisPlan.model_validate(payload)
    except ValidationError as exc:
        raise ValueError(f"Invalid analysis plan: {exc}") from exc
