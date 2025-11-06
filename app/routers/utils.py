
from fastapi import APIRouter
from app.schemas.draft import StrToArrayReq, StrToArrayResp

router = APIRouter()

@router.post("/str_to_array", response_model=StrToArrayResp)
def str_to_array(req: StrToArrayReq):
    parts = [p for p in req.text.split(req.sep) if p != ""]
    return {"array": parts}
