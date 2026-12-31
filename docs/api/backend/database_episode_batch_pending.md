# `database.episode_batch_pending`

<small>`database/episode_batch_pending.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_batch_pending.py)</small>

Stamp a batch member's deadline in the membership transaction, once only.

## Functions

### `audio_finalized(row)`

The audio close owns the member once it is closed or its end is committed.

A late admission attach must never place a capture after this point: the
close-time window is final, and its provisional one-second bounds are stale.

### `matches_closed_audio(row, start, end)`

Compare the same microsecond-normalized archive clock used at admission.

### `read_patch(transaction, client, uid, cid, pending_at, deadline_floor = None)`
