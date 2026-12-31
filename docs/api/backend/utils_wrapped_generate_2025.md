# `utils.wrapped.generate_2025`

<small>`utils/wrapped/generate_2025.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/wrapped/generate_2025.py)</small>

Wrapped 2025 generation logic.

Computes analytics from user's 2025 data and generates LLM-based insights.

**`YEAR_2025_START`** = `datetime(2025, 1, 1, 0, 0, 0, tzinfo=timezone.utc)`

**`YEAR_2025_END`** = `datetime(2026, 1, 1, 0, 0, 0, tzinfo=timezone.utc)`

**`SIGNATURE_PHRASES`** = `["let's do this", 'sounds good', 'makes sense', 'i think', 'we should', 'let me', 'i need to', 'we need to', "that's int`

**`DECISION_ARCHETYPES`** = `[{'name': 'Reflective Executor', 'description': 'You think deeply, then move decisively.', 'traits': ['high_completion_r`


## Functions

### `generate_wrapped_2025(uid: str, year: int = 2025)`

`@generated_compute_scoped`

Generate Wrapped 2025 for a user.

This fetches all 2025 data, computes analytics, generates LLM insights,
and stores the result in Firestore.

## Internal functions

### `_content_str(response: Any) -> str`

Extract a string from an LLM response's content.

### `_update_progress(uid: str, year: int, step: str, pct: float)`

Update generation progress.

### `_compute_conversation_duration(conv: Conversation) -> float`

Compute conversation duration in seconds.

### `_find_signature_phrases(conversations: List[Conversation], sample_size: int = 50) -> Dict[str, int]`

Find signature phrases in user's conversations (sample for performance).

### `_determine_archetype_with_llm(conversations: List[Conversation], stats: Dict[str, Any]) -> Dict[str, str]`

Use Gemini to determine decision style archetype based on conversation patterns.

### `_find_top_phrases_with_llm(conversations: List[Conversation]) -> List[Dict[str, Any]]`

Use Gemini to find the user's top 5 most used phrases.

### `_build_conversations_context(conversations: List[Conversation], max_chars: int = 800000) -> str`

Build a context string from conversations for Gemini analysis (title + overview for broad coverage).

### `_analyze_memorable_days_with_llm(conversations: List[Conversation]) -> Dict[str, Any]`

Use Gemini to analyze and find the most memorable days of the year.

### `_find_funniest_event_with_llm(conversations: List[Conversation]) -> Dict[str, Any]`

Use Gemini to find the funniest event/moment from the year.

### `_find_most_embarrassing_event_with_llm(conversations: List[Conversation]) -> Dict[str, Any]`

Use Gemini to find the most embarrassing moment from the year.

### `_find_top_buddies_with_llm(conversations: List[Conversation]) -> List[Dict[str, Any]]`

Use Gemini to find the top 5 people the user interacted with most.

### `_find_obsessions_with_llm(conversations: List[Conversation]) -> Dict[str, Any]`

Find what shows, movies, books, celebrities, and food the user couldn't stop talking about.

### `_find_movie_recommendations_with_llm(conversations: List[Conversation]) -> List[str]`

Find 5 movies the user would recommend to friends based on their conversations.

### `_find_struggles_and_wins_with_llm(conversations: List[Conversation]) -> Dict[str, Any]`

Find the biggest struggle and personal win of the year.

### `_compute_all_stats(conversations: List[Conversation], action_items: List[Dict[str, Any]]) -> Dict[str, Any]`

Compute all analytics stats from conversations and action items.

### `_send_wrapped_ready_notification(uid: str)`

Send push notification that Wrapped is ready.
