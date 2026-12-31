# `APIClient.swift`

<small>`APIClient.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/APIClient.swift)</small>

## struct `Message : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Choice : Decodable`

## struct `Message : Decodable`

## struct `SearchResult : Decodable`

## enum `CodingKeys : String, CodingKey`

## actor `APIClient`

### `invalidateSessionAfterUnauthorized(endpoint: String, signOutOn401: Bool)`

### `endpointLabel(for request: URLRequest)`

## struct `Resp : Decodable`

## struct `Resp : Decodable`

## struct `RealtimeTokenMintError : LocalizedError`

## struct `MCPKeyCreatedResponse : Codable`

## extension `APIClient`

### `createMCPKey(name: String = "Desktop")`

Creates a new MCP API key and returns the raw secret (shown only once by the server).
Used to wire Omi memory into external MCP clients (Claude, ChatGPT, Claude Code, Codex).

## struct `Body : Encodable`

## extension `APIClient`

### `getConversationPhotoImage(conversationId: String, photoId: String)`

Reads conversation-lifetime photo bytes. Storage-backed photos no longer
require inline base64 in the conversation JSON payload.

### `getOmiCapture(id: String)`

Reads a capture detail through the archive's strict Omi-device provenance
contract. This is intentionally separate from the legacy mixed-source
conversation detail API.

### `setConversationStarred(id: String, starred: Bool)`

Updates the starred status of a conversation

### `separateConversationFromCaptureGroup(id: String)`

Separates a conversation from its cross-surface capture group. Sticky: the
server never regroups it with the members it left.

### `setConversationVisibility(id: String, visibility: String = "shared")`

Sets the visibility of a conversation for sharing
- Parameters:
- id: The conversation ID
- visibility: The visibility level ("shared", "public", or "private")

### `getConversationShareLink(id: String)`

Gets a shareable link for a conversation by setting it to shared visibility.

The visibility write is idempotent. When it fails, one read of the current
conversation decides the outcome: `shared` or `public` means the link
already exists, and any other state rethrows the original error.

### `getConversationShareRecipients(id: String)`

Calendar-detected people the meeting summary could be sent to (the other
participants' emails, never the owner's own address). Empty when the
conversation has no calendar identity or the meeting was too large for a
blanket proposal.

### `sendConversationSummaryEmail(id: String, recipientEmails: [String])`

One-click send of the meeting summary email to detected participants.
The backend validates membership against the detected set and flips the
conversation to shared visibility so the emailed link resolves.

### `updateConversationTitle(id: String, title: String)`

Updates the title of a conversation

### `invalidateConversationsCountCache()`

### `hasOmiDeviceConversations()`

True when this account has any conversations captured by an Omi wearable
(paired on any platform — usually the mobile app).

### `getChatMessageCount()`

Gets the count of AI chat messages from PostHog

### `mergeConversations(ids: [String], reprocess: Bool = true)`

Merges multiple conversations into a new conversation

### `getFolders()`

Gets all folders for the user

### `createFolder(name: String, description: String? = nil, color: String? = nil)`

Creates a new folder

### `deleteFolder(id: String, moveToFolderId: String? = nil)`

Deletes a folder

### `moveConversationToFolder(conversationId: String, folderId: String?)`

Moves a conversation to a folder

## struct `SeparateResponse : Decodable`

## struct `SearchRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `CountResponse : Decodable`

## struct `CountResponse : Decodable`

## struct `CountResponse : Decodable`

## struct `MergeRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `getGoals(authorizationSnapshot: RuntimeOwnerAuthorizationSnapshot? = nil)`

Fetches all active goals (up to 4). Uses 5-second cache to deduplicate parallel calls.

### `updateGoalProgress(goalId: String, currentValue: Double)`

Updates a goal's progress

### `updateGoal(goalId: String, title: String, currentValue: Double, targetValue: Double)`

Updates editable goal fields.

### `getCompletedGoals()`

Gets completed goals for history

### `completeGoal(id: String)`

Completes a goal (marks as inactive with completed_at)

### `deleteGoal(id: String)`

Deletes a goal

### `getScores(date: Date? = nil)`

Get all scores (daily, weekly, overall) with default tab selection

## struct `CreateGoalRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `UpdateGoalRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `CompleteGoalRequest : Encodable`

## extension `APIClient`

## Functions

### `evidenceText(answer: String)`
