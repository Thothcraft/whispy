# `utils.episodes.timeline`

<small>`utils/episodes/timeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/timeline.py)</small>

One ownership question for every device: which episode owns recorded time T?

## Functions

### `choose_recorded_episode(rows: list[dict], started: datetime, finished: datetime) -> dict | None`

Arrival-independent interval/gap policy; deterministic across devices.

Overlap wins before adjacency. Exactly thirty minutes of recorded quiet
starts another occasion. An explicit close is a boundary after its recorded
activity, but does not exclude speech inside that occasion's window.

### `episode_owning_recorded_time(uid: str, at: datetime, *, ended_at: datetime | None = None, firestore_client: Any = None) -> dict | None`

Read-only agent/service API. No episode is created, opened or closed.

A bounded complete metadata window plus pure policy identifies the owner;
only the selected episode's compact content is then read.

### `ownership_end(row: dict) -> datetime | None`

Half-open recorded ownership window; scheduling/arrival is not an edge.

### `episode_at(uid: str, at: datetime, *, firestore_client: Any = None) -> dict | None`

Which persisted episode owns recorded time T? Read-only, half-open windows.

### `episodes_between(uid: str, start: datetime, end: datetime, *, firestore_client: Any = None) -> list[dict]`

Episodes whose ownership windows intersect [start, end), in recorded order.
