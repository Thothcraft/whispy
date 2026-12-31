# `utils.firestore_document_size`

<small>`utils/firestore_document_size.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/firestore_document_size.py)</small>

Firestore's documented per-document storage size, for writes near the 1 MiB ceiling.

**`FIRESTORE_MAX_DOCUMENT_BYTES`** = `1048576`

**`_FALLBACK_DOCUMENT_NAME_BYTES`** = `256`


## Functions

### `estimate_firestore_document_bytes(data: Mapping[str, Any], document_path: str | None) -> int`

Firestore's documented storage size of one document.

Document name: each path segment plus one byte, plus 16. Document: the
fields plus 32. Field: name (UTF-8 plus one) plus value. Strings are UTF-8
plus one; booleans and null one; numbers and timestamps eight; geo points
sixteen; bytes their length; arrays (the SDK also accepts sets) the sum of
their values; vectors eight per dimension; references their document name;
maps are sized like an embedded document (their fields plus 32). See
https://firebase.google.com/docs/firestore/storage-size.

Exact for those documented types. Any other SDK value is sized from its
text form with a 16-byte floor, which is not guaranteed to over-count.

## Internal functions

### `_value_bytes(value: Any) -> int`

### `_is_vector(value: Any) -> bool`

``google.cloud.firestore_v1.vector.Vector``, recognised without importing the SDK.

Duck-typed so this pure module never pulls Firestore into import-isolated
test harnesses.
