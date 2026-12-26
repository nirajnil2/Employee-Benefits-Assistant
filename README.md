# Employee Benefits Assistant (Python, Gemini, FastAPI)

## Run (Windows PowerShell)
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    copy .env.example .env      # then put your Gemini key in .env
    python -m uvicorn app.main:app --reload

Open http://127.0.0.1:8000 for the web page (API test page: /docs).

## Test
    python -m pytest

## Workflow
See docs/WORKFLOW.md
