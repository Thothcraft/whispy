# `models.home_feed`

<small>`models/home_feed.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/home_feed.py)</small>

Compact, content-bounded Home timeline contract (details hydrate separately).

## class `HomeFeedCard(BaseModel)`

- **`id`** = `str`
- **`kind`** = `Literal['episode', 'conversation']`
- **`detail_id`** = `str`
- **`sort_at`** = `datetime`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`title`** = `str`
- **`emoji`** = `str`
- **`preview`** = `str`
- **`status`** = `str`
- **`home_step`** = `Optional[str]`
- **`starred`** = `bool`
- **`is_locked`** = `bool`
- **`has_tasks`** = `bool`
- **`member_count`** = `int`
- **`sources`** = `list[str]`
- **`summary_available`** = `bool`
- **`revision`** = `str`

## class `HomeFeedResponse(BaseModel)`

- **`generation`** = `str`
- **`items`** = `list[HomeFeedCard]`
- **`next_cursor`** = `Optional[str]`
- **`has_more`** = `bool`
- **`truncated`** = `bool`

## class `HomeFeedPreparationResponse(BaseModel)`

- **`ready`** = `bool`
- **`processed`** = `int`
- **`has_more`** = `bool`
