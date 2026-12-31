# `utils.conversations.v3.models`

<small>`utils/conversations/v3/models.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/models.py)</small>

Gateway-only outline and notes clients; existing notes prompts stay authoritative.

## class `CallEvents(BaseCallbackHandler)`

### `__init__(self, kind)`

### `on_chat_model_start(self, serialized, messages, **kwargs)`

## class `SectionEvents(BaseCallbackHandler)`

### `__init__(self, emit)`

### `on_llm_new_token(self, token, **kwargs)`

## Functions

### `get_or_create_omi_gateway_llm(*args, **kwargs)`

Gateway model, with LangChain providers loaded on first use.

process_conversation imports v3 at module load; that import must not pull in
every chat-model provider.

### `notes_mode(uid, *, foreground = False, emit = None)`

`@contextmanager`

### `active()`

### `notes_client()`

### `outline(uid, messages)`

### `foreground()`

### `short_tasks(uid, conversation)`

Keep the existing task extraction rules without buying a short summary.

## Internal functions

### `_action_items(text)`

The action items from the first complete JSON value in the reply.

Tolerates a code fence or prose around it. An object must carry an ``action_items`` list; a bare
array is taken as the list. Anything else raises so the task retries.
