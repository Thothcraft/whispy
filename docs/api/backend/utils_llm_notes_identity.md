# `utils.llm.notes_identity`

<small>`utils/llm/notes_identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_identity.py)</small>

Server-owned identity evidence for notes. People search is spelling data, never a voice binding.

**`IDENTITY_REPAIR_ENV`** = `'SPEAKER_IDENTITY_REPAIR_ENABLED'`

**`_TEXT_FIELDS`** = `frozenset(('title', 'overview', 'heading', 'body_markdown', 'description', 'context', 'owner_name', 'text', 'name', 'evi`


## class `NotesIdentity`

Decorators: `dataclass`

- **`speaker_names`** = `tuple[tuple[str, str | None], ...]`
- **`meeting_names`** = `tuple[str, ...]`
- **`owner_names`** = `tuple[str, ...]`
- **`transcript`** = `str`
- **`corrections`** = `tuple[str, ...]`
- **`screen_bindings`** = `tuple[tuple[str, str], ...]`

### `supported(self, name: str, speaker: str | None = None) -> bool`

## Functions

### `notes_identity(prefix: Any, inputs: Mapping[str, Any], packet: Mapping[str, Any] | None = None) -> NotesIdentity`

Take only server-supplied, conversation-tied fields; never parse model evidence lines.

### `repair_identity(submission: Mapping[str, Any], identity: NotesIdentity) -> tuple[dict[str, Any], list[str]]`

Reject unsupported participant bindings, never catalog-only prose mentions.

A heard name can survive as a hedged rendering, never as a verified participant
or a title lead. No probabilities or speaker labels are invented here.

### `screen_speaker_bindings(identity: NotesIdentity) -> list[dict[str, str]]`

Shared evidence for agentic and one-shot notes, including legacy packets.

## Internal functions

### `_pattern(name: str) -> re.Pattern[str]`

### `_corrected_name(name: str, corrections: tuple[str, ...]) -> bool`
