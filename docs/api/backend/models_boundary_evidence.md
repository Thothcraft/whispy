# `models.boundary_evidence`

<small>`models/boundary_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/boundary_evidence.py)</small>

Contract for conversation and episode boundary evidence (refactor lane L4; desktop sends via L5).

The server owns segmentation for every client. A client or integration reports what it
observed; the server decides where conversations and episodes start and end.

## class `BoundaryParticipant(BaseModel)`

- **`name`** = `Optional[str]`
- **`email`** = `Optional[str]`

## class `BoundarySignal(BaseModel)`

- **`kind`** = `BoundaryKind`
- **`started_at`** = `datetime`
- **`ended_at`** = `Optional[datetime]`
- **`title`** = `Optional[str]`
- **`meeting_link`** = `Optional[str]`
- **`call_controls_detected`** = `Optional[bool]`
- **`call_platform`** = `Optional[str]`
- **`participants`** = `List[BoundaryParticipant]`
- **`confidence`** = `float`
- **`source_device`** = `Optional[str]`
- **`external_id`** = `Optional[str]`
