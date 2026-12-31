# `utils.task_intelligence.reminder_policy`

<small>`utils/task_intelligence/reminder_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/reminder_policy.py)</small>

Explicit-reminder validation on notes output. No model, store, or provider calls.

Lexical checks may veto or retain review work; they never extract a task. The notes
packet is still the sole producer of task descriptions and cited claims.

**`REMINDER_RULES`** = `'EXPLICIT REMINDER CLAIMS (explicit-reminders-v1)\n- Use this schema in the SAME notes extraction; never add an extracti`

**`_DIRECT`** = `re.compile("^(?:please\\s+)?(?:hey\\s+omi[,!]?\\s+)?(?:remind me\\b|don['’]?t let me forget\\b)", re.I)`


## class `SpeakerEvidence`

Decorators: `dataclass(frozen=True)`

- **`owner`** = `str`
- **`revision`** = `str`

## Functions

### `source_input(conversation: Any) -> dict[str, Any]`

Minimal recorded-clock/identity input for notes and its retry fingerprint.

### `instructions(base: str) -> str`

### `speaker_evidence(segments: Sequence[Any], *, cited_ids: set[str] | None = None) -> SpeakerEvidence`

Only seam to identity. Reuse its decisions; do not infer new identities here.

### `resolve_due(expression: str | None, *, source_at: datetime | None, capture_timezone: str | None) -> TaskDue`

Bounded deterministic grammar; unsupported/ambiguous speech stays unresolved.

ISO dates/times, English month/day (including ordinals), today and tomorrow.
DST folds/gaps require an explicit offset. Past explicit dates are preserved.

### `prepare_reminder(item: Any, *, conversation: Any, extracted_at: datetime, evidence: Callable[[Sequence[Any]], SpeakerEvidence] | None = None) -> Any | None`

Validate an extracted claim and return a precision-safe copy, or decline it.

## Internal functions

### `_unresolved(expression: str, reason: str) -> TaskDue`
