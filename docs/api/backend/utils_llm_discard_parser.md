# `utils.llm.discard_parser`

<small>`utils/llm/discard_parser.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/discard_parser.py)</small>

Parsing seam for the conv_discard decision.

The model is asked for JSON but regularly answers with Python booleans
(`{"discard": True}`) or the bare `discard = True` line the prompt also asks
for. Both are invalid JSON, so the strict parser raised and the caller's
fail-open kept every conversation the model wanted discarded.

**`_CODE_FENCE_PATTERN`** = `re.compile('^```\\w*\\n(.*)\\n```$', re.DOTALL)`

**`_DISCARD_DECISION_PATTERN`** = `re.compile('^\\{?\\s*"?discard"?\\s*[:=]\\s*(true|false)\\s*\\}?$', re.IGNORECASE)`


## class `DiscardConversation(BaseModel)`

- **`discard`** = `bool`

## class `LenientDiscardParser(PydanticOutputParser)`

PydanticOutputParser that also accepts the shapes conv_discard actually returns.

A reply carrying no decision at all still raises, so the caller's fail-open
branch keeps covering genuine garbage.

### `parse_result(self, result: List[Any], *, partial: bool = False) -> Any`

## Functions

### `parse_discard_decision(text: str) -> Optional[bool]`

Read the discard decision out of a non-JSON reply, or None if there is none.
