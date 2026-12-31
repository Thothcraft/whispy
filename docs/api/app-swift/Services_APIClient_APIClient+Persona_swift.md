# `APIClient+Persona.swift`

<small>`Services/APIClient/APIClient+Persona.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+Persona.swift)</small>

## extension `APIClient`

### `getPersona()`

Fetches user's persona (if exists)

### `createPersona(name: String, username: String? = nil)`

Creates a new persona

### `deletePersona()`

Deletes user's persona

### `regeneratePersonaPrompt()`

Regenerates persona prompt from current public memories

### `checkPersonaUsername(_ username: String)`

Checks if a username is available

## struct `CreateRequest : Encodable`

## struct `UpdateRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `EmptyRequest : Encodable`

## struct `Persona : Codable, Identifiable`

AI Persona model

## enum `CodingKeys : String, CodingKey`

## struct `GeneratePromptResponse : Codable`

Response for prompt generation

## enum `CodingKeys : String, CodingKey`

## struct `UsernameAvailableResponse : Codable`

Response for username availability check
