"""Minimal HTTP API for the job feed: GET /jobs?city=Pune&q=analyst."""
from fastapi import FastAPI, Query
from jobfeed.feed import load, search
app = FastAPI(title="Pehla Kadam Job Feed", version="1.0.0")
@app.get("/jobs")
def get_jobs(city: str | None = None, q: str | None = Query(default=None, description="Substring of job title")):
    return search(load(), city=city, role_contains=q, fresher_only=True)
@app.get("/health")
def health():
    return {"status": "ok"}