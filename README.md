
# growAI Jianying Assistant (Minimal)

## Quickstart (Local)
```bash
cd growai_jianying
python3 -m venv .venv && source .venv/bin/activate
pip install -U pip -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload
# open http://localhost:5000/api/v1/health
```

## Docker
```bash
docker build -t growai-jy .
docker run --rm -p 5000:5000 -v $(pwd)/projects:/workspace/projects -v $(pwd)/assets:/workspace/assets growai-jy
```

## Endpoints
- GET /api/v1/health
- POST /api/v1/draft/create
- POST /api/v1/draft/{draft_id}/add_image
- POST /api/v1/draft/{draft_id}/add_audio
- POST /api/v1/draft/{draft_id}/add_captions
- POST /api/v1/draft/{draft_id}/add_video
- POST /api/v1/draft/{draft_id}/add_effects
- GET  /api/v1/draft/{draft_id}/timelines?type=audio|video|caption

## Coze Tools
Import `coze_tools/tools.yaml` and replace `{{BASE_URL}}` with your public URL (e.g., ngrok https URL).
