# `ChatTranscriptGeometry.swift`

<small>`MainWindow/Components/ChatTranscriptGeometry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatTranscriptGeometry.swift)</small>

## enum `ChatTranscriptSpace`

The two coordinate spaces the transcript measures itself in.

They live outside the view because `ChatMessagesView` is generic over its
welcome content, and a generic type cannot hold a static — and because the
geometry closures that read them are `Sendable`, which rules out reaching
back into a main-actor view for a string.

## struct `ChatTranscriptContentFrame : Equatable`

One geometry read of the transcript's content: how tall it is, and how far
it has travelled up past the top of the scroll view. Taken together so a
scroll reports once rather than twice.

## class `ChatTranscriptGeometry : ObservableObject`

### `setMessages(_ messages: [ChatMessage])`

The prompt/reply text. Rebuilt only when the transcript itself changes:
it walks every message and normalises their text, which is far too much
work to repeat while a document is merely growing a few points at a time.

### `setRowOffset(_ offset: CGFloat, for id: String)`

### `setContent(height: CGFloat, scrollTop: CGFloat)`

### `prependSnapshot()`

### `setViewport(_ size: CGSize, columnWidth: CGFloat?)`

### `setFollowingLiveEdge(_ isFollowing: Bool)`

Follows the scroll controller's explicit intent rather than waiting for a
layout pass to prove the bottom position. That prevents the final prompt
from briefly lighting the penultimate mark after initial restore or a new
message. Entering live-follow also drops a rail pin: Jump to latest is an
outright choice of the newest turn, even if the follow flag was already true.

### `selectMark(_ id: String)`

The reader picked a prompt, from the rail or from ⌘↑ / ⌘↓.

Tracking alone gets this wrong, and correctly so: the jump puts the prompt
at the top of the viewport, and if its answer is short the *next* prompt is
already sitting on the reading line — so the mark that lights is the one
below the one that was clicked. An outright choice is not a guess to be
overruled by geometry, so it holds until the reader scrolls away from it.

### `releaseSelection()`

Physical scrolling hands authority back to the reading line. Called from
the transcript's user-scroll detector, which is the only thing that can
tell a reader's gesture from the jump the selection itself performed.

### `reset()`

A conversation switch must not leave the previous transcript's rows on the
rail: the ids are gone, so their marks would never be measured again.
