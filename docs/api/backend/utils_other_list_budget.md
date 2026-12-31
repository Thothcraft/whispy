# `utils.other.list_budget`

<small>`utils/other/list_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/list_budget.py)</small>

Request-scoped budget for bounded list GET reads.

GET /v1/action-items, GET /v1/conversations, and GET /v3/memories can each
drive aggregate Firestore work that outlives the edge request budget
(``HTTP_GET_TIMEOUT``, 30s in prod) and come back as a bare middleware 504
(#11831). A :class:`ListReadBudget` is created once per request at the route
and threaded through the route's read path. It owns:

* a monotonic wall-clock deadline derived from the request start (leaving
  headroom under the middleware cutoff for response serialization),
* a remaining document allowance charged with every row that actually
  crosses the wire (including rows a Firestore ``offset()`` skips and rows a
  scan walks past without emitting),
* aggregate counters for telemetry (route, documents scanned, elapsed), and
* a typed exhaustion outcome (:class:`ListReadBudgetExhausted`).

Route adapters keep their query/pagination semantics; this module never
builds queries or response shapes. Exhaustion must map to the route's
explicit truncated outcome (``X-Omi-List-Truncated`` response header, plus
the optional ``truncated`` field on ``ActionItemsResponse``) — never to a
silent partial page that looks complete, and never to a catch-all handler
for unrelated exceptions. Only deadline exceptions raised by calls that were
given a budget-derived timeout are converted here; every other error keeps
its existing status.

**`OMI_LIST_TRUNCATED_HEADER`** = `'X-Omi-List-Truncated'`

**`OMI_LIST_TRUNCATED_VALUE`** = `'true'`

**`REQUEST_STARTED_MONOTONIC_STATE_KEY`** = `'omi_request_started_monotonic'`

**`LIST_READ_SERIALIZATION_HEADROOM_SECONDS`** = `6.0`

**`LIST_READ_DEFAULT_BUDGET_SECONDS`** = `24.0`

**`LIST_READ_DEFAULT_MAX_DOCUMENTS`** = `25000`

**`LIST_READ_MIN_RPC_SECONDS`** = `0.05`

**`_STREAM_RETRY_UNSET`** = `object()`


## class `ListReadBudgetExhausted(Exception)`

The request's list-read budget ran out; the read must return truncated.

Distinct from every other exception on purpose: only deadline exceptions
raised by RPCs that were given a budget-derived timeout (and document
allowances charged here) produce it. Firestore/auth/validation failures
never become truncation.

### `__init__(self, reason: BudgetExhaustionReason)`

## class `ListReadBudget`

One request's wall-clock and document allowance for list reads.

### `__init__(self, *, deadline_monotonic: float, max_documents: int = LIST_READ_DEFAULT_MAX_DOCUMENTS, route: str = '', clock: Callable[[], float] = time.monotonic, started_monotonic: Optional[float] = None, strict_documents: bool = False) -> None`

### `for_request(cls, request: Any, *, route: str, seconds: Optional[float] = None, max_documents: Optional[int] = None, owner_uid: Optional[str] = None, context: Any = None, clock: Callable[[], float] = time.monotonic) -> 'ListReadBudget'`

`@classmethod`

Build the route's budget from the middleware-stamped request start.

### `truncated(self) -> bool`

`@property`

True once any charge or deadline check exhausted this budget.

### `exhaustion_reason(self) -> Optional[BudgetExhaustionReason]`

`@property`

### `remaining_seconds(self) -> float`

`@property`

### `remaining_documents(self) -> int`

`@property`

### `max_documents(self) -> int`

`@property`

### `mark_exhausted(self, reason: BudgetExhaustionReason) -> None`

Flag truncation without raising; partial results still ship.

### `check(self) -> None`

Raise :class:`ListReadBudgetExhausted` if the budget is spent.

### `charge(self, documents: int = 1) -> None`

Charge rows that crossed the wire (emitted, suppressed, or skipped).

### `rpc_timeout(self) -> float`

Per-RPC timeout so a blocked call surfaces at the internal deadline.

The middleware's hard cutoff stays the outer bound; this value makes
the Firestore client itself raise ``DeadlineExceeded`` a headroom
before that, which callers map to the truncated outcome.

### `observe(self, outcome: str) -> None`

Record route, documents scanned, and elapsed for this read.

Labels carry only the route and outcome — never uid, query, payload,
or raw URL fragments.

## Functions

### `indexed_list_reads_enabled() -> bool`

Dark rollout of index-gated memory and slim conversation list reads.

### `canonical_demand_window_enabled() -> bool`

Size raw canonical reads to page demand without changing candidate policy.

### `canonical_scan_window_size(demand: int, raw_chunk: int, *, indexed: bool, filtered: bool = False) -> int`

Keep indexed batching unchanged; remove only surplus raw candidates.

### `resolve_list_read_budget_seconds() -> float`

Internal read deadline for one list request.

``OMI_LIST_READ_BUDGET_SECONDS`` wins outright (tests and operators).
Otherwise derive from the middleware's GET cutoff minus the serialization
headroom, capped at the default.

### `resolve_list_read_max_documents(*, owner_uid: Optional[str] = None, context: Any = None) -> int`

Single injectable document-limit authority for request budgets.

API routes supply the authenticated owner and authorization context, never
a client header/query identity. A future api_max_reads_per_request entitlement
belongs here; no plan lookup or extra read is performed today. Existing env
overrides and the 25,000-document fallback keep their released semantics.

### `list_read_budget_for_request(request: Any, *, route: str, seconds: Optional[float] = None, max_documents: Optional[int] = None, owner_uid: Optional[str] = None, context: Any = None, clock: Callable[[], float] = time.monotonic) -> ListReadBudget`

Route-facing factory: the one budget shared by a list GET's reads.

### `budgeted_stream_list(query: Any, budget: Optional[ListReadBudget]) -> List[Any]`

Materialize ``query.stream()`` under the budget.

With a budget the stream gets the derived per-RPC timeout, its documents
are charged, and a deadline exception from that call becomes the typed
exhaustion. Without a budget the call is unchanged (legacy callers and
pre-budget test fakes).

### `budgeted_get_all(client: Any, refs: Iterable[Any], budget: Optional[ListReadBudget]) -> List[Any]`

Materialize ``client.get_all(refs)`` under the budget.

### `budgeted_document_get(reference: Any, budget: Optional[ListReadBudget], *, transaction: Any = None) -> Any`

``reference.get()`` under the budget.

### `budgeted_stream_iter(query: Any, budget: Optional[ListReadBudget], *, retry: Any = _STREAM_RETRY_UNSET) -> Iterable[Any]`

Iterate ``query.stream()`` lazily under the budget, charging per row.

Unlike :func:`budgeted_stream_list` the rows fetched before exhaustion are
still yielded to the caller, so a page cut mid-stream can keep its honest
prefix. Deadline exceptions from the budget-derived RPC timeout become the
typed exhaustion after the partial rows have been produced.

``retry`` is forwarded to ``query.stream`` only when given; an omitted
retry means the shared no-retry policy (:data:`FIRESTORE_NO_RETRY`) for
budgeted streams, since Firestore's default query retry also retries
``DeadlineExceeded`` and would restart the derived timeout. A bounded
scan may still pass an explicit retry that excludes it.

### `apply_truncation_header(headers: Any, budget: Optional[ListReadBudget]) -> None`

Set the documented truncation header on a mutable header mapping.

### `finish_list_budget(response: Any, budget: ListReadBudget) -> None`

Stamp the truncation header on the response (when one exists) and record the outcome.

## Internal functions

### `_env_float(name: str) -> Optional[float]`

### `_env_int(name: str) -> Optional[int]`

### `_strict_document_budget(budget: Any) -> bool`

### `_strict_query_window(query: Any, budget: ListReadBudget) -> Any`
