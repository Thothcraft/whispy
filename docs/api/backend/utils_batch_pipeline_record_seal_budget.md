# `utils.batch_pipeline.record_seal_budget`

<small>`utils/batch_pipeline/record_seal_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_budget.py)</small>

Cancellation for bounded sweep IO, without leaking provider error payloads.

## class `BudgetExhausted(BaseException)`

Like cancellation, must escape dependency handlers that catch Exception.

## class `SweepBudget`

### `__init__(self, seconds, *, clock = time.monotonic)`

### `check(self)`

### `timeout(self)`

### `interrupt_io(self)`

`@contextmanager`
