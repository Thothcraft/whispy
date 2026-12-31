# `APIClient+XConnector.swift`

<small>`MainWindow/Pages/APIClient+XConnector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/APIClient+XConnector.swift)</small>

## extension `APIClient`

Backend transport owned by the X connector import feature.

### `xOAuthURL(successRedirectURL: String)`

Ask the Python backend for the X OAuth authorize URL. The desktop passes
its own deep link so the backend can redirect back to this exact build.

### `xConnectionStatus()`

### `xSync()`

### `xDisconnect()`

## struct `XOAuthURLResponse : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `XConnectionStatus : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `XSyncResult : Decodable`

## enum `CodingKeys : String, CodingKey`
