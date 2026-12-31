# `utils.enrichment.custody`

<small>`utils/enrichment/custody.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/custody.py)</small>

Atomic, content-free custody transfer for absorbed sync conversations.

## Functions

### `discard_blocked(document_id: str) -> bool`

A deletion/protection fence retires derived work without recreating it.

### `transfer_redirect(document_id: str, token: str, owner: str, canonical: str, *, now: float) -> dict | None`

Coalesce into one canonical outbox before retiring the donor.

Revalidate the same-owner redirect/privacy chain in the transaction. The
canonical callback still takes its normal snapshot and publication fences;
transferring metadata is never a summary/provider completion receipt.
