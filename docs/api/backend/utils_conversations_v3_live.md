# `utils.conversations.v3.live`

<small>`utils/conversations/v3/live.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/live.py)</small>

Which open row the live read may serve as the conversation in progress.

**`MAX_IDLE`** = `timedelta(hours=2)`


## Functions

### `active(rows: Sequence[Mapping[str, Any]], now: Optional[datetime] = None) -> Optional[Mapping[str, Any]]`

The newest open v3 window with activity inside the cap.

A capture that never closed stays in_progress for days. Served as live, it hides the
client's capture card and sits under its own start date, so Home shows nothing in progress.
A legacy in-progress row (not ``v3_derived``) is never the live tile, however new: one left
by an old capture path rendered as an untitled live tile. Rows come from the indexed v3
read, so legacy rows cannot crowd the window out; the checks here are the visibility rule.

## Internal functions

### `_aware(value: Any) -> Optional[datetime]`
