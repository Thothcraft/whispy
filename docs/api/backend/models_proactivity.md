# `models.proactivity`

<small>`models/proactivity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/proactivity.py)</small>

Non-null, generated first-party proactivity HTTP contract.

## class `ProactivityModel(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`

## class `ProactivityTarget(ProactivityModel)`

- **`kind`** = `Literal['conversation', 'action_item']`
- **`id`** = `str`

## class `ProactivityFeedItem(ProactivityModel)`

- **`id`** = `str`
- **`producer`** = `str`
- **`created_at`** = `AwareDatetime`
- **`title`** = `str`
- **`body`** = `str`
- **`target`** = `ProactivityTarget`
- **`acted`** = `bool`
- **`dismissed`** = `bool`
- **`feedback`** = `Literal['none', 'thumbs_up', 'thumbs_down']`

### `serialize_time(self, value: datetime) -> str`

`@field_serializer('created_at')`

## class `ProactivityFeedResponse(ProactivityModel)`

- **`schema_version`** = `Literal[1]`
- **`enabled`** = `bool`
- **`items`** = `list[ProactivityFeedItem]`
- **`next_cursor`** = `str`
- **`has_more`** = `bool`
- **`server_time`** = `AwareDatetime`

### `serialize_time(self, value: datetime) -> str`

`@field_serializer('server_time')`

## class `ProactivityOutcomeRequest(ProactivityModel)`

- **`event_id`** = `UUID`
- **`action`** = `Literal['shown', 'opened', 'accepted', 'thumbs_up', 'replied', 'thumbs_down', 'producer_disabled', 'dismissed', 'timeout']`
- **`surface`** = `Literal['ios', 'android', 'macos', 'windows']`
- **`channel`** = `Literal['feed', 'push']`

## class `ProactivityOutcomeResponse(ProactivityModel)`

- **`item_id`** = `str`
- **`recorded`** = `bool`
- **`acted_24h`** = `bool`
- **`negative`** = `bool`
