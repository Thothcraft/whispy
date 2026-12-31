# `live_conversation_end_button.dart`

<small>`pages/conversations/widgets/live_conversation_end_button.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/live_conversation_end_button.dart)</small>

## class `LiveConversationEndButton extends StatefulWidget`

Ends the conversation this phone is capturing: the same action as a pendant double-tap
(`CaptureProvider.forceProcessingCurrentConversation`). It sits in the live conversation's detail
bar beside Ask Omi, never on Home.

It shows only when [conversation] is this phone's own capture: its transcript holds a segment
this phone captured (a v3 window copies its recordings' segments, ids included). The live window
on the page can belong to another device (a desktop capture) while this phone also records, and
End would then finalize this phone's capture, not the one on screen; so with no shared segment,
including before the window's transcript has loaded, End is hidden. [leadingGap] goes with it,
so the Ask bar keeps the full width.

One tap ends it. The capture keeps its segments until the WAL drain finishes (seconds), so the
button is still on screen meanwhile; taps before that settles are ignored rather than starting a
second finalize, as the pendant's double-tap gate does.

### `ownsCapture(ServerConversation conversation, Iterable<String> capturedIds)`

True when [conversation] holds any of this phone's captured segments.

## class `_LiveConversationEndButtonState extends State<LiveConversationEndButton>`

### `build(BuildContext context)`

### `unawaited(capture.forceProcessingCurrentConversation().whenComplete(()`
