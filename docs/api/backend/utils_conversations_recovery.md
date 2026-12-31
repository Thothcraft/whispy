# `utils.conversations.recovery`

<small>`utils/conversations/recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/recovery.py)</small>

Pure helpers shared by the self-heal recovery admission fence and verifier.

No Firestore, model clients, or clock: ``database/conversation_finalization_jobs``
evaluates these inside its outbox transaction, so nothing here may touch those.
The one project import, ``home_titles.is_fallback_title``, is pure policy with
no side effects. Firestore document dicts and ``Structured`` models go through
the same definitions so admission and verification cannot drift.

**`RECOVERY_MAX_AUDIO_FILE_IDS`** = `256`

**`RECOVERY_QUIET_MINIMUM_MAX_WORDS`** = `12`

**`_RICH_STRUCTURED_FIELDS`** = `('overview', 'sections', 'action_items', 'events')`

**`_PROTECTED_STRUCTURED_TEXT_FIELDS`** = `('title', 'overview', 'gist')`

**`_PROTECTED_STRUCTURED_LIST_FIELDS`** = `('sections', 'action_items', 'events')`

**`TERMINAL_NO_DERIVED_EFFECTS_FIELD`** = `'terminal_no_derived_effects'`

**`_RECOVERY_SKIP_RULES`** = `frozenset({'empty_transcript', 'filler_only', 'mic_check', 'no_content_words'})`


## class `RecoveryStructureUnavailableError(RuntimeError)`

SERVER_RECOVERY kept a row but produced only the deterministic minimum.

Raised before persistence so the row keeps its in-progress content and
lifecycle status untouched; the durable finalization workflow owns the
terminal disposition through its existing dead-letter path.

## Functions

### `recovery_minimum_terminal_enabled() -> bool`

Kill switch for ending a recovery whose enrichment returned only a minimum.

### `recovery_empty_structure_minimum_enabled() -> bool`

Kill switch (on unless set off) for completing a keep verdict whose enrichment returned nothing.

### `recovery_transcript_word_count(conversation: Any) -> int`

Count decoded transcript words without logging or retaining transcript text.

### `recovery_transcript_below_content_floor(conversation: Any) -> bool`

Whether a non-empty recovery transcript is short enough for a quiet minimum.

This never discards. The existing deterministic relevance rules run first
and remain the only path that may discard; short contentful speech is kept
with a minimum title rather than requiring an enriched summary.

### `recovery_terminal_minimum_output(conversation: Any) -> bool`

Whether recovery durably kept a non-empty terminal minimum title.

### `recovery_rule_discard(decision: Any) -> bool`

Only the original content-free rule ids may skip paid recovery notes.

Deterministic outage decisions and future rule ids are not admission proof.

### `structured_is_rich(structured: Any) -> bool`

Whether the structured payload holds model-enriched content.

The deterministic minimum keeps every rich field empty, so any non-empty
one proves enrichment ran. A recovery attempt that would persist only the
minimum must be refused: completing the job on it would hide the failure.

### `stored_structure_is_replaceable(structured: Any) -> bool`

Whether recovery may replace this stored structure with the deterministic minimum.

No content and no real title. A placeholder label ("Discussion notes") is not
a title, so a row that only carries one is still replaceable; a
``server_minimum`` stand-in is provisional by definition (2026-11-16
incident). One owner for the rule: the recovery guard and the
post-enrichment eligibility both call this.

### `verified_recovery_discard(discarded: Any, decision: Any) -> bool`

An explicit recovery relevance discard is a valid terminal outcome.

The processor stores the decision before completing the job. Requiring its
trigger and verdict prevents an old discard flag or a title-only minimum
from passing the self-heal verifier without enrichment.

### `structured_has_protected_content(structured: Any, user_title: Any = None) -> bool`

Whether regenerating the row could overwrite content worth keeping.

Admission and discard-commit predicate: unlike ``structured_is_rich`` (which verifies new
enrichment actually landed), a real ``title`` — set by the user or by an
earlier successful pass — and the user-authored ``user_title`` field each
make the row ineligible even with no notes, so recovery never clobbers a
useful title for a deterministic-minimum replacement. A placeholder label
("Discussion notes") is not a real title and protects nothing (2026-11-16
incident).

### `recovery_batch_audio_pending(conversation: Any) -> bool`

A batch-owned capture with retained audio still owes its batch transcript.

Its live transcript is only a preview, so a content-free preview proves
nothing about the audio; a discard would drop the batch obligation.

### `raw_transcript_bytes(conversation: Mapping[str, Any]) -> int`

Byte length of the raw encoded transcript field, never its text.

``transcript_segments`` may be a compressed/encoded blob or a decoded
segment list. The byte count is a content fingerprint the follow-up tick
compares after completion without ever logging transcript text.

### `recovery_audio_file_ids(conversation: Mapping[str, Any]) -> list[str] | None`

Sorted durable audio-file ids, or ``None`` when the row cannot be tracked.

The verification fingerprint must describe every stored file: an oversized
list, a non-mapping entry, or a missing/blank id all refuse rather than
silently narrowing the set the follow-up tick preserves.

## Internal functions

### `_field(structured: Any, name: str) -> Any`

### `_real_title(value: str) -> bool`

Exactly the stored fallback labels and Home's wait label are not titles.
