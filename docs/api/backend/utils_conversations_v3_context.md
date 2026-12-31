# `utils.conversations.v3.context`

<small>`utils/conversations/v3/context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/context.py)</small>

Bounded account background. It never supplies transcript or identity evidence.

**`SUMMARY_TOKENS`** = `2000`

**`OUTLINE_TOKENS`** = `320`

**`CONTEXT_VERSION`** = `'v3-personal-context-1'`


## Functions

### `summary(uid, conversation, language, tz)`

### `outline_sources(uid, groups)`

One second and at most 53 documents per reconcile, no queued work.

### `outline_block(group, sources, prior = ())`

### `context_zone(profile)`

### `cache_key(group, messages)`
