# `utils.batch_pipeline.admission`

<small>`utils/batch_pipeline/admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/admission.py)</small>

Backend-only spend policy RPC. GPU images must not import Redis/provider code.

**`AUTHORIZE_SECONDS`** = `4.0`

**`MAX_AUTHORIZE_SECONDS`** = `8.0`


## Functions

### `admitted_as_byok(job: object) -> bool`

Admission decides funding once (contract (c)): a BYOK unit is never re-held at GPU dispatch.

The dispatch re-check runs without the user's keys or BYOK consent, so for a BYOK owner it
would hold the unit on every lease. Only the admission-time policy snapshot can say BYOK;
a missing or malformed policy keeps today's re-check (fail closed).

### `deadline_seconds(requested: str | float | None) -> float`

One call's deadline: the worker's advertised budget clamped to [AUTHORIZE_SECONDS, MAX_AUTHORIZE_SECONDS].

### `batch_admission(job: dict, seconds: float, provider: str, *, path: DispatchPath) -> tuple[bool, str]`

Spend gate with its bounded DispatchReason surfaced for the durable per-unit record.

### `async authorize(store, leases: list[dict], *, now: float | None = None, budget: str | float | None = None) -> dict`

Return completed decisions within the call's deadline; unfinished work never gets an allow.

Keep leases serial: fresh funding/fair-use is check-then-act, not an atomic
reservation. Parallel evaluation would widen the existing overshoot risk.
Cancelling an executor await cannot stop an in-flight Redis/Firestore RPC
(including transaction retries/commit). It can finish conservatively, but
cannot schedule another stage or mutate this receipt after the deadline.
