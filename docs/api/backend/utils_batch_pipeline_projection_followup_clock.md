# `utils.batch_pipeline.projection_followup_clock`

<small>`utils/batch_pipeline/projection_followup_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_followup_clock.py)</small>

Opt into durable follow-up discovery only after the writer/backfill rollout.

## class `FollowupClock`

### `__init__(self, projector)`

### `before(self, enabled: bool) -> float | None`

### `observe(self, segment: str, entry: dict)`

### `settle(self, segment: str, outcome: str, ceiling: float) -> bool`
