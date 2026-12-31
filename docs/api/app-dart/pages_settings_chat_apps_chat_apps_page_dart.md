# `chat_apps_page.dart`

<small>`pages/settings/chat_apps/chat_apps_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/chat_apps/chat_apps_page.dart)</small>

## class `ChatAppsIntegrationsEntry extends StatelessWidget`

"Chat apps" on Integrations: one row opening [ChatAppsPage]. Hidden unless the surface is on
for this account or a link already exists (so Disconnect stays reachable).

### `build(BuildContext context)`

## enum `_ProStatus`

Whether the account holds the plan the gateway admits. Unknown until the subscription loads.

## class `ChatAppsPage extends StatefulWidget`

Connect Telegram, iMessage and WhatsApp, see what is connected, and join the WhatsApp waitlist
while WhatsApp is not configured.

## class `_ChatAppsPageState extends State<ChatAppsPage>`

### `initState()`

### `_proStatus(UsageProvider usage)`

### `_openPlans()`

### `_connect(ChatChannel channel)`

### `setState(()`

### `_joinWaitlist(ChatChannel channel)`

### `_openWaitlist(MessagingChannelsProvider provider)`

### `_openChannel(ChatChannel channel)`

### `build(BuildContext context)`

### `_channelRow(BuildContext context, MessagingChannelsProvider provider, ChatChannel channel, _ProStatus pro)`

## class `_Hero extends StatelessWidget`

### `build(BuildContext context)`

## class `_ConnectedBanner extends StatelessWidget`

### `build(BuildContext context)`

## class `_InlineNotice extends StatelessWidget`

### `build(BuildContext context)`

## class `_WhatOmiDoes extends StatelessWidget`

### `build(BuildContext context)`

## class `_TryAsking extends StatelessWidget`

### `build(BuildContext context)`

## class `_ProCard extends StatelessWidget`

### `build(BuildContext context)`
