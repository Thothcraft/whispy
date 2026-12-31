# `models.daily_summary`

<small>`models/daily_summary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/daily_summary.py)</small>

## class `DailySummaryActionItem(BaseModel)`

- **`description`** = `Optional[str]`
- **`priority`** = `Optional[str]`
- **`source_conversation_id`** = `Optional[str]`
- **`completed`** = `Optional[bool]`

## class `DailySummaryTopicHighlight(BaseModel)`

- **`topic`** = `Optional[str]`
- **`emoji`** = `Optional[str]`
- **`summary`** = `Optional[str]`
- **`conversation_ids`** = `Optional[List[str]]`

## class `DailySummaryUnresolvedQuestion(BaseModel)`

- **`question`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`

## class `DailySummaryDecisionMade(BaseModel)`

- **`decision`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`

## class `DailySummaryKnowledgeNugget(BaseModel)`

- **`insight`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`

## class `DailySummaryDayStats(BaseModel)`

- **`total_conversations`** = `Optional[int]`
- **`total_duration_minutes`** = `Optional[int]`
- **`action_items_count`** = `Optional[int]`
- **`memories_created`** = `Optional[int]`
- **`action_items_created`** = `Optional[int]`
- **`watching_minutes`** = `Optional[int]`
- **`proactive_moments`** = `Optional[int]`
- **`memories_learned_count`** = `Optional[int]`
- **`summarized_conversations`** = `Optional[int]`
- **`watching_minutes_unit`** = `str`
- **`watching_minutes_basis`** = `Optional[str]`
- **`watching_coverage`** = `Optional[str]`
- **`reported_device_watching_minutes`** = `Optional[int]`

## class `DailySummaryLocationPin(BaseModel)`

- **`latitude`** = `Optional[float]`
- **`longitude`** = `Optional[float]`
- **`address`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`
- **`time`** = `Optional[str]`

## class `DailySummaryResponse(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `Optional[str]`
- **`date`** = `Optional[str]`
- **`created_at`** = `Optional[datetime]`
- **`headline`** = `Optional[str]`
- **`overview`** = `Optional[str]`
- **`day_emoji`** = `Optional[str]`
- **`stats`** = `Optional[DailySummaryDayStats]`
- **`highlights`** = `Optional[List[DailySummaryTopicHighlight]]`
- **`action_items`** = `Optional[List[DailySummaryActionItem]]`
- **`unresolved_questions`** = `Optional[List[DailySummaryUnresolvedQuestion]]`
- **`decisions_made`** = `Optional[List[DailySummaryDecisionMade]]`
- **`knowledge_nuggets`** = `Optional[List[DailySummaryKnowledgeNugget]]`
- **`memories_learned`** = `List[LearnedMemoryRef]`
- **`locations`** = `Optional[List[DailySummaryLocationPin]]`

## class `DailySummariesResponse(BaseModel)`

- **`summaries`** = `List[DailySummaryResponse]`
