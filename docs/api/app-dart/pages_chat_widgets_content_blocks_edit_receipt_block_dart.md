# `edit_receipt_block.dart`

<small>`pages/chat/widgets/content_blocks/edit_receipt_block.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/edit_receipt_block.dart)</small>

## class `EditReceiptBlock extends StatefulWidget`

Renders an `editReceipt` block: what a chat agent changed, a tap to open the
changed item, and Undo while the server still allows it.

Mirrors the memory and task chips: the same card, an existing icon per
kind, the summary line. A kind this client does not know shows the summary
with no destination; Undo still works because it is keyed by receipt.

### `resetSessionState()`

## class `_EditReceiptBlockState extends State<EditReceiptBlock>`

### `_undo()`

### `_open()`

### `build(BuildContext context)`
