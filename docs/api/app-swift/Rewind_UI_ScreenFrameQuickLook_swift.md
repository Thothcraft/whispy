# `ScreenFrameQuickLook.swift`

<small>`Rewind/UI/ScreenFrameQuickLook.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/ScreenFrameQuickLook.swift)</small>

## struct `QuickLookFrame : Identifiable, Equatable`

One frame, described well enough to put on screen and to fetch on demand.

Value-typed and free of pixels: a set of these is cheap to build on every render of a strip,
and nothing is fetched until someone actually opens one.

## enum `Source : Equatable`

## enum `QuickLookScratch`

Where materialised frames live, and the guarantee that they stop living there.

One directory we own, rather than loose files in the system's temp: purging then is a single
`removeItem` we can reason about, instead of a filename pattern we would have to trust.

## class `QuickLookItem : NSObject, QLPreviewItem, @unchecked Sendable`

A reference type on purpose. `QLPreviewPanel` holds items and asks them for a URL whenever it
needs one, so an item that fills its URL in later can be handed over before its bytes have
landed — which is what lets the panel open on the frame the user clicked without first
downloading the other five.

**Not `@MainActor`, and that is load-bearing rather than a preference.** Quick Look renders out
of process and reads `previewItemURL` from whichever thread its own machinery is on. An actor
hop is not available from a synchronous protocol getter, and `MainActor.assumeIsolated` there
would not be an assumption, it would be a trap waiting for the first off-main read. So the one
piece of mutable state is held under a lock and every accessor is `nonisolated`.

### `materialize()`

Fetch and write, once. A second call while the first is in flight, or after it has landed, is
a no-op — the panel asks for items far more often than they change.

A *failure* is deliberately not latched. `present` builds fresh items on every open, so a
latch could only ever suppress a retry inside one presentation, and the errors here are the
transient kind: an expired signed URL, a video chunk still being written, or — measured, this
is how the bug was found — Rewind storage not yet initialised when the click arrived.

## class `ScreenFrameQuickLook : NSObject`

### `probeState()`

What an automation probe can read back about the live panel.

This exists because the risky part of this design is invisible to every capture path the app
has: `capture_main_window_png` uses `cacheDisplay`, which draws only Omi's own content view,
and Quick Look's panel is a separate window belonging to the system. Whether the responder
chain accepted the panel is therefore not a thing anyone can screenshot — but it is a thing
the app can be asked.

### `dismissForProbe()`

Close the panel from code and wait until AppKit has actually delivered the close.

Automation only, and the waiting is the whole point. AppKit delivers `endPreviewPanelControl`
on its own schedule, and it carries no identity — so an end for a panel that was ordered out
is indistinguishable from an end for the one that is on screen now. A person cannot expose
that: their next click is dispatched on the same run loop *behind* the close AppKit already
queued. Two HTTP requests can, and did — one round in four came up with no data source
because the previous round's end landed on top of it. So a scripted close does not return
until the close it asked for has been observed.

## extension `ScreenFrameQuickLook : QLPreviewPanelDataSource`

## extension `ScreenFrameQuickLook : QLPreviewPanelDelegate`

## extension `AppDelegate`

The three methods `QLPreviewPanel` looks for. They live on the app delegate rather than on a
view because the delegate is in the responder chain no matter what SwiftUI has done with first
responder — see this file's header.
