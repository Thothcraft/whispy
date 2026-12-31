# `utils.llm.external_integrations`

<small>`utils/llm/external_integrations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/external_integrations.py)</small>

**`_DAILY_SUMMARY_GEOCODE_ATTEMPT_CAP`** = `10`


## Functions

### `get_message_structure(text: str, started_at: datetime, language_code: str, tz: str, text_source_spec: Optional[str] = None, output_language_code: Optional[str] = None) -> Structured`

### `summarize_experience_text(text: str, text_source_spec: Optional[str] = None, tz: Optional[str] = None) -> Structured`

### `get_conversation_summary(uid: str, memories: List[Conversation]) -> str`

### `generate_comprehensive_daily_summary(uid: str, conversations: List[Conversation], date_str: str, start_date_utc: Optional[datetime] = None, end_date_utc: Optional[datetime] = None, memories_learned: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]`

Generate a comprehensive daily summary with structured data for storage.

``memories_learned`` is the already-selected review contract from
``utils.memory.learned_today``. It is passed in rather than read here: this
module is the LLM summary builder, and making it reach into the memory stack
would put a Firestore read behind every caller and every test of it.

Returns a dictionary matching the DailySummary model structure.

## Internal functions

### `_daily_summary_depth_copy(value: object) -> tuple[str, str, str]`

Keep one JSON shape while varying only the user's chosen recap detail.

### `_deep_reflection_context(uid: str, date_str: str) -> str`

Supply bounded, older account context only for deep recaps.

These are user-derived records, not instructions. One failed optional read
must not prevent today's recap from being generated.

### `_daily_summary_entry_examples(depth: str) -> tuple[str, str, str]`

### `_content_str(response: Any) -> str`

### `_coerce_structured(response: Any) -> Structured`

### `_basic_daily_summary(date_str: str, total_conversations: int, total_duration_minutes: float, actual_action_items: List[Dict[str, Any]], locations: List[Dict[str, Any]], stats: DailySummaryDayStatsPayload, memories_learned: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]`

### `_total_duration_minutes(conversations: List[Any]) -> float`

Per-conversation duration from the transcript span, not the capture-session window.

`started_at` is the live-socket streaming-session origin, so `finished_at - started_at`
inflated a short dictation inside a long socket to the socket's whole wall window (#4056).
`conversation_duration_seconds` (utils/conversations/duration.py) is the single authority;
it degrades to the wall window only for transcript-free captures.
