# `ChatMessageRatingPersistence.swift`

<small>`Chat/ChatMessageRatingPersistence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatMessageRatingPersistence.swift)</small>

## enum `ChatMessageRatingPersistence : Equatable`

When a finished assistant reply can persist a thumbs rating to the backend.

The live tail shows rating actions as soon as there is copyable text
(`ChatBubbleMetadataBand.actions`). The backend row is keyed by the kernel
turn id and only exists after journal sync (`isSynced`). A PATCH before that
404s and used to revert the optimistic local rating.

## struct `ChatMessageRatingQueue : Equatable`

Last-write-wins queue of ratings that must wait for journal sync.

### `contains(_ messageId: String)`

## struct `Entry : Equatable`
