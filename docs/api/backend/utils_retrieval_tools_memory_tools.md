# `utils.retrieval.tools.memory_tools`

<small>`utils/retrieval/tools/memory_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/memory_tools.py)</small>

Tools for accessing user memories and facts.

**`MAX_MEMORIES_FOR_LLM`** = `300`

**`_MEMORY_TRUNCATION_RESERVE`** = `256`


## Functions

### `get_memories_tool(limit: int = 50, offset: int = 0, start_date: Optional[str] = None, end_date: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Retrieve structured FACTS and PREFERENCES about the user (NOT events/incidents).

Memories are STATIC FACTS about the user (name, age, preferences, habits, goals, relationships)
that the system has learned over time. This is DIFFERENT from events/incidents that happened.

**CRITICAL DISTINCTION - Use the right tool:**
- "What's my favorite food?" → USE THIS TOOL (preference/fact)
- "When did I get food poisoning?" → DO NOT USE THIS - use search_conversations_tool (event)
- "Do I like dogs?" → USE THIS TOOL (preference)
- "When did a dog bite me?" → DO NOT USE THIS - use search_conversations_tool (event)
- "What are my hobbies?" → USE THIS TOOL (facts about user)
- "What happened at the party?" → DO NOT USE THIS - use search_conversations_tool (event)

Use this tool ONLY when:
- User asks "what do you know about me?" or "tell me about my preferences"
- You need background context about the user's preferences to personalize responses
- User asks about their interests, goals, habits, or relationships (static facts)
- Questions like "do I like X?", "what's my favorite Y?", "what are my Z?"

DO NOT use this tool when:
- User asks about specific events/incidents (use search_conversations_tool instead)
- Questions like "when did X happen?", "what happened at Y?", "when did I get Z?"

Memory retrieval guidance - choosing the right limit:
- For broad questions about the user ("what do you know about me", "tell me about myself",
  "who am I", "what are all my interests"), use a high limit (e.g. 300) to get a comprehensive
  set of facts.
- For specific questions about a single narrow topic ("what do I know about machine learning"),
  use limit=50-200.
- For a very large memory bank the result is automatically capped to the most relevant memories
  so it cannot overflow context; summarize what is returned and offer to narrow to a specific
  topic if the user needs more.
- Use the offset parameter to page through additional memories when needed.

Args:
    limit: Number of memories to retrieve (default: 50, recommended: 50-200, max per call: 5000)
    offset: Pagination offset for retrieving additional memories beyond the limit (default: 0)
    start_date: Filter memories after this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T15:00:00-08:00")
    end_date: Filter memories before this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T23:59:59-08:00")

Returns:
    Formatted list of facts about the user with categories, dates, and emoji representations.

### `search_memories_tool(query: str, limit: int = 5, config: RunnableConfig = None) -> str`

`@tool`

Search memories using semantic vector search to find relevant facts about the user.

This tool uses AI embeddings to find memories (facts/preferences) that are semantically
similar to your query, even if they don't contain the exact keywords.

**When to use this tool:**
- Searching for specific facts or preferences about the user
- Finding memories related to a concept or theme
- Looking up what the user knows/likes/dislikes about a topic
- Questions like "what do I know about cooking?", "my preferences for travel"

**When NOT to use this tool:**
- For finding when specific events happened (use search_conversations_tool instead)
- Questions like "when did X happen?", "what happened at Y?"

**Examples:**
- "cooking preferences" → finds memories about food, cooking habits
- "work goals" → finds career-related facts and goals
- "family members" → finds memories about relationships

Args:
    query: Natural language description of what to search for (required)
    limit: Number of memories to retrieve (default: 5, max: 20)

Returns:
    Formatted string with semantically matching memories ranked by relevance.

## Internal functions

### `_memory_truncation_suffix(shown: int) -> str`

### `_publish_memory_refs(configurable, memories)`

### `_channel_empty_memories(date_info = '')`

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_memory_tools_blocked_by_chat_scope(configurable: Any) -> Optional[str]`

Conversation hard-scope cannot be honored by global memory tools (#4515).

### `_memory_in_scope(created_at: Optional[datetime], start_dt: Optional[datetime], end_dt: Optional[datetime]) -> bool`

### `_parse_date_from_chat_scope(value: object) -> Optional[datetime]`

### `_memory_read_date(memory: object) -> Optional[datetime]`

Use memory creation time for date ranges and display.
