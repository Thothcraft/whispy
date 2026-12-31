# `ScreenshotThumbnailView.swift`

<small>`Rewind/UI/ScreenshotThumbnailView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/ScreenshotThumbnailView.swift)</small>

## class `RewindThumbnailLoader`

### `cached(_ screenshot: Screenshot)`

What is already decoded, answered synchronously.

Checked before the card ever shows its placeholder: a cell that scrolls back into view has its
picture on the very first frame, so a fast scroll does not flash grey wells behind it.

### `thumbnail(for screenshot: Screenshot)`

Decode this screenshot's thumbnail, or hand back what was already decoded.

## struct `RewindSearchWell : View`

The card's picture, or the words that stand in for it.

Both forms are built here, from the same shape, aspect ratio, clip and edge, so they are the same
object at the same size and neither can drift into being taller than the other. That identity is
what lets `RewindSearchLayout.cardHeight` describe a card without knowing which kind it is.

## struct `RewindSearchResultCard : View`

One thing the search found: a moment on screen, as a picture with a title and a source under it.

## enum `RewindSearchTime`

How a card says when it was.

A pure function of two dates so the phrasing is a test rather than a screenshot. Relative for
anything inside a day, because "3 hours ago" is the question a person actually asks of their own
screen history; a clock time for anything older, because "at 5:49 PM" without a day is a lie.

## Functions

### `makeBody(configuration: Configuration)`
