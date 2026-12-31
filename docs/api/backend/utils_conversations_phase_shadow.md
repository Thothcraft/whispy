# `utils.conversations.phase_shadow`

<small>`utils/conversations/phase_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/phase_shadow.py)</small>

Best-effort observation of existing read verdicts. Never changes a reader's result.

Boolean projections are deliberately independent of lane, age and reader-specific
policy gates. Disagreements include those gates as well as contradictory legacy
state. Samples count reads, not distinct recordings; nested readers can each emit.

**`READERS`** = `frozenset({'home_visibility', 'settling_hold', 'episode_member', 'processing_attention', 'summary_repair', 'batch_admiss`

**`VISIBLE`** = `frozenset({C.COMPLETE, C.SETTLED, C.DEAD_LETTER, C.FAILED})`

**`WAITING`** = `frozenset({C.SEALED, C.PROCESSING, C.TRANSCRIBED})`

**`SHADOW`** = `reuse_or_create(Counter, 'omi_phase_shadow_total', 'Legacy reader verdict agreement with derived phase', ['reader', 'der`

**`ERRORS`** = `reuse_or_create(Counter, 'omi_phase_shadow_errors_total', 'Shadow observation failures; legacy result preserved', ['read`

**`AGE`** = `reuse_or_create(Histogram, 'omi_phase_age_seconds', 'Observed legacy lifecycle or summary-debt age, sampled at readers',`

**`F`** = `TypeVar('F', bound=Callable[..., Any])`


## Functions

### `phase_entered_at(row: Mapping[str, Any], phase: C | E) -> float | None`

Use existing event timestamps only; never created_at as a guessed seal clock.

No seal timestamp is persisted today, so sealed dwell is unavailable. For
transcribed rows summary_first_pending_at measures summary-debt age, not
an exact transcript-entry time (debt may predate or follow transcription).
processing_admitted_at measures processing, including waiting for batch; a
queued-only row uses summary_first_pending_at when available. No new reads.

### `observe(reader: str, doc: Mapping[str, Any] | None, verdict: bool, *, episode: Mapping[str, Any] | None = None, now: float | None = None) -> None`

All shadow work, including the kill switch and metric errors, is fenced here.

### `compare(reader: str, *, accepts: Callable[[Any], bool] = bool) -> Callable[[F], F]`

Observe every early return without editing the legacy predicate.

## Internal functions

### `_timestamp(value: Any) -> float | None`
