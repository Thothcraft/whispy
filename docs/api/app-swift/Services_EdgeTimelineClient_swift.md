# `EdgeTimelineClient.swift`

<small>`Services/EdgeTimelineClient.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/EdgeTimelineClient.swift)</small>

## struct `EdgeTimelineClient`

### `signIn(secret: String)`

### `timeline(token: String, minutes: Int, end: Date?)`

### `messages(token: String)`

### `listTasks(token: String)`

### `runTask(token: String, prompt: String, inputNames: [String])`

### `taskStatus(token: String, taskId: String)`

### `taskFile(token: String, taskId: String, path: String)`

### `send(token: String, text: String, interval: DateInterval?)`

### `companion(token: String, body: Data)`

## struct `Timeline : Decodable, Sendable`

## struct `Minute : Decodable, Identifiable, Sendable`

## struct `Observation : Decodable, Identifiable, Sendable`

## struct `Report : Decodable, Sendable`

## struct `ChatMessage : Decodable, Identifiable, Sendable`

## struct `LocalTask : Decodable, Identifiable, Sendable`

## struct `Input : Decodable, Sendable`

## struct `LocalTaskStatus : Decodable, Sendable`

## enum `Failure : LocalizedError`

## struct `Session : Decodable`

## struct `List : Decodable`

## struct `Run : Encodable`

## struct `Input : Encodable`

## struct `Started : Decodable`

## struct `Message : Encodable`

## struct `Context : Encodable`
