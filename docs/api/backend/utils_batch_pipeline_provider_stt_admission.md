# `utils.batch_pipeline.provider_stt_admission`

<small>`utils/batch_pipeline/provider_stt_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/provider_stt_admission.py)</small>

Lightweight C8 route admission, shared by native capture and CPU provider stages.

**`PARAKEET_MODEL`** = `'nvidia/parakeet-tdt-0.6b-v3'`

**`PROVIDER_ADMISSIONS`** = `Counter('omi_batch_pipeline_provider_admissions_total', 'Provider-route admissions by merge class and capture-to-admissi`

**`PENDING`** = `'provider_pending'`

**`_ROUTES`** = `frozenset({'parakeet', 'provider'})`

**`_PROVIDER_REASONS`** = `frozenset({'none', 'byok', 'unsupported_language'})`

**`_SERVICES`** = `frozenset({'none', 'byok', 'soniox', 'deepgram', 'modulate'})`


## class `SttRoute`

Admission-time STT route; the contract (c) policy fields of the same names.

Decorators: `dataclass(frozen=True)`

- **`stt_route`** = `SttRouteName`
- **`provider_reason`** = `ProviderReason`
- **`provider_service`** = `ProviderService`
- **`language`** = `str`

### `__post_init__(self)`

## Functions

### `provider_admission(lag_seconds: float, fresh: bool) -> None`

A late bulk sync shows as fresh admissions in the lt1h and lt24h buckets.

### `resolve_route(language: str | None, *, byok: bool = False) -> SttRoute`

Decide once at admission. Unknown language is ``multi``: Parakeet, as legacy sync.

BYOK uploads are routed like every other upload (David, 10-19): sync
pre-recorded STT has never used a BYOK key, and enrichment runs on Omi's keys.
``provider_reason='byok'`` only records the admission-time funding decision,
made while the validated keys were present, so later keyless stages never
re-hold the unit (contract (c): admission decides once).

### `enqueue_in_transaction(tx, item: WorkItem, now: float, *, route: SttRoute, policy: BatchUnitPolicy, native_record: bool = False) -> bool`

Write a provider unit outside the GPU ring; the admission ``enqueue`` hook.

Mirrors ``Scheduler.enqueue_in_transaction``'s immutable-work check, owner
revision fence and late-capture watermark, but never touches queues or
control shards, so no GPU pull can lease it.

### `provider_enqueue(route: SttRoute, outbox: Any, wakes: dict[str, str], *, native_record: bool = False) -> Callable[..., bool]`

The admit() ``enqueue`` hook: the job row and its outbox row commit together.

``wakes`` collects ``row_id -> wake_token``; the caller calls ``outbox.wake``
for each after the admission transaction commits (contract (b), invariant 4).
A retried transaction body overwrites the same keys.
