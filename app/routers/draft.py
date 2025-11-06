
from fastapi import APIRouter, Path, HTTPException, Query
from app.schemas.draft import (
    CreateDraftReq, CreateDraftResp, AddImageReq, AddAudioReq,
    AddCaptionsReq, AddVideoReq, AddEffectsReq, TimelineResp, TimelineClip
)
from app.services.draft_service import DraftService

router = APIRouter()
svc = DraftService()

@router.post("/create", response_model=CreateDraftResp)
def create(req: CreateDraftReq):
    try:
        return svc.create_draft(req)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{draft_id}/add_image")
def add_image(draft_id: str = Path(...), req: AddImageReq = ...):
    try:
        return svc.add_image(draft_id, req)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{draft_id}/add_audio")
def add_audio(draft_id: str, req: AddAudioReq):
    try:
        return svc.add_audio(draft_id, req)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{draft_id}/add_captions")
def add_captions(draft_id: str, req: AddCaptionsReq):
    try:
        return svc.add_captions(draft_id, req)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{draft_id}/add_video")
def add_video(draft_id: str, req: AddVideoReq):
    try:
        return svc.add_video(draft_id, req)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{draft_id}/add_effects")
def add_effects(draft_id: str, req: AddEffectsReq):
    try:
        return svc.add_effects(draft_id, req)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{draft_id}/timelines", response_model=TimelineResp)
def get_timelines(draft_id: str, type: str = Query("audio")):
    try:
        data = svc.get_timelines(draft_id, type)
        return {"draft_id": draft_id, "timelines": [TimelineClip(**x) for x in data]}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
