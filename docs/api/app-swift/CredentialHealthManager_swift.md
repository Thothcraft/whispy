# `CredentialHealthManager.swift`

<small>`CredentialHealthManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CredentialHealthManager.swift)</small>

## enum `CredentialAuthMode : String, Equatable`

## enum `CredentialFailureClass : Equatable`

## struct `CredentialRecoveryIssue : Equatable`

## enum `CredentialHealthError : LocalizedError, Equatable`

## class `CredentialHealthManager : ObservableObject`

### `reset()`

### `canUseBYOK(provider: BYOKProvider, fingerprint: String?)`

### `record(_ error: CredentialHealthError, context: String)`

## struct `APIErrorPayload : Decodable, Equatable`

## enum `CodingKeys : String, CodingKey`
