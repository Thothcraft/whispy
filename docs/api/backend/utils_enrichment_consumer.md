# `utils.enrichment.consumer`

<small>`utils/enrichment/consumer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/consumer.py)</small>

``QueueConsumer`` for ``OutboxKind.ENRICHMENT`` (contract (a)), served at ``POST /v2/enrichment/run``.

Mirrors ``utils.enrichment.outbox.run`` outcome for outcome, with every settlement going through the
``Outbox`` calls instead of in-line CAS writes:

| ``run`` status | Result | row write (by ``run_push``'s settle, or the consumer where kind-specific) |
|---|---|---|
| processed | DONE processed | ``ack``: retire, dormant receipt (``record_summary``) or re-arm on a newer version |
| superseded, no revision | DISCARDED superseded | ``ack`` (same finish rules) |
| superseded, retry revision | STALE superseded | consumer: ``repair`` re-arms with the repair fence |
| deferred (live target, missing) | DEFERRED not_due | ``defer`` at +120s |
| redirected | STALE redirected | consumer: ``custody.transfer_redirect`` moved the obligation |
| blocked (empty budget spent) | STALE empty_output_blocked | consumer: ``record_empty_failure`` retired it |
| v3 custody conflict | DEFERRED / DISCARDED v3_custody_conflict | ``defer`` twice, then ``ack`` holds the row |
| callback pending / empty output | RETRY callback_pending | ``release``: 409, the queue retry claims again |
| transient Firestore / gateway fault | RETRY dependency_warming | ``release``: 409, the queue retry claims again |

A consumer-side write leaves nothing for ``run_push`` to settle, so it reports STALE: this delivery no
longer owns a lease. Every lease heartbeats (120s lease, 30s beat), so a long summary never outlives it, up
to a 1500s hold cap after which a hung callback's lease lapses for the sweep to re-wake.

**`_TRANSIENT_HTTP_STATUSES`** = `frozenset({429, 500, 502, 503, 504})`


## class `EnrichmentConsumer`

- **`kind`** = `ClassVar[OutboxKind]`
- **`role`** = `ClassVar[Role]`
- **`lease_seconds`** = `ClassVar[float]`
- **`heartbeat_seconds`** = `ClassVar[float]`
- **`max_hold_seconds`** = `ClassVar[float]`

### `__init__(self, outbox: Any = None, process: Callable[[str, str, str], Any] | None = None)`

### `process(self, claim: Claim, heartbeat: Callable[[], bool]) -> Result`

**Internal methods**

### `_callback(self) -> Callable[[str, str, str], Any]`

### `_deliver(self, claim: Claim, heartbeat: Callable[[], bool]) -> Result`

## Internal functions

### `_transient_dependency(error: BaseException) -> bool`

A Firestore or LLM-gateway transport fault (typed, never message text), anywhere in the cause chain.

Prod 11-03: Firestore ``Aborted`` on the conversation claim and gateway embedding 503s/read timeouts
answered 500. A 500 keeps the 120s lease, so the queue's own retry is consumed as BUSY and the
obligation waits for the maintenance sweep; a 409 releases the lease and the retry claims again.

### `_fenced_redirect(uid: str, conversation_id: str) -> tuple[str, str | None]`

How a fenced run with custody settles: ('superseded', None), ('transfer', canonical) or ('defer', None).

Mirrors the callback's entry rule: a row a merge redirected moves its custody to the canonical conversation,
and a redirect that cannot be resolved (broken topology, a failed read) keeps the row deferred, never retired.
A live row or a plain user deletion stays superseded.

### `_cause(error: BaseException) -> str`

### `_callback_pending(cause: str, now: float) -> Result`

Every callback_pending 409 names its cause: one reason covers four different waits.

### `_beating(heartbeat: Callable[[], bool], seconds: float, context: dict[str, Any] | None) -> Iterator[threading.Event]`

`@contextmanager`

Renew the lease until the block exits; ``lost`` is set when a renewal is refused.

Renewal stops after ``max_hold_seconds``: a callback hung on a dependency then lets its lease lapse, so the
maintenance sweep fences it and re-wakes the row, instead of heartbeating one obligation forever. A callback
that finishes before the lease lapses still settles normally.
