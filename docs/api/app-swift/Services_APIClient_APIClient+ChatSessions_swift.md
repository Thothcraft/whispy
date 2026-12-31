# `APIClient+ChatSessions.swift`

<small>`Services/APIClient/APIClient+ChatSessions.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+ChatSessions.swift)</small>

## extension `APIClient`

## struct `AIUserProfileResponse : Decodable, Equatable, Sendable`

Wire shape of `GET`/`PATCH /v1/users/ai-profile` and `POST /v1/users/ai-profile/refresh`.

Local DTO: the generated OpenAPI client types these routes as `OmiAnyCodable`. Every
field is optional and dates decode leniently, so one malformed timestamp never hides
the profile text from the prompts that read it.

## enum `CodingKeys : String, CodingKey`

## enum `AIUserProfileEditSource : String, Encodable, Sendable`

Who wrote the text sent with `PATCH /v1/users/ai-profile`.

## extension `APIClient`

### `getAIUserProfile()`

The backend-owned profile, or nil when none exists yet. A read also lets the backend
schedule its own refresh when the profile is stale; it never waits on generation.

### `refreshAIUserProfile()`

Synchronous backend regeneration (Settings "Generate Now" / "Regenerate"); ~10-40 s.

### `updateAIUserProfile(profileText: String, source: AIUserProfileEditSource)`

### `deleteAIUserProfile()`

## struct `UpdateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `RestoreRequest : Encodable`

## enum `CodingKeys : String, CodingKey`
