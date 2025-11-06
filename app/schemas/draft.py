
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class CreateDraftReq(BaseModel):
    canvas_width: int = Field(..., ge=320)
    canvas_height: int = Field(..., ge=320)
    fps: int = 30
    title: Optional[str] = None
    metadata: Dict[str, Any] = {}

class CreateDraftResp(BaseModel):
    draft_id: str
    project_path: str

class AddImageReq(BaseModel):
    image_path: str
    position_sec: float = 0.0
    duration_sec: float = 1.0
    transform: Dict[str, Any] = {}
    style: Dict[str, Any] = {}

class AddAudioReq(BaseModel):
    audio_path: str
    position_sec: float = 0.0
    fade_in_sec: float = 0.0
    fade_out_sec: float = 0.0
    volume: float = 1.0

class CaptionItem(BaseModel):
    text: str
    start_sec: float
    end_sec: float

class AddCaptionsReq(BaseModel):
    captions: List[CaptionItem]
    style: Dict[str, Any] = {}
    position: Dict[str, Any] = {}

class AddVideoReq(BaseModel):
    video_path: str
    trim_in_sec: float = 0.0
    trim_out_sec: float = -1.0
    position_sec: float = 0.0
    transform: Dict[str, Any] = {}

class EffectItem(BaseModel):
    effect_id: str
    params: Dict[str, Any] = {}

class AddEffectsReq(BaseModel):
    target: Dict[str, Any]
    effects: List[EffectItem]

class TimelineClip(BaseModel):
    clip_id: str
    start_sec: float
    end_sec: float
    path: str

class TimelineResp(BaseModel):
    draft_id: str
    timelines: List[TimelineClip]

class StrToArrayReq(BaseModel):
    text: str
    sep: str = "|"

class StrToArrayResp(BaseModel):
    array: List[str]
