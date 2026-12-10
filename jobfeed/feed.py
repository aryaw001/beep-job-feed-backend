"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter"""
import json
import re
from datetime import date, datetime
from pathlib import Path

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}
def load(path="data/jobs.json"):
    """Load job data; the default path is relative to the repository root."""
    candidate = Path(path)
    if not candidate.exists() and path == "data/jobs.json":
        candidate = Path(__file__).resolve().parent.parent / path
    with candidate.open(encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    """Normalize city casing and known aliases."""
    c = str(city or "").strip()
    if not c:
        return ""
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?", e)
    if not nums:
        return None
    lowest = min(float(n) for n in nums)
    return int(lowest) if lowest.is_integer() else lowest

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove duplicate posts by case-insensitive company, title and city."""
    seen, out = set(), []
    for j in jobs:
        k = tuple(str(j.get(field, "")).strip().casefold() for field in ("company", "title", "city"))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    """Return de-duplicated fresher posts with normalized city names."""
    return [dict(j, city=normalize_city(j.get("city", ""))) for j in dedupe(jobs) if is_fresher(j)]

def _posted_key(job):
    value = job.get("posted_on") or job.get("posted_at") or job.get("date") or ""
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).timestamp()
    except (TypeError, ValueError, OverflowError):
        try:
            return date.fromisoformat(str(value)[:10]).toordinal() * 86400
        except (TypeError, ValueError):
            return float("-inf")

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role text, returning newest posts first."""
    cleaned = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j.get("city", ""))) for j in dedupe(jobs)
    ]
    wanted_city = normalize_city(city).casefold() if city else None
    role = str(role_contains).strip().casefold() if role_contains else None
    results = [
        job for job in cleaned
        if (wanted_city is None or job.get("city", "").casefold() == wanted_city)
        and (role is None or role in str(job.get("title", "")).casefold())
    ]
    return sorted(results, key=_posted_key, reverse=True)