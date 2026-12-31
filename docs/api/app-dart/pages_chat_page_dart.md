# `page.dart`

<small>`pages/chat/page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/page.dart)</small>

## class `ChatPage extends StatefulWidget`

## class `ChatPageState extends State<ChatPage> with AutomaticKeepAliveClientMixin, WidgetsBindingObserver`

### `initState()`

### `_runLater(const Duration(milliseconds: 300), ()`

### `_onMessageProviderChanged()`

### `_scheduleDraftSave()`

Coalesce draft writes; SharedPreferences on every keystroke is wasteful.

### `_persistDraft()`

### `didChangeMetrics()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_cancelOwnedLifecycleTimers()`

### `_syncAppleHealthIfConnected()`

### `build(BuildContext context)`

### `_loadOlderMessages(MessageProvider provider)`

### `_buildTranscript(MessageProvider provider)`

### `setState(()`

### `_buildComposer(BuildContext context, MessageProvider provider, ConnectivityProvider connectivityProvider)`

The composer card: the field (or the voice waveform) on top; attach, who answers, and the
mic or send button underneath.

### `_buildAttachButton(BuildContext context, MessageProvider provider)`

### `_buildAppChip(BuildContext context, MessageProvider provider)`

Omi, or the chat app picked for this thread; opens the chat apps drawer.

### `_sendMessageUtil(String text)`

### `_retryReply(ServerMessage failed)`

Sends the message behind a failed reply again (the reply's Try Again).

### `_showPlansSheetOnQuotaExceeded()`

### `sendInitialAppMessage(App? app)`

### `_observeMessagesForAutoScroll(MessageProvider provider)`

### `_handleScrollNotification(ScrollNotification notification)`

### `_showLatestJumpOnActivity()`

### `_buildJumpToLatestButton()`

### `scrollToBottomOnSend()`

### `_cancelPendingScrolls()`

### `_handleAppSelection(String? val, AppProvider provider)`

### `_showClearChatDialog()`

### `_navigateToChatAppsPage()`

### `_refreshChatAppsFromLocal()`

### `_disableChatApp(App app)`

Disables a chat app everywhere, with Undo (the same action as Disable on its detail page).

### `_selectApp(String appId, AppProvider appProvider)`

## class `_OfflineHint extends StatelessWidget`

"You're offline" above the composer; Send is disabled until the connection returns.

### `build(BuildContext context)`

## class `_ComposerChip extends StatelessWidget`

A small chip above or inside the composer with a remove control (the conversation scope).

### `build(BuildContext context)`

## class `_SelectedTextChip extends StatelessWidget`

The quoted text the next message asks about ("Ask Omi" on a selection), with a remove control.

### `build(BuildContext context)`

## class `_PlansSheetWrapper extends StatefulWidget`

## class `_PlansSheetWrapperState extends State<_PlansSheetWrapper> with TickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

## class `_StableChatMessageDelegate extends SliverChildBuilderDelegate`

Keeps already-built chat rows when a reply is appended or an existing
identity stays put. Relocation looks up these keys, because placeholder
ids are not unique. Content changes reach the row through [_ChatMessageSlot].

### `shouldRebuild(covariant _StableChatMessageDelegate oldDelegate)`

## class `_ChatMessageSlot extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `_chatMessageSignature(MessageProvider provider, int index)`
