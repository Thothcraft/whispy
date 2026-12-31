# `utils.batch_pipeline.worker_io`

<small>`utils/batch_pipeline/worker_io.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/worker_io.py)</small>

Attempt-local CPU preparation and a bounded, post-CUDA persistence receipt.

## class `PendingResults`

No WorkResult escapes until all encrypted writes have settled.

### `__init__(self, finish, futures)`

### `settle(self)`

### `close(self)`

### `futures(self)`

`@property`

## class `FirstDecode`

One lane's first decode; never a cache indexed by segment identity.

### `__init__(self, budget, item, future)`

### `cancel(self)`

### `segment_ids(self)`

`@property`

### `take(self, item)`

### `close(self)`

## class `PreparedFlight`

A waiting lane's leading decodes, in admitted order, one receipt each.

Positional and identity-matched by the consumer; never a cache indexed by
segment identity. Cancelling discards the whole prefix: the pump then skips
(refunds) every prepared unit rather than let a cancelled fetch become a
fake decode failure.

### `__init__(self, handles)`

### `item(self)`

`@property`

### `future(self)`

`@property`

### `segment_ids(self)`

`@property`

### `decodes(self)`

### `cancel(self)`

### `release_settled(self)`

Close receipts whose IO already finished, without waiting on any.

The consuming chain calls this once its decoded waveforms are dropped,
so the shared budget and the buffers return at the end of the GPU
section rather than after publication. Running fetches keep their
reservation for the owner's final ``close`` (idempotent per receipt).

### `close(self)`

## class `DecodeBudget`

Shared across pump lanes; oversize items use ordinary locked decode.

### `__init__(self, seconds = 1800)`

### `submit(self, executor, decode, item)`

### `release(self, item)`
