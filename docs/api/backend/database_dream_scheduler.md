# `database.dream_scheduler`

<small>`database/dream_scheduler.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_scheduler.py)</small>

Durable due-work queue: bootstrap discovery is independent from admission.

**`EPOCH`** = `datetime(1970, 1, 1, tzinfo=timezone.utc)`

**`DISCOVERY_TRANSACTION_ROWS`** = `100`

**`DISCOVERY_BUDGET_SECONDS`** = `120.0`

**`PAYOFF_AGING`** = `timedelta(days=30)`

**`PAYOFF_HEAVY_BONUS`** = `0`

**`PAYOFF_AGING_FLOOR`** = `300`

**`PAYOFF_RANKED`** = `1000`


## Functions

### `priority(row, now, *, weight = 1)`

### `owner_hunt_interval(uid, state)`

Today's hunt interval, backed off by the owner's dry-hunt streak when the lever serves them.

### `due_time(state, now, uid = None)`

### `candidate_page(*, after = None, limit = 499, transaction = None, firestore_client = None)`

### `discover(database, now, *, pages = 20, budget_seconds = DISCOVERY_BUDGET_SECONDS)`

10,000 owners/hour on bootstrap, without waiting for any session to finish.

Dirty writes enqueue immediately; this rotating scan supplies never-dirty
owners and repairs missing queue rows. Future hunts remain in the queue.

Each page commits in ``DISCOVERY_TRANSACTION_ROWS`` chunks so a fully
eligible page stays well inside the 3 s RPC deadlines; the cursor advances
only with a page's final chunk, so a failed or budget-stopped page re-scans
from its start next sweep. Chunk commits are idempotent under that replay:
the transactional ``dream_due`` read skips owners a concurrent dirty write
already enqueued, and dirty writes overwrite ``due_at`` after us anyway.
The scan also stops once ``budget_seconds`` of wall time is spent, keeping
discovery from eating the drain's pass budget.

### `payoff_order(rows, now, *, firestore_client = None)`

Rank due (uid, due_at) rows: aged owners first, then recent yield and material.

Reads one dream_users doc per ranked owner (at most PAYOFF_RANKED, in
DISCOVERY_TRANSACTION_ROWS bulk gets). Keep the oldest PAYOFF_AGING_FLOOR
rows, then sample evenly through the rest, including the newest due row.
Unsampled owners keep due order after the ranked window, except that
the aging guard always precedes payoff-ranked owners across the whole queue.

### `remove_due(uid, *, firestore_client = None)`

Drop an ineligible scheduler row, retaining owner state and dirty work.

Discovery recreates the row if the owner becomes eligible again.

### `candidates(*, limit = 5000, now = None, firestore_client = None, with_due = False)`

### `required_retry_page(*, limit = 4990, firestore_client = None)`

Independent rotating owner inventory for owed intake, never paid-gated.

Reuse the projected, indexed Dream discovery query. Its own cursor is
committed only through the completed prefix, so a pass deadline cannot
skip unvisited owners. No new queue, job or Scheduler is involved.

### `finish_required_retry_page(before, after, *, firestore_client = None)`

## Internal functions

### `_fallback_reason(error: BaseException) -> str`

### `_record_discovery_degrade(to_mode: str, reason: str) -> None`

### `_parked(uid, state)`

Idle-skip serve owners with no pending score wait for mark_dirty, not a timed hunt.

Fails open: any doubt (lever error, a score, an unreadable state) enqueues as before.

### `_backlog_owed(uid)`
