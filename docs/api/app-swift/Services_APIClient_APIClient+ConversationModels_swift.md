# `APIClient+ConversationModels.swift`

<small>`Services/APIClient/APIClient+ConversationModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+ConversationModels.swift)</small>

## enum `ConversationStatus : String, Codable`

## enum `ConversationDisplayState : Equatable`

What the conversation row/header should communicate about a conversation's
state. Computed from `status`, `isLocked`, and `structured.title` together
so the UI can show a meaningful label instead of collapsing every empty-
title case to "Untitled".

## enum `ConversationSource : String, Codable`

## struct `ConversationMutationResponse : Decodable`

## struct `ConversationFinalizationStatusResponse : Decodable, Equatable`

Durable Cloud Tasks finalization projection returned by
GET /v1/conversations/{id}/finalization.

## enum `CodingKeys : String, CodingKey`

## enum `TranscriptPresenceState : Equatable`

## struct `CaptureAudioFile : Codable, Equatable, Identifiable`

Minimal playback metadata projected from the generated conversation DTO.
The archive adapter resolves short-lived signed URLs separately, so these
values deliberately contain no URL or provider-specific storage path.

## struct `CaptureConversationAudioSpan : Codable, Equatable`

## struct `CaptureConversationAudio : Codable, Equatable`

## struct `ServerCaptureGroup : Codable, Equatable`

Conversations from different capture surfaces (desktop, pendant, phone) that
recorded one event. Server-authored only after the captures are shown to
share speech; `id` is the event identity and survives a change of primary.

## struct `Member : Codable, Equatable`

## enum `CaptureGroupPresentation`

One list row per capture group, built only from rows the client has loaded.

Every member stays in the loaded list (paging offsets count server rows), so
a member whose group has no other loaded member is shown as itself: grouping
can hide a duplicate, never a conversation.

## struct `ServerConversation : Codable, Identifiable, Equatable`

## enum `CodingKeys : String, CodingKey`

## struct `SummarySection : Codable, Equatable, Identifiable`

One headed block of the conversation's written summary. The overview may be a compatibility
projection of these sections or an explicit legacy/user-edited body; the selection policy owns
which representation is displayed.

## struct `Structured : Codable, Equatable`

### `encode(to encoder: Encoder)`

## struct `ActionItem : Codable, Identifiable, Equatable`

### `encode(to encoder: Encoder)`

## struct `Event : Codable, Identifiable, Equatable`

### `encode(to encoder: Encoder)`

## enum `LegacyKeys : String, CodingKey`

## struct `TranscriptSegment : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `ConversationPhoto : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `AppResponse : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `ConversationSearchResult : Codable`

## enum `CodingKeys : String, CodingKey`

## struct `MergeConversationsResponse : Decodable`

Response from merge conversations API

## enum `CodingKeys : String, CodingKey`

## struct `Folder : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## struct `CreateFolderRequest : Encodable`

## struct `UpdateFolderRequest : Encodable`

## struct `MoveToFolderRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `ConversationShareRecipient : Codable, Equatable`

A calendar-detected meeting participant the summary can be emailed to.

## struct `ConversationShareRecipientsResponse : Codable`

## struct `ConversationShareEmailResponse : Codable`

## enum `CodingKeys : String, CodingKey`
