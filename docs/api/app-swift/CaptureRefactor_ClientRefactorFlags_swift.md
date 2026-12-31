# `ClientRefactorFlags.swift`

<small>`CaptureRefactor/ClientRefactorFlags.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/CaptureRefactor/ClientRefactorFlags.swift)</small>

## enum `ClientRefactorFlags`

PostHog selects the serving cohort; absent/non-boolean values keep the old path.

## struct `ResolvedSpeakerLabel : Equatable, Sendable`

### `apply(to segment: SpeakerSegment)`

## enum `ServerSegmentLabelMerge`

Backend identity is the only safe join key after re-segmentation.

## Functions

### `addingSpeakerLabelSourceMigration(_ original: DatabaseMigrator)`
