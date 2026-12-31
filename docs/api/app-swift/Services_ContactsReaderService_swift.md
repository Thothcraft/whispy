# `ContactsReaderService.swift`

<small>`Services/ContactsReaderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/ContactsReaderService.swift)</small>

## struct `ContactRecord : Identifiable, Sendable`

Resolves people to messaging handles from the local Contacts store.

This exists so `send_message` receives a handle the user can recognize on the
approval card rather than the agent guessing a phone number.

## struct `ContactHandle : Sendable`

## enum `ContactsReaderError : LocalizedError`

## enum `ContactsReaderService`
