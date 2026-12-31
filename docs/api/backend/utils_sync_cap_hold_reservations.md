# `utils.sync.cap_hold_reservations`

<small>`utils/sync/cap_hold_reservations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_hold_reservations.py)</small>

Funded-capacity reservations for cap-held audio handed to batch (lane 6; Subscription ruling 10-19).

Legacy recovery debits the ladder budget synchronously when it transcribes a held piece. A hold handed to
batch admission is debited only when projection commits its usage, so the backlog worker would otherwise
check the next candidate against stale capacity. Each hand-off therefore reserves the hold's units (the
worker's own ``_candidate`` units) until the batch outcome is known:

- projected: projection committed ``transcription_seconds`` atomically with the content ledger, so the
  reservation is dropped. The usage is already visible before the reservation goes, so the two briefly
  both count (conservative, never over-admits); there is never a moment where neither counts;
- failed (every unit terminally quarantined) or abandoned (no intake): released, nothing was debited;
- still pending after ``STALE_SECONDS``: kept and still counted (slow is not lost; a lost job reads as
  abandoned), marked stale once with an error log and ``outcome=stale`` so it is alerted on.

Only reservations made in the current funded period reduce capacity: a previous month's reservation never
shrinks the new month. One document per owner holds a small map; the backlog job lease serializes its
writers, and every write is a read-modify-write transaction.

**`COLLECTION`** = `'stt_cap_hold_reservations'`

**`DOCUMENT`** = `'current'`

**`STALE_SECONDS`** = `6 * 3600`

**`PRUNE_SECONDS`** = `7 * 24 * 3600`

**`MAX_OPEN`** = `1000`

**`OUTCOMES`** = `('projected', 'failed', 'abandoned', 'pruned', 'stale')`

**`CAP_HOLD_RESERVATIONS_RELEASED`** = `Counter('omi_cap_hold_reservations_released_total', 'Cap-hold funded-capacity reservation events by outcome: projected/f`


## class `ReservationBoundExceeded(ValueError)`

A ledger is full of live reservations: the hand-off is deferred, not failed.

``live`` is the entry count after the settle pass and ``settled`` is how many terminal entries that
pass released. ``settled == 0`` means every entry is genuinely live (backpressure); ``settled > 0``
means terminal entries were released and the ledger is still full, which is the deadlock signature.

### `__init__(self, live: int, settled: int) -> None`

## class `_Ledger(NamedTuple)` *(internal)*

- **`units`** = `float`
- **`settled`** = `int`
- **`live`** = `int`

## Functions

### `reserve(uid: str, hold_id: str, *, units: float, period: str, batch_job_id: str, now: float | None = None, firestore_client: Any = None) -> None`

Idempotent per hold: a retried hand-off keeps the first reservation (and its age clock).

### `release_projected(uid: str, hold_id: str, batch_job_id: str) -> None`

Release the matching reservation after the hand-off's projection has been verified.

### `open_units(uid: str, period: str, *, status_reader: StatusReader, now: float | None = None, firestore_client: Any = None) -> float`

Units still reserved in ``period`` after settling every reservation whose batch outcome is known.

Only a terminal batch outcome releases a reservation. A job still pending past ``STALE_SECONDS`` is
slow, not lost (lost jobs read as 'abandoned'), so it keeps counting; it is marked stale once, with an
error log and ``outcome=stale``. Entries from another period stop counting immediately and are pruned
after ``PRUNE_SECONDS``.

### `batch_status(uid: str, batch_job_id: str) -> str`

Read-only batch outcome for a handed-off hold. Unreadable state is 'pending' (keeps the reservation).

## Internal functions

### `_bounded_outcome(outcome: str) -> str`

Label value for CAP_HOLD_RESERVATIONS_RELEASED: a member of OUTCOMES, else 'unknown'.

### `_ref(uid: str, client: Any) -> Any`

### `_entries(data: Any) -> dict[str, dict[str, Any]]`

### `_valid_units(units: object) -> float`

### `_open_ledger(uid: str, period: str, *, status_reader: StatusReader, now: float | None = None, firestore_client: Any = None) -> _Ledger`

Settle known outcomes once and report open units, entries released, and entries still live.

### `_settle(uid: str, settled: dict[str, tuple[str, str]], stale: dict[str, str], stamp: float, client: Any) -> None`
