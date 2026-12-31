# `models.episode`

<small>`models/episode.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/episode.py)</small>

Wire models for episodes: the live occasion overlay over conversations.

An episode never owns conversation content. It lists the conversations
("moments" are the speech stretches inside them) that belong to one occasion
and carries the compact running state the cheap incremental update keeps:
a topic, running bullets, people, and provisional tasks that are shown live
but are not tasks until the conversation's normal processing saves them.

## class `EpisodePoint(BaseModel)`

One point of a composed moment, with optional supporting specifics under it.

- **`text`** = `str`
- **`details`** = `list[str]`

## class `EpisodeMoment(BaseModel)`

- **`id`** = `str`
- **`conversation_id`** = `str`
- **`started_at`** = `datetime`
- **`ended_at`** = `datetime`
- **`start_offset`** = `float`
- **`end_offset`** = `float`
- **`heading`** = `str`
- **`points`** = `list[EpisodePoint]`

## class `EpisodeProvisionalItem(BaseModel)`

- **`id`** = `str`
- **`text`** = `str`
- **`kind`** = `ProvisionalItemKind`
- **`status`** = `ProvisionalItemStatus`
- **`explicit`** = `bool`
- **`due_at`** = `Optional[datetime]`
- **`conversation_id`** = `Optional[str]`
- **`segment_offset`** = `Optional[float]`
- **`created_at`** = `datetime`
- **`action_item_id`** = `Optional[str]`

## class `EpisodeMember(BaseModel)`

Retained member metadata; transcript is hydrated by the existing detail API.

- **`id`** = `str`
- **`title`** = `str`
- **`emoji`** = `str`
- **`gist`** = `str`
- **`home_step`** = `Optional[str]`
- **`started_at`** = `datetime`
- **`finished_at`** = `Optional[datetime]`
- **`status`** = `str`

## class `Episode(BaseModel)`

- **`id`** = `str`
- **`status`** = `EpisodeStatus`
- **`started_at`** = `datetime`
- **`timer_started_at`** = `Optional[datetime]`
- **`last_activity_at`** = `datetime`
- **`closed_at`** = `Optional[datetime]`
- **`close_reason`** = `Optional[EpisodeCloseReason]`
- **`title`** = `str`
- **`emoji`** = `str`
- **`members`** = `list[EpisodeMember]`
- **`bullets`** = `list[str]`
- **`lede`** = `str`
- **`compose_deferred`** = `bool`
- **`follow_ups`** = `list[str]`
- **`people`** = `list[str]`
- **`provisional_items`** = `list[EpisodeProvisionalItem]`
- **`moments`** = `list[EpisodeMoment]`
- **`conversation_ids`** = `list[str]`
- **`sources`** = `list[str]`
- **`state_updated_at`** = `Optional[datetime]`

## class `EpisodeLiveResponse(BaseModel)`

``enabled`` is the server capability: false means today's per-conversation UI.

- **`enabled`** = `bool`
- **`episode`** = `Optional[Episode]`
- **`last_closed_episode`** = `Optional[Episode]`

## class `EpisodeLookupResponse(BaseModel)`

- **`enabled`** = `bool`
- **`episode`** = `Optional[Episode]`

## class `EpisodeWrapUpRequest(BaseModel)`

- **`conversation_id`** = `Optional[str]`

## class `EpisodeListResponse(BaseModel)`

- **`enabled`** = `bool`
- **`episodes`** = `list[Episode]`
- **`next_cursor`** = `Optional[str]`
