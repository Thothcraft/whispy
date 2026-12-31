# `database.dream_turns`

<small>`database/dream_turns.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_turns.py)</small>

Transactional minute headroom and per-turn receipts under the owner lease.

Minute shards remain the local tokens-per-minute backstop. Dollar headroom is
the per-user daily cap, and only moves when an attempt has a real rate-card
price. Unpriced attempts do not post a zero charge.

**`HEADROOM_SHARDS`** = `64`


## Functions

### `headroom_ref(database, shard)`

### `headroom_quota(tokens_per_minute, shard)`

Integer shard quotas sum exactly to the configured minute ceiling.

### `reserve(uid, run_id, tokens, caps, *, cost_micro_usd = None, now = None, firestore_client = None)`

### `settle(uid, run_id, turn, *, firestore_client = None)`

## Internal functions

### `_held_usd(lease)`
