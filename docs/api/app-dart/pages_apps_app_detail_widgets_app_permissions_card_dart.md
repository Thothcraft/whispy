# `app_permissions_card.dart`

<small>`pages/apps/app_detail/widgets/app_permissions_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/app_detail/widgets/app_permissions_card.dart)</small>

## enum `_PermissionKind`

## class `_Permission`

## class `AppDetailSectionCard extends StatelessWidget`

The rounded card every section of the app detail page sits in.

### `build(BuildContext context)`

## class `AppPermissionsCard extends StatelessWidget`

What an app that works outside Omi can read, create and what starts it.

Renders nothing for apps that stay inside Omi or declare no actions or trigger.

### `_permissions(BuildContext context)`

### `build(BuildContext context)`

## class `_PermissionRow extends StatelessWidget`

### `build(BuildContext context)`

### `final(label, color) = switch (permission.kind)`

## class `AppChatToolsCard extends StatelessWidget`

The chat tools an app adds to Omi's chat, as chips.

### `formatToolName(String name)`

"send_slack_message" → "Send Slack Message".

### `build(BuildContext context)`
