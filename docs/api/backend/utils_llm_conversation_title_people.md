# `utils.llm.conversation_title_people`

<small>`utils/llm/conversation_title_people.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_title_people.py)</small>

General-path conversation titles name the identified people (#3602).

Rich meeting notes carry their own roster-based title rules. The general notes
path gets a static TITLE block (identical across conversations, so the cached
prefix is unchanged) and a volatile PEOPLE IN THIS CONVERSATION block naming the
non-owner people and the account owner from ``ConversationPromptPrefix``.

**`GENERAL_TITLE_RULES`** = `'TITLE\n- Write a specific headline of at most 10 words about the central topic or outcome.\n- When PEOPLE IN THIS CONVE`


## Functions

### `general_title_static_instructions(instructions: str, format_instructions: str) -> str`

Append general title rules before the shaped writer's parser schema.

### `title_people_block(prefix: ConversationPromptPrefix) -> str`

Name the identified people and the account owner for the TITLE rules.
