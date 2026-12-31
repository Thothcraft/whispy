# `ChatResource.swift`

<small>`Chat/ChatResource.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatResource.swift)</small>

## enum `ChatResourceOrigin : String, Equatable`

## struct `ChatResource : Identifiable, Equatable`

Surface-neutral resource shown in chat. User attachments and agent artifacts
keep different lifecycles upstream, but render through this shared shape.

### `refreshedFromKernelArtifact(_ artifact: AgentArtifactProjection)`

### `carryingImageData(from local: ChatResource?)`

Returns `self` with in-memory image bytes that this (replayed) resource
lost at the persistence boundary re-attached from a same-id local row.

The journal and message metadata persist resource metadata only —
`imageData` is never encoded — so every replayed row arrives with nil
bytes even when the row it replaces was rendering its thumbnail from
memory. Without those bytes the tile falls back to the original file path
(which for a temp export may already be gone) or the server thumbnail,
and a sent attachment can go blank mid-session. The replay stays the
authority for every field it does carry; only the bytes come back.

### `markingUnavailableOnDisk()`

## enum `State : Equatable`

## extension `ChatResource .State`

## extension `AgentArtifactProjection`

## struct `ChatResourceStrip : View`

## enum `Density`

## enum `ChatResourceActions`
