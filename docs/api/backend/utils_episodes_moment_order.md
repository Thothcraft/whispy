# `utils.episodes.moment_order`

<small>`utils/episodes/moment_order.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/moment_order.py)</small>

An episode's moments read by time, whichever form their clocks are stored in.

## Functions

### `newest_moments(moments: list[dict[str, Any]]) -> list[dict[str, Any]]`

The cap drops the earliest moments by time; a late recording's moment arrives last and may be old.

### `timeline_moments(moments: list[dict[str, Any]]) -> list[dict[str, Any]]`

Moments in time order, not arrival order. A stored section seconds long runs to the next on its recording.

## Internal functions

### `_moment_time(value: Any) -> Optional[datetime]`

A moment's clock as a datetime: fresh writes hold one, a document unsealed from storage holds ISO text.

### `_moment_order(moment: Mapping[str, Any]) -> datetime`
