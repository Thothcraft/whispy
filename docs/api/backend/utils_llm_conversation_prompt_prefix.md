# `utils.llm.conversation_prompt_prefix`

<small>`utils/llm/conversation_prompt_prefix.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_prompt_prefix.py)</small>

Conversation cache routing; prompt text is built by conversation_prompt_context.

## Functions

### `shared_conversation_cache_supported() -> bool`

Return true only when notes and L1 memory reach the same OpenAI model cache.
