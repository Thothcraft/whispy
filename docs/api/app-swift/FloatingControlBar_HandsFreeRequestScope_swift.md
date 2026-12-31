# `HandsFreeRequestScope.swift`

<small>`FloatingControlBar/HandsFreeRequestScope.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/HandsFreeRequestScope.swift)</small>

## struct `HandsFreeRequest : Equatable, Sendable`

One hands-free (wake word) command on its way through the floating bar's chat route: the
account that spoke it, and an identity for the presentation state it arms.

## struct `QuietSurfaceLatch`

Quiets the visible surface for exactly the request that armed it.

A global "next query is quiet" flag outlived any request that was rejected before
presenting, and then hid the answer to the user's next typed question. Scoping the arm to
one request means a rejected request releases only its own arm, and an older request can
never consume or clear a newer one's.

## struct `RequestBoundSlot <Payload>`

One queued query. A query that belongs to a hands-free request is handed out at most once,
and only while that request's account is still current.
