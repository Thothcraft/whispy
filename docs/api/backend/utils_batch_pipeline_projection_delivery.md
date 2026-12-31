# `utils.batch_pipeline.projection_delivery`

<small>`utils/batch_pipeline/projection_delivery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_delivery.py)</small>

Carry one scheduling claim through the canonical projector and its executors.

## Functions

### `fenced_delivery(key: Obligation, token: str, clock: Callable[[], float])`

`@contextmanager`

### `assert_delivery_claim(segment_id: str, row: dict | Callable[[], dict]) -> None`
