# `message_action_bar.dart`

<small>`pages/chat/widgets/message_action_bar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/message_action_bar.dart)</small>

## enum `FeedbackReason`

Why a reply was rated down. [key] is the wire value the backend stores.

### `label(AppLocalizations l10n) => switch (this)`

## class `FeedbackBottomSheet extends StatefulWidget`

The body of the "What went wrong?" sheet shown for a thumbs-down: a reason (required), an
optional comment and Submit. Present it with [showFeedbackBottomSheet].

## class `_FeedbackBottomSheetState extends State<FeedbackBottomSheet>`

### `dispose()`

### `_submit()`

### `build(BuildContext context)`

## class `MessageActionBar extends StatefulWidget`

Copy, Helpful, Not Helpful and Share under an AI reply.

## class `_MessageActionBarState extends State<MessageActionBar>`

### `dispose()`

### `initState()`

### `didUpdateWidget(MessageActionBar oldWidget)`

### `setState(()`

### `_showThumbsDownReasonPicker()`

Show bottom sheet with thumbs down reason options and comment field

### `build(BuildContext context)`
