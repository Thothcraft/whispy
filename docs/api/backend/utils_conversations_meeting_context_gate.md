# `utils.conversations.meeting_context_gate`

<small>`utils/conversations/meeting_context_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_context_gate.py)</small>

Pure eligibility gate; optional context retrieval stays lazily loaded.

**`MIN_CLUSTER_COUNT`** = `2`

**`MIN_SPEECH_SECONDS`** = `300`


## Functions

### `should_gather_meeting_context(conversation: Any, resolved_context: Optional[CalendarMeetingContext]) -> bool`

Whether this conversation is meeting-like enough to pay for context reads.

True for a desktop meeting-role capture, whenever meeting identity already
resolved, or when the transcript shows a real multi-party conversation
(>= 2 speaker clusters and >= 300 seconds of deduplicated speech). The rich
flag check itself stays at the call site so this stays a pure gate.
