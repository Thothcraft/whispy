# `utils.users`

<small>`utils/users.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/users.py)</small>

## Functions

### `get_user_display_name(uid: str, default: str = 'Someone') -> str`

Get a user's display name from Firebase Auth.

Uses the same Firebase Auth lookup as the rest of the codebase
(see database/auth.py:get_user_name), returning the user's first name.
Falls back to the provided default if no name is found.
