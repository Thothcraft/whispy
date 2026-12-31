# `models.screen_frame`

<small>`models/screen_frame.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/screen_frame.py)</small>

Wire types and internal models for meeting-note screenshot egress.

Mirror these exactly in Swift (Lane B) and TS (Lane C) — see
`data/reports/meeting-screenshots/DESIGN-sol.md` for rationale, and the
authoritative contract at the time this was written for the exact shapes.

The one property that must not be broken: the client never decides what may
be stored. It uploads candidate bytes; the server canonicalises them, judges
those exact bytes, mints an internal approval, and only a holder of that
approval may write to the screenshot bucket. `ScreenFrameApprovalClaims` is
never serialized into any response model — it does not leave the process.

**`_JOINERS`** = `'\u200d\u200c️︎'`

**`SCREEN_SUMMARY_MAX_CHARS`** = `280`

**`VISIBLE_PARTICIPANT_NAMES_MAX`** = `8`

**`VISIBLE_PARTICIPANT_NAME_MAX_CHARS`** = `60`


## class `ScreenFrameEgressPurpose(str, Enum)`

- **`MEETING_NOTE_V1`** = `'meeting_note_v1'`

## class `ScreenFrameRetentionClass(str, Enum)`

- **`WITH_SUBJECT`** = `'with_subject'`

## class `ScreenFrameSubjectIn(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`kind`** = `Literal['conversation']`
- **`id`** = `str`

## class `ScreenFrameCandidateIn(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`client_frame_id`** = `str`
- **`captured_at`** = `datetime`
- **`mime_type`** = `Literal['image/jpeg', 'image/png']`
- **`declared_width`** = `int`
- **`declared_height`** = `int`
- **`sha256_base64`** = `str`
- **`bytes_base64`** = `str`

## class `ScreenFrameAdjudicationRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal[1]`
- **`attempt_id`** = `UUID`
- **`purpose`** = `Literal['meeting_note_v1']`
- **`subject`** = `ScreenFrameSubjectIn`
- **`candidates`** = `List[ScreenFrameCandidateIn]`

## class `ScreenFrameSharingUpdateRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`enabled`** = `bool`

## class `ScreenFrameSettings(BaseModel)`

The account-level setting gating screen-frame egress admission
(contract §6, setting_key="meeting_note_screenshots_enabled"). Shared and
authoritative across every device — desktop, web, a reinstall — because
it protects the user from themselves (accidentally leaving the feature
on), not third parties from the user; the privacy judge is what protects
people appearing in frames. It does not need to be tamper-proof, only
consistent, so it is a plain user-profile field, not a signed claim.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`meeting_note_screenshots_enabled`** = `bool`

## class `ScreenFrameSettingsUpdateRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`meeting_note_screenshots_enabled`** = `bool`

## class `NormalizedRect(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`x`** = `float`
- **`y`** = `float`
- **`width`** = `float`
- **`height`** = `float`

## class `ScreenFrameGround(BaseModel)`

Gradient stops derived from the canonical bytes at approval time.

Both clients render the banner from these; neither samples pixels. A
signed cross-origin URL cannot be read back from a canvas (no guaranteed
CORS headers), and two independent extractions (Swift on macOS, JS on
web) would drift from each other anyway. Extracted once, server-side,
from the canonical JPEG — see utils/screen_frames/palette.py, a port of
desktop/macos/Desktop/Sources/MeetingScreenshots/MeetingBannerPalette.swift.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`stops`** = `List[str]`
- **`is_neutral`** = `bool`

## class `ConversationScreenFrame(BaseModel)`

- **`id`** = `str`
- **`captured_at`** = `datetime`
- **`role`** = `Literal['banner', 'strip']`
- **`rank`** = `int`
- **`caption`** = `str`
- **`labels`** = `List[str]`
- **`source_badge`** = `Optional[Literal['code', 'browser', 'document', 'slides', 'product']]`
- **`focal_region`** = `Optional[NormalizedRect]`
- **`width`** = `int`
- **`height`** = `int`
- **`content_url`** = `str`
- **`thumbnail_url`** = `str`
- **`url_expires_at`** = `datetime`
- **`ground`** = `ScreenFrameGround`

## class `ConversationScreenFrameSet(BaseModel)`

- **`revision`** = `int`
- **`banner`** = `Optional[ConversationScreenFrame]`
- **`strip`** = `List[ConversationScreenFrame]`
- **`adjudicated_at`** = `Optional[datetime]`
- **`selection_fingerprint`** = `Optional[str]`
- **`trusted_selection_fingerprint`** = `Optional[str]`

## class `ScreenFrameAdjudicationResponse(BaseModel)`

- **`attempt_id`** = `UUID`
- **`outcome`** = `Literal['committed', 'no_approved_frames']`
- **`frame_set`** = `ConversationScreenFrameSet`

## class `ScreenFrameJudgement(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`outcome`** = `Literal['approved_clean', 'rejected']`
- **`reject_reason`** = `Optional[Literal['credentials', 'private_messages', 'email', 'banking', 'medical', 'identifiable_person', 'personal_document', 'unreadable', 'other']]`
- **`caption`** = `str`
- **`labels`** = `List[str]`
- **`source_badge`** = `Optional[Literal['code', 'browser', 'document', 'slides', 'product']]`
- **`banner_suitability`** = `float`
- **`visible_participant_names`** = `List[str]`
- **`screen_summary`** = `str`

**Internal methods**

### `_truncate_caption(cls, value: object) -> object`

`@field_validator('caption', mode='before')` `@classmethod`

### `_cap_labels(cls, value: object) -> object`

`@field_validator('labels', mode='before')` `@classmethod`

### `_normalize_screen_summary(cls, value: object) -> object`

`@field_validator('screen_summary', mode='before')` `@classmethod`

### `_normalize_participant_names(cls, value: object) -> object`

`@field_validator('visible_participant_names', mode='before')` `@classmethod`

## class `ScreenFrameApprovalClaims(BaseModel)`

- **`iss`** = `Literal['omi-screen-frame-adjudicator']`
- **`aud`** = `Literal['omi-screen-frame-writer']`
- **`jti`** = `UUID`
- **`uid`** = `str`
- **`purpose`** = `str`
- **`subject_kind`** = `Literal['conversation']`
- **`subject_id`** = `str`
- **`canonical_sha256`** = `str`
- **`model`** = `str`
- **`policy_version`** = `str`
- **`prompt_version`** = `str`
- **`retention`** = `str`
- **`decision`** = `Literal['approved_clean']`
- **`labels_digest`** = `str`
- **`issued_at`** = `datetime`
- **`expires_at`** = `datetime`

## Internal functions

### `_truncate_graphemes(value: str, limit: int) -> str`

Cut to ``limit`` codepoints without leaving a dangling joiner or mark.

A plain slice can cut inside a grapheme cluster and leave a zero-width joiner
or combining mark, which every client then renders as a broken glyph. Back
off to the last codepoint that can end a string.
