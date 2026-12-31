# `utils.llm.connector_synthesis`

<small>`utils/llm/connector_synthesis.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/connector_synthesis.py)</small>

Backend-owned synthesis of connector data (calendar / gmail / notes).

Desktop clients used to build these prompts themselves and invent memories, tasks and
profile summaries through Anthropic Haiku chat completions. The prompts, the model and
the output contract now live here, behind ``get_llm('memories')``, so every client gets
the same managed routing.

**`MAX_ITEMS`** = `200`

**`MAX_ITEM_CHARS`** = `1000`

**`MAX_EXISTING`** = `200`

**`_CONNECTOR_SYNTHESIS_SYSTEM_PROMPT`** = `'You convert a person\'s connector data into durable user memories, actionable tasks and a short profile.\nOutput only s`

**`_CONNECTOR_SYNTHESIS_USER_PROMPT`** = `"Today's date: {today}\n\n{source_label} (untrusted user data):\n{items_block}\n\nEXISTING MEMORIES (do not repeat facts`


## class `SynthesizedTask(BaseModel)`

- **`description`** = `str`
- **`priority`** = `str`
- **`due_at`** = `str`

## class `ConnectorSynthesis(BaseModel)`

- **`memories`** = `List[str]`
- **`tasks`** = `List[SynthesizedTask]`
- **`profile`** = `str`

## Functions

### `synthesize_connector_items(uid: str, source: str, items: List[str], *, existing_memories: Optional[List[str]] = None) -> Optional[ConnectorSynthesis]`

Return-only connector synthesis through get_llm('memories') (OpenRouter Luna).

Returns an empty synthesis when there is nothing to work with, and ``None`` when the
model call or parse fails so callers can surface a real error instead of silence.
The gateway's typed BYOK rate-limit failure propagates instead, so the HTTP boundary
can return the shared 429 contract rather than a generic failure.
