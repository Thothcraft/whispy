# `live_episode_page.dart`

<small>`pages/episodes/live_episode_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/live_episode_page.dart)</small>

## enum `LiveEpisodeTab`

## class `LiveEpisodePage extends StatefulWidget`

The one live page, opened from Home's live row, the record button, notifications and the
capture deep link.

With episodes on (the server's capability) it is the live episode: today's conversation page in a
live state, Summary (running notes and captured tasks) and the
live Transcript, with "Wrap up now" at the bottom and Pause in the ⋯ menu. With episodes off it
is today's live capture page, unchanged: the transcript with Pause and Finish.

## class `LiveEpisodePageState extends State<LiveEpisodePage> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `_toggleMute(CaptureProvider provider)`

### `_stopConversation(CaptureProvider provider)`

Finish (and Wrap Up Now): the one stop. No confirmation: it is explicit. It processes the
conversation (a phone recording stops first) and opens it: its page when the server already
made it, otherwise a processing page that turns into it ([finishLiveCapture],
[presentFinishOutcome]). Until the server answers, and after a failure, the transcript the
reader saw stays on screen; a failure keeps them here with Try Again, which sends it again.

### `setState(()`

### `build(BuildContext context)`

### `_legacyPage(BuildContext context, _LegacyShell shell)`

### `_episodePage(BuildContext context, EpisodeProvider episodes, bool listening, bool hasCapture, bool canPause)`

### `ConversationDetailTabs(controller: _tabs, onTap: (_)`

### `_dismiss(BuildContext context, EpisodeProvider episodes, EpisodeItem item)`

### `_openMenu(BuildContext context, CaptureProvider provider)`

### `_participantsMemo(CaptureProvider capture, List<Person> people)`

### `_resume(CaptureProvider provider)`

## class `_LiveSummaryTab extends StatelessWidget`

Summary of a live episode: the running notes and the tasks captured so far. The newest words
are on the Transcript tab.

### `build(BuildContext context)`

## class `_SoFarCard extends StatelessWidget`

### `build(BuildContext context)`

## class `_V3LiveTitle extends StatelessWidget`

v3: the conversation in progress's title over its transcript, "Listening" (Home's live row title)
until the server names it. Nothing for an account off v3.

### `build(BuildContext context)`

### `final(v3, title) = context.select<ConversationsV3Provider?, (bool, String)>((p)`

## Functions

### `switchHomeToConversationsTab(BuildContext context)`

Switch the home IndexedStack to Home (the conversation list) *before* popping the live route so
the user lands there with no flash of the previous page.
