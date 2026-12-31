# `database.helpers`

<small>`database/helpers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/helpers.py)</small>

**`F`** = `TypeVar('F', bound=Callable[..., Any])`


## Functions

### `set_data_protection_level(data_arg_name: str) -> Callable[[F], F]`

Decorator to automatically set 'data_protection_level' on a dictionary or a list of dictionaries.

It retrieves the user's current data protection level from cache or DB and adds it to the data dictionary
(or each dictionary in a list). This ensures that all data written to the database has the
correct protection level set, abstracting this logic away from the individual database functions.

Assumes 'uid' is an argument to the decorated function.

### `prepare_for_write(data_arg_name: str, prepare_func: Callable[[Dict[str, Any], str, str], Dict[str, Any]], *, preserve_result: bool = False) -> Callable[[F], F]`

Decorator to prepare data before writing to the database.
It uses the provided prepare_func to handle the specifics of data preparation,
such as compression or encryption, based on the data's protection level.
By default the decorated function's return value is ignored and the decorator
returns the original, unencrypted data.  Callers that need a transactional
admission result can opt into ``preserve_result``.

Assumes 'uid' and the data dictionary (specified by data_arg_name) are arguments
to the decorated function. Also assumes 'data_protection_level' is already set on the data.
This decorator should be placed AFTER @set_data_protection_level.

### `prepare_for_read(decrypt_func: Callable[..., Optional[Dict[str, Any]]], *, read_budget_arg: Optional[str] = None) -> Callable[[F], F]`

Decorator to decrypt data after reading from the database.
It processes the return value of the decorated function. If the return value is a dict or
list of dicts, it applies the decrypt_func based on the 'data_protection_level' field.

Assumes 'uid' is an argument to the decorated function to be used for decryption.
An explicit read_budget_arg forwards that getter argument into its decoder;
existing unbudgeted read contracts retain their two-argument decoder call.

### `with_photos(photos_getter: Callable[..., Any]) -> Callable[[F], F]`

Decorator to automatically populate the 'photos' field for a conversation or a list of conversations.
It fetches documents from the 'photos' sub-collection and attaches them using the provided getter.
This should be applied to functions that return conversation dicts and have a 'uid' parameter.

## Internal functions

### `_typed_doc(raw: object) -> Dict[str, Any]`

### `_get_user_profile_for_data_protection(uid: str, firestore_client: Any = None) -> Dict[str, Any]`
