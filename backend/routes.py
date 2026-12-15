from uuid import uuid4
from fastapi import APIRouter, File, HTTPException, UploadFile
from services.dataset_service import load_dataset, profile_dataset
from schemas.analysis_schema import AnalysisRequest

router = APIRouter()
_DATASETS = {}

@router.post("/datasets/upload")
async def upload_dataset(file: UploadFile = File(...)):
    name = file.filename or ""
    if not name.lower().endswith((".csv", ".xlsx", ".xls")):
        raise HTTPException(status_code=400, detail="Only CSV and Excel files are supported.")
    content = await file.read()
    try:
        df = load_dataset(content, name)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    dataset_id = str(uuid4())
    _DATASETS[dataset_id] = df
    return {"dataset_id": dataset_id, "profile": profile_dataset(df)}

@router.get("/datasets/{dataset_id}/profile")
def get_profile(dataset_id: str):
    df = _DATASETS.get(dataset_id)
    if df is None:
        raise HTTPException(status_code=404, detail="Dataset not found.")
    return profile_dataset(df)

@router.post("/analysis/start")
def start_analysis(request: AnalysisRequest):
    if request.dataset_id not in _DATASETS:
        raise HTTPException(status_code=404, detail="Dataset not found.")
    # The full graph invocation is currently exposed through Streamlit.
    # This endpoint confirms the request and is ready for graph/API integration.
    return {
        "status": "accepted",
        "dataset_id": request.dataset_id,
        "question": request.question,
        "message": "Connect this endpoint to graph.workflow.build_workflow for API-driven execution."
    }
