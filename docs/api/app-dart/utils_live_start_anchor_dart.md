# `live_start_anchor.dart`

<small>`utils/live_start_anchor.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/live_start_anchor.dart)</small>

## class `LiveStartAnchor`

The start a live running length counts from. While an episode is live, its own start owns the
timer. Without an episode, capture time is the fallback and survives short server gaps.

### `clear()`

### `restart(DateTime now)`

The person ended the live conversation: the running length starts again at 0 from [now].
