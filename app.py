from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).parent
app = FastAPI(title="Neon Blocks")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


class ScoreEntry(BaseModel):
    name: str = Field(default="PLAYER", min_length=1, max_length=16)
    score: int = Field(ge=0)
    lines: int = Field(ge=0)


scores: list[dict] = []


@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")


@app.get("/api/scores")
def list_scores():
    return sorted(scores, key=lambda entry: entry["score"], reverse=True)[:10]


@app.post("/api/scores", status_code=201)
def save_score(entry: ScoreEntry):
    row = entry.model_dump()
    scores.append(row)
    return row


@app.delete("/api/scores", status_code=204)
def clear_scores():
    scores.clear()


@app.get("/{path:path}")
def spa_fallback(path: str):
    if path.startswith(("api/", "static/")):
        raise HTTPException(status_code=404)
    return FileResponse(ROOT / "static" / "index.html")
