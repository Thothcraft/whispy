# `aiagent.handler.query`

<small>`aiagent/handler/query.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/handler/query.py)</small>

AI Core Module

This module handles the core AI functionality, including:
- Communication with the OPENAI API
- Query generation with context
- Response processing

**`_MODULE_PATH`** = `os.path.dirname(os.path.abspath(__file__))`

**`_BOT_PATH`** = `os.path.dirname(_MODULE_PATH)`

**`DEFAULT_DATA_PATH`** = `os.path.join(_BOT_PATH, 'data')`

**`CURRENT_USER_ID`** = `ContextVar('current_user_id', default=None)`


## Functions

### `query_openai(query: str, long_term_memory: LongTermMemoryManager, short_term_memory: ShortTermMemoryManager, max_tokens: int = 1024, temperature: float = 0.7, aux_data: Optional[Dict[str, Any]] = None) -> str`

Send a query to OPENAI's model with context.

Includes context from:
- User profile and preferences stored in long_term_memory.json (if provided).
- Content of files found in the 'references' directory.
- The conversation will be summarized and stored in short_term_memory.json.

Args:
    query: The user's question
    long_term_memory: User profile and preferences information
    max_tokens: Maximum tokens in response (default: 1024)
    temperature: Response randomness (0-1, default: 0.7)

Returns:
    str: The AI's response, or an error message if the query fails.
#

### `summarize_conversation(query: str, response: str) -> str`

Create a brief summary of the conversation.

Uses the same AI model to generate a concise summary for memory storage.

Args:
    query: The user's question
    response: The AI's answer

Returns:
    str: A brief summary of the conversation

### `update_memory(query: str, response: str, memory: BaseMemoryManager)`

### `ask_ai(query: str, max_tokens: int = 1024, temperature: float = 0.7, client_dir: Optional[str] = None, aux_data: Optional[Dict[str, Any]] = None, update_memory: bool = True) -> str`

Query the AI with a given query and optional auxiliary data.

Args:
    query: The user's question
    aux_data: Optional auxiliary data to include in the context
    max_tokens: Maximum tokens in response
    temperature: Response randomness (0.0-1.0)
    update_memory: Whether to update memory with the conversation

Returns:
    str: The AI's response
