# `utils.conversations.historical_summary`

<small>`utils/conversations/historical_summary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/historical_summary.py)</small>

Summary-on-open for historical-tier (T1+) rows: ``POST /v1/conversations/{id}/summary/open``.

A historical row (``config/historical_tier.py``) carries a transcript and a
deterministic title. Its one summary is generated when the owner opens it,
summary-only: no memories, tasks, apps, folders, webhooks or notifications
(``process_conversation``'s historical seam). Refusals answer before any model
work, in this order: 404 gone; 409 locked, discarded or not historical; 200
``existing`` (idempotent, no model); 503 switch off; 429 per-user hourly,
per-user daily or global daily cap; 409 BYOK without keys; 402 budget; 429 the
row's daily attempts; 409 another writer. Then 200 ``generated``, 502 empty
output, or a typed retryable 503.

**`OUTCOME_HEADER`** = `'X-Omi-Summary-Outcome'`

**`HOURLY_POLICY`** = `'conversations:historical_summary_open'`

**`DAILY_POLICY`** = `'conversations:historical_summary_open_daily'`

**`GLOBAL_POLICY`** = `'historical_summary_global'`

**`ATTEMPTS_POLICY`** = `'historical_summary_attempts'`

**`COMPUTE_FEATURE`** = `'historical_summary_open'`

**`MAX_ATTEMPTS_PER_ROW_PER_DAY`** = `3`

**`DAY_SECONDS`** = `86400`

**`TRANSIENT_RETRY_AFTER_SECONDS`** = `30`

**`OPEN_TOTAL`** = `Counter('omi_historical_summary_open_total', 'Historical summary-on-open requests by outcome', ['outcome'])`

**`LATENCY`** = `Histogram('omi_historical_summary_latency_seconds', 'Historical summary-on-open generation latency', buckets=(1, 2, 5, 1`


## Functions

### `after_summary(uid: str, conversation: Any) -> None`

The one follow-up a landed historical summary takes: its search vector.

### `release(slots: list[tuple[str, str]]) -> None`

Return reserved slots after a refusal; an admitted generation keeps them.

### `admit(uid: str, conversation_id: str) -> list[tuple[str, str]]`

Every gate an owner-triggered historical generation takes (open and ``/reprocess``).

Free refusals (switch, BYOK, budget) answer before any slot is taken. Then the
owner's hourly and daily slots, the fleet slot and the row's attempt slot are
reserved; any later refusal or store error returns them all.

### `open_summary(uid: str, conversation_id: str) -> tuple[Any, str]`

Return ``(wire body, outcome)`` or raise the typed refusal.

## Internal functions

### `_count(outcome: Outcome) -> None`

### `_refuse(outcome: Outcome, status: int, code: str, message: str, headers: dict | None = None) -> HTTPException`

### `_reserve(key: str, policy: str, limit: int, window: int = DAY_SECONDS) -> tuple[bool, int, bool]`

(allowed, reset_seconds, reserved). Redis outages fail open (David, 2026-11-18).

### `_release(key: str, policy: str) -> None`

### `_llm_key_funded(uid: str) -> bool`

### `_retry(error: BaseException | None = None, outcome: Outcome = Outcome.TRANSIENT) -> HTTPException`

### `_take(slots: list, key: str, policy: str, limit: int, window: int, outcome: Outcome, code: str, message: str)`

### `_claim(uid: str, conversation_id: str, row: dict[str, Any], slots: list) -> dict`

### `_generate(uid: str, row: dict[str, Any]) -> tuple[Any, bool]`

### `_reread(uid: str, conversation_id: str, operation: dict, slots: list) -> dict[str, Any]`
