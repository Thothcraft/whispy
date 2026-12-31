# `database.conversation_mutations`

<small>`database/conversation_mutations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_mutations.py)</small>

Durable, idempotent conversation mutations for offline-capable clients.

**`_RECEIPTS_COLLECTION`** = `'mutation_receipts'`


## class `ConversationMutationNotFoundError(LookupError)`

The target conversation disappeared before its mutation committed.

## class `ConversationMutationLockedError(PermissionError)`

A new mutation cannot change a plan-locked conversation.

## class `ConversationMutationConflictError(RuntimeError)`

A durable typed conflict for a mutation that cannot be applied.

### `__init__(self, response: Dict[str, Any])`

## class `ConversationMutationReceiptUnavailableError(RuntimeError)`

A committed receipt could not be read back into a canonical response.

## Functions

### `apply_conversation_sync_mutation(uid: str, conversation_id: str, *, client_mutation_id: str, base_revision: datetime, operation: Dict[str, Any], firestore_client: Any = None) -> tuple[Dict[str, Any], bool]`

Apply one user mutation exactly once against a canonical revision.

The conversation write and its compact receipt share one Firestore commit.
For a real state change, the receipt document's own ``update_time`` is the
commit revision returned on both the first response and every retry. A no-op
stores the conversation's existing revision because Firestore may preserve
a document's old ``update_time`` when an update changes no values.

## Internal functions

### `_normalized_revision(value: Any) -> Optional[datetime]`

### `_sync_state(data: Dict[str, Any], revision: Any) -> Dict[str, Any]`

Build the bounded user-owned projection stored in mutation receipts.

### `_fingerprint(base_revision: datetime, operation: Dict[str, Any]) -> str`

### `_receipt_id(client_mutation_id: str) -> str`

Keep arbitrary released-client identifiers out of Firestore paths.

### `_apply_operation(current: Dict[str, Any], operation: Dict[str, Any]) -> tuple[Dict[str, Any], Dict[str, Any]]`

Project one validated user-owned operation into state and Firestore patch.
