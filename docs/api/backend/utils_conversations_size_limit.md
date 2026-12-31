# `utils.conversations.size_limit`

<small>`utils/conversations/size_limit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/size_limit.py)</small>

Shared encoded-document bound for unattended conversation absorption.

**`CONVERSATION_ABSORPTION_BYTE_CAP`** = `800 * 1024`

**`PROJECTED_SIZE_BUCKETS`** = `frozenset({'lt_500k', '500_700k', '700_800k', '800_900k', '900k_1m', 'gt_1m'})`


## Functions

### `projected_size_bucket(size: int) -> str`

Content-free KiB bands; exactly 1 MiB remains in the last non-overflow band.

### `projected_document_bytes(reference: Any, payload: Mapping[str, Any], current: Mapping[str, Any] | None = None) -> int`

Size the stored row after an encoded top-level update, including removals.

Call only after the real write encoder and its projection invalidations.
All absorption patches replace top-level fields; no extra document read.
