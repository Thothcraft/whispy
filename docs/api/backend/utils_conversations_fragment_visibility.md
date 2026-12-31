# `utils.conversations.fragment_visibility`

<small>`utils/conversations/fragment_visibility.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/fragment_visibility.py)</small>

Which sync review fragments intake stores as discarded.

Sync keeps short filler speech as a durable, reviewable record so a later
chunk can promote the complete recording; intake stores it ``discarded=True``
and every reader trusts that stored flag.  Rows written before intake did so
are rewritten by ``scripts/conversation_relevance_backfill.py``.

This predicate deliberately uses only server-owned metadata.  It never
decodes transcript text, and it never treats duration by itself as evidence
that a recording is low signal.  The content verdict itself belongs to the
relevance step (``utils/conversations/relevance.py``).

**`BATCH_RECORD_OWNERS`** = `frozenset({'batch_live_v1', 'batch_sync_v1'})`

**`SETTLING_ROW_MAX_SECONDS`** = `60`

**`SETTLING_MAX_HOLD_SECONDS`** = `2 * 60 * 60`

**`SETTLING_FIELDS`** = `('summary_blocked_reason', 'record_lane_owner', 'record_projection_revision', 'record_upload_failed', 'record_audio_part`

**`_RULE_DISCARD_REASONS`** = `frozenset({'no_content_words', 'filler_only', 'mic_check', 'empty_transcript'})`


## Functions

### `is_user_curated(data: Mapping[str, Any]) -> bool`

Whether a user action (or a live owner) protects this row from any relevance discard.

Only user actions count. A generated summary is not evidence that anyone
cares: the pipeline writes one for whatever it processes.

### `is_relevance_discarded(data: Mapping[str, Any]) -> bool`

Final visibility verdict; sync_relevance is only intake's keep/review hint.

A restore outranks an older assessment. The stored discarded flag also
covers explicit discards without a relevance receipt.

### `is_rule_discard_decision(decision: Any) -> bool`

Whether ``relevance_decision`` records a deterministic-rule discard.

### `superseded_intake_discard(data: Mapping[str, Any], content_changed: bool) -> bool`

Meaningful appended speech supersedes an automatic verdict on older text.

Called only by the atomic intake writer after it constructs a new content
revision. Transport replays and content still needing fragment review retain
the previous model assessment.
Deterministic rule receipts keep their existing occasion-deferral behavior.

### `is_automatic_discard(data: Mapping[str, Any]) -> bool`

Whether a stored discard is only the pipeline's verdict, never the user's.

An explicit discard writes ``sync_relevance_user_kept=False`` (or carries no
relevance receipt at all); a restore marks the row curated. Either one
leaves the discard to the user.

### `is_completed_rule_discard(data: Mapping[str, Any] | None) -> bool`

Whether ``data`` is a finished, uncurated row the rules already discarded.

Rows written while live ownership or sharing counted as curation carry the
stored ``rule``/``discard`` decision but kept ``discarded=False``. Readers
treat that decision as the durable verdict: the conversation is hidden
until a user restores it, and ``prepare_conversation_for_read`` projects
the effective flag onto the read copy without rewriting storage.

### `is_low_signal_sync_fragment(data: Mapping[str, Any] | None) -> bool`

Whether ``data`` is an uncurated completed sync review fragment.

### `is_completed_below_floor(data: Mapping[str, Any]) -> bool`

A settled content verdict has no expiry; curation still releases it.

### `held_for_notes(data: Mapping[str, Any], *, now: float | None = None) -> bool`

A kept legacy sync piece whose notes wait on its quiet hold or its open live bridge.

The only content evidence is intake's: ``keep`` (the deterministic rules did
not classify it as filler) and ``has_content``; no transcript is decoded. Discarded, blocked, below-floor, already-summarized and v3-layer
rows never qualify: a stale bridge field outlives a standalone run.
The wait counts from the last content arrival and ends with the settling
bound, so a lost obligation cannot keep a row processing.

### `is_settling_fragment(data: Mapping[str, Any], *, now: float | None = None, show_held: bool = False) -> bool`

`@phase_shadow.compare('settling_hold')`

Hold minimum/floor rows across capture lanes, without discarding speech.

Batch-owned short provisional rows retain their existing hold too. User
curation releases every hold. Only unsettled rows expire after two hours;
a completed below-floor verdict stays off Home permanently. ``show_held``
(the legacy Home list of a non-v3 owner) shows a kept piece held for notes
as processing: a growing piece's ``finished_at`` keeps moving and would
otherwise hide it for as long as the capture lasts.

## Internal functions

### `_value(value: Any) -> Any`

Return enum values without importing model modules into read paths.

### `_epoch(value: Any) -> float | None`
