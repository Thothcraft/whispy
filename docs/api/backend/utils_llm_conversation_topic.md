# `utils.llm.conversation_topic`

<small>`utils/llm/conversation_topic.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_topic.py)</small>

Backend-owned fast topic line (emoji + short title) for a finished conversation.

Desktop clients used to build this prompt themselves and call Anthropic Haiku so a
just-saved conversation would not sit untitled while full processing ran. The prompt,
the model and the output contract now live here, behind ``get_llm('conv_structure')``.

**`MAX_TRANSCRIPT_CHARS`** = `4000`

**`DETERMINISTIC_ANSWERS`** = `Counter('conversation_topic_deterministic_total', 'Topic requests answered without a model call, by bounded reason', ['r`

**`_CONVERSATION_TOPIC_PROMPT`** = `'Summarize this conversation as a topic.\nOutput only structured data matching the format instructions.\n\nRULES:\n- emo`


## class `ConversationTopic(BaseModel)`

- **`emoji`** = `str`
- **`title`** = `str`

## Functions

### `generate_conversation_topic(uid: str, transcript: str, *, conversation_language: str | None = None, segments: Sequence[Mapping[str, Any]] | None = None) -> Optional[ConversationTopic]`

Return-only emoji + short title through get_llm('conv_structure') (OpenRouter Luna).

Returns an empty topic for an empty transcript and ``None`` when the model call or
parse fails, so callers can leave the conversation untitled rather than show noise.
