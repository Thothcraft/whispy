# `utils.llm.temporal`

<small>`utils/llm/temporal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/temporal.py)</small>

Current-date grounding for LLM prompts.

Several generators (proactive insight notifications, memory extraction) ask the model to
reason about whether the user's dated content is upcoming, overdue, or in the future, but
did not tell the model what "today" is. With no anchor the model falls back to its
training-cutoff year, so it flags correctly recorded future-year dates as errors ("your
clock is wrong", "this date is two years in the future"). These helpers produce a date to
inject into those prompts.

``normalize_extracted_dates`` is the other half: it bounds the dates the model hands back,
relative to the content's own date rather than a fixed calendar year.

``current_date_in_tz``, ``date_in_tz`` and ``normalize_extracted_dates`` are pure and import no
DB layer, so a module can use them without pulling the Firestore client in at import time; only
``current_date_for_uid`` touches the database, and it does so lazily.

**`MAX_EXTRACTED_DATE_LOOKAHEAD_DAYS`** = `731`


## Functions

### `current_date_in_tz(tz: Optional[str] = None) -> str`

Current calendar date as YYYY-MM-DD in ``tz``.

A missing or invalid timezone falls back to UTC. Only the date is returned; the year is
the part that actually fixes the "treats real future-year dates as wrong" bug, and a
date-only string keeps the prompt cache-friendly within a day.

### `date_in_tz(dt: datetime, tz: Optional[str] = None) -> str`

Calendar date (YYYY-MM-DD) of ``dt`` rendered in ``tz`` (UTC fallback).

Used to ground memory extraction in the date the content was captured rather than the
processing time, so relative expressions in delayed or backfilled content resolve
correctly. A naive datetime is treated as UTC.

### `normalize_extracted_dates(dates: Optional[Iterable[str]], reference_date: str) -> List[str]`

Parse model-extracted ``YYYY-MM-DD`` dates, bounded relative to ``reference_date``.

Values the model did not emit as a full date, and dates more than
``MAX_EXTRACTED_DATE_LOOKAHEAD_DAYS`` after the reference, are dropped. An unparseable
reference keeps every parseable date rather than discarding the whole set.

### `current_date_for_uid(uid: str) -> str`

Current date (YYYY-MM-DD) in the user's saved timezone, UTC fallback on any error.

The ``database.notifications`` import is deferred so importing this module for the pure
helpers above never pulls the Firestore client (which initializes at import time), and a
timezone lookup failure falls back to UTC rather than raising.

## Internal functions

### `_zone(tz: Optional[str])`
