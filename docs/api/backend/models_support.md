# `models.support`

<small>`models/support.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/support.py)</small>

Private support response allowlists. Never serialize a customer document directly.

## class `SupportLookupResponse(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`uid`** = `str`
- **`email`** = `str`
- **`plan`** = `str`
- **`last_active_at`** = `datetime | None`
- **`last_active_platform`** = `str | None`
- **`transcription_seconds_used`** = `float`
- **`transcription_seconds_limit`** = `int | None`
- **`transcription_seconds_remaining`** = `float | None`
- **`fair_use_stage`** = `str`

## class `SupportTraceRow(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`conversation_id`** = `str`
- **`started_at`** = `datetime`
- **`duration_seconds`** = `float | None`
- **`status`** = `str`
- **`postprocessing_status`** = `PostProcessingStatus | None`
- **`captured`** = `bool`
- **`synced`** = `bool`
- **`processed`** = `bool`
- **`saved`** = `bool`
- **`discarded`** = `bool`
- **`deleted`** = `bool`
- **`failed`** = `bool`
- **`failure_stage`** = `Literal['capture', 'sync', 'process', 'save'] | None`
- **`audio_present`** = `bool`
- **`has_transcript`** = `bool`

## class `SupportTraceResponse(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', populate_by_name=True)`
- **`email`** = `str`
- **`uid`** = `str`
- **`window_from`** = `datetime`
- **`window_to`** = `datetime`
- **`truncated`** = `bool`
- **`rows`** = `list[SupportTraceRow]`
