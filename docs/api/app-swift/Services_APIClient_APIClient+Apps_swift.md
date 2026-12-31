# `APIClient+Apps.swift`

<small>`Services/APIClient/APIClient+Apps.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+Apps.swift)</small>

## struct `OmiApp : Codable, Identifiable, Sendable`

App summary for list views (lightweight)

## enum `CodingKeys : String, CodingKey`

## struct `OmiAppDetails : Codable, Identifiable`

Full app details

## enum `CodingKeys : String, CodingKey`

## struct `OmiAppCategory : Codable, Identifiable, Sendable`

App category

## struct `OmiAppCapability : Codable, Identifiable, Sendable`

App capability definition

## enum `CodingKeys : String, CodingKey`

## struct `AuthStep : Codable, Sendable`

Auth step for external integration setup

## struct `ExternalIntegration : Codable, Sendable`

External integration setup details

## enum `CodingKeys : String, CodingKey`

## struct `OmiAppReview : Codable, Identifiable`

App review

## enum `CodingKeys : String, CodingKey`

## struct `OmiCapabilityInfo : Codable, Sendable`

Capability info in v2/apps response

## struct `OmiPaginationMeta : Codable, Sendable`

Pagination metadata in v2/apps response

## struct `OmiAppGroup : Codable, Sendable`

A single group in the v2/apps response

## struct `OmiAppsV2Meta : Codable, Sendable`

Metadata in v2/apps response

## struct `OmiAppsV2Response : Codable, Sendable`

Full v2/apps grouped response

## extension `APIClient`

### `getAppsWithRatings(limit: Int = 200)`

Fetches apps grouped by capability (v2 API - matches Flutter/Python backend)
Returns groups: Featured, Integrations, Chat Assistants, Summary Apps, Realtime Notifications
Fetches all apps with real rating data from v1/apps

### `getAppsV2(offset: Int = 0, limit: Int = 50)`

### `getAppDetails(appId: String)`

Fetches app details by ID

### `getAppReviews(appId: String)`

Fetches app reviews

### `getEnabledApps()`

Fetches user's enabled apps

### `enableApp(appId: String)`

Enables an app for the current user

### `disableApp(appId: String)`

Disables an app for the current user

### `isAppSetupCompleted(url: String, uid: String)`

Checks if an external integration app's setup is complete

### `submitAppReview(appId: String, score: Int, review: String)`

Submits a review for an app

### `getAppCategories()`

Fetches all app categories

### `getAppCapabilities()`

Fetches all app capabilities

### `reprocessConversation(conversationId: String, appId: String)`

Reprocess a conversation with a specific app.

The route returns the updated conversation (backend
`response_model=Conversation`); the caller adopts it so the summary pane
re-renders with the reprocessed app as primary. Decoding a synthetic
`{success, message}` envelope here used to throw on every successful call.

### `restoreConversation(conversationId: String)`

Same explicit restore intent as mobile. The server carries `user_kept`
from the stored discarded state through reprocessing and persists it;
this endpoint does not accept a client `user_kept` body/query field.

### `setPreferredSummarizationApp(appId: String)`

Sets the user's preferred summarization app; the backend keys future
conversation processing on it (mobile uses the same route).

## struct `SearchResponse : Decodable`

## struct `ToggleResponse : Decodable`

## struct `ToggleResponse : Decodable`

## struct `ReviewRequest : Encodable`

## struct `StatusResponse : Decodable`
