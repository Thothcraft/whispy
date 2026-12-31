# `thoth.observations`

<small>`thoth/observations.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/observations.py)</small>

Normalized observation envelope + uplink spool (observation-contract-v1).

The edge side of the canonical flow:

    sources → observations → predictions/evidence → context state
            → context events → applications

An :class:`Observation` is the *curated* uplink unit — low-rate,
context-relevant, JSON-safe. High-rate raw data (camera/radar frames,
raw IMU samples) never enters the spool; it stays on the capture/tail
path (``/api/v1/sources/{id}/observations``).

:class:`ObservationSpool` gives producers a bounded, restart-durable
outbox. ``ThothDaemon._tick`` drains it into ``observation_batch`` frames
on the Brain WS channel; Brain maps each item to a ``ContextEvidence``
row keyed by ``external_id="obs:<observation_id>"``, so redelivery after
a reconnect is idempotent.

**`OBSERVATION_ENVELOPE`** = `'observation/v1'`

**`BATCH_FRAME_TYPE`** = `'observation_batch'`

**`BATCH_MAX_ITEMS`** = `200`

**`SPOOL_FILE`** = `'observations.jsonl'`

**`SPOOL_MAX_BYTES`** = `10 * 1024 * 1024`

**`MEM_MAX_ITEMS`** = `4096`

**`_SCHEMA_RE`** = `re.compile('^[a-z0-9_]+(\\.[a-z0-9_]+)*\\.v\\d+$')`


## class `ObservationError(ValueError)`

Raised when an envelope violates observation/v1.

## class `Observation`

One normalized physical-world fact (contract §1).

Producers set ``schema``, ``source_id``, ``value`` and normally a
``subject``; ``observation_id``, ``timestamp`` and ``provenance``
defaults are filled on construction. ``validate()`` enforces the
frozen wire shape — producers should validate before spooling.

### `__init__(self, schema: str, source_id: str, value: Any, *, subject: Optional[str] = None, observer: Optional[str] = None, timestamp: Optional[float] = None, observation_id: Optional[str] = None, batch_id: Optional[str] = None, units: Optional[Mapping[str, str]] = None, confidence: Optional[float] = None, sequence: Optional[int] = None, provenance: Optional[Mapping[str, Any]] = None, sync: Optional[Mapping[str, Any]] = None)`

### `validate(self) -> 'Observation'`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Observation'`

`@classmethod`

### `__repr__(self) -> str`

## class `ObservationSpool`

Bounded, restart-durable observation outbox.

Items live in an in-memory deque (cap ``mem_max``) mirrored to a JSONL
file (cap ``max_bytes``). ``pending()``/`ack()` implement peek-then-
acknowledge semantics: a batch that never reached the socket stays
pending and is re-sent after reconnect — Brain dedupes on
``observation_id`` so duplicates are harmless.

Overflow drops the *oldest* pending items and counts them; the next
flush emits a ``observation.dropped.v1`` marker so the loss is
visible upstream instead of silent.

### `__init__(self, directory: Path, *, mem_max: int = MEM_MAX_ITEMS, max_bytes: int = SPOOL_MAX_BYTES)`

### `append(self, obs: Observation | Mapping[str, Any]) -> str`

Validate + enqueue one observation. Returns observation_id.

### `pending(self, limit: int = BATCH_MAX_ITEMS) -> List[Dict[str, Any]]`

Oldest-first view of pending items (peek — nothing removed).

### `ack(self, observation_ids: Iterable[str]) -> int`

Remove delivered items. Returns count acked.

### `requeue_front(self, items: Iterable[Mapping[str, Any]]) -> None`

Return a failed batch to the front of the queue (socket died
mid-send). Bounded the same way as ``append``.

### `__len__(self) -> int`

**Internal methods**

### `_load(self) -> None`

Rehydrate pending items on daemon start (oldest dropped first
when the spool exceeds the memory window).

### `_rewrite(self) -> None`

Compact the JSONL file to exactly the pending set.

## Functions

### `build_batch(items: Iterable[Mapping[str, Any]], batch_id: Optional[str] = None) -> Dict[str, Any]`

Wrap validated observation dicts in the ``observation_batch`` frame
(contract §2). Stamps ``batch_id`` onto every item.
