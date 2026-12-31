# `APIClient+Settings.swift`

<small>`Services/APIClient/APIClient+Settings.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+Settings.swift)</small>

## extension `APIClient`

### `getDailySummarySettings()`

Fetches daily summary settings

### `getTranscriptionPreferences()`

Fetches transcription preferences

### `updateTranscriptionPreferences(singleLanguageMode: Bool? = nil, vocabulary: [String]? = nil)`

Updates transcription preferences

### `getUserLanguage()`

Fetches user language preference

### `getRecordingPermission()`

Fetches recording permission status

### `setRecordingPermission(enabled: Bool)`

Sets recording permission

### `getPrivateCloudSync()`

Fetches private cloud sync setting

### `setPrivateCloudSync(enabled: Bool)`

Sets private cloud sync

### `getNotificationSettings()`

Fetches notification settings

### `updateNotificationSettings(enabled: Bool? = nil, frequency: Int? = nil)`

Updates notification settings

### `getUserProfile()`

Fetches user profile

### `deleteAccount()`

Deletes the authenticated user's account and all server data.

### `getAssistantSettings()`

Fetches assistant settings from the backend

### `updateAssistantSettings(_ settings: AssistantSettingsResponse)`

Updates assistant settings on the backend (partial update — only non-nil fields are changed)

### `getDesktopUpdatePolicy(currentBuild: Int?)`

Fetches server-controlled desktop update/banner policy.

### `deleteKnowledgeGraph()`

## struct `UpdateRequest : Encodable`

## struct `StatusResponse : Decodable`

## struct `UpdateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `StatusResponse : Decodable`

## struct `UpdateRequest : Encodable`

## struct `UpdateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `StatusResponse : Decodable`

## struct `UpdateRequest : Encodable`

## struct `UpdateRequest : Encodable`

## enum `DailySummaryDepth : String, Codable, CaseIterable`

## enum `DailySummaryDepthSaveError : Error`

## struct `DailySummarySettings : Decodable`

Daily summary notification settings. Older backends omit depth; brief remains the default.

## struct `TranscriptionPreferences : Codable`

Transcription preferences

## enum `CodingKeys : String, CodingKey`

## struct `UserLanguageResponse : Codable`

User language response (GET /v1/users/language)

## struct `SetUserLanguageResponse : Codable`

Response shape for PATCH /v1/users/language — deliberately distinct from
UserLanguageResponse; the backend's set_user_language handler returns
{status, single_language_mode}, never {language}.

## struct `RecordingPermissionResponse : Codable`

Recording permission response

## enum `CodingKeys : String, CodingKey`

## struct `PrivateCloudSyncResponse : Codable`

Private cloud sync response

## enum `CodingKeys : String, CodingKey`

## struct `NotificationSettingsResponse : Codable`

Notification settings response

## enum `SubscriptionPlanType : Codable, Equatable, RawRepresentable`

### `encode(to encoder: Encoder)`

## enum `SubscriptionPlanNames`

Title compatibility for catalogs that predate explicit plan IDs.
Omi Pro is `unlimited_v2`; bare Pro is the retired Operator plan.

## enum `SubscriptionStatusType : String, Codable`

## struct `SubscriptionLimitsResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `UserSubscriptionInfo : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `SubscriptionPriceOption : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `SubscriptionPlanOption : Codable, Identifiable`

## struct `TranscriptionAllowanceSnapshot : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `UserSubscriptionResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `CheckoutSessionResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `UpgradeSubscriptionResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `AvailablePlanPriceOption : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `AvailablePlansResponse : Codable`

## struct `OverageInfoResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `CustomerPortalResponse : Codable`

## struct `TrialMetadataResponse : Codable`

Trial metadata from `/v1/users/me/trial` (Python backend) — timing info for countdown UI

## enum `CodingKeys : String, CodingKey`

## struct `UserProfileResponse : Codable`

User profile response

## enum `CodingKeys : String, CodingKey`

## struct `DesktopUpdatePolicyResponse : Decodable, Equatable, Sendable`

## enum `Severity : String, Codable, Sendable`

## enum `CodingKeys : String, CodingKey`

## struct `SharedAssistantSettingsResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `TaskSettingsResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `MemorySettingsResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `FloatingBarSettingsResponse : Codable`

## enum `CodingKeys : String, CodingKey`

## enum `AssistantSettingsJSONValue : Codable, Equatable`

### `encode(to encoder: Encoder)`

## struct `AssistantSettingsResponse : Codable`

### `encode(to encoder: Encoder)`

## enum `CodingKeys : String, CodingKey, CaseIterable`

## struct `AssistantSettingsDynamicCodingKey : CodingKey`

## extension `APIClient`
