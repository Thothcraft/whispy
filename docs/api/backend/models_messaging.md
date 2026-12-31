# `models.messaging`

<small>`models/messaging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/messaging.py)</small>

First-party linking API wire models. Proofs are never identity claims.

## class `ChannelLinkRequest(BaseModel)`

- **`channel`** = `str`
- **`provider`** = `str`
- **`kind`** = `Literal['token', 'code']`

## class `ChannelLinkProof(BaseModel)`

- **`proof`** = `str`
- **`kind`** = `Literal['token', 'code']`
- **`expires_at`** = `datetime`
- **`deep_link`** = `Optional[str]`
- **`address`** = `Optional[str]`

## class `ChannelLink(BaseModel)`

- **`id`** = `str`
- **`channel`** = `str`
- **`provider`** = `str`
- **`external_id`** = `str`
- **`visible_in_app`** = `bool`
- **`voice_notes`** = `bool`
- **`keep_private_memories_in_app`** = `bool`
- **`insights`** = `bool`
- **`display_handle`** = `Optional[str]`
- **`linked_at`** = `datetime`

## class `ChannelAvailability(BaseModel)`

Whether this user may link a channel now, and why not. Content-free.

- **`available`** = `bool`
- **`reason`** = `Optional[str]`
- **`waitlisted`** = `bool`

## class `ChannelLinksResponse(BaseModel)`

- **`links`** = `list[ChannelLink]`
- **`availability`** = `dict[str, ChannelAvailability]`

## class `ChannelVisibilityRequest(BaseModel)`

Partial per-link settings. Omitted fields stay as stored.

- **`visible_in_app`** = `Optional[bool]`
- **`voice_notes`** = `Optional[bool]`
- **`keep_private_memories_in_app`** = `Optional[bool]`
- **`insights`** = `Optional[bool]`

### `require_one_setting(self)`

`@model_validator(mode='after')`

## class `ChannelLinkReceipt(BaseModel)`

- **`status`** = `str`
