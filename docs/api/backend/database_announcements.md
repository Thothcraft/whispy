# `database.announcements`

<small>`database/announcements.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/announcements.py)</small>

## Functions

### `get_announcement_by_id(announcement_id: str, *, firestore_client: Optional[Any] = None) -> Optional[Announcement]`

Get a single announcement by ID.

### `get_app_changelogs(from_version: str, to_version: str, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get all app changelog announcements between two versions.
Returns changelogs where from_version < app_version <= to_version.
Sorted by app_version descending (newest first).

### `get_recent_changelogs(limit: int = 5, max_version: Optional[str] = None, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get the most recent app changelog announcements.
Returns up to `limit` changelogs sorted by version descending.
If max_version is provided, only returns changelogs with app_version <= max_version.

### `get_firmware_features(firmware_version: str, device_model: Optional[str] = None, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get feature announcements for a specific firmware version.
Optionally filter by device model.

### `get_app_features(app_version: str, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get feature announcements for a specific app version.

### `get_general_announcements(last_checked_at: Optional[datetime] = None, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get active, non-expired general announcements.
If last_checked_at is provided, only returns announcements created after that time.

### `get_all_announcements(announcement_type: Optional[AnnouncementType] = None, active_only: bool = False, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get all announcements with optional filtering.

Args:
    announcement_type: Filter by type (changelog, feature, announcement)
    active_only: If True, only return active announcements

### `create_announcement(announcement: Announcement, *, firestore_client: Optional[Any] = None) -> Announcement`

Create a new announcement.

### `update_announcement(announcement_id: str, updates: Dict[str, Any], *, firestore_client: Optional[Any] = None) -> Optional[Announcement]`

Update an existing announcement.

### `delete_announcement(announcement_id: str, *, firestore_client: Optional[Any] = None) -> bool`

Delete an announcement.

### `deactivate_announcement(announcement_id: str, *, firestore_client: Optional[Any] = None) -> bool`

Soft delete - set active to False.

### `compare_versions(v1: str, v2: str) -> int`

Two-pass version comparison.

Pass 1: Compare semantic versions (major.minor.patch)
Pass 2: If semantic versions are equal, compare build numbers
        BUT if either version has no build number, consider them equal

This allows:
- '1.0.521' to match all builds like '1.0.521+607', '1.0.521+608', etc.
- '1.0.521+607' < '1.0.521+608' (when both have build numbers)
- '1.0.521' < '1.0.522' (semantic comparison)

Returns: -1 if v1 < v2, 0 if v1 == v2, 1 if v1 > v2

### `get_dismissed_announcement_ids(uid: str, *, firestore_client: Optional[Any] = None) -> set[str]`

Get the set of announcement IDs that a user has dismissed.

### `dismiss_announcement(uid: str, announcement_id: str, cta_clicked: bool = False, *, firestore_client: Optional[Any] = None) -> bool`

Mark an announcement as dismissed for a user.
Returns True if successful.

### `is_announcement_dismissed(uid: str, announcement_id: str, *, firestore_client: Optional[Any] = None) -> bool`

Check if a user has dismissed a specific announcement.

### `get_pending_announcements(uid: str, app_version: str, platform: str, trigger: str, firmware_version: Optional[str] = None, device_model: Optional[str] = None, *, firestore_client: Optional[Any] = None) -> List[Announcement]`

Get all active, non-dismissed announcements matching the user's version, platform, and trigger, sorted by priority descending.

## Internal functions

### `_clean_uid(uid: Optional[str]) -> str`

### `_clean_test_uids(values: Iterable[object]) -> set[str]`

Normalize legacy target values while retaining the runtime string check.

### `_has_uid(uid: Optional[str]) -> bool`

### `_clean_id(id_val: Optional[str], name: str = 'id') -> str`

### `_ensure_utc(dt: Optional[datetime]) -> Optional[datetime]`

### `_doc_to_announcement(doc: Any) -> Optional[Announcement]`

### `_parse_version(version: str) -> Tuple[Any, ...]`

Parse version string into semantic tuple, build number, and has_build flag.

Returns: (semantic_tuple, build_number, has_build)

Examples:
- '1.0.10' -> ((1, 0, 10), 0, False)
- 'v1.0.10' -> ((1, 0, 10), 0, False)
- '1.0.510+240' -> ((1, 0, 510), 240, True)

### `_version_tuple(version: str) -> Tuple[Any, ...]`

Convert version string to tuple for sorting.
Returns full tuple including build number for proper sorting.
