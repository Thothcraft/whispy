# `database.batch_pipeline_leader`

<small>`database/batch_pipeline_leader.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_leader.py)</small>

Transactional ownership witness shared by strict maintenance callers.

## class `LeaseLost(RuntimeError)`

Discovery must stop; durable group custody is unaffected.

## class `LeaseGuard`

Decorators: `dataclass(frozen=True)`

- **`role`** = `str`
- **`holder`** = `str`
- **`token`** = `str`
- **`clock`** = `Callable[[], float]`

### `check(self, tx)`
