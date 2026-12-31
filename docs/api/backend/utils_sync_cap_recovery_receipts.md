# `utils.sync.cap_recovery_receipts`

<small>`utils/sync/cap_recovery_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_recovery_receipts.py)</small>

Existing provider-empty reconciliation receipt, separate from coverage proof.

## Functions

### `settled_empty(receipt: dict[str, Any] | None) -> dict[str, Any] | None`

A dispatch whose provider reply completed with no words is terminal.

The fenced result checkpoint proves the call finished, so there is nothing
to reconcile and nothing to charge; only a dispatch with no completion
checkpoint stays ambiguous.
