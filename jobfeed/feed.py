"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, city.strip().title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, case-insensitive)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].lower(), j["title"].lower(), j["city"].lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    normalized = [dict(j, city=normalize_city(j["city"])) for j in jobs]
    return [j for j in dedupe(normalized) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role keyword, and/or fresher status. Returns newest first."""
    normalized = [dict(j, city=normalize_city(j["city"])) for j in jobs]
    result = [j for j in dedupe(normalized) if is_fresher(j)] if fresher_only else list(dedupe(normalized))
    if city:
        target = normalize_city(city).lower()
        result = [j for j in result if j["city"].lower() == target]
    if role_contains:
        q = role_contains.lower()
        result = [j for j in result if q in j["title"].lower()]
    return sorted(result, key=lambda j: j.get("posted_on", ""), reverse=True)
