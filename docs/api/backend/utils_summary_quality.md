# `utils.summary_quality`

<small>`utils/summary_quality.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/summary_quality.py)</small>

Shared generated-note policy. No provider calls, transcript reads, or content logging.

Automatic refreshes retain valid titles until at least 40% of their current content
units arrived since the title was set (and at least 20 units were added). User
edits always win. Legacy titles bootstrap a numeric basis without renaming.

**`NOTE_QUALITY_RULES`** = `'Write concrete notes, not narration about a conversation.\nState the actual proposal, reason, number with its referent,`

**`_MECHANICS`** = `re.compile('\\b(?:missing from (?:the )?transcript(?:[.!?]|$)|(?:not|never) (?:in|captured in|present in) (?:the )?trans`

**`_META_NARRATION`** = `re.compile('\\b(?:(?:a |the )?(?:speaker discusses|conversation covers)|episode notes.*continue)\\b', re.I)`

**`_JAPANESE_MECHANICS`** = `re.compile('(?:文字起こし|書き起こし|録音|音声)(?:が|は)(?:ない|無い|ありません|不足|利用でき|存在しない)[^。！？\\n]{0,45}(?:要約でき|まとめられ|内容を確認でき)|^(?:文字起こし|書き起`

**`_QUALITY_PATH`** = `re.compile('^(?:title|overview|gist|moment_heading|lede|(?:bullets|follow_ups|open_questions)\\.\\d+|sections\\.\\d+\\.(`

**`_PLACEHOLDER`** = `re.compile('^(?:[-—–….*\\s]+|(?:new|unknown) moment.*|untitled|none|null|in progress|processing[.…]*|transcribing[.…]*|w`


## Functions

### `capture_availability(value: Any) -> bool`

### `filter_output(data: Mapping[str, Any]) -> dict[str, Any]`

Consume generated field-path classifications; they never reach client/storage models.

### `safe_text(value: Any) -> str`

### `valid_title(value: Any) -> str`

### `title_or_fallback(value: Any, *, index: int | None = None) -> str`

### `content_units(segments: Any) -> int`

Word units, with CJK characters counted separately; no text/hash history is stored.

### `stable_title(previous: Any, proposed: Any, *, index: int | None = None, previous_units: float = 0, current_units: float = 0) -> tuple[str, str | None]`

### `title_basis(previous: Any, current: float, reason: str | None) -> float`

### `safe_body(value: Any) -> str`

Drop unsafe sentences/bullets, keeping unrelated supported specifics.

### `clean_structured(data: Mapping[str, Any]) -> dict[str, Any]`

### `episode_quality(previous: Mapping[str, Any], proposed: Mapping[str, Any]) -> dict[str, Any]`

Apply inside the episode CAS, after membership/deletion handling.

## Internal functions

### `_drop_flagged_text(value: str, flag: Mapping[str, Any]) -> str`
