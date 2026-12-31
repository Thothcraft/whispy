# `utils.llm.persona`

<small>`utils/llm/persona.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/persona.py)</small>

## Functions

### `initial_persona_chat_message(uid: str, app: Optional[App] = None, messages: List[Message] = []) -> str`

### `answer_persona_question_stream(uid: str, app: App, messages: List[Message], callbacks: List[Any]) -> str`

### `condense_memories(memories: List[str], name: str) -> str`

### `generate_persona_description(memories: Any, name: str) -> str`

### `condense_conversations(conversations: List[str]) -> str`

### `condense_tweets(tweets: Any, name: str) -> str`

### `generate_twitter_persona_prompt(tweets: Any, name: str) -> str`

### `generate_persona_intro_message(prompt: str, name: str) -> str`

## Internal functions

### `_content_str(response: Any) -> str`

Extract string content from an LLM response (langchain content is typed as a union).
