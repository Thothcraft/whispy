# `models.daily_summary_payload`

<small>`models/daily_summary_payload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/daily_summary_payload.py)</small>

## class `DailySummaryHighlight(BaseModel)`

- **`topic`** = `str`
- **`emoji`** = `str`
- **`summary`** = `str`
- **`conversation_numbers`** = `list[int]`

## class `DailySummaryQuestion(BaseModel)`

- **`question`** = `str`
- **`conversation_number`** = `int | None`

## class `DailySummaryDecision(BaseModel)`

- **`decision`** = `str`
- **`conversation_number`** = `int | None`

## class `DailySummaryKnowledgeNugget(BaseModel)`

- **`insight`** = `str`
- **`conversation_number`** = `int | None`

## class `DailySummaryDayStatsPayload(BaseModel)`

- **`total_conversations`** = `int`
- **`total_duration_minutes`** = `int`
- **`action_items_count`** = `int`
- **`memories_created`** = `int`
- **`action_items_created`** = `int`
- **`watching_minutes`** = `int`
- **`proactive_moments`** = `int`
- **`memories_learned_count`** = `Optional[int]`
- **`summarized_conversations`** = `Optional[int]`
- **`watching_minutes_unit`** = `str`
- **`watching_minutes_basis`** = `Optional[str]`
- **`watching_coverage`** = `Optional[str]`
- **`reported_device_watching_minutes`** = `Optional[int]`

## class `DailySummaryPayload(BaseModel)`

- **`headline`** = `str`
- **`overview`** = `str`
- **`day_emoji`** = `str`
- **`highlights`** = `list[DailySummaryHighlight]`
- **`unresolved_questions`** = `list[DailySummaryQuestion]`
- **`decisions_made`** = `list[DailySummaryDecision]`
- **`knowledge_nuggets`** = `list[DailySummaryKnowledgeNugget]`
- **`stats`** = `DailySummaryDayStatsPayload | None`

## class `LearnedMemoryRef(BaseModel)`

One memory the day actually produced, addressed by its canonical id.

This is the identity `knowledge_nuggets` never had: a client can render a
native review card and vote or correct through the existing memory
endpoints. Review state (`user_review`, `edited`) is deliberately absent —
clients read it live from the memory so a vote on one device shows on the
other.

- **`memory_id`** = `str`
- **`content`** = `str`
- **`category`** = `str`
- **`captured_at`** = `Optional[datetime]`
