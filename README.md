# job-feed-starter

A small Python job feed (325 fictional posts) with fresher filtering and a JSON API.

## Setup and tests

```bash
python -m pip install -r requirements.txt pytest
pytest -q
```

## Run the API

From the repository root:

```bash
uvicorn app:app --reload
```

- `GET http://127.0.0.1:8000/jobs` — fresher jobs, newest first
- `GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst` — filter by city and title substring
- `GET http://127.0.0.1:8000/health` — health check
- `GET http://127.0.0.1:8000/docs` — interactive API docs

The dataset is fictional and is loaded from `data/jobs.json`.
