# `conversation_state_tile.dart`

<small>`pages/conversations/widgets/conversation_state_tile.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/conversation_state_tile.dart)</small>

## class `ConversationStateTile extends StatefulWidget`

A Home row's tile. For an account on v3 it shows where the conversation is in the pipeline:
today's breathing dot while it is going, a spinner while its transcript arrives, a pen while its
summary is written, and the subject's emoji when done. Otherwise (and for every conversation without
v3 fields, or after a rollback leaves them on old documents) it shows the emoji, as before.

The tile changes in place: live → transcribing → writing → done cross-fade at
`OmiMotion.standard`, never a pop, and a screen reader hears when the summary is ready.

## class `_ConversationStateTileState extends State<ConversationStateTile>`

### `build(BuildContext context)`

### `final(Widget child, String? label) = switch (state)`

## class `ConversationWritingPen extends StatefulWidget`

The pen that marks a summary being written, on the Home tile and on the conversation page. It
nods gently while it writes; still under Reduce Motion.

## class `_ConversationWritingPenState extends State<ConversationWritingPen> with SingleTickerProviderStateMixin`

### `dispose()`

### `build(BuildContext context)`
