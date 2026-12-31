# `APIClient+GoalModels.swift`

<small>`Services/APIClient/APIClient+GoalModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+GoalModels.swift)</small>

## enum `GoalType : String, Codable, CaseIterable`

Type of goal measurement

## struct `Goal : Codable, Identifiable`

User goal

### `encode(to encoder: Encoder)`

## enum `CodingKeys : String, CodingKey`

## struct `DailyScore : Codable`

Daily score calculation result

## enum `CodingKeys : String, CodingKey`

## struct `ScoreData : Codable`

Single score data (used for daily, weekly, overall)

## enum `CodingKeys : String, CodingKey`

## struct `ScoreResponse : Codable`

Combined score response with all three score types

## enum `CodingKeys : String, CodingKey`
