# `chat_answer_notification_handler.dart`

<small>`services/notifications/chat_answer_notification_handler.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/notifications/chat_answer_notification_handler.dart)</small>

## class `ChatAnswerNotificationHandler`

Local BigText notifications for click-to-talk / chat answer pushes (#4375).

Android system FCM trays collapse long bodies without BigTextStyle. Chat
answers are therefore delivered as data-oriented pushes and rendered here
so the shade shows more of the answer and the tap payload includes
`navigate_to` for deep-linking into the matching chat.

Display policy matches [MergeNotificationHandler]: create a shade entry only
when the app is backgrounded. Foreground answers are consumed in-app via
ServerMessage; the FCM listen path also gates on speaking state.

### `isChatAnswerData(Map<String, dynamic> data)`

True when this FCM data map is a chat/plugin answer that should use the
shared BigText + deep-link path.

### `_resolveBody(Map<String, dynamic> data)`
