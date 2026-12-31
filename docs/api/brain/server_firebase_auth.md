# `server.firebase_auth`

<small>`server/firebase_auth.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/firebase_auth.py)</small>

Firebase ID-token verification for the omi-based Thothcraft apps.

The phone/desktop/web apps (forks of omi) sign in with Firebase Auth and
send ``Authorization: Bearer <Firebase ID token>``. Brain verifies the
token against Google's public certificates for ``FIREBASE_PROJECT_ID`` and
links it to a ``user_account`` row:

1. ``firebase_uid`` match, else
2. verified-email match (existing Brain/Supabase account adopts the uid), else
3. a new account is created with privacy-first defaults.

Verification is disabled (returns ``None``) until ``FIREBASE_PROJECT_ID``
is configured, so existing Brain JWT logins are unaffected.

## Functions

### `firebase_project_id() -> str`

### `looks_like_firebase_token(token: str) -> bool`

Cheap pre-check: RS256 JWT with a ``kid`` header (Brain JWTs are HS256).

### `verify_firebase_token(token: str) -> Optional[Dict[str, Any]]`

Return verified claims, or ``None`` when not configured / invalid.

### `default_privacy() -> Dict[str, bool]`

Privacy-first defaults for accounts created through Firebase.

### `resolve_firebase_user(db: Session, claims: Dict[str, Any]) -> User`

Find or create the Brain user for verified Firebase ``claims``.

## Internal functions

### `_google_request()`

Shared transport so Google's cert response is reused per process.

### `_unique_username(db: Session, email: Optional[str], uid: str) -> str`
