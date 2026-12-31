# `utils.llm.notes_agent_serving`

<small>`utils/llm/notes_agent_serving.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_agent_serving.py)</small>

Serve agentic notes for an eligible conversation, or return None for the one-shot path.

Called only from the shaped notes writer. Every failure (gateway capability not
yet deployed, provider error, deadline, no submission) records a fallback and
returns None, so the existing one-shot call writes the notes instead.

**`TRANSPORT_SKIPS`** = `PromCounter('omi_notes_agent_transport_skips_total', 'Agentic notes skipped by transport eligibility reason', ['reason']`

**`_WORDS_PER_MINUTE`** = `150`


## Functions

### `naming_leads(packet: Mapping[str, Any]) -> list[str]`

Names strong enough that a note naming nobody is sent back once to check them.

### `transport_ready(model: Any) -> bool`

Only the gateway client has the tool transport this agent requires.

### `transport_skip_reason(uid: Optional[str], model: Any) -> Optional[str]`

Low-cardinality reason this request cannot use the owner tools.

### `agentic_notes_payload(*, uid: Optional[str], prefix: Any, model: Any, capture_evidence: str, words: int, frames: Sequence[NotesFrameImage], kwargs: dict[str, Any]) -> Optional[dict[str, Any]]`

A validated ``submit_notes`` payload, or None to keep the one-shot path.

## Internal functions

### `_window_end(started_at: datetime, finished_at: Any, words: int) -> datetime`
