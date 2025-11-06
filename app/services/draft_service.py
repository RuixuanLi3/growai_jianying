
import os, uuid, json
from datetime import datetime
from typing import Dict, Any, List
from app.config import settings

class DraftService:
    def __init__(self):
        os.makedirs(settings.PROJECTS_DIR, exist_ok=True)

    def _draft_dir(self, draft_id: str) -> str:
        return os.path.join(settings.PROJECTS_DIR, draft_id)

    def _project_json(self, draft_id: str) -> str:
        return os.path.join(self._draft_dir(draft_id), "project.json")

    def _load(self, draft_id: str) -> Dict[str, Any]:
        pj = self._project_json(draft_id)
        if not os.path.exists(pj):
            raise FileNotFoundError(f"draft not found: {draft_id}")
        with open(pj, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, draft_id: str, project: Dict[str, Any]):
        pj = self._project_json(draft_id)
        with open(pj, "w", encoding="utf-8") as f:
            json.dump(project, f, ensure_ascii=False, indent=2)

    def create_draft(self, req) -> Dict[str, Any]:
        draft_id = str(uuid.uuid4())
        ddir = self._draft_dir(draft_id)
        os.makedirs(ddir, exist_ok=True)
        project = {
            "meta": {
                "draft_id": draft_id,
                "created_at": datetime.utcnow().isoformat(),
                "title": req.title or "untitled"
            },
            "canvas": {"w": req.canvas_width, "h": req.canvas_height, "fps": req.fps},
            "tracks": {"video": [], "audio": [], "caption": [], "effect": []},
            "assets": []
        }
        self._save(draft_id, project)
        return {"draft_id": draft_id, "project_path": self._project_json(draft_id)}

    def add_image(self, draft_id: str, req):
        if not os.path.exists(req.image_path):
            raise FileNotFoundError(f"image_path not found: {req.image_path}")
        project = self._load(draft_id)
        clip_id = str(uuid.uuid4())
        clip = {
            "clip_id": clip_id,
            "type": "image",
            "path": req.image_path,
            "position_sec": req.position_sec,
            "duration_sec": req.duration_sec,
            "transform": req.transform,
            "style": req.style
        }
        project["tracks"]["video"].append(clip)
        project["assets"].append({"type":"image","path":req.image_path})
        self._save(draft_id, project)
        return {"clip_id": clip_id, "track_index": 0}

    def add_audio(self, draft_id: str, req):
        if not os.path.exists(req.audio_path):
            raise FileNotFoundError(f"audio_path not found: {req.audio_path}")
        project = self._load(draft_id)
        clip_id = str(uuid.uuid4())
        # naive end time: position + 9999 (unknown length), timeline API won't be exact
        clip = {
            "clip_id": clip_id,
            "type": "audio",
            "path": req.audio_path,
            "position_sec": req.position_sec,
            "fade_in_sec": req.fade_in_sec,
            "fade_out_sec": req.fade_out_sec,
            "volume": req.volume
        }
        project["tracks"]["audio"].append(clip)
        project["assets"].append({"type":"audio","path":req.audio_path})
        self._save(draft_id, project)
        return {"clip_id": clip_id}

    def add_captions(self, draft_id: str, req):
        project = self._load(draft_id)
        count = 0
        for c in req.captions:
            clip_id = str(uuid.uuid4())
            clip = {
                "clip_id": clip_id,
                "type": "caption",
                "text": c.text,
                "start_sec": c.start_sec,
                "end_sec": c.end_sec,
                "style": req.style,
                "position": req.position
            }
            project["tracks"]["caption"].append(clip)
            count += 1
        self._save(draft_id, project)
        return {"count": count}

    def add_video(self, draft_id: str, req):
        if not os.path.exists(req.video_path):
            raise FileNotFoundError(f"video_path not found: {req.video_path}")
        project = self._load(draft_id)
        clip_id = str(uuid.uuid4())
        clip = {
            "clip_id": clip_id,
            "type": "video",
            "path": req.video_path,
            "trim_in_sec": req.trim_in_sec,
            "trim_out_sec": req.trim_out_sec,
            "position_sec": req.position_sec,
            "transform": req.transform
        }
        project["tracks"]["video"].append(clip)
        project["assets"].append({"type":"video","path":req.video_path})
        self._save(draft_id, project)
        return {"clip_id": clip_id}

    def add_effects(self, draft_id: str, req):
        project = self._load(draft_id)
        applied = 0
        target = req.target
        effects = [ {"effect_id": e.effect_id, "params": e.params} for e in req.effects ]
        if target.get("type") == "clip":
            cid = target.get("clip_id")
            for t in project["tracks"].values():
                for c in t:
                    if c.get("clip_id") == cid:
                        c.setdefault("effects", []).extend(effects)
                        applied += len(effects)
        elif target.get("type") == "track":
            idx = target.get("track_index", 0)
            # apply track-level effects (store in a separate structure)
            project.setdefault("track_effects", {}).setdefault(str(idx), []).extend(effects)
            applied += len(effects)
        else:
            raise ValueError("target.type must be 'clip' or 'track'")
        self._save(draft_id, project)
        return {"applied_count": applied}

    def get_timelines(self, draft_id: str, kind: str):
        project = self._load(draft_id)
        out = []
        if kind == "audio":
            for c in project["tracks"]["audio"]:
                out.append({
                    "clip_id": c["clip_id"],
                    "start_sec": c.get("position_sec", 0.0),
                    "end_sec": c.get("position_sec", 0.0) + 1.0,  # placeholder
                    "path": c["path"]
                })
        elif kind == "video":
            for c in project["tracks"]["video"]:
                start = c.get("position_sec", 0.0)
                dur = c.get("duration_sec", 1.0)
                out.append({
                    "clip_id": c["clip_id"],
                    "start_sec": start,
                    "end_sec": start + dur,
                    "path": c.get("path", "")
                })
        elif kind == "caption":
            for c in project["tracks"]["caption"]:
                out.append({
                    "clip_id": c["clip_id"],
                    "start_sec": c.get("start_sec", 0.0),
                    "end_sec": c.get("end_sec", 0.0),
                    "path": ""
                })
        else:
            raise ValueError("invalid timeline type")
        return out
