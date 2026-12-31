# `server.inference_auth`

<small>`server/inference_auth.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/inference_auth.py)</small>

Hosted inference authorization and metering.

Every path that calls a hosted model — ``POST /v1/context/infer``,
background context-builder builds, the AI assistant — must go through
:func:`inference_call`. It is the single point that:

1. **authorizes** the call against the plan's monthly inference
   allowance (``inference_quota`` in ``server.entitlements.PLANS``,
   overridable per-deploy via ``INFERENCE_MONTHLY_QUOTA``), and
2. **accounts** it in the shared ``api_usage`` ledger with
   ``source="inference"`` and a lifecycle ``status``
   (``reserved`` → ``ok``/``error``/``rejected``) so usage survives
   crashes and concurrent calls can't silently bypass the quota.

Reservation is insert-then-count: the reserved row is committed before
the model is called, then rows in (reserved, ok, error) are counted
for the period; if the count exceeds the allowance the new row is
flipped to ``rejected`` and the call raises 402. A boundary race can
over-reject (conservative) but can never let a call through once the
allowance is spent. Idempotent retries and worker crashes therefore
can't double-consume or bypass allowance — a crashed call stays
``reserved`` until the period rolls over, and a call that fails after
the model ran consumed its reservation.

**`INFERENCE_SOURCE`** = `'inference'`


## Functions

### `inference_allowance(user: Optional[User]) -> Optional[int]`

Monthly call allowance for the user's plan; ``None`` = unlimited.

The allowance is the plan's ``inference_quota`` entitlement
(``server.entitlements`` is the single source of truth);
``INFERENCE_MONTHLY_QUOTA`` overrides it deployment-wide (-1 =
unlimited).

### `period_start(now: Optional[float] = None) -> float`

Epoch of the first instant of the current UTC calendar month.

### `inference_used(db: Session, user_id: int, since: Optional[float] = None) -> int`

Calls consumed this period — every reservation counts
(``reserved``/``ok``/``error``); only ``rejected`` rows are free.

### `inference_call(db: Session, principal: Union[User, int, None], *, kind: str, model_id: Optional[str] = None) -> Iterator[Dict[str, Any]]`

`@contextmanager`

Authorize + meter one hosted model call.

Yields a mutable ``meter`` dict the caller may fill with
``model_id``/``tokens``/``latency_ms``; fields are reconciled onto
the ledger row when the call finishes. Raises HTTP 402 when the
plan allowance is exhausted.

### `inference_status(db: Session, user: User) -> Dict[str, Any]`

Quota consumption for the current period — the usage surface.

## Internal functions

### `_plan_key(user: Optional[User]) -> str`

### `_row_status_meta(meta: Optional[str]) -> str`

### `_insert_row(db: Session, user_id: int, kind: str, status: str) -> ApiUsage`

### `_finish_row(db: Session, row: ApiUsage, status: str, meter: Dict[str, Any], error: Any = None) -> None`
