# `utils.messaging.receipt_presentation`

<small>`utils/messaging/receipt_presentation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/receipt_presentation.py)</small>

App receipt cards own the outcome text; channel bubbles retain their prose.

## Functions

### `app_receipt_text(text: str, blocks: Sequence[Mapping[str, Any]], *, surface: str = 'app') -> str`

Avoid repeating model-written outcomes beside the native edit receipt.

Mobile recognizes this canonical summary body and renders the cards once.
Older clients can still display the outcome as ordinary text. Existing create blocks
and read-only replies retain their current body behavior.
