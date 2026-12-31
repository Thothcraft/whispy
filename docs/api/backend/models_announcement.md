# `models.announcement`

<small>`models/announcement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/announcement.py)</small>

## class `AnnouncementType(str, Enum)`

- **`CHANGELOG`** = `'changelog'`
- **`FEATURE`** = `'feature'`
- **`ANNOUNCEMENT`** = `'announcement'`

## class `TriggerType(str, Enum)`

- **`IMMEDIATE`** = `'immediate'`
- **`VERSION_UPGRADE`** = `'version_upgrade'`
- **`FIRMWARE_UPGRADE`** = `'firmware_upgrade'`

## class `Targeting(BaseModel)`

Controls who sees the announcement

- **`app_version_min`** = `Optional[str]`
- **`app_version_max`** = `Optional[str]`
- **`firmware_version_min`** = `Optional[str]`
- **`firmware_version_max`** = `Optional[str]`
- **`device_models`** = `Optional[List[str]]`
- **`platforms`** = `Optional[List[str]]`
- **`trigger`** = `TriggerType`
- **`test_uids`** = `Optional[List[str]]`

### `to_dict(self) -> dict[str, Any]`

## class `Display(BaseModel)`

Controls how/when the announcement is displayed

- **`priority`** = `int`
- **`start_at`** = `Optional[datetime]`
- **`expires_at`** = `Optional[datetime]`
- **`dismissible`** = `bool`
- **`show_once`** = `bool`

### `to_dict(self) -> dict[str, Any]`

**Internal methods**

### `_normalize_display_datetimes(cls, v: Optional[datetime]) -> Optional[datetime]`

`@field_validator('start_at', 'expires_at', mode='after')` `@classmethod`

## class `ChangelogItem(BaseModel)`

- **`title`** = `str`
- **`description`** = `str`
- **`icon`** = `Optional[str]`

## class `ChangelogContent(BaseModel)`

- **`title`** = `str`
- **`changes`** = `List[ChangelogItem]`

## class `FeatureStep(BaseModel)`

- **`title`** = `str`
- **`description`** = `str`
- **`image_url`** = `Optional[str]`
- **`video_url`** = `Optional[str]`
- **`highlight_text`** = `Optional[str]`

## class `FeatureContent(BaseModel)`

- **`title`** = `str`
- **`steps`** = `List[FeatureStep]`

## class `AnnouncementCTA(BaseModel)`

- **`text`** = `str`
- **`action`** = `str`

## class `AnnouncementContent(BaseModel)`

- **`title`** = `str`
- **`body`** = `str`
- **`image_url`** = `Optional[str]`
- **`cta`** = `Optional[AnnouncementCTA]`

## class `Announcement(BaseModel)`

- **`id`** = `str`
- **`type`** = `AnnouncementType`
- **`created_at`** = `datetime`
- **`active`** = `bool`
- **`app_version`** = `Optional[str]`
- **`firmware_version`** = `Optional[str]`
- **`device_models`** = `Optional[List[str]]`
- **`expires_at`** = `Optional[datetime]`
- **`targeting`** = `Optional[Targeting]`
- **`display`** = `Optional[Display]`
- **`content`** = `dict[str, Any]`

### `get_changelog_content(self) -> ChangelogContent`

### `get_feature_content(self) -> FeatureContent`

### `get_announcement_content(self) -> AnnouncementContent`

### `get_effective_targeting(self) -> Targeting`

Get targeting config, falling back to legacy fields if not set.

### `get_effective_display(self) -> Display`

Get display config, falling back to legacy fields if not set.

### `from_dict(data: Mapping[str, Any]) -> 'Announcement'`

`@staticmethod`

### `to_dict(self) -> dict[str, Any]`

**Internal methods**

### `_normalize_created_at(cls, v: datetime) -> datetime`

`@field_validator('created_at', mode='after')` `@classmethod`

### `_normalize_expires_at(cls, v: Optional[datetime]) -> Optional[datetime]`

`@field_validator('expires_at', mode='after')` `@classmethod`

## class `ChangelogResponse(BaseModel)`

- **`changelogs`** = `List[Announcement]`

## class `FeatureResponse(BaseModel)`

- **`features`** = `List[Announcement]`

## class `AnnouncementListResponse(BaseModel)`

- **`announcements`** = `List[Announcement]`

## Internal functions

### `_ensure_utc(value: Optional[datetime]) -> Optional[datetime]`

### `_coerce_utc_datetime(value: Any, fallback: Optional[datetime] = None) -> Optional[datetime]`

### `_nested_dict(value: Any) -> Optional[dict[str, Any]]`

### `_optional_submodel(model_cls: type[_SubModel], sub_data: Optional[Mapping[str, Any]]) -> Optional[_SubModel]`
