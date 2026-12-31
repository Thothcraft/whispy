# `utils.stt.outcomes`

<small>`utils/stt/outcomes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/outcomes.py)</small>

Privacy-safe semantic outcomes for pre-recorded transcription boundaries.

**`_KNOWN_PROVIDERS`** = `{PrerecordedSTTService.DEEPGRAM, PrerecordedSTTService.MODULATE, PrerecordedSTTService.PARAKEET, 'soniox', 'deepgram_clo`


## class `TranscriptionFailure(RuntimeError)`

Typed terminal failure whose exposed fields never contain provider text.

### `__init__(self, outcome: TranscriptionOutcome, *, provider: str | None = None, retryable: bool | None = None) -> None`

### `as_detail(self) -> dict[str, Any]`

Safe, machine-readable HTTP/SSE payload.

The released app-client decoders reject unknown ``outcome`` values, so
server-only outcomes map onto their public counterpart here; the
``error`` code keeps the precision (``stt_provider_budget_exhausted``).

## Functions

### `bounded_provider(provider: str | None) -> str`

Return a stable provider label without accepting arbitrary cardinality.

### `failure_from_exception(error: BaseException, *, provider: str | None = None) -> TranscriptionFailure`

Map internal provider exceptions to the closed public failure contract.

### `is_destructive_operation_in_progress(error: BaseException) -> bool`

True when a transient account-level destructive-op fence is in the chain.

### `sync_failure_from_exception(error: BaseException, *, provider: str | None = None) -> TranscriptionFailure`

Map a sync-job exception without collapsing a transient fence to generic STT failure.

### `empty_unexpected_failure(provider: str | None = None) -> TranscriptionFailure`

Create the shared failure for speech-positive audio with an empty result.

## Internal functions

### `_exception_chain(error: BaseException) -> Iterator[BaseException]`
