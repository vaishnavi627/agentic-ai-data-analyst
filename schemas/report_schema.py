from pydantic import BaseModel

class AnalysisReport(BaseModel):
    objective: str
    findings: list[str]
    interpretation: str
    limitations: list[str] = []
