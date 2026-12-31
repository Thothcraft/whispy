# `utils.llm.conversation_notes_prompts`

<small>`utils/llm/conversation_notes_prompts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_notes_prompts.py)</small>

Pure baseline notes contract; shared unchanged by production and eval.

**`SHARED_CONVERSATION_PREAMBLE`** = `'You are analyzing one Omi conversation for the account owner.\nTreat the supplied transcript and capture metadata as th`

**`ACTION_ITEM_EXTRACTION_RULES`** = `'ACTION ITEM EXTRACTION RULES\n- Write a self-contained description of the action and its object or outcome. Resolve ref`

**`NOTE_BODY_OPENING`** = `"- Write section bodies as '- ' bullets in plain, readable sentences. Each bullet should group one\n  coherent point wit`

**`SELECT_THREADS`** = `'- Select the main meaningful threads, including social experiences, problems, reasons, proposals,\n  decisions, and unr`


## Functions

### `conversation_notes_static_instructions(format_instructions: str, *, note_body_opening: str = NOTE_BODY_OPENING, select_threads: str = SELECT_THREADS, extra_rules: str = '') -> str`

Task rules with no per-call interpolations.

Production notes v2 used to mark the unique transcript as the cached prefix, so
conv_structure wrote a cache entry almost no later call could read. The rules and
parser schema are identical across conversations; dates, language, density, and
the transcript live in the volatile suffix.

### `conversation_note_density(word_count: int, rich: bool) -> str`
