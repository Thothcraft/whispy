# `utils.conversations.duration`

<small>`utils/conversations/duration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/duration.py)</small>

Single source of truth for a conversation's duration.

`started_at` is the live-socket streaming-session origin, not the moment this
conversation's speech began: it is derived from the STT stream offset plus the
socket's first-audio-byte wall time, so it drifts tens of minutes behind wall
clock across a long socket. Any consumer that computes
`finished_at - started_at` therefore over-counts — an 8-second dictation scrap
recorded 42 minutes into a socket measures as a 42-minute conversation (#4056).

The duration this module returns is the **transcript span**: the largest
validated segment `end`, i.e. how far into the capture the last transcribed
speech landed. It is deliberately NOT summed speech time (see
`meeting_treatment.deduplicated_transcribed_speech_seconds` for that) and it is
not guaranteed elapsed capture time — silence after the last segment is not
counted.

The Flutter app (`ServerConversation.getDurationInSeconds`) and macOS
(`ServerConversation.durationInSeconds`) implement the same rule so the three
platforms report one number; the shared vectors live in
`contracts/parity/conversation_duration.json`.

## Functions

### `transcript_span_seconds(segments: Any) -> Optional[float]`

Return the largest valid segment ``end``, or ``None`` when none is valid.

A segment is ignored when its text is empty, when ``start``/``end`` are
non-numeric or non-finite, or when ``end < start``. ``None`` means "this
transcript cannot answer the question", which is different from ``0.0``
("the transcript says zero seconds").

### `conversation_duration_seconds(conversation: Any) -> Optional[float]`

Return the conversation's duration in seconds, or ``None`` if unknowable.

Transcript span when the conversation has usable transcript segments;
otherwise the wall window ``finished_at - started_at`` (clamped at zero),
which is the only signal a transcript-free record — a photo-only capture —
carries. Accepts the Pydantic ``Conversation``/``CreateConversation`` models
and plain dicts.

## Internal functions

### `_value(item: Any, name: str, default: Any = None) -> Any`

### `_wall_duration_seconds(conversation: Any) -> Optional[float]`

### `_as_utc(value: datetime) -> datetime`
