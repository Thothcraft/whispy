# `utils.llm.ai_user_profile`

<small>`utils/llm/ai_user_profile.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/ai_user_profile.py)</small>

Backend-owned synthesis of the AI user profile.

``utils.ai_profile_refresh`` selects the sources, runs this synthesis and owns the
stored ``users/{uid}.ai_user_profile``; clients only read and edit it. The return-only
``/v1/users/ai-profile/synthesize`` route still calls this for released desktop builds.

Inspired by the ContextAgent paper (arXiv:2505.14668): a once-daily, LLM-synthesized
"what we know about this user" document injected as grounding context into other AI
pipelines — not a raw memories list.

**`MAX_PROFILE_CHARS`** = `10000`

**`MAX_LINES_PER_SOURCE`** = `500`

**`MAX_LINE_CHARS`** = `1000`

**`MAX_PAST_PROFILES`** = `5`

**`SOURCE_ORDER`** = `('memories', 'tasks', 'goals', 'conversations', 'messages')`

**`_SOURCE_HEADERS`** = `{'memories': 'Memories about the user', 'tasks': 'Recent tasks', 'goals': 'Active goals', 'conversations': 'Recent conve`

**`_STAGE1_SYSTEM_PROMPT`** = `'You are generating a structured user profile that will be injected as context into AI pipelines (task extraction, goal `

**`_STAGE2_SYSTEM_PROMPT`** = `'You are merging a newly generated user profile with historical profiles to create one holistic, up-to-date user profile`

**`_STAGE1_USER_PREAMBLE`** = `'Generate a factual user profile from the following data. Output a flat list of concrete facts (one per line, prefixed w`

**`_STAGE2_USER_PREAMBLE`** = `'Merge the following into one holistic user profile. Under 2000 characters.'`


## class `ProfileSources(BaseModel)`

- **`memories`** = `List[str]`
- **`tasks`** = `List[str]`
- **`goals`** = `List[str]`
- **`conversations`** = `List[str]`
- **`messages`** = `List[str]`

### `cleaned(self) -> 'ProfileSources'`

### `lines_for(self, source: str) -> List[str]`

### `total_items(self) -> int`

### `used_source_names(self) -> List[str]`

## class `ProfileSynthesis(BaseModel)`

- **`profile_text`** = `str`
- **`data_sources_used`** = `List[str]`
- **`item_count`** = `int`

## Functions

### `enforce_char_cap(text: str, cap: int = MAX_PROFILE_CHARS) -> str`

### `synthesize_ai_user_profile(uid: str, sources: ProfileSources, *, past_profiles: Optional[List[str]] = None, latest_past_user_edited: bool = False) -> Optional[ProfileSynthesis]`

Two-stage AI user profile synthesis through get_llm('memories') (OpenRouter Luna).

Stage 1 synthesizes today's profile from the raw source lines; stage 2 consolidates it
with up to five past profiles (oldest first) so knowledge accumulates. With
``latest_past_user_edited`` the newest past profile is the user's own edit and is
merged as a correction. Returns ``None``
when the model call fails or returns nothing, so callers keep the previous profile
rather than storing an empty one.

## Internal functions

### `_stage1_user_prompt(sources: ProfileSources) -> str`

### `_stage2_user_prompt(fresh_profile: str, past_profiles: List[str], *, latest_past_user_edited: bool = False) -> str`

### `_invoke(uid: str, system_prompt: str, user_prompt: str) -> str`
