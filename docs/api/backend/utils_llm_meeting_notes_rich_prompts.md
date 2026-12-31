# `utils.llm.meeting_notes_rich_prompts`

<small>`utils/llm/meeting_notes_rich_prompts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/meeting_notes_rich_prompts.py)</small>

**`_RICH_NOTE_BODY_OPENING`** = `'- Open each section with a one-line takeaway bullet. Put supporting details in short, specific bullets (aim for at most`

**`_RICH_SELECT_THREADS`** = `'- Select the main meaningful threads, including social experiences, problems, reasons, proposals, decisions, and unreso`

**`MEETING_PEOPLE_HEADING`** = `'MEETING TITLE AND PEOPLE'`

**`MEETING_TITLE_RULE`** = `'- The note title must be at most 70 characters. Never use a raw window title, meeting code, app name, or unread counter`

**`PERSON_NAME_RULE`** = `"- A person's name may come only from the roster's display names, from the transcript (self-introductions, being address`

**`PERSON_REFERENCE_RULE`** = `'- Refer to non-owner humans by name when known. Otherwise use a role grounded in this conversation (for example, "the c`

**`PERSON_ORGANIZATION_RULE`** = `"- Set a participant's organization when the conversation, a non-freemail email domain, or background screen text (for e`

**`PARTICIPANT_RULE`** = `'- Fill participants from the roster and transcript evidence. Exclude the account owner. Keep a roster-only human namele`

**`MEETING_TYPE_RULE`** = `' Set meeting_type only to interview, intro, sales, customer, one_on_one, team_sync, planning, demo, social, or other.'`

**`COUNTERPART_TASK_RULE`** = `'- A request the account owner makes of another participant that they accept (for example, "keep an eye out for introduc`

**`TASK_OWNER_RULE`** = `'- When the transcript makes an action item\'s owner clear, set owner_name to that participant\'s name, including the ac`

**`SIDE_NOTES_HEADING`** = `'SIDE NOTES AND BACKGROUND'`

**`SIDE_NOTES_RULE`** = `'- At most one section has kind side_notes: place it last with heading Side notes and 1–4 short bullets on worthwhile ta`

**`BACKGROUND_RULE`** = `'- BACKGROUND CONTEXT (not part of this conversation) may help identify people, spell names/products/companies, and conn`

**`SCREEN_RULE`** = `'- SCREEN MOMENTS and any attached call screenshots show what was on screen during this call (who was on the video tiles`

**`INSIGHTS_RULE`** = `'- Prior-meeting links and goal relevance go ONLY in insights, never in sections or overview. Insights are private: at m`

**`_RICH_MEETING_RULES`** = `'\n'.join((MEETING_PEOPLE_HEADING, MEETING_TITLE_RULE, PERSON_NAME_RULE, PERSON_REFERENCE_RULE, PERSON_ORGANIZATION_RULE`

**`RICH_PERSON_RULES`** = `'\n'.join((PERSON_NAME_RULE, PERSON_REFERENCE_RULE, PERSON_ORGANIZATION_RULE, PARTICIPANT_RULE, COUNTERPART_TASK_RULE, T`


## class `NotesFrameImage`

One approved call screenshot, ready to attach to the notes call as an image part.

Decorators: `dataclass(frozen=True)`

- **`frame_id`** = `str`
- **`offset_label`** = `str`
- **`data_url`** = `str`

## Functions

### `rich_static_instructions(format_instructions: str, legacy_static: Callable[..., str]) -> str`

### `screen_frames_message(frames: Sequence[NotesFrameImage], *, episode_mode: bool = False) -> dict[str, Any]`

The approved call screenshots as one user message: a caption line, then image parts.

Every frame must reach the provider as an ``image_url`` part; a gateway or
translator that drops image parts would silently produce a blind call, so
tests pin the parts through the request payload.
