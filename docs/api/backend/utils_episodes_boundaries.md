# `utils.episodes.boundaries`

<small>`utils/episodes/boundaries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/boundaries.py)</small>

Shared calendar, screen and participant evidence.

## Functions

### `context_signal(context: Mapping[str, Any]) -> BoundarySignal | None`

### `ingest_context(uid: str, context: Mapping[str, Any] | None, *, firestore_client: Any = None, allow_reschedule: bool = False) -> None`

`@_safe(None)`

### `boundary_roster(uid: str, conversation_id: str, *, conversation: Mapping[str, Any] | None = None) -> list[BoundaryParticipant]`

Roster candidates only; L2 owns identity probabilities and projections.

## Internal functions

### `_safe(default)`
