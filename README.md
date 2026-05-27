# ocr4d

A FastAPI web service deployable on Render.

## Local development

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
cp .env.example .env
python main.py
```

API docs available at `http://localhost:8000/docs`

## Deploy to Render

1. Push this repo to GitHub.
2. In the Render dashboard → **New Web Service** → connect the repo.
3. Render auto-detects `render.yaml` and configures the service.
4. Set any secret env vars in the Render dashboard (they override `render.yaml`).

## Project structure

```
ocr4d/
├── app/
│   ├── models/      # Pydantic request/response schemas
│   ├── routes/      # FastAPI routers
│   └── services/    # Business logic
├── main.py          # App entry point
├── render.yaml      # Render deployment config
└── requirements.txt
```
