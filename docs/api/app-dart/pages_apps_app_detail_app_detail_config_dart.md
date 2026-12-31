# `app_detail_config.dart`

<small>`pages/apps/app_detail/app_detail_config.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/app_detail/app_detail_config.dart)</small>

## Functions

### `hasAppDetailConfigChanged(App current, App updated)`

Returns true when [updated] differs from [current] in name, description, or
user-visible/editable external integration URL fields shown on the app detail page.

### `hasExternalIntegrationChanged(ExternalIntegration? current, ExternalIntegration? updated)`

Returns true when user-visible/editable external integration URL fields differ.

Compares only fields relevant to app-detail refresh for integration URL updates
(#3309): appHomeUrl, setupCompletedUrl, webhookUrl, setupInstructionsFilePath,
and auth step names/urls. Hidden fields (triggersOn, actions, chatToolsManifestUrl,
mcpServerUrl, isInstructionsUrl) are intentionally ignored.
