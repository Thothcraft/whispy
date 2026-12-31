# `utils.retrieval.tools.action_item_tools`

<small>`utils/retrieval/tools/action_item_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/action_item_tools.py)</small>

Tools for accessing and managing user action items.

**`MAX_ACTION_ITEMS_FOR_LLM`** = `200`

**`MAX_RESULT_CHARS`** = `60000`


## Functions

### `get_action_items_tool(limit: int = 50, offset: int = 0, completed: Optional[bool] = None, conversation_id: Optional[str] = None, start_date: Optional[str] = None, end_date: Optional[str] = None, due_start_date: Optional[str] = None, due_end_date: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Retrieve the user's action items (tasks, to-dos) with optional filters.

Action items are tasks or to-dos that have been extracted from the user's conversations
or manually created. Each action item has a description, completion status, optional due date,
and may be linked to a conversation.

Use this tool when:
- User asks "what are my tasks?" or "show me my to-dos" or "what should i focus on"
- User wants to see pending or completed action items
- User asks about tasks from a specific conversation
- User asks about tasks due in a certain time period
- User wants to know what they need to do
- **ALWAYS use this tool when the user asks about their tasks or action items**

Filtering guidance:
- **CRITICAL**: By default, ALWAYS use due_start_date/due_end_date (DUE dates) for time-based queries
- **ONLY use start_date/end_date (CREATION dates) when the user explicitly asks about when tasks were created**

Date parameter priority:
1. **PRIMARY (use by default)**: due_start_date/due_end_date for filtering by when tasks are DUE
   - "tasks for today" → use due_start_date/due_end_date for today
   - "tasks this week" → use due_start_date/due_end_date for this week
   - "what do I need to do tomorrow" → use due_start_date/due_end_date for tomorrow
   - "upcoming tasks" → use due_start_date/due_end_date

2. **SECONDARY (only when explicitly requested)**: start_date/end_date for filtering by CREATION date
   - "tasks I created today" → use start_date/end_date for today
   - "tasks I added yesterday" → use start_date/end_date for yesterday
   - "tasks created this week" → use start_date/end_date for this week

Other filters:
- Use completed=False to get only pending tasks (default for most queries)
- Use completed=True to get only completed tasks
- Use conversation_id to get tasks from a specific conversation
- Default limit is 50, which is suitable for most queries
- Prefer date or status filters over a large limit: only the most relevant items are returned to
  stay within the chat context, and a broad pull is summarized rather than listed in full

Args:
    limit: Number of action items to retrieve (default: 50, max: 500)
    offset: Pagination offset for retrieving additional items (default: 0)
    completed: Filter by completion status (None=all, True=completed, False=pending)
    conversation_id: Filter by conversation ID that generated the action item
    start_date: Filter by creation date - items created after this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T15:00:00-08:00")
    end_date: Filter by creation date - items created before this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T23:59:59-08:00")
    due_start_date: Filter by due date - items due after this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T15:00:00-08:00")
    due_end_date: Filter by due date - items due before this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T23:59:59-08:00")

Returns:
    Formatted list of action items with their details.

### `create_action_item_tool(description: str, due_at: Optional[str] = None, conversation_id: Optional[str] = None, config: RunnableConfig = None, *, due_in_minutes: Optional[int] = None) -> str`

`@tool`

Create a new action item (task/to-do) for the user.

**ONLY use this tool when user EXPLICITLY asks to create a task:**
- "add task...", "create a task...", "remind me to..."
- "add to my list...", "add these tasks..."
- "I need to do X tomorrow" (clear commitment language)

**DO NOT use this tool when:**
- User asks a question ("how would this help?", "what do you think?")
- User acknowledges something ("nice", "I like it", "sounds good")
- You're giving advice or suggestions
- User is exploring ideas without committing to action

**Task description rules:**
- Keep descriptions SHORT: 5-10 words max
- Just the action, no explanations
- Good: "Ship mentor to production"
- Bad: "Ship mentor to production - Make the mentor/goal-tracking flow usable end-to-end"

Args:
    description: Short task description (5-10 words, just the action)
    due_at: Optional due date (ISO format with timezone: YYYY-MM-DDTHH:MM:SS+HH:MM)
    due_in_minutes: Relative reminder interval; anchored to original message time on channels. Do not also pass due_at.
    conversation_id: Optional conversation ID this task came from

Returns:
    Brief confirmation message.

### `update_action_item_tool(action_item_id: str, completed: Optional[bool] = None, description: Optional[str] = None, due_at: Optional[str] = None, delete: bool = False, clear_due_date: bool = False, config: RunnableConfig = None) -> str`

`@tool`

Update or soft-delete a task only when the user asks or confirms a proposed correction.
Deletion is reversible. clear_due_date removes a due date.

Use this tool when:
- User asks to mark a task as complete/done
- User asks to mark a task as incomplete/pending
- User wants to change a task's description
- User wants to set or change a task's due date
- User says things like "mark task X as done", "complete the first task", "change task description"

**CRITICAL**: To update an action item, you MUST first use get_action_items_tool to retrieve the action_item_id.
The ID is shown in the output of get_action_items_tool.

Examples:
- "Mark the first task as complete" -> First call get_action_items_tool, then use the ID from item #1
- "Complete the task about buying milk" -> First call get_action_items_tool, find the matching task, then use its ID
- "Change the due date of my meeting task" -> First call get_action_items_tool, find the task, then use its ID

Due date formatting:
- Use ISO format with timezone: YYYY-MM-DDTHH:MM:SS+HH:MM
- Example: "2024-01-20T14:30:00-08:00" for January 20, 2024 at 2:30 PM in PST

Args:
    action_item_id: The ID of the action item to update (get this from get_action_items_tool)
    completed: Set completion status (True=completed, False=pending, None=no change)
    description: New description for the action item (None=no change)
    due_at: New due date in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-20T14:30:00-08:00") (None=no change)

Returns:
    Confirmation message about the update.

## Internal functions

### `_cap_action_items_for_llm(items: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], bool]`

Keep at most ``MAX_ACTION_ITEMS_FOR_LLM`` action items for the chat model.

Items arrive in the order the database returned them, so this keeps the first ones. Returns
``(capped_list, truncated)`` where ``truncated`` is True when some rows were dropped.

### `_bounded_action_items_result(result: str, truncated: bool, order: str = 'database order') -> str`

Apply a hard character budget and, when the set was truncated, append a note telling the
model to summarize what it has and to offer to narrow, so it answers instead of freezing.

The note deliberately does not claim a total count: the database query is capped by ``limit``,
so the rows in hand are a page and not necessarily the full set, and stating a total would
mislead. When clipping for size, cut back to the last complete line so a record is not sliced
mid-field.
