# `utils.retrieval.tool_services.transcript_search`

<small>`utils/retrieval/tool_services/transcript_search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tool_services/transcript_search.py)</small>

Direct transcript recall shared by mobile chat and desktop/web tools.

## Functions

### `search_saved_transcripts_text(uid: str, transcript_query: str, *, start_date: datetime | None = None, end_date: datetime | None = None, limit: int = 5, cursor: str | None = None, conversation_id: str | None = None, clock: DisplayClock = DisplayClock.utc(), source_sink: list[dict[str, Any]] | None = None, citation_for: Callable[[Conversation], str] | None = None) -> str`

Search literal words in current authorized transcripts, without any index.

Each call has a fifty-document/six-second budget. Continuation resumes after
the last examined record, including when the result/character cap stops a
page early. Never turn incomplete coverage or a lexical miss into a factual
absence claim.
