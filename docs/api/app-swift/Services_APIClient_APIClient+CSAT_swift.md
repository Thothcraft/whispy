# `APIClient+CSAT.swift`

<small>`Services/APIClient/APIClient+CSAT.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+CSAT.swift)</small>

## struct `CsatConfig : Codable, Equatable`

Server-driven config for the built-in product CSAT ask
(`csat_config/product` in Firestore, served by `GET /v1/csat/config`).
Admin.omi.me edits the copy; clients pick changes up within one poll.

## enum `CodingKeys : String, CodingKey`

## struct `CsatRatingReceipt : Decodable`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `getCsatConfig(platform: String = "macos")`
