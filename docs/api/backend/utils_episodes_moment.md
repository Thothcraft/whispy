# `utils.episodes.moment`

<small>`utils/episodes/moment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/moment.py)</small>

The unit the live stream and finalization hand to the episode service. Pure.

## class `MomentFragment`

Buffered speech from an earlier conversation in the same live stretch.

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`source`** = `Optional[str]`
- **`segments`** = `Sequence[Mapping[str, Any]]`
- **`started_at`** = `datetime`
- **`ended_at`** = `datetime`

## class `MomentInput`

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`source`** = `Optional[str]`
- **`segments`** = `Sequence[Mapping[str, Any]]`
- **`started_at`** = `datetime`
- **`ended_at`** = `datetime`
- **`trigger`** = `str`
- **`calendar_identity`** = `Optional[str]`
- **`language`** = `Optional[str]`
- **`carried`** = `Sequence[MomentFragment]`
- **`current_started_at`** = `Optional[datetime]`
- **`current_ended_at`** = `Optional[datetime]`
- **`recovery_receipts`** = `Any`
