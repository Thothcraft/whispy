# `utils.conversations.l1_admission`

<small>`utils/conversations/l1_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/l1_admission.py)</small>

Why a conversation cannot yield a durable memory, or None to extract.

Pure: no IO, no environment read beyond the kill switch, no mutation. The
verdicts mirror the deterministic noise decision the Home row contract already
makes (``utils.conversations.home_step``): a server minimum, a media/noise
content kind, or content the relevance rules settled as content-free. The
presentation-only parts of that contract (processing age, stand-in titles) are
not repeated here.

**`NOISE`** = `'noise'`

**`SHORT_OWNER_SPEECH`** = `'short_owner_speech'`

**`SKIPPED`** = `Counter('omi_memory_l1_skipped_total', 'L1 memory extraction skipped before the model call', ['reason'])`

**`_CURATED_FIELDS`** = `('sync_relevance_user_kept', 'has_photos', 'photos', 'user_title', 'starred', 'folder_user_set')`


## Functions

### `total_word_count(segments: Sequence[Any] | None) -> int`

### `owner_word_count(segments: Sequence[Any] | None) -> int | None`

Words the owner spoke, or None when no owner is positively identified.

None is unknown, never zero: a transcript without owner evidence must not be
read as "the owner said nothing".

### `skip_reason(conversation: Any) -> str | None`

The reason to skip this conversation's L1 call, or None to extract.

### `skip(uid: str, conversation: Any) -> bool`

Count, log and report whether this conversation's L1 call must be skipped.

## Internal functions

### `_field(row: Any, name: str, default: Any = None) -> Any`

### `_value(value: Any) -> Any`

### `_curated(conversation: Any) -> bool`

### `_text(row: Any) -> str`
