# `utils.conversations.relevance_content`

<small>`utils/conversations/relevance_content.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_content.py)</small>

Content-kind policy and the shared derived-consumer gate. Duration never discards.

**`MEDIA_NOISE_MODE_ENV`** = `'MEDIA_NOISE_MODE'`

**`FLAG`** = `MEDIA_NOISE_MODE_ENV`

**`MEDIA_SERVE_PERCENT_ENV`** = `'MEDIA_NOISE_MODE_SERVE_PERCENT'`

**`MEDIA_SERVE_DIGESTS_ENV`** = `'MEDIA_NOISE_MODE_SERVE_UID_SHA256S'`

**`OWNER_FLOOR_SECONDS`** = `2.0`

**`WORD_FLOOR`** = `12`

**`BYSTANDER_MIN_SECONDS`** = `10 * 60`


## class `ContentDecision`

Decorators: `dataclass(frozen=True)`

- **`content_kind`** = `ContentKind`
- **`reason`** = `str`
- **`owner_seconds`** = `float | None`
- **`words`** = `int`
- **`signals`** = `tuple[BoundarySignal, ...]`

### `title(self) -> str`

`@property`

## Functions

### `value(row: Any, name: str, default: Any = None) -> Any`

### `owner_speech_seconds(evidence: SpeakerEvidence | None, segments: Sequence[Any]) -> float | None`

Consume producer bands, without re-thresholding probability or legacy is_user.

Missing/partial/stale evidence is unknown, never evidence of owner absence.
A plausible acoustic owner protects its whole cluster against exclusion,
without granting owner attribution. Manual decisions protect only their
explicitly bound segments.

### `classify_content(segments: Sequence[Any], *, started_at: datetime, finished_at: datetime, evidence: SpeakerEvidence | None, screen_rows: Sequence[Mapping[str, Any]] = (), boundaries: Sequence[BoundarySignal] = (), protected: bool = False) -> ContentDecision`

### `exclude_from_derived(uid: str, conversation: Any, *, consumer: str) -> bool`

One check per consumer; both shadow and rollback preserve legacy behavior.

### `noise_hidden_from_home(uid: str, conversation: Any, *, client_supports_discarded: bool = False, user_kept: bool = False) -> bool`

Reuse the existing discard projection only for a client known to support it.

A discard is recoverable in Show discarded/history; absent capability retains
the row's visibility. This never changes the deterministic relevance rules.

## Internal functions

### `_owner_in_call(signals: Sequence[BoundarySignal], start: datetime, end: datetime) -> bool`

### `_protected_from_stored_media(conversation: Any) -> bool`

Current user authority outranks a pre-correction content-kind snapshot.

Reuse P2's segment-scoped roles. A manual excerpt contributes only its own
duration, matching the classifier's owner floor; it never labels siblings.
No evidence IO or classification write belongs on this read boundary.
