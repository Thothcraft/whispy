# `utils.conversations.episode_evidence`

<small>`utils/conversations/episode_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/episode_evidence.py)</small>

Pure episode evidence adapters, rendering, and structural claim validation.

**`_PROVENANCE_KINDS`** = `{'said': {'speech'}, 'shown': {'screen_frame', 'screen_ocr', 'roster', 'device_state'}, 'written': {'roster', 'screen_oc`


## class `EvidenceItem(BaseModel)`

- **`id`** = `str`
- **`source_kind`** = `SourceKind`
- **`time`** = `str | None`
- **`actor`** = `str | None`
- **`content`** = `str`
- **`source_ref`** = `str | None`
- **`wake_word_invocation`** = `bool`
- **`diarization_key`** = `str | None`

## Functions

### `evidence_time(value: Any) -> str | None`

### `capture_evidence(conversation: Any, *, transcript: str = '', speaker_map: Mapping | None = None, roster: Any = None, desktop_capture: bool = False) -> list[EvidenceItem]`

### `meeting_evidence(roster: Any, calendar: Any, frames: Sequence[Any]) -> list[EvidenceItem]`

### `context_pack_evidence(pack: Any) -> list[EvidenceItem]`

### `open_task_evidence(tasks: Sequence[dict]) -> list[EvidenceItem]`

### `episode_evidence_aliases(items: Sequence[Any]) -> dict[str, str]`

Short prompt-local IDs; durable annotations retain original evidence IDs.

### `restore_episode_claim_ids(claims: Sequence[Any], items: Sequence[Any]) -> None`

### `render_episode_evidence(items: Sequence[EvidenceItem]) -> str`

### `claim_violations(structured: Structured, items: Sequence[EvidenceItem], *, drop_invalid: bool = False) -> set[str]`

Validate source IDs, target spans, coverage; never infer factual truth.

## Internal functions

### `_item(kind: SourceKind, index: Any, content: Any, *, time = None, actor = None, ref = None)`

### `_screen_tile_names(row: dict) -> tuple[dict, dict] | None`

Move structured tile names out of an observed screen row.

``visible_names`` is already a field on frame evidence. This does not parse
window titles, chat chrome, or free text. A name merely shown on a tile is
expected context; the rest of the frame stays an observation.

### `_split_writer_evidence(rows: Sequence[dict]) -> tuple[list[dict], list[dict]]`

Keep expectations out of the actor list the writer would read as attendance.
