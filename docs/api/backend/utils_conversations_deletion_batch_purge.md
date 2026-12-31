# `utils.conversations.deletion_batch_purge`

<small>`utils/conversations/deletion_batch_purge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/deletion_batch_purge.py)</small>

Conversation deletes arm batch-purge obligations; the reconciler dispatches them.

That purge scans every batch-pipeline row the owner has (prod 2026-11-11: a
6k-row owner held the account gate 53 s, a 34k-row owner 366 s), so the delete
request only arms a durable obligation next to its tombstone. Producers never
enqueue: dispatch belongs to this reconciler, which first proves the serving
consumer has the route, then sends each due obligation as a new generation.

It also dispatches accepted-delete erasures (``conversation_erasure_jobs``). One
account's erasures run one at a time behind its gate, so at most
``MAX_ERASURES_PER_ACCOUNT`` of them go out per pass and the rest are spread
over later passes: a 53-delete burst neither fills the queue with gate
waiters nor starves other accounts.

Both kinds run on the conversation-erasure queue, apart from account wipes. A
generation whose task is still in a queue is left to run: redriving it would only
add a duplicate behind it (prod 2026-11-14: a cleanup backlog waited past the
redrive delay and every waiting obligation was queued again).

**`ENQUEUE_RETRY_SECONDS`** = `60`

**`ALERT_AFTER_ATTEMPTS`** = `8`

**`MAX_ERASURES_PER_ACCOUNT`** = `6`

**`ERASURE_SPREAD_SECONDS`** = `60`

**`ERASURE_SCAN_FACTOR`** = `4`


## Functions

### `accepts_conversation_deletes() -> bool`

A busy account gate may accept a delete only where its erasure obligation is dispatched.

### `deferred_batch_purges(uid: str) -> Iterator[None]`

`@contextmanager`

Inside this scope ``record_deletion`` arms an obligation instead of purging inline.

Without task dispatch configured (dev, local, tests) the purge stays inline.

### `reconcile_conversation_batch_purges(limit: int = 50) -> dict[str, int]`

Dispatch due obligations: new deletes, lost tasks, exhausted retries, released holds.

## Internal functions

### `_task_pending(job: str, generation: int, erasure: bool, counts: dict[str, int]) -> bool`

### `_enqueue(job: str, generation: int, erasure: bool) -> None`

### `_dispatch(snapshot: Any, collection: str, counts: dict[str, int]) -> bool`
