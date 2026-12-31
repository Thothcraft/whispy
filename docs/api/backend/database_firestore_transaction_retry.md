# `database.firestore_transaction_retry`

<small>`database/firestore_transaction_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_transaction_retry.py)</small>

Bounded outer retries for Firestore transaction contention.

The Firestore SDK retries ``Aborted`` errors raised by commit, but not errors
raised while the decorated transaction body performs reads.  A fresh outer
transaction is therefore required for read-time contention.  Keep this helper
narrow: ambiguous commit outcomes and unrelated provider failures must not be
replayed.

Attempts are bounded twice.  ``max_attempts`` bounds the chain count for every
caller.  A caller that owns a wall-clock budget — the sync handler's request
budget, a batch projection claim's lease — additionally scopes a deadline, and
a retry (attempt 2 onward) starts only while the remaining budget covers a
reserve derived from the last attempt's observed duration, so total retry wall
time stays at ``deadline + one in-flight attempt`` at worst.  The deadline
never refuses the first attempt: a caller that reached the transaction always
gets one try, so scoping a deadline can only remove retries, never the attempt
itself.  Expired-transaction retirements count as contention here (an expired
chain is atomic and wrote nothing, exactly like an aborted one), but only
under those bounds; with no deadline in scope they keep the three-fresh-chain
ceiling of the inner ``run_transactional`` default.

**`T`** = `TypeVar('T')`

**`DEFAULT_MAX_ATTEMPTS`** = `5`

**`_INITIAL_MAX_DELAY_SECONDS`** = `0.2`

**`_MAX_DELAY_SECONDS`** = `1.0`

**`FIRESTORE_TRANSACTION_CHAIN_SECONDS`** = `270.0`

**`RETRY_RESERVE_FACTOR`** = `1.5`

**`RETRY_RESERVE_FLOOR_SECONDS`** = `30.0`

**`_EXPIRED_CHAIN_CEILING_WITHOUT_DEADLINE`** = `3`

**`_EXPIRED_TRANSACTION_MARKER`** = `'transaction has expired'`


## class `FirestoreContentionExhausted(RuntimeError)`

Raised after every bounded transaction-contention attempt is used.

``reason`` is the closed outcome token ``attempts_exhausted`` or
``deadline_exhausted``; callers log it, never the message.

### `__init__(self, message: str, *, reason: str = 'attempts_exhausted') -> None`

## Functions

### `is_expired_transaction(error: BaseException) -> bool`

True when ``error`` itself (not its causes) reports a retired transaction chain.

### `transaction_retry_deadline_scope(deadline: float | None) -> Iterator[None]`

`@contextmanager`

Bound nested Firestore transaction retries to ``deadline`` (monotonic seconds).

``run_blocking`` copies ContextVars into executor leaves, so a caller that
owns a wall-clock budget scopes it once here and every nested
``run_with_transaction_contention_retry`` inherits it; ``None`` restores
the default attempt-only bound.  Scopes nest by token, and a ``None``
scope inside a bounded one opts a subregion back out.

A caller may enter this scope in one Context and exit it in another: the
batch projection follow-up enters its advisory claim in one
``run_blocking`` leaf and releases it in a later leaf, and each leaf runs
in its own context copy.  The exit context never observed this scope's
``set`` — the scoped value lived and died with the entry context — so a
token mismatch leaves nothing to undo and must not raise.

### `equal_jitter_delay(attempt: int, random_value: Callable[[], float] = random.random) -> float`

Equal-jitter delay for one failed attempt. ``attempt`` is 1-based.

Two delays at the default schedule stay under half a second, so a
three-attempt caller finishes well inside a few seconds.

### `run_with_transaction_contention_retry(transaction_factory: Callable[[], Any], operation: Callable[[Any], T], *, operation_name: str, max_attempts: int = DEFAULT_MAX_ATTEMPTS, deadline: float | None = None, sleep: Callable[[float], None] = time.sleep, random_value: Callable[[], float] = random.random, monotonic: Callable[[], float] = time.monotonic) -> T`

Run a decorated Firestore transaction with bounded equal-jitter retry.

A new transaction is created for every outer attempt.  Only explicit
``Aborted`` contention — including the SDK's exhausted-attempt wrapper —
and expired-transaction retirements are replayed.  Firestore aborts and
expiries are atomic, so callers must keep all writes and idempotency
checks inside ``operation``.  When this helper nests ``run_transactional``,
the outer layer owns every attempt: the inner call runs with
``attempts=1`` so a single budget bounds the whole chain count.

``deadline`` (monotonic seconds; the ambient ``transaction_retry_deadline_scope``
applies when the parameter is ``None``) adds a wall-clock bound.  The first
attempt is never gated — a caller that reached the transaction always gets
one try, so a deadline scope can only remove retries, never make the call
worse than running the transaction once.  Each retry (attempt 2 onward)
starts only while the remaining budget covers
``max(last attempt's observed duration × RETRY_RESERVE_FACTOR,
RETRY_RESERVE_FLOOR_SECONDS)``, and a post-failure jitter sleep never runs
past the deadline.  When the reserve does not fit, the loop stops with
``FirestoreContentionExhausted(reason='deadline_exhausted')``.  The
accepted bound is ``deadline + one in-flight attempt``: an attempt that
already started cannot be stopped, and Firestore retires any chain at
270 s; callers keep a post-transaction margin (the sync handler's 120 s)
to absorb that tail.  Callers without a deadline keep the attempt-only
bound — expiry at three fresh chains, Aborted at ``max_attempts``.

## Internal functions

### `_is_expired_transaction(error: BaseException) -> bool`

### `_is_transaction_contention(error: BaseException) -> bool`
