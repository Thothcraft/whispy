# `review_provider.dart`

<small>`providers/review_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/review_provider.dart)</small>

## enum `ReviewAvailability`

Whether the Review surface exists for this account. Unknown until the first load answers.

## enum `OpenLoopAnswerStatus`

The outcome of one open-loop card answer, per request: a 409 (answered on
another device) stays gone and is reported differently from a send failure.

## class `ReviewProvider extends ChangeNotifier`

The few questions Omi needs the user to answer, shared by the Home entry card, the Review page,
and the same cards shown in context (a transcript, a person page).

Answers leave the list at once; a failed send puts the item back and reports false so the
caller can say so.

### `questionAbout(String entityId)`

The pending question about [entityId], if one is queued (shown inline on that entity's page).

### `speakerQuestionIn(String conversationId)`

The pending speaker question for [conversationId], if one is queued.

### `reportReleaseChannel()`

Reports this install's release channel once per session, for every build (a Store launch
must clear an earlier TestFlight record). Failures are ignored; the next launch retries.

### `conversationEntities(String conversationId)`

The organizations and projects [conversationId] belongs to; empty while Review is off.

### `loadProjects()`

### `_load()`

### `answer(ReviewItem item, ReviewAnswer answer)`

Sends [answer]. The item leaves the list immediately and comes back if the send fails,
except a 409, which means the item's evidence changed and it no longer applies.

### `answerOpenLoop(OpenLoopCard card, OpenLoopAction action)`

Sends an open-loop card answer. The card leaves the list immediately; on
failure only that card comes back, at its original position — a concurrent
answer or reload that changed the list meanwhile is kept, never rolled
back with a stale snapshot. A 409 means the card was answered elsewhere
and stays gone.

### `togglePlay(ReviewItem item)`

### `stopPlayback()`

### `_playWithJustAudio(Uint8List wav, int ticket)`

### `_defaultAppBuild()`

### `_notify()`

### `dispose()`
