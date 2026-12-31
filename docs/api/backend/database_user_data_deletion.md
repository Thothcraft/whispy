# `database.user_data_deletion`

<small>`database/user_data_deletion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/user_data_deletion.py)</small>

Account-data erasure across top-level batch stores and recursive user data.

## Functions

### `purge_user_subtree(uid: str, client: Any, delete_collection: Callable) -> dict`

`@invalidate_around_write` `@suppress_during_account_erasure`
