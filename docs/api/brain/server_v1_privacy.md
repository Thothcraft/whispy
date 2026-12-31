# `server.v1.privacy`

<small>`server/v1/privacy.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/privacy.py)</small>

Privacy settings, export and deletion (NFR-PRV-01/03).

GET    /v1/privacy/settings
PUT    /v1/privacy/settings     {raw_upload?, cloud_processing?, cloud_backup?, analytics?}
GET    /v1/privacy/export       everything Brain stores for the caller (JSON)
DELETE /v1/privacy/data         {"confirm": "DELETE"} — erase the caller's cloud data

**`_RETAINED_TABLES`** = `{'user_account', 'payment'}`

**`_SECRET_COLUMNS`** = `{'hashed_password', 'key_hash', 'token_hash', 'secret', 'pairing_secret'}`


## class `PrivacyIn(BaseModel)`

- **`raw_upload`** = `bool | None`
- **`cloud_processing`** = `bool | None`
- **`cloud_backup`** = `bool | None`
- **`analytics`** = `bool | None`

## class `DeleteIn(BaseModel)`

- **`confirm`** = `str`

## Functions

### `async get_settings(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/settings')`

### `async put_settings(body: PrivacyIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/settings')`

### `async export_data(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/export')`

### `async delete_data(body: DeleteIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/data')`

## Internal functions

### `_user_tables() -> List[Any]`

Mapped tables owning per-user rows (``user_id`` column), FK-safe order.

### `_jsonable(value: Any, column: Any) -> Any`
