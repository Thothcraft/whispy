# `APIClient+People.swift`

<small>`Services/APIClient/APIClient+People.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+People.swift)</small>

## struct `Person : Codable, Identifiable`

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `getUserSubscription(authorizationSnapshot: RuntimeOwnerAuthorizationSnapshot? = nil)`

### `getTrialMetadata()`

### `getAvailablePlans()`

### `getOverageInfo()`

### `createCheckoutSession(priceId: String, promotionCode: String? = nil)`

### `upgradeSubscription(priceId: String, promotionCode: String? = nil)`

### `createCustomerPortalSession()`

### `activateBYOK(fingerprints: [String: String])`

Activate the Bring-Your-Own-Keys free plan on the backend.
Sends SHA-256 fingerprints (never the keys themselves) so the backend
can tell when the user rotates keys and re-validate.

### `deactivateBYOK()`

Deactivate BYOK (user cleared keys) so they return to the paid plan gate.

### `getPeople()`

Fetches all people for the current user

### `createPerson(name: String)`

Creates a new person

### `fetchTotalOmiAICost()`

### `fetchApiKeys()`

### `synthesizeSpeech(request body: TtsSynthesizeRequest)`

## struct `Request : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Request : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Request : Encodable`

## struct `Empty : Decodable`

## struct `CreatePersonRequest : Encodable`

## struct `AssignBulkRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `SpeakerAssignmentReceipt : Decodable, Sendable`

## struct `Segment : Decodable, Sendable`

## enum `CodingKeys : String, CodingKey`

## enum `CodingKeys : String, CodingKey`

## struct `Req : Encodable`

## struct `Res : Decodable`

## struct `Res : Decodable`

## struct `ChatAtCap : Decodable, Equatable`

Current-month chat usage + the plan's cap. Backed by Python backend
endpoint `/v1/users/me/usage-quota` which reads `users/{uid}/llm_usage/*`.

## enum `CodingKeys : String, CodingKey`

## struct `ChatUsageQuota : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `ApiKeysResponse : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `TtsSynthesizeRequest : Encodable`

## enum `CodingKeys : String, CodingKey`
