from pydantic import BaseModel, Field

class AnalysisRequest(BaseModel):
    dataset_id: str
    question: str = Field(min_length=5, max_length=2000)

class AnalysisPlan(BaseModel):
    objective: str
    steps: list[str]
    suggested_tools: list[str] = []
    chart: str = "none"
