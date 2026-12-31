# `database.phone_calls`

<small>`database/phone_calls.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/phone_calls.py)</small>

**`PENDING_VERIFICATION_TTL_SECONDS`** = `300`


## Functions

### `upsert_phone_number(uid: str, phone_number_data: Dict[str, Any]) -> None`

`@set_data_protection_level(data_arg_name='phone_number_data')` `@prepare_for_write(data_arg_name='phone_number_data', prepare_func=_prepare_phone_number_for_write)`

Create or update a verified phone number for a user.

### `get_phone_numbers(uid: str) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=_prepare_phone_number_for_read)`

Get all verified phone numbers for a user.

### `get_phone_number(uid: str, phone_number_id: str) -> Optional[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=_prepare_phone_number_for_read)`

Get a specific verified phone number.

### `get_phone_number_by_number(uid: str, phone_number: str) -> Optional[Dict[str, Any]]`

Get a verified phone number by the actual phone number string.

For enhanced protection, queries by hash since the phone_number field is encrypted.
Falls back to plaintext query for standard protection (backward compatibility).

### `delete_phone_number(uid: str, phone_number_id: str) -> None`

Delete a verified phone number.

### `get_primary_phone_number(uid: str) -> Optional[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=_prepare_phone_number_for_read)`

Get the user's primary verified phone number.

### `set_pending_verification(uid: str, phone_number: str) -> None`

Record that a user initiated verification for a phone number.

Uses a hash of the phone number as the document ID for efficient lookup.

### `get_pending_verification_uid(phone_number: str) -> Optional[str]`

Get the UID of the user who initiated verification for a phone number.

Returns None if no pending verification exists or if it has expired.

### `delete_pending_verification(phone_number: str) -> None`

Delete a pending verification record after it has been processed.

## Internal functions

### `_hash_phone_number(phone_number: str) -> str`

Create a deterministic hash of a phone number for queryable lookup.

### `_prepare_phone_number_for_write(data: Dict[str, Any], uid: str, level: str) -> Dict[str, Any]`

Encrypt phone_number field if data protection level is enhanced.

### `_prepare_phone_number_for_read(data: Dict[str, Any], uid: str) -> Dict[str, Any]`

Decrypt phone_number field if data protection level is enhanced.
