# `utils.llm.openglass`

<small>`utils/llm/openglass.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/openglass.py)</small>

## class `AsyncVisionLlm(Protocol)`

### `async ainvoke(self, input: object, *, config: dict[str, Any] | None = None, max_completion_tokens: int | None = None) -> object`

## Functions

### `async describe_image(uid: str, base64_data: str, content_type: str = 'image/jpeg') -> str`

Generates a description for a base64 encoded image using a vision model via LangChain.

## Internal functions

### `_response_text(response: object) -> str`
