# `utils.episodes.batch_close`

<small>`utils/episodes/batch_close.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/batch_close.py)</small>

Attach retained batch audio before its transcript/finalization work starts.

## Functions

### `attach_admitted_batch_capture(uid: str, conversation_id: str, row: Mapping[str, Any], *, collaborators: service.Collaborators | None = None) -> str`

Metadata only: give an admitted batch capture its episode before audio close.

The recorded start is known at admission; the end is not, so the member joins
with a one-second provisional window and a pending-transcription deadline.
The audio-close attach then writes the real end through the same fenced
transaction, so Home never paints the capture as a standalone row for the
length of the recording. Finalization remains the repair path after a
transient failure; the capture stays a standalone row until it lands.

### `attach_closed_batch_capture(uid: str, conversation_id: str, row: Mapping[str, Any], *, collaborators: service.Collaborators | None = None) -> str`

Metadata only: recorded audio, never arrival time or the live pointer.

The existing fenced timeline transaction owns membership and idempotency.
Finalization remains the repair path after a transient attachment failure;
source rows remain available while they wait. No client-seen or paid work.

## Internal functions

### `_admissible(row: Mapping[str, Any]) -> bool`

The privacy and ownership guards shared by admission and audio close.

### `_moved_owner(uid: str, conversation_id: str, row: Mapping[str, Any], started: datetime, finished: datetime, c: service.Collaborators) -> str | None`

The episode the real recorded window selects, when it is not the current owner.

The admission attach decides on the recorded start alone. If the completed
window now belongs to a different occasion, the close attach re-places the
member and removes the stale provisional membership in the same transaction.
A capture that never joined at admission has no owner to move.
