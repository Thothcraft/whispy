# `whispy.whispy.streams`

<small>`whispy/whispy/streams/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/streams/__init__.py)</small>

Bounded timestamped sample streams.

A :class:`SampleStream` wraps a driver ``stream()`` iterator into a
bounded, thread-safe ring buffer that windowing/synchronization consumes.
Slow consumers drop the oldest samples rather than blocking ingestion
(§55: "sensor ingestion must not block").

## class `StreamSubscription`

A per-consumer bounded queue fed by a :class:`SampleStream`.

Each subscription receives every sample the parent stream ingests from
the moment it is created. Reading a subscription drains *only* that
subscription's private queue — it never removes samples from the
parent buffer or from other subscriptions, so independent consumers
(captures, telemetry, inference) cannot starve one another (§55).

### `__init__(self, maxlen: int = 4096, name: str = '') -> None`

### `read(self) -> List[SensorSample]`

Return and clear the samples buffered for this consumer.

### `peek(self) -> List[SensorSample]`

### `dropped(self) -> int`

`@property`

### `close(self) -> None`

**Internal methods**

### `_put(self, sample: SensorSample) -> None`

## class `SampleStream`

Bounded ring buffer over a sensor sample iterator.

``maxlen`` bounds memory; ``put`` never blocks. Consumers call
``snapshot()`` or iterate ``drain()`` to read without stopping the
producer thread. Consumers that must not disturb the shared buffer
call :meth:`subscribe` for a private queue instead.

### `__init__(self, source: Iterator[SensorSample], maxlen: int = 4096, name: str = '') -> None`

### `start(self, daemon: bool = True) -> 'SampleStream'`

Pump the source iterator into the buffer on a background thread.

### `put(self, sample: SensorSample) -> None`

### `subscribe(self, maxlen: int = 4096, name: str = '') -> StreamSubscription`

Return a private queue receiving every future sample.

The subscription starts empty — it does not replay samples already
in the shared buffer — so a consumer sees only samples ingested
after it subscribes.

### `unsubscribe(self, sub: StreamSubscription) -> None`

### `snapshot(self) -> List[SensorSample]`

### `since(self, timestamp: float) -> List[SensorSample]`

### `window(self, start: float, end: float) -> List[SensorSample]`

### `drain(self) -> List[SensorSample]`

### `last(self) -> Optional[SensorSample]`

`@property`

### `dropped(self) -> int`

`@property`

### `last_timestamp(self) -> Optional[float]`

`@property`

### `stale(self, max_age_s: float, now: Optional[float] = None) -> bool`

True when the newest sample is older than ``max_age_s``.

### `close(self) -> None`

### `__enter__(self) -> 'SampleStream'`

### `__exit__(self, *exc) -> None`
