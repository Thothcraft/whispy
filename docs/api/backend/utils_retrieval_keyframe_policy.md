# `utils.retrieval.keyframe_policy`

<small>`utils/retrieval/keyframe_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/keyframe_policy.py)</small>

Deterministic metadata-only selection for one conversation keyframe.

Capture/storage adapters supply candidates after applying their local Rewind
exclusion policy. This boundary never receives pixels; the upload boundary
decodes, strips metadata, and enforces the dimensions/egress budget. Here we
choose a stable winner and declare conversation-lifetime retention.

**`_SENSITIVE_SURFACE_MARKERS`** = `('1password', 'bitwarden', 'keychain', 'password', 'private browsing', 'incognito', 'secret', 'security code', 'authenti`


## class `KeyframeCandidate`

Decorators: `dataclass(frozen=True)`

- **`frame_id`** = `str`
- **`captured_at`** = `datetime`
- **`app_name`** = `str`
- **`window_title`** = `str`
- **`content_hash`** = `str`
- **`excluded`** = `bool`
- **`capture_complete`** = `bool`

## class `ConversationKeyframe`

Decorators: `dataclass(frozen=True)`

- **`frame_id`** = `str`
- **`captured_at`** = `datetime`
- **`content_hash`** = `str`
- **`retention_class`** = `str`
- **`expires_at`** = `None`

## Functions

### `select_conversation_keyframe(candidates: Iterable[KeyframeCandidate]) -> ConversationKeyframe | None`

Choose one complete, non-excluded candidate with deterministic ties.

The latest eligible frame is used because it best represents the completed
conversation.  The lexical frame id tie-breaker makes retries idempotent
when two captures have the same timestamp.

## Internal functions

### `_sensitive(candidate: KeyframeCandidate) -> bool`

### `_utc(value: datetime) -> datetime`
