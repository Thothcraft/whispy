# `models.score`

<small>`models/score.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/score.py)</small>

Scores — daily, weekly, and overall productivity scores computed from action items.

Response wire shapes for /v1/daily-score and /v1/scores. Source of truth for the
score response schema; the database layer (database.action_items) constructs dicts
matching these fields.

## class `DailyScore(BaseModel)`

Single-day productivity score (`get_daily_score`).

- **`date`** = `str`
- **`score`** = `int`
- **`completed_tasks`** = `int`
- **`total_tasks`** = `int`

## class `ScorePeriod(BaseModel)`

One scoring window (daily / weekly / overall) inside `get_scores`.

- **`score`** = `float`
- **`completed_tasks`** = `int`
- **`total_tasks`** = `int`

## class `Scores(BaseModel)`

Daily, weekly, and overall scores plus the recommended default tab (`get_scores`).

- **`daily`** = `ScorePeriod`
- **`weekly`** = `ScorePeriod`
- **`overall`** = `ScorePeriod`
- **`default_tab`** = `str`
- **`date`** = `str`
