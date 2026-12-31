# `utils.open_loops.daily`

<small>`utils/open_loops/daily.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/open_loops/daily.py)</small>

The open-loops daily pass: one structured result per user per local day.

A sibling step of the daily recap job: when the recap cohort processes a
user's completed local day, this pass is dispatched after the recap's own
work is fully done — push, backfill and webhook — onto a dedicated executor
with its own deadline (see ``utils.other.notifications``), so a slow pass can
never spend recap budget, delay the webhook or defer another user's recap.
It renders the day with the recap's own deserializer, char budget and
renderer — the same *view* of the day, though not a byte-identical shared
prompt prefix (the recap's system prompt and eligibility filter differ, so
no prompt-cache prefix is actually shared) — then invokes the usage-tracked
``open_loop_daily`` model, with one retry on provider timeout, to produce a result that:

1. decides statuses for carried loops, open tasks and today's extractions —
   only loops with signal come back;
2. resolves loops the day's evidence shows are done;
3. proposes up to three ranked surface candidates with a 1–5 value score.

Deterministic post-processing owns everything the UI depends on: task-aware
dedupe (link, never drop; only a model-asserted ``from_task_id`` link is
strong enough for Done to complete a task), loop-to-loop dedupe (merge,
task-linked survivor wins), the two-day re-ask cooldown, snoozes, expiry and
the three-slot / value-≥3 ranking. Terminal loops never come back: they are
excluded from update matching and merging, and their follow-up can open a
NEW loop only after ``store.REMENTION_COOLDOWN_DAYS``. Cards render through
``utils.open_loops.card`` and persist per local day; nothing is served to
clients in this PR — PR 3 adds the Review source and the mobile UI through
``utils.open_loops.service``.

Fail-open contract: this pass may raise; the dispatcher catches every
failure, logs it and moves on. A day whose pass failed simply has no cards.

Cost guards: ``OPEN_LOOPS_ENABLED`` off skips the pass and writes nothing; a
user with no extractions and no open loops, or with no conversations and no
due-soon loop, skips the model call; an atomic per-day claim
(``database.open_loops.claim_daily_pass``) is taken **before** the model
call, so retried recap ticks and competing workers cannot repeat an active
or completed pass. The per-day cards document still marks the day as run.

**`RAN`** = `'ran'`

**`SKIPPED_DISABLED`** = `'skipped_disabled'`

**`SKIPPED_ALREADY_RAN`** = `'skipped_already_ran'`

**`SKIPPED_CLAIMED`** = `'skipped_claimed'`

**`SKIPPED_NO_SIGNAL`** = `'skipped_no_signal'`

**`_MODEL_BUDGET_SECONDS`** = `30`

**`_MODEL_REQUEST_TIMEOUT_SECONDS`** = `25`

**`DECIDABLE_STATUSES`** = `frozenset({'opened', 'progressing', 'stale', 'due_soon', 'resolved'})`


## Functions

### `local_today(tz: Optional[str], now: Optional[datetime] = None) -> date`

### `parse_model_output(content: Any) -> Optional[dict[str, Any]]`

Lenient JSON parse of the daily pass output (code fences tolerated).

### `eligible_day_rows(uid: str, rows: Sequence[Mapping[str, Any]]) -> List[Mapping[str, Any]]`

The day's conversation rows the pass may read.

Merge donors (``sync_merged_into`` — their content lives in the merge
target), locked and discarded rows, and content excluded from derived
consumers (the recap's own eligibility rule) never contribute loops.

### `day_extractions(uid: str, rows: Sequence[Mapping[str, Any]]) -> List[Dict[str, Any]]`

Per-conversation extraction entries for the prompt input.

### `render_day(rows: Sequence[Mapping[str, Any]]) -> str`

The day rendered as the recap renders it: same deserializer, the recap's
own char budget over whole conversations, then the same renderer.

### `open_tasks_view(uid: str, today: date) -> List[Dict[str, Any]]`

The owner's open tasks with created/due dates and age, capped.

### `day_summary_view(uid: str, date_str: str) -> Optional[Dict[str, Any]]`

### `ingest_model_loops(model_loops: Sequence[Any], existing: Sequence[Mapping[str, Any]], tasks: Sequence[Mapping[str, Any]], *, today: date, conversation_meta: Mapping[str, Mapping[str, Any]], now: datetime) -> Tuple[List[Dict[str, Any]], List[str], Dict[str, str]]`

Apply the model's status decisions to the store.

Returns ``(loop_writes, absorbed_ids, model_id_map)``. Deterministic rules,
model proposals only:

- Terminal loops (resolved/dropped/expired) are never update targets: a
  ``loop_id`` or similarity hit against one is ignored, and the same
  follow-up can open a NEW loop only after
  ``store.REMENTION_COOLDOWN_DAYS`` — a re-mentioned dropped item never
  revives the dropped loop.
- A carried ``loop_id``, a stable-key hit, or a token-similarity duplicate
  updates or merges into one loop — never a second document.
- A loop from an open task (``from_task_id``) keeps the ``task-<id>``
  identity the prompt defines; ``linked_task_id`` records the link and
  ``task_link='model'`` its strength (Done may complete the task).
- A loop matching an open task is linked (``task_link='heuristic'``),
  never dropped (task-aware dedupe; see ``store.find_task_match`` for the
  documented Jev seam).
- History and ``last_activity_at`` move only on a status decision, and
  only the decidable status vocabulary is accepted.
- ``absorbed_ids`` are store documents a merge retired; the caller deletes
  them so the store never grows duplicates.

### `build_pass_input(*, date_str: str, tz: Optional[str], extraction_entries: Sequence[Mapping[str, Any]], carried: Sequence[Mapping[str, Any]], tasks: Sequence[Mapping[str, Any]], day_summary: Optional[Mapping[str, Any]]) -> Dict[str, Any]`

### `run_daily_pass(uid: str, *, date_str: str, start_utc: Optional[Any] = None, end_utc: Optional[Any] = None, tz: Optional[str] = None, now: Optional[datetime] = None, firestore_client: Any = None, llm: Optional[Any] = None, polisher: Optional[Callable] = None) -> str`

Run (or skip) one user's daily pass for one local day. Never serves cards.

``start_utc``/``end_utc`` are the local day's UTC bounds, as the recap
computes them. Returns ``RAN`` or a ``SKIPPED_*`` reason; raises on
infrastructure/model failure — the dispatching sibling step owns the
fail-open catch, and a raised pass releases its claim so the day may
retry exactly once.

## Internal functions

### `_zone(tz: Optional[str]) -> ZoneInfo`

### `_iso(value: Any) -> Optional[str]`

### `_row_title(row: Mapping[str, Any]) -> str`

### `_source_fields(entry: Mapping[str, Any], conversation_meta: Mapping[str, Mapping[str, Any]], target: Optional[Mapping[str, Any]]) -> Dict[str, Any]`

### `_link_tasks(loops: List[Dict[str, Any]], tasks: Sequence[Mapping[str, Any]]) -> List[Dict[str, Any]]`

Task-aware dedupe: link matching open loops to their task, never drop.

These links are heuristic (``find_task_match`` token overlap) — ask-only:
the card keeps the loop's wording and a Done answer resolves the loop
without completing the task.

### `_run_claimed_pass(uid: str, *, date_str: str, tz: Optional[str], rows: Sequence[Mapping[str, Any]], extraction_entries: List[Dict[str, Any]], loops: List[Dict[str, Any]], open_loops: List[Dict[str, Any]], today: date, now: datetime, firestore_client: Any, llm: Optional[Any], polisher: Optional[Callable]) -> str`

Build the prompt, obtain one result and persist it under this claim.
