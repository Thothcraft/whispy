# `utils.chat_citations`

<small>`utils/chat_citations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/chat_citations.py)</small>

Final in-app/channel answers share the conversation-card citation contract.

## Functions

### `resolve_conversation_citations(text: str, conversations: list[dict[str, Any]]) -> tuple[str, list[dict[str, Any]]]`

Strip source markers and select their supplied one-based conversation cards.

Preserve first mention order so the bounded card list is deterministic. A set of
the same indices iterates in hash order, so the five-card cap would keep a
different subset. Numeric Markdown links remain links; channel adapters
separately own Markdown rendering. Unknown markers are stripped too, without
inventing a source.
