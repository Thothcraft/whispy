# `memory_review.dart`

<small>`backend/schema/memory_review.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/memory_review.dart)</small>

## class `MemoryReviewItem`

One memory Omi says it learned, as referenced by the daily summary.

Deliberately carries no review verdict: `user_review`/`edited` are read live
from the memory itself (`MemoriesProvider`), so a vote cast on one device is
visible on the other. A reference that has gone stale still renders its
content; only the controls depend on the live row.

### `tryFromBlockItem(Object? value)`

Decode one `memoryReviewCard.items[]` entry. Returns null for anything
without an id or content: an unusable row must not become a blank control.

### `read(String camel, String snake)`

## class `MemoryReviewCardBlock`

The `memoryReviewCard` chat content block.

Built by `backend/utils/memory/learned_today.py`; the block never carries
review state, only identity plus the paraphrase to show.

### `tryFromBlock(Map<String, dynamic> block)`

Fail-soft: an unknown, malformed, or item-less block decodes to null so the
day summary text renders exactly as it did before this block existed.

### `read(String camel, String snake)`
