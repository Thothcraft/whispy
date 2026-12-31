# `server.desktop_chat`

<small>`server/desktop_chat.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/desktop_chat.py)</small>

OpenAI-compatible local inference for the existing desktop agent clients.

**`_CTRL`** = `__import__('re').compile('<\\|[^>]*\\|>')`

**`_FINAL_MARK`** = `'<|channel|>final<|message|>'`

**`_EOS_MARK`** = `'<|end|>'`


## class `_StreamSanitizer` *(internal)*

Hold SSE deltas until the final channel starts, then forward text
only — clients never see reasoning or control tokens.

### `__init__(self) -> None`

### `feed(self, chunk: bytes)`

## Functions

### `async completions(request: Request, _user: User = Depends(local_owner))`

`@router.post('/v2/chat/completions')`

## Internal functions

### `_visible_text(raw: str) -> str`

gpt-oss emits harmony channels + control tokens as plain text when
llama-server's template doesn't split them: analysis monologue,
tool-call channels and <|end|><|start|> markers all land in content.
Keep only the final-channel segment; if the model never reached it,
keep clean pre-channel prose and drop the rest.

### `_sanitize_body(doc: dict) -> dict`
