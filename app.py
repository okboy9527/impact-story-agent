from __future__ import annotations

from typing import List

from fastapi import FastAPI
from pydantic import BaseModel, Field

from agents.orchestrator import StoryOrchestrator

app = FastAPI(title="Impact Story Agent", version="0.1.0")
orchestrator = StoryOrchestrator()


class GenerateRequest(BaseModel):
    target: str = Field(default="application")
    raw_notes: List[str]


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/generate")
def generate(req: GenerateRequest) -> dict:
    return orchestrator.run(req.target, req.raw_notes)
