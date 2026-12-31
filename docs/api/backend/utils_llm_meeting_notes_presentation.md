# `utils.llm.meeting_notes_presentation`

<small>`utils/llm/meeting_notes_presentation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/meeting_notes_presentation.py)</small>

Bounded repair orchestration for generated conversation-note presentation.

## Functions

### `has_note_content(structured: Structured) -> bool`

### `enforce_static_conversation_note_presentation(structured: Structured, transcript_segment_ids: Optional[Iterable[object]], *, title_people: Sequence[str] = ()) -> None`

Apply presentation repairs within shaped notes' single model-turn budget.

### `enforce_conversation_note_presentation(structured: Structured, *, raw_response: str, model: Any, messages: list[Any], extraction_parser: Any, transcript_segment_ids: Optional[Iterable[object]], post_parse_validator: Optional[Callable[[Structured], None]] = None) -> Structured`

Apply static repair, one targeted revision, then a sanitized fallback.

## Internal functions

### `_response_text(response: Any) -> str`

### `_record_contract(*, outcome: str, reasons: Iterable[str]) -> None`

### `_record_fallback(*, reason: str) -> None`
