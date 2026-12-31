# `server.schemas.ai`

<small>`server/schemas/ai.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/schemas/ai.py)</small>

Pydantic models for AI-related endpoints and functionality.

## class `QueryRequest(BaseModel)`

Request model for AI queries.

- **`query`** = `str`
- **`chat_id`** = `Optional[str]`
- **`temperature`** = `Optional[float]`
- **`max_tokens`** = `Optional[int]`

Nested classes: `Config`

## class `QueryResponse(BaseModel)`

Response model for AI queries.

- **`response`** = `str`
- **`chat_id`** = `str`
- **`tokens_used`** = `int`
- **`model`** = `str`

Nested classes: `Config`

## class `ChatMessage(BaseModel)`

A single message in a chat conversation.

- **`role`** = `str`
- **`content`** = `str`
- **`timestamp`** = `datetime`

### `validate_role(cls, v)`

`@validator('role')`

## class `ChatHistory(BaseModel)`

A conversation history between user and AI.

- **`chat_id`** = `str`
- **`user_id`** = `int`
- **`title`** = `Optional[str]`
- **`messages`** = `List[ChatMessage]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`metadata`** = `Dict[str, Any]`

## class `AIConfig(BaseModel)`

Configuration for AI model parameters.

- **`model_name`** = `str`
- **`temperature`** = `float`
- **`max_tokens`** = `int`
- **`top_p`** = `float`
- **`frequency_penalty`** = `float`
- **`presence_penalty`** = `float`
- **`stop`** = `Optional[List[str]]`
