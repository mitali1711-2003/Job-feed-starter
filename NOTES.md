# NOTES

## What broke
1. `normalize_city` did a case-sensitive dict lookup — `"Bangalore"` missed the alias for `"Bengaluru"`. Fixed by lowercasing before the lookup.
2. `min_years` returned `nums[-1]` (the *last* number), so `"0-2 yrs"` → 2 instead of 0. Fixed to `nums[0]`.
3. `dedupe` keyed on raw strings, so `"DATA ANALYST"` / `"pune"` weren't recognised as duplicates. Fixed by lowercasing the key tuple.

## What was added
- `search(jobs, city, role_contains, fresher_only)` in `jobfeed/feed.py` — filters fresher feed by city and/or keyword, returns newest first.
- `app.py` — Flask endpoint `GET /jobs?city=Pune&q=analyst` that calls `search`.
- `index.html` — mobile-first static page; replicates fresher/dedupe logic in JS, fetches `data/jobs.json`, city dropdown + keyword search.

## What was thrown away
Nothing removed; `venv/` is left in place (already gitignored).
