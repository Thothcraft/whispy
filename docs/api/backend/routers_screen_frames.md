# `routers.screen_frames`

<small>`routers/screen_frames.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/screen_frames.py)</small>

Screen-frame egress (meeting-note screenshots) — contract §1, §6.

The one property that must not be broken: the client never decides what may
be stored. It uploads candidate bytes; this router canonicalises them,
judges those exact bytes, mints an internal approval, and only a holder of
that approval (utils/screen_frames/writer.py) may write to the screenshot
bucket. There is no client-supplied verdict anywhere in this router.

**`MAX_CANDIDATE_DECODED_BYTES`** = `20 * 1024 * 1024`

**`CAPTURE_WINDOW_SLACK_SECONDS`** = `120`

**`IDEMPOTENCY_TTL_SECONDS`** = `86400`

**`EMPTY_FRAME_SET`** = `ConversationScreenFrameSet(revision=0, banner=None, strip=[])`

**`_OPEN_ADJUDICABLE_STATUSES`** = `{ConversationStatus.in_progress.value, ConversationStatus.processing.value}`


## Functions

### `get_screen_frame_settings(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/screen-frame-egress/settings', response_model=ScreenFrameSettings, tags=['screen_frames'])`

Account-level, shared across every device (desktop, web, a
reinstall) — this is the setting the adjudication route's admission
check reads (contract §6). It protects the user from themselves, not
third parties from the user (the privacy judge does that), so it lives
as a plain user-profile field rather than a signed claim.

### `update_screen_frame_settings(request: ScreenFrameSettingsUpdateRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/screen-frame-egress/settings', response_model=ScreenFrameSettings, tags=['screen_frames'])`

### `adjudicate_screen_frames(request: ScreenFrameAdjudicationRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'screenshots:adjudicate')))`

`@router.post('/v1/screen-frame-egress/adjudications', response_model=ScreenFrameAdjudicationResponse, tags=['screen_frames'])`

### `get_conversation_screenshots(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/screenshots', response_model=ConversationScreenFrameSet, tags=['screen_frames'])`

### `delete_conversation_screenshot(conversation_id: str, frame_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/conversations/{conversation_id}/screenshots/{frame_id}', response_model=ConversationScreenFrameSet, tags=['screen_frames'])`

### `delete_all_conversation_screenshots(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/conversations/{conversation_id}/screenshots', response_model=ConversationScreenFrameSet, tags=['screen_frames'])`

### `update_conversation_screenshot_sharing(conversation_id: str, request: ScreenFrameSharingUpdateRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/screenshot-sharing', response_model=ConversationScreenFrameSet, tags=['screen_frames'])`

### `get_shared_conversation_screenshots(conversation_id: str)`

`@router.get('/v1/conversations/{conversation_id}/shared/screenshots', response_model=ConversationScreenFrameSet, tags=['screen_frames'])`

Public, unauthenticated. Returns an empty set unless the conversation
is currently shareable AND screenshot_sharing_enabled is true — never a
404, so this route cannot be used to probe whether a conversation_id
exists (contract §1/§9, and matches the existing
GET /v1/conversations/{id}/shared 404-avoidance pattern for public
conversation lookups... except this one specifically must not leak
existence via status code, so it always returns 200).

## Internal functions

### `_get_owned_conversation(uid: str, conversation_id: str) -> Dict[str, Any]`

### `_require_adjudication_admission(uid: str, conversation: Dict[str, Any]) -> None`

Contract §6 admission checks that apply before any judging: existence
and ownership are already established by the caller via
_get_owned_conversation; this covers status + the account setting.

One pass: the Mac adjudicates at meeting finalization, before it asks the
backend to finalize, so the notes see the frames. The conversation is then
still in_progress (or processing). It is admitted only when its transcript
already fixes a trusted content window, the same window the client derived
its selection fingerprint from; otherwise the client retries once completed.

### `_validate_capture_window(conversation: Dict[str, Any], candidates: List[ScreenFrameCandidateIn]) -> str`

### `_discard_orphaned_frame(uid: str, conversation_id: str, frame_id: str) -> None`

### `_request_fingerprint(request: ScreenFrameAdjudicationRequest) -> str`
