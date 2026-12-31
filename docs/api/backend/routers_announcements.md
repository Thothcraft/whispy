# `routers.announcements`

<small>`routers/announcements.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/announcements.py)</small>

## class `AnnouncementDeleteResponse(BaseModel)`

- **`success`** = `bool`
- **`message`** = `str`

## class `DismissAnnouncementRequest(BaseModel)`

Request body for dismissing an announcement.

- **`cta_clicked`** = `bool`

## class `DismissAnnouncementResponse(BaseModel)`

- **`success`** = `bool`
- **`message`** = `str`

## class `CreateAnnouncementRequest(BaseModel)`

Request body for creating an announcement.

- **`id`** = `str`
- **`type`** = `AnnouncementType`
- **`active`** = `bool`
- **`app_version`** = `Optional[str]`
- **`firmware_version`** = `Optional[str]`
- **`device_models`** = `Optional[List[str]]`
- **`expires_at`** = `Optional[datetime]`
- **`targeting`** = `Optional[Targeting]`
- **`display`** = `Optional[Display]`
- **`content`** = `Dict[str, Any]`

## class `UpdateAnnouncementRequest(BaseModel)`

Request body for updating an announcement.

- **`active`** = `Optional[bool]`
- **`app_version`** = `Optional[str]`
- **`firmware_version`** = `Optional[str]`
- **`device_models`** = `Optional[List[str]]`
- **`expires_at`** = `Optional[datetime]`
- **`targeting`** = `Optional[Targeting]`
- **`display`** = `Optional[Display]`
- **`content`** = `Optional[Dict[str, Any]]`

## Functions

### `get_changelogs(from_version: Optional[str] = Query(None, description='Previous app version (before upgrade)'), to_version: Optional[str] = Query(None, description='Current app version (after upgrade)'), max_version: Optional[str] = Query(None, description='Maximum version to include (filters out future versions)'), limit: int = Query(5, description='Maximum number of changelogs to return'))`

`@router.get('/v1/announcements/changelogs', response_model=List[Announcement])`

Get app changelog announcements.

If from_version and to_version are provided:
    Returns changelogs where from_version < app_version <= to_version.

If max_version is provided (without from/to):
    Returns the most recent `limit` changelogs where app_version <= max_version.

If none provided:
    Returns the most recent `limit` changelogs.

Sorted by version descending (newest first).
User sees the latest version's changelog first, can swipe to see older versions.

### `get_features(version: str = Query(..., description='Version user upgraded to'), version_type: str = Query(..., description="Type: 'app' or 'firmware'"), device_model: Optional[str] = Query(None, description='Device model (for firmware features)'))`

`@router.get('/v1/announcements/features', response_model=List[Announcement])`

Get feature announcements for a specific version.

For firmware updates: returns features explaining new device behavior.
For app updates: returns features explaining major new app functionality.

### `get_announcements(last_checked_at: Optional[str] = Query(None, description='ISO timestamp of last check (only returns newer announcements)'))`

`@router.get('/v1/announcements/general', response_model=List[Announcement])`

Get active, non-expired general announcements.
If last_checked_at is provided, only returns announcements created after that time.

These are time-based announcements (promotions, notices) not tied to versions.

### `get_pending_announcements_endpoint(app_version: str = Query(..., description="Current app version (e.g., '1.0.522+240')"), platform: str = Query(..., description="Platform: 'ios' or 'android'"), trigger: str = Query(..., description="Trigger: 'app_launch', 'version_upgrade', or 'firmware_upgrade'"), firmware_version: Optional[str] = Query(None, description='Current firmware version (optional)'), device_model: Optional[str] = Query(None, description='Device model name (optional)'), uid: str = Depends(auth_endpoints.get_current_user_uid))`

`@router.get('/v1/announcements/pending', response_model=List[Announcement], tags=['announcements'])`

Get all pending announcements for a user.

This is the new unified endpoint that replaces the separate changelogs/features/general endpoints.
It supports flexible targeting and per-user dismissal tracking.

Filtering logic:
1. active == True
2. Not in user's dismissed_announcements (if show_once == True)
3. Within time window (start_at <= now <= expires_at)
4. Matches targeting rules (version range, device, platform)
5. Matches trigger type
6. Sorted by priority (descending)

Triggers:
- app_launch: Check every app launch (for immediate announcements)
- version_upgrade: Check only when app version changed
- firmware_upgrade: Check only when firmware version changed

### `dismiss_announcement_endpoint(announcement_id: str, data: DismissAnnouncementRequest, uid: str = Depends(auth_endpoints.get_current_user_uid))`

`@router.post('/v1/announcements/{announcement_id}/dismiss', tags=['announcements'], response_model=DismissAnnouncementResponse)`

Mark an announcement as dismissed for the current user.

This prevents the announcement from being shown again if show_once is True.
The cta_clicked field can be used to track whether the user engaged with the call-to-action.

### `list_all_announcements(secret_key: str = Header(..., description='Admin secret key'), announcement_type: Optional[AnnouncementType] = Query(None, description='Filter by type'), active_only: bool = Query(False, description='Only return active announcements'))`

`@router.get('/v1/announcements/all', response_model=List[Announcement], tags=['admin'])`

List all announcements with optional filtering.
Requires admin authentication via secret-key header.

Useful for admin dashboard to see all announcements.

### `get_announcement(announcement_id: str, secret_key: str = Header(..., description='Admin secret key'))`

`@router.get('/v1/announcements/{announcement_id}', response_model=Announcement, tags=['admin'])`

Get a single announcement by ID.
Requires admin authentication via secret-key header.

### `create_announcement_endpoint(data: CreateAnnouncementRequest, secret_key: str = Header(..., description='Admin secret key'))`

`@router.post('/v1/announcements', response_model=Announcement, tags=['admin'])`

Create a new announcement.
Requires admin authentication via secret-key header.

Content structure depends on type:
- changelog: {"title": "...", "changes": [{"title": "...", "description": "...", "icon": "🔀"}, ...]}
- feature: {"title": "...", "steps": [{"title": "...", "description": "...", "image_url": "...", "highlight_text": "..."}, ...]}
- announcement: {"title": "...", "body": "...", "image_url": "...", "cta": {"text": "...", "action": "..."}}

### `update_announcement_endpoint(announcement_id: str, data: UpdateAnnouncementRequest, secret_key: str = Header(..., description='Admin secret key'))`

`@router.put('/v1/announcements/{announcement_id}', response_model=Announcement, tags=['admin'])`

Update an existing announcement.
Requires admin authentication via secret-key header.
Only provided fields will be updated.

### `delete_announcement_endpoint(announcement_id: str, secret_key: str = Header(..., description='Admin secret key'), soft_delete: bool = Query(True, description='If true, deactivates instead of permanently deleting'))`

`@router.delete('/v1/announcements/{announcement_id}', tags=['admin'], response_model=AnnouncementDeleteResponse)`

Delete an announcement.
Requires admin authentication via secret-key header.

By default, performs a soft delete (sets active=false).
Set soft_delete=false to permanently remove the announcement.

## Internal functions

### `_verify_admin_key(secret_key: str)`

Verify the secret key matches the ADMIN_KEY environment variable.
