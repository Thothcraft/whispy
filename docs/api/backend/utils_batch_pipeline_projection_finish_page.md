# `utils.batch_pipeline.projection_finish_page`

<small>`utils/batch_pipeline/projection_finish_page.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_finish_page.py)</small>

Finish-page discovery and classification for the async skip policy.

**`CLASSIFY_COOLDOWN_SECONDS`** = `20.0`


## class `FinishPage`

### `__init__(self, projector)`

### `page(self, size: int) -> list[str]`

### `observed_async(self, segment_id: str, entry: dict) -> None`
