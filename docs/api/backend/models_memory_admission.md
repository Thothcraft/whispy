# `models.memory_admission`

<small>`models/memory_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_admission.py)</small>

Canonical durable-memory admission receipt contract.

**`REQUIRED_PROCESSING_RECEIPT_VERSION`** = `'canonical_memory_processing_receipt.v1'`

**`REQUIRED_PROCESSOR_ID`** = `'canonical_required_memory'`

**`REQUIRED_PROCESSOR_VERSION`** = `'v1'`


## Functions

### `valid_required_processing_receipt(*, content: str, item_revision: int, promotion: Dict[str, Any]) -> bool`

Return whether admission proof is bound to the current content lineage.
