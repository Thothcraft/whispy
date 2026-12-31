# `utils.observability.journeys`

<small>`utils/observability/journeys.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/journeys.py)</small>

Closed, privacy-safe outcome metrics for real product traffic journeys.

**`_JOURNEYS`** = `frozenset({'chat_response', 'pusher_session', 'capture_finalization'})`

**`OMI_JOURNEY_FAILURE_REASON_TOTAL`** = `cast(Counter, getattr(REGISTRY, '_names_to_collectors', {}).get('omi_journey_failure_reason_total') or Counter('omi_jour`

**`_OUTCOMES`** = `frozenset({'success', 'failure', 'cancelled', 'stale'})`

**`_RECONCILIATION_OUTCOMES`** = `frozenset({'requeued', 'enqueue_failed'})`

**`_RECORDER_WARNING_INTERVAL_SECONDS`** = `60.0`


## class `JourneyAttempt`

In-process accepted journey with a one-shot terminal outcome.

### `__init__(self, journey: JourneyName) -> None`

### `finished(self) -> bool`

`@property`

### `finish(self, outcome: JourneyOutcome, *, failure_reason: ChatResponseFailureReason | None = None, error_type: str | None = None) -> None`

## class `_ObservedClientJourneyStream(AsyncIterator[_StreamItem])` *(internal)*

Lazily start an observed stream and close abandoned attempts.

### `__init__(self, attempt: 'ClientJourneyAttempt', iterator_factory: Callable[[], AsyncIterator[_StreamItem]]) -> None`

### `__aiter__(self) -> '_ObservedClientJourneyStream[_StreamItem]'`

### `async __anext__(self) -> _StreamItem`

### `async aclose(self) -> None`

### `__del__(self) -> None`

## class `ClientJourneyAttempt`

Fail-closed client journey attempt with streaming-aware completion.

A normal context exit without an explicit terminal is a failure. Attaching
a stream transfers terminal ownership to the returned iterator so a
``StreamingResponse`` can consume it after the context has exited.

### `__init__(self, journey: ClientJourneyName, client_kind: ClientKind, *, clock: Callable[[], float] = monotonic) -> None`

### `finished(self) -> bool`

`@property`

### `outcome(self) -> ClientJourneyOutcome | None`

`@property`

### `issue_class(self) -> ClientJourneyIssueClass | None`

`@property`

### `__enter__(self) -> 'ClientJourneyAttempt'`

### `__exit__(self, exc_type: type[BaseException] | None, _exc: BaseException | None, _tb: object) -> bool`

### `finish(self, outcome: object, *, issue_class: object | None = None) -> None`

### `succeed(self) -> None`

### `fail(self, issue_class: object = 'unknown') -> None`

### `degrade(self, issue_class: object) -> None`

### `cancel(self) -> None`

### `abandon_stream(self) -> None`

Terminalize an attached stream that was not exhausted.

### `observe_stream(self, source: AsyncIterable[_StreamItem], *, success_when: Callable[[_StreamItem], bool], failure_when: Callable[[_StreamItem], bool], failure_class: object = 'provider_error', missing_success_class: object = 'empty_answer') -> AsyncIterator[_StreamItem]`

Yield a stream and terminalize only after its semantic contract is known.

``failure_when`` terminalizes immediately, so an in-band error frame
wins over a later success marker. Seeing a success item is necessary but
not sufficient: clean exhaustion is also required, so a later source
exception cannot leave a success.

## Functions

### `record_journey_accepted(journey: JourneyName) -> None`

Record an accepted journey after its authoritative durable/protocol boundary.

### `record_journey_terminal(journey: JourneyName, outcome: JourneyOutcome, elapsed_seconds: float, *, failure_reason: ChatResponseFailureReason | None = None) -> None`

Record exactly one terminal outcome and its elapsed time for one journey.

A failure terminal also counts its closed reason; a missing reason counts as ``unknown``.

### `record_client_journey_accepted(journey: object, client_kind: object) -> None`

Record a bounded acceptance event without creating labels from raw input.

### `record_client_journey_terminal(journey: object, client_kind: object, outcome: object, elapsed_seconds: float, *, issue_class: object | None = None) -> None`

Record one bounded terminal event plus duration and optional issue detail.

This function is also the cross-process API: a durable worker can pass an
elapsed duration derived from persisted acceptance time. These counters are
not queue state and must never be subtracted to infer in-flight work.

### `record_conversation_finalization_client_terminal(outcome: object, job: Mapping[str, object], *, client_kind: object | None = None, issue_class: object | None = None) -> None`

Terminalize a client journey only when its originating client is known.

### `record_capture_finalization_terminal(outcome: JourneyOutcome, accepted_at: datetime | None) -> None`

Terminalize a durable capture job using its persisted acceptance time.

### `record_capture_finalization_reconciliation(outcome: ReconciliationOutcome) -> None`

Record a bounded reconciliation event for stale capture work.

## Internal functions

### `_journey(value: str) -> JourneyName`

### `_outcome(value: str) -> JourneyOutcome`

### `_record_fail_open(what: str, record: Callable[[], None]) -> None`

Run a metric write that must never propagate into a product request.

Observability is not allowed to break the thing it observes. It is equally
not allowed to fail silently: a recorder that quietly stops writing is
indistinguishable from a healthy path with nothing to report, which is the
failure mode this whole metric family exists to make visible. Failures are
swallowed for the caller and logged at a bounded rate for the operator.
