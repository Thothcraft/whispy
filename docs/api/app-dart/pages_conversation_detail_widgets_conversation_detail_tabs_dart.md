# `conversation_detail_tabs.dart`

<small>`pages/conversation_detail/widgets/conversation_detail_tabs.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/conversation_detail_tabs.dart)</small>

## class `ConversationDetailTabs extends StatelessWidget`

Summary and Transcript under the title and its chips (Omi v8 `.ctabs`): 15/600 labels 22 pt
apart at the leading edge, the open one in the primary ink with a 2 pt underline sitting on a hairline,
the other in the tertiary ink. Swiping the pages below moves the underline with them. A shared
conversation says so at the trailing end, which opens [ConversationVisibilitySheet]; a private one
(the default) shows nothing there, and Visibility stays in the ⋯ menu.

### `build(BuildContext context)`

## class `_VisibilityLabel extends StatelessWidget`

"Shared" with a globe in green, only when the conversation is not private (the default).

### `build(BuildContext context)`
