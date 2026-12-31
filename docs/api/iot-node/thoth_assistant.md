# `thoth.assistant`

<small>`thoth/assistant.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/assistant.py)</small>

Personal assistant on the node — local LLM with a JSON memory file and
live context timeline (thothcraft earbuds/voice feature).

Wraps :class:`~thoth.ai_services.AIServices.chat` with:

* **Memory** — ``memory.json`` in the AI state dir::

      {
        "facts": {"<key>": "<value>"},        # durable user facts
        "people": {"<name>": "<note>"},       # who is who
        "preferences": {"<key>": "<value>"},  # how the user wants things
        "summary": "<rolling paragraph>",     # what happened lately
        "history": [{"role", "text", "ts"}]   # bounded chat log
      }

  ``history`` appends after every turn; the ``facts``/``people``/
  ``preferences``/``summary`` fields are updated by a second, cheap
  "reflect" pass at the end of each chat (``settings.reflect``), which
  asks the model for a compact JSON patch and merges it best-effort.

* **Context timeline** — a ``context_fn`` supplied by the daemon returns
  recent node events (presence/zone/activity predictions, gestures,
  digital-activity samples) inside ``settings.history_s``; they go into
  the system prompt so the assistant can answer "what was I doing" and
  notice the room around it.

* **Settings** — stored inside the same memory doc under ``settings`` so
  GET/PUT is a single file:

      history_s (float)  how far back the context timeline reaches
      max_tokens (int)   reply budget
      temperature (float)
      reflect (bool)     post-chat memory update pass
      persona (str)      system-prompt persona line

Every surface degrades when the LLM isn't configured — ``chat`` returns
``{"status": "unavailable", ...}`` like ``AIServices.chat``.

**`_HISTORY_MAX`** = `100`


## class `Assistant`

Owns memory.json + builds the chat context; one per daemon.

### `__init__(self, ai: Any, memory_path: Path, context_fn: Optional[Callable[[float], List[Dict[str, Any]]]] = None)`

### `memory(self) -> Dict[str, Any]`

### `put_memory(self, patch: Dict[str, Any]) -> Dict[str, Any]`

App-side edit: shallow-merge facts/people/preferences, replace
summary, merge settings. History is append-only via chat.

### `clear_memory(self) -> Dict[str, Any]`

### `chat(self, text: str, max_tokens: Optional[int] = None, reflect: Optional[bool] = None) -> Dict[str, Any]`

One turn: memory+timeline context → LLM → history + memory update.

**Internal methods**

### `_load(self) -> Dict[str, Any]`

### `_save(self, mem: Dict[str, Any]) -> None`

### `_merge_settings(mem: Dict[str, Any], patch: Dict[str, Any]) -> None`

`@staticmethod`

### `_timeline_text(self, mem: Dict[str, Any]) -> str`

### `_system_prompt(self, mem: Dict[str, Any]) -> str`

### `_reflect(self, user_text: str, reply: str) -> None`

Post-chat memory pass — one small completion producing a JSON
patch merged into facts/people/preferences/summary.

## Internal functions

### `_default_memory() -> Dict[str, Any]`
