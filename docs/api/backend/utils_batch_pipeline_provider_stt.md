# `utils.batch_pipeline.provider_stt`

<small>`utils/batch_pipeline/provider_stt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/provider_stt.py)</small>

C8 batch provider-STT stage: languages Parakeet cannot serve, without legacy sync.

A provider unit is admitted like any batch unit but never joins the GPU DRR
ring. It waits as ``provider_pending`` with ``merge_pending`` set, so
OrderedMerge holds the owner's later captures behind it exactly as it holds a
GPU unit. One at-most-once vendor call through ``utils.stt.pre_recorded``
produces an encrypted result; the unit then takes the same ``result_ready``
transition ``Scheduler.complete`` performs, and OrderedMerge, projection,
privacy and usage stay the single path.

Paid-once per vendor attempt (slice D, ``vendor_route_contracts``): the vendor is
called only by the delivery that wins the CAS ``provider_pending ->
provider_running``, which mints the attempt's token. Every later delivery of a
running unit reconciles that token's deterministic result object and never calls
the vendor again. A vendor-side failure may fail over to one other vendor (a
second attempt, never the same vendor twice once billed); when no permitted
vendor is healthy the unit parks in non-terminal ``vendor_held`` with its audio
and owner order intact and is redriven later. Only exhausted attempts, or our own
failures, settle terminal ``failed_held`` as before. Guarded validated-empty
exhaustion instead enters the bounded quarantine recovery while enabled.

**`RUNNING`** = `'provider_running'`

**`SUPERSEDED`** = `'provider_superseded'`

**`STAGE_STATES`** = `frozenset({PENDING, RUNNING, VENDOR_HELD})`

**`_TRANSIENT_FENCES`** = `frozenset({BatchPrivacyReason.CONVERSATION_REDIRECT_CYCLE, BatchPrivacyReason.CONVERSATION_REDIRECT_MISSING, BatchPrivac`

**`ABANDON_SECONDS`** = `900.0`

**`FUNDING_RETRY_SECONDS`** = `60.0`

**`_CALLABLE_SERVICES`** = `frozenset(contracts.VENDOR_SERVICES)`

**`_HOLD_REASONS`** = `{VendorHealthReason.FUNDS_REFUSAL: VendorHoldReason.FUNDS_REFUSAL, VendorHealthReason.DAILY_CAP_REACHED: VendorHoldReaso`

**`_REFUSAL_HEALTH`** = `{VendorAttemptOutcome.RATE_LIMITED: VendorHealthReason.RATE_LIMITED, VendorAttemptOutcome.CREDIT_REFUSAL: VendorHealthRe`

**`_MODULATE_OUTCOMES`** = `{'breaker_open': VendorAttemptOutcome.RATE_LIMITED, 'credit_refusal': VendorAttemptOutcome.CREDIT_REFUSAL, 'rate_limited`

**`_SONIOX_OUTCOMES`** = `{'refused': VendorAttemptOutcome.LOCAL_FAILURE, 'credit_refusal': VendorAttemptOutcome.CREDIT_REFUSAL, 'rate_limited': V`

**`_VOICE_LABEL`** = `re.compile('SPEAKER_[0-9]{2,3}')`

**`_DURABLE_DENIALS`** = `frozenset({DispatchReason.ALLOWANCE_EXHAUSTED.value, DispatchReason.BUDGET_EXHAUSTED.value})`

**`NEAR_EXPIRY_WINDOW_SECONDS`** = `86400.0`

**`NEAR_EXPIRY_RECHECK_SECONDS`** = `7200.0`

**`RETRY_SECONDS`** = `30.0`


## class `VendorCallFailure(RecoveryFailure)`

A vendor call failed with a typed attempt outcome (never a body or a key).

### `__init__(self, stage: str, reason: str, outcome: VendorAttemptOutcome)`

## class `ProviderSttStore`

Job-row intent fences. Privacy and content ownership use RecoveryStore's checks.

### `__init__(self, store: Any)`

### `read(self, segment_id: str) -> dict`

### `start(self, segment_id: str, token: str, now: float, service: str, *, table_version: str = 'builtin', measured_vad_speech_seconds: float | None = None, vendor_skipped: bool = False)`

CAS pending -> running, minting attempt N. Returns the job if running (ours or a prior
intent), else None. Raises ``AttemptRefused`` when the paid-once bounds forbid the mint.

### `settle(self, segment_id: str, token: str, now: float, result_uri: str | None = None, *, outcome: str = 'success', failure: dict | None = None, attempt_outcome: VendorAttemptOutcome | None = None, audio_seconds: float = 0.0, failover_to: tuple[str, ...] = (), measured_held_vad_speech_seconds: float | None = None) -> Literal['settled', 'failover', False]`

Settle the running attempt ``token``: a result, a failover back to pending, or terminal.

A failure fails over only when the attempt outcome is a vendor-side failover outcome and
``check_new_attempt`` still admits one of ``failover_to``; otherwise it is terminal
failed-held. Guarded validated-empty attempts enter bounded quarantine recovery
while its kill switch is on. Returns
``'failover'`` for the pending transition, ``'settled'`` otherwise, False when the
attempt is no longer the unit's current one (a late result: nothing is written).

### `terminal(self, segment_id: str, now: float, failure: dict, *, measured_held_vad_speech_seconds: float | None = None) -> bool`

Quarantine an exhausted unit; guarded empty answers may enter bounded recovery.

### `hold(self, segment_id: str, hold: VendorHold) -> bool`

CAS pending -> vendor_held. ``merge_pending`` and the audio stay: owner order holds.

### `redrive(self, segment_id: str) -> dict | None`

CAS vendor_held -> pending (attempts preserved, the hold kept as history). Returns the job.

### `supersede(self, segment_id: str, now: float) -> bool`

Terminal release of a unit whose content run was superseded (ProjectionBlocked).

Clears ``merge_pending`` and bumps the owner revision in one transaction, as terminal
quarantine does, so OrderedMerge stops holding the owner's later captures behind it.

**Internal methods**

### `_settle_attempt(self, job: dict, token: str, outcome: VendorAttemptOutcome, now: float, audio: float)`

## class `UnitOutcome`

Transport-free result; the queue consumer maps it onto contract (a)'s Result.

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `UnitOutcomeName`
- **`reason`** = `str`
- **`available_at`** = `float | None`
- **`provider_reason`** = `str`

## class `_Call` *(internal)*

A minted attempt awaiting its one vendor call (between ``prepare`` and ``finish``).

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`item`** = `WorkItem`
- **`route`** = `SttRoute`
- **`token`** = `str`
- **`service`** = `str`
- **`inspected`** = `tuple | None`
- **`failure`** = `dict | None`
- **`failover_to`** = `tuple[str, ...]`
- **`allowance_period`** = `str | None`
- **`skip_vendor`** = `bool`

## class `ProviderSttStage`

### `__init__(self, store: Any, artifacts: Any, *, stt: Callable[..., dict] = transcribe, stt_async: Callable[..., Awaitable[dict]] | None = None, allowed: Callable[[str, float, str], bool | tuple[bool, str]] = _default_allowed, inspect: Callable[[WorkItem, bytes], tuple] = inspect_audio, clock: Callable[[], float] = time.time, health: VendorHealth | None = None, failover_routes: Callable[[str | None], tuple[str, ...]] = _default_failover_routes, armed: Callable[[], bool] = _default_armed)`

### `run(self, segment_id: str) -> UnitOutcome`

One delivery, synchronously (vendor call through the sync seam).

### `async run_async(self, segment_id: str, run_sync: Callable[..., Awaitable[Any]]) -> UnitOutcome`

One delivery: Firestore/GCS/VAD work through ``run_sync`` (an executor), the vendor call
awaited on the event loop, so a long vendor answer never holds an executor thread.

**Internal methods**

### `_guarded(self, segment_id: str, fn: Callable[..., Any], *args) -> Any`

### `_call_sync(self, plan: _Call) -> dict | RecoveryFailure`

### `async _call_async(self, plan: _Call) -> dict | RecoveryFailure`

### `_prepare(self, segment_id: str) -> UnitOutcome | _Call`

### `_finish(self, plan: _Call, response: dict | RecoveryFailure, latency: float | None = None) -> UnitOutcome`

### `_candidates(self, route: SttRoute) -> list[str]`

The admitted vendor first, then the table's other vendors when failover is on.

### `_healthy(self, segment_id: str, job: dict, services: list[str], just_refused: VendorAttempt | None = None) -> str | UnitOutcome`

The first healthy service, or park the unit in vendor_held waiting for the refused ones.

### `_held(self, segment_id: str, job: dict) -> UnitOutcome | None`

A held unit's delivery: redrive when due (or early when a waited-for vendor is back);
otherwise defer to ``redrive_at``. Returns None once the unit is pending again.

### `_armed(self) -> bool`

### `_allows_quietly(self, service: str) -> bool`

### `_record_attempt(self, service: str, outcome: VendorAttemptOutcome, latency: float | None) -> None`

Feed a settled vendor attempt to slice C's breaker windows, when the health has them.

### `_reconcile(self, segment_id: str, job: dict, item: WorkItem, route: SttRoute) -> UnitOutcome`

### `_settle_skipped_silence(self, segment_id: str, intent: dict, item: WorkItem, route: SttRoute) -> UnitOutcome`

An abandoned intent whose strict VAD found no speech never reached the vendor.

Its result is the same local silence the first delivery computed before its save failed:
persist and settle that silence under the intent's token. It is not an ABANDONED vendor
attempt, so it records no health failure (a burst cannot open a healthy vendor's breaker)
and bills no audio.

### `_log(outcome: str, reason: str) -> None`

`@staticmethod`

## class `ProviderSttConsumer`

Push consumer: one outbox row per provider unit, keyed by its segment id.

- **`kind`** = `ClassVar[OutboxKind]`
- **`role`** = `ClassVar[Role]`
- **`lease_seconds`** = `ClassVar[float]`
- **`heartbeat_seconds`** = `ClassVar[float]`

### `__init__(self, stage_factory: Callable[[], ProviderSttStage] = _service_stage, clock = time.time, *, settled: Callable[[str], None] | None = None)`

### `process(self, claim: Claim, heartbeat: Callable[[], bool]) -> Result`

### `async process_async(self, claim: Claim, heartbeat: Callable[[], bool], run_sync: Callable[..., Awaitable[Any]]) -> Result`

**Internal methods**

### `_wake_merge(self, owner_id: str, unit: UnitOutcome) -> None`

### `_segment(self, claim: Claim) -> str | None`

### `_result(self, unit: UnitOutcome) -> Result`

## Functions

### `attempts_of(job: dict) -> list[VendorAttempt]`

The unit's attempt records. A running unit from before slice D has only ``provider_intent``:
that intent is attempt 1, so a pre-D running unit reconciles and settles exactly as before.

### `bounding_attempts(attempts: list[VendorAttempt]) -> list[VendorAttempt]`

The records a new attempt is bounded by. Once the records are full, a trailing settled
unbilled refusal (429, credits, client breaker) processed nothing, so the next attempt takes
its record: a rate-limit or credit outage longer than a few redrives never exhausts
``MAX_ATTEMPT_RECORDS`` and ends the unit terminal. The refusal stays in the attempt metrics.

### `attempt_outcome_for(failure: RecoveryFailure) -> VendorAttemptOutcome`

Classify a stage failure. Untyped provider failures are vendor errors; payload and local
failures are ours and never fail over.

### `vendor_turns(words: list[dict], duration: float, *, fallback: bool = False) -> list[dict]`

Pyannote-shaped turns from the vendor's labelled utterances.

Only positive-duration records with a valid label carry voice; touching
records of one label merge, so pauses never enter a voice clip. A response
with any defaulted speaker is no diarization at all: its words-only labels
could join two people into one voice. Past the centroid label budget, the
labels with the least speech keep their text but carry no voice evidence.

### `async transcribe_async(item: WorkItem, language: str | None, inspected: tuple, *, service: str) -> dict`

One vendor call, awaited on the event loop: Velma batch has no submit/poll mode, so the
open request holds a socket, never an executor thread. No client retry (one paid POST).

### `transcribe(item: WorkItem, language: str | None, inspected: tuple, *, service: str) -> dict`

Synchronous seam for callers without an event loop (pull consumers, offline tools).

### `funding_retry_seconds(decision: bool | tuple[bool, str], *, job: dict | None = None, now: float | None = None) -> float | None`

None when funded; otherwise how long the refused unit waits before re-checking.

## Internal functions

### `_exhausted_recovery_state(job: dict) -> str`

Only guarded validated-empty answers may spend the bounded recovery intent.

### `_can_attempt(attempts: list[VendorAttempt], service: str) -> bool`

### `_settled(attempt: VendorAttempt, outcome: VendorAttemptOutcome, now: float, audio_seconds: float) -> VendorAttempt`

### `_record_held_vad(job: dict, speech_seconds: float | None) -> None`

F2: a terminal failed_held unit carries its strict-VAD speech, as quarantine recovery's do, so
the T2 observer measures it instead of falling back to the whole duration. Unmeasured stays unset.

### `_vendor_skipped(intent: dict) -> bool`

True when the stage answered this intent's unit as local silence without a vendor call.

New intents carry ``vendor_skipped``. An intent minted by an older worker has only the
strict-VAD measurement: spans are validated with ``start < end``, so 0 measured speech
seconds means no spans, the same condition ``_call_sync`` uses to skip the vendor.

### `_speech_seconds(inspected: tuple | None) -> float | None`

Strict-VAD speech seconds from ``inspect_audio``'s (pcm, duration, spans), or None.

### `_skips_vendor(inspected: tuple | None) -> bool`

True when this inspected unit is answered as local silence without a vendor call.

Strict VAD found no speech spans, or found less speech than ``min_speech_seconds()``
(``BATCH_VENDOR_MIN_SPEECH_SECONDS``, default 2 s; 0 restores the no-spans-only rule). A unit is
billed for its whole ~31 s span, so a sub-2 s fragment costs as much as a full one for a word
or two. The intent records ``vendor_skipped`` with the measured speech, so a short-speech skip
stays distinguishable from true silence (speech > 0).

### `_wav(pcm: bytes) -> bytes`

### `async _vendor_words(service: str, wav: bytes, duration: float, language: str | None) -> Any`

One awaited vendor call; failures become ``VendorCallFailure`` with a typed outcome.

### `_default_allowed(owner_id: str, seconds: float, service: str) -> tuple[bool, str]`

### `_hold_before_expiry(wait: float, job: dict | None, now: float | None) -> float`

### `_default_health() -> VendorHealth`

### `_default_armed() -> bool`

Whether a configured route table is served. Until then the stage keeps pre-D semantics.

Failover back to ``provider_pending`` and ``vendor_held`` are transitions a pre-D worker
mishandles (it would re-call the admitted vendor, or ack a held unit and strand it). They arm
only once the lead serves a configured table, which happens after every provider-STT worker runs
this build. Before rolling back past it: unset the table, then wait until no `vendor_held` unit and
no `provider_pending` unit with a settled attempt (a failover awaiting its immediate redelivery)
remains; a pre-D worker ignores `provider_attempts` and would re-call the admitted vendor.

### `_default_failover_routes(language: str | None) -> tuple[str, ...]`

Vendor routes the served route table (slice B) lists for the language, in row order.

The builtin table (today's routing; also the kill-switch target) lists Modulate only, so no
unit fails over until a configured table names a second vendor.

### `_service_stage() -> ProviderSttStage`
