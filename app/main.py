import logging
import time
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from google import genai
from google.genai import errors
from pydantic import BaseModel, Field

from .llm import generate
from .logger import log_query
from .search import Index
from .validate import check

load_dotenv()
app = FastAPI(title="Employee Benefits Assistant")


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@lru_cache
def get_index() -> Index:
    return Index(genai.Client())


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).resolve().parent.parent / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "up"}


@app.post("/ask")
def ask(body: Question):
    start = time.time()
    status = "error"
    try:
        index = get_index()
        chunks = index.search(body.question)
        result = generate(index.client, body.question, chunks)
        status, text, ids = check(result.found, result.answer, result.sources, len(chunks))
        return {
            "status": status,
            "answer": text,
            "eligibility": result.eligibility if status == "ok" else "",
            "sources": [chunks[i - 1] for i in ids],
        }
    except errors.APIError as e:
        logging.exception("Gemini error")
        raise HTTPException(503 if e.code in (429, 500, 503) else 502,
                            f"Model service error {e.code}. Please try again.")
    except Exception:
        logging.exception("Request failed")
        raise HTTPException(500, "Something went wrong. Check the server log.")
    finally:
        log_query(body.question, status, time.time() - start)
