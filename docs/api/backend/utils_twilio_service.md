# `utils.twilio_service`

<small>`utils/twilio_service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/twilio_service.py)</small>

**`_TWILIO_NOT_FOUND_CODES`** = `{20404}`


## Functions

### `generate_access_token(uid: str, ttl: int = 3600) -> Dict[str, Any]`

Generate a Twilio Access Token with Voice grant for the given user.

Args:
    uid: User ID used as the token identity
    ttl: Token time-to-live in seconds (default 1 hour)

Returns:
    dict with access_token, ttl, and identity

### `start_caller_id_verification(phone_number: str) -> Dict[str, Any]`

Start the caller ID verification process via Twilio.
Twilio will call the user's phone with a verification code.

Args:
    phone_number: Phone number in E.164 format

Returns:
    dict with verification_sid and status

### `check_caller_id_verified(phone_number: str) -> bool`

Check if a phone number has been verified as a caller ID.

Args:
    phone_number: Phone number in E.164 format

Returns:
    True if the number is verified

### `get_caller_id(phone_number: str) -> Optional[Dict[str, Any]]`

Get the caller ID record for a verified phone number.

Args:
    phone_number: Phone number in E.164 format

Returns:
    dict with sid, phone_number, friendly_name or None

### `delete_caller_id(sid: str) -> bool`

Delete a verified caller ID.

Args:
    sid: The Twilio SID of the outgoing caller ID

Returns:
    True if deleted successfully

### `delete_user_caller_ids(uid: str) -> int`

### `delete_user_caller_ids_strict(uid: str) -> int`

Delete every verified Twilio caller ID owned by ``uid``.

Unlike ``delete_user_caller_ids``, this account-deletion variant raises if
listing or deleting any caller ID fails. The account deletion worker must
keep Firestore metadata until Twilio cleanup has either succeeded or can be
retried with the phone-number documents still present.

### `list_caller_ids() -> List[Dict[str, Any]]`

List all verified outgoing caller IDs for the account.

Returns:
    List of caller ID records

### `validate_twilio_signature(url: str, params: Dict[str, Any], signature: str) -> bool`

Validate that a request originated from Twilio using the X-Twilio-Signature header.

Args:
    url: The full URL of the request
    params: The POST parameters
    signature: The X-Twilio-Signature header value

Returns:
    True if the signature is valid

## Internal functions

### `_get_client() -> Client`

### `_delete_caller_id_status(sid: str) -> str`

### `_delete_user_caller_ids(uid: str, *, strict: bool) -> int`
