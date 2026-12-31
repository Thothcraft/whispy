# `ExternalSurfaceRunAuthority.swift`

<small>`Chat/ExternalSurfaceRunAuthority.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ExternalSurfaceRunAuthority.swift)</small>

## enum `ExternalSurfaceRunMode : String, Sendable`

## enum `ExternalSurfaceRunTerminalStatus : String, Sendable`

## enum `ExternalSurfaceRunAnswer`

The single definition of a non-blank external answer.

The wire guard and the receipt validator disagreed about this: the wire used
`!isEmpty` while the kernel trimmed, so a whitespace-only answer was sent,
trimmed away kernel-side, reported as not persisted, and then thrown on by a
validator that only checked `!= nil`. A run that had terminalized cleanly failed.
It lives here, beside the binding and completion types both sides already use,
rather than inside either caller.

## struct `ExternalSurfaceRunBinding : Sendable, Equatable`

## struct `ExternalSurfaceRunCompletion : Sendable, Equatable`

## struct `ExternalSurfaceAuthorityError : LocalizedError, Sendable, Equatable`

## extension `AgentRuntimeProcess`
