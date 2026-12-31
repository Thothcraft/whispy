# `utils.retrieval.rag`

<small>`utils/retrieval/rag.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/rag.py)</small>

## Functions

### `retrieve_for_topic(uid: str, topic: str, start_timestamp: Optional[int], end_timestamp: Optional[int], k: int, memories_id: defaultdict[str, List[str]]) -> List[str]`

### `retrieve_memories_for_topics(uid: str, topics: List[str], dates_range: List[datetime]) -> Tuple[defaultdict[str, List[str]], List[Dict[str, Any]]]`

### `build_conversation_context(memory: Conversation, topics: List[str], people: Optional[List[Person]] = None, user_name: Optional[str] = None, clock: Optional[DisplayClock] = None) -> str | None`

### `get_better_conversation_chunk(memory: Conversation, topics: List[str], context_data: Dict[str, str], people: Optional[List[Person]] = None, user_name: Optional[str] = None, clock: Optional[DisplayClock] = None) -> None`

### `retrieve_rag_conversation_context(uid: str, memory: Conversation) -> Tuple[str, List[Conversation]]`
