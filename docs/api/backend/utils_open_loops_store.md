# `utils.open_loops.store`

<small>`utils/open_loops/store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/open_loops/store.py)</small>

Open-loop store domain logic: identity, expiry, dedupe, cooldown, ranking.

Pure functions over plain loop dicts — no I/O, so every rule here is testable
without Firestore. ``database/open_loops.py`` owns persistence; the daily pass
(``utils/open_loops/daily.py``) composes these rules.

A loop is one checkable follow-up the owner may later be asked about. Kinds:
``owed_to_user`` (delegated, or another's commitment to the owner),
``own_commitment`` (the owner's own task going stale), ``issue_or_blocker``
(work defect to file / blocked dated errand). Statuses: ``opened``,
``progressing``, ``stale``, ``due_soon`` are open; ``resolved``, ``dropped``,
``expired`` are terminal and never surface again.

Task-aware dedupe: a loop that matches an open task is *linked*
(``linked_task_id``), never dropped — the card then asks about the task
("Did you send Tyler the Stably bullets?") instead of duplicating it. Links
come in two strengths: ``task_link='model'`` (the model asserted the task as
the loop's origin via ``from_task_id`` — a strong link; the card renders the
task's own description, and Done completes the task) and ``task_link=
'heuristic'`` (``find_task_match`` token overlap — ask-only; Done resolves
the loop but never completes the task). ``find_task_match`` is the documented
seam a Jev-based matcher replaces later without touching any caller.

Terminal loops (resolved/dropped/expired) never come back: they are excluded
from update matching and merging, and the same follow-up can open a NEW loop
only after ``REMENTION_COOLDOWN_DAYS`` without signal.

**`LOOP_KINDS`** = `('owed_to_user', 'own_commitment', 'issue_or_blocker')`

**`OPEN_STATUSES`** = `frozenset({'opened', 'progressing', 'stale', 'due_soon'})`

**`TERMINAL_STATUSES`** = `frozenset({'resolved', 'dropped', 'expired'})`

**`DEFAULT_EXPIRY_DAYS`** = `7`

**`EXPIRY_DAYS_BY_KIND`** = `{'own_commitment': 10, 'owed_to_user': 14, 'issue_or_blocker': DEFAULT_EXPIRY_DAYS}`

**`TERMINAL_RETENTION_DAYS`** = `14`

**`OPEN_LOOP_STORE_CAP`** = `60`

**`CARRIED_LOOPS_PROMPT_CAP`** = `20`

**`OPEN_TASKS_PROMPT_CAP`** = `40`

**`SURFACE_COOLDOWN_DAYS`** = `2`

**`SNOOZE_DAYS`** = `2`

**`DAILY_CARD_SLOTS`** = `3`

**`MIN_SURFACE_VALUE`** = `3`

**`TASK_MATCH_JACCARD_MIN`** = `0.6`

**`TASK_MATCH_CONTAINMENT_MIN`** = `0.8`

**`LOOP_MERGE_JACCARD_MIN`** = `0.7`

**`LOOP_MERGE_CONTAINMENT_MIN`** = `0.8`

**`REMENTION_COOLDOWN_DAYS`** = `14`

**`MODEL_LOOPS_CAP`** = `40`

**`LOOP_TEXT_MAX_CHARS`** = `160`

**`DUE_MAX_CHARS`** = `40`

**`_WORD_RE`** = `re.compile('[a-z0-9]+')`

**`_FUNCTION_WORDS`** = `frozenset({'the', 'a', 'an', 'and', 'or', 'to', 'of', 'for', 'on', 'in', 'with', 'at', 'by', 'is', 'are', 'it', 'this', `

**`_STATUS_PRIORITY`** = `{'due_soon': 0, 'stale': 1, 'progressing': 2, 'opened': 3}`


## Functions

### `normalize_text(value: Any) -> str`

Lowercased word tokens joined by one space; punctuation dropped.

### `stable_key(kind: Any, who: Any, what: Any) -> str`

The upsert identity of a loop: its kind plus normalized who+what.

Two extractions of the same promise land on the same key even when the
wording differs in case or punctuation.

### `significant_tokens(*values: Any) -> frozenset[str]`

### `similarity_parts(a: frozenset[str], b: frozenset[str]) -> tuple[float, float]`

``(jaccard, containment)`` over significant tokens.

Containment matters because a loop's "send the vendor write-up" is often a
short restatement of a longer task title; Jaccard alone would miss it.
Callers combine the two parts with the AND rules the threshold constants
document — a single loose max() is what let the wrong task complete.

### `now_utc() -> datetime`

### `is_open(loop: Mapping[str, Any]) -> bool`

### `days_since(value: Any, today: date) -> Optional[int]`

### `last_activity_day(loop: Mapping[str, Any]) -> Optional[date]`

### `append_history(loop: Mapping[str, Any], day: date, status: str, evidence: str) -> dict[str, Any]`

Return a copy of ``loop`` with one status entry appended (last ten kept).

### `expiry_days(loop: Mapping[str, Any]) -> int`

### `expiry_due(loop: Mapping[str, Any], today: date) -> bool`

True when an open loop has had no signal for its kind's expiry window.

### `terminal_day(loop: Mapping[str, Any]) -> Optional[date]`

The day a terminal loop closed (last history entry), for retention.

### `sweep(loops: Iterable[Mapping[str, Any]], today: date) -> tuple[list[dict[str, Any]], list[str]]`

One bounded-store maintenance pass. Returns ``(writes, deletes)``.

- Open loops past their kind's no-signal window become ``expired``.
- Terminal loops older than ``TERMINAL_RETENTION_DAYS`` are deleted.
- When more than ``OPEN_LOOP_STORE_CAP`` open loops remain, the least
  recently active ones expire first.

### `merge_loop(existing: Mapping[str, Any], incoming: Mapping[str, Any]) -> dict[str, Any]`

Merge a duplicate into the surviving loop.

Identity, counters and history survive from ``existing``; wording prefers
the fresher ``incoming`` when it carries a value. Source conversations
accumulate so the card can still name where it came from.

### `find_task_match(loop: Mapping[str, Any], tasks: Sequence[Mapping[str, Any]]) -> Optional[Mapping[str, Any]]`

The open task this loop is asking about, or None.

First-version heuristic (documented seam — the single function a Jev-based
matcher replaces): significant-token overlap of the loop's who+what against
each task title, requiring **both** Jaccard ≥ ``TASK_MATCH_JACCARD_MIN``
and containment ≥ ``TASK_MATCH_CONTAINMENT_MIN``; the best task wins. When
both sides name a ``who`` it must be the same person: "Tyler: send deck"
never links to "send deck to investors" — that false link is what completed
the wrong task in review.

### `text_names_task(text: Any, title: Any) -> bool`

Whether a rendered card's text names the task by its significant tokens.

The Done-completion gate: only an answer to a card that actually carried
the task's own description may complete that task.

### `loops_match(a: Mapping[str, Any], b: Mapping[str, Any]) -> bool`

Whether two loops are the same follow-up in different wording.

Same normalized ``who`` is required whenever both name one (a deliverable
from Tyler is not a deliverable from Ann), and the token overlap must pass
both merge thresholds — stricter than the task-match pair because a merge
rewrites the store while a task link only annotates a card.

### `remention_blocked(existing: Iterable[Mapping[str, Any]], *, kind: Any, who: Any, what: Any, today: date, linked_task_id: Any = None) -> bool`

Whether a terminal loop closed this same follow-up too recently.

A dropped/resolved/expired loop is never revived. Within
``REMENTION_COOLDOWN_DAYS`` of its terminal day, a re-mention of the same
follow-up (same stable identity, same task link, or a ``loops_match`` hit)
opens nothing at all; after the cool-off it may open a NEW loop with fresh
history (by then the sweep has deleted the terminal document).

### `merge_duplicates(loops: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]`

Collapse duplicate loops; a task-linked survivor beats a plain one.

Blind-label evidence (KB D31): a stand-in dedupe that dropped wanted cards
whenever a matching task existed was wrong 7/12 times — so here the match
*merges* and the task link always survives.

A terminal loop never merges with anything: merging would pull it back
into a survivor that can still surface, and a closed loop must stay closed.

### `surfaced_recently(loop: Mapping[str, Any], today: date) -> bool`

### `snoozed(loop: Mapping[str, Any], today: date) -> bool`

### `surfaceable(loop: Mapping[str, Any], today: date) -> bool`

Cooldown + snooze + terminal gate for one surfaced card.

- Terminal (resolved/dropped/expired) loops never surface.
- A loop surfaced in the last two days is not re-asked unless it is now
  due_soon (status change re-arms the question).
- A snoozed loop stays quiet until its snooze passes.

### `select_surface_cards(candidates: Sequence[Mapping[str, Any]], today: date, *, slots: int = DAILY_CARD_SLOTS) -> list[Mapping[str, Any]]`

Deterministic slot fill: value >= 3, due_soon first, work first, cap 3.

``candidates`` items carry ``loop`` and ``value`` (the pass's 1–5 score).
The model proposes; this filter decides — a coherent ranking the UI can
trust without re-scoring.

### `carried_relevance(loop: Mapping[str, Any]) -> tuple[int, int]`

Ordering for the ~20 most relevant open loops carried in the prompt.

### `carried_view(loop: Mapping[str, Any], today: date) -> dict[str, Any]`

The compact prompt projection of one open loop.

### `mark_surfaced(loop: Mapping[str, Any], day: date) -> dict[str, Any]`

Count one surfacing. History/last_activity stay untouched on purpose:
surfacing is our action, not the owner's follow-up.

### `card_view(loop: Mapping[str, Any]) -> dict[str, Any]`

The field names ``utils.open_loops.card.build_card`` renders from.

A strong (model-asserted) task link renders the task's own description in
the card — "Did you send Tyler the bullets for the Stably write-up? (your
task from Thu)" — so a Done answer is evidence about the task itself. A
heuristic-only link stays ask-only: the card keeps the loop's wording and
Done resolves the loop without completing the task.

## Internal functions

### `_as_date(value: Any) -> Optional[date]`

### `_same_or_absent_who(a: Mapping[str, Any], b: Mapping[str, Any]) -> bool`
