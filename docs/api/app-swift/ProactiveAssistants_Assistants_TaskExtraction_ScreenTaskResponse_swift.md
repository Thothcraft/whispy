# `ScreenTaskResponse.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskResponse.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/ScreenTaskResponse.swift)</small>

## enum `ScreenTaskFailure : Error`

## struct `ScreenTaskResponse : Decodable`

### `results(app: String, context: [TaskSearchResult], today: String)`

## struct `Item : Codable`

## struct `ScreenTaskGeminiResponse : Decodable`

Vertex candidates carry camelCase on the existing proxy wire. Ignore thinking parts.

### `text()`

## struct `Candidate : Decodable`

## struct `Content : Decodable`

## struct `Part : Decodable`

## enum `ScreenTaskPartialJSON`

On output-cap truncation retain only fully closed JSON objects in the tasks array.
String escapes and nested arrays/objects are parsed structurally, never with a regex.
