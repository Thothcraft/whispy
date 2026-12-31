# `apps.dart`

<small>`backend/http/api/apps.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/apps.dart)</small>

## enum `AppSetupStatus`

## Functions

### `_categoryFromWire(wire.GeneratedAppSelectOption option)`

### `_paymentPlanFromWire(wire.GeneratedAppSelectOption option)`

### `_appCapabilityFromWire(wire.GeneratedAppCapabilityResponse capability)`

### `_paginationToJson(wire.GeneratedAppPagination? pagination, int offset, int limit)`

### `retrievePopularApps()`

### `getEnabledAppsServer()`

### `disableAppServer(String appId)`

### `reviewApp(String appId, AppReview review)`

### `uploadAppThumbnail(File file)`

### `updateAppReview(String appId, AppReview review)`

### `replyToAppReview(String appId, String reply, String reviewerUid)`

### `getAppMarkdown(String appMarkdownPath)`

### `appSetupUrlWithUid(String url, String uid)`

### `updateAppServer(File? file, Map<String, dynamic> appData)`

### `getAppCategories()`

### `getAppCapabilitiesServer()`

### `changeAppVisibilityServer(String appId, bool makePublic)`

### `refreshAppManifestServer(String appId)`

### `deleteAppServer(String appId)`

### `getAppDetailsServer(String appId)`

### `getPaymentPlansServer()`

### `getGenratedDescription(String name, String description)`

### `getGeneratedAppPrompts()`

Fetches AI-generated sample prompts for the app generator

### `generateAppFromPrompt(String prompt)`

Generates app configuration from a natural language prompt using AI

### `generateAppIcon(String name, String description, String category)`

Generates an app icon using AI (DALL-E)
Returns base64 encoded PNG image string

### `listApiKeysServer(String appId)`

### `createApiKeyServer(String appId)`

### `deleteApiKeyServer(String appId, String keyId)`

### `authorizeMcpServer(String appId)`

Add an MCP server as a private app with chat tools.
Returns {app_id, requires_oauth, auth_url?, tools_count?, tool_names?}
Fresh OAuth authorization for an existing MCP registration. The original URL's state
is single-use and expires, so an explicit retry needs a new one. Null on any failure.
