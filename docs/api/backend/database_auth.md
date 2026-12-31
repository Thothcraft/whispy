# `database.auth`

<small>`database/auth.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/auth.py)</small>

**`_PROFILE_IDENTITY`** = `re.compile("- (?P<name>[A-Z\\u3400-\\u9fff\\u3040-\\u30ff\\uac00-\\ud7a3][\\w'-]+(?: [A-Z\\u3400-\\u9fff\\u3040-\\u30ff\`


## Functions

### `get_user_from_uid(uid: str) -> Optional[Dict[str, Any]]`

### `get_user_name(uid: str, use_default: bool = True) -> Optional[str]`

Owner first name: Firebase, explicit Firestore name, then AI identity line.

Callers share this precedence and the existing one-hour name cache. Unknown
identities preserve the historical ``use_default`` contract.

### `get_user_full_name(uid: str) -> Optional[str]`

Owner name with every word, from the sources ``get_user_name`` reads, in its order.

For callers that compare whole names, such as a transcript's "Jane Doe:" speaker
label; ``get_user_name`` keeps only the first word. None when no source has one.
Not cached: the name cache holds first names.

## Internal functions

### `_firebase_get_user(uid: str) -> Any`

Wrap firebase_admin.auth.get_user at the SDK boundary.

firebase_admin.auth ships incomplete type stubs; its UserRecord fields
surface as partially-unknown. Sealing the call here lets callers treat the
result as Any and read fields without propagating Unknown.

### `_profile_name(profile_text: object) -> Optional[str]`

### `_get_firestore_user_full_name(uid: str, *, firestore_client: Any = None) -> Optional[str]`

Resolve the explicit profile name before its first-line AI identity bullet, every word of it.
