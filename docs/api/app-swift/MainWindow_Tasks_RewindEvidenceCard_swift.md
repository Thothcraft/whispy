# `RewindEvidenceCard.swift`

<small>`MainWindow/Tasks/RewindEvidenceCard.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Tasks/RewindEvidenceCard.swift)</small>

## struct `RewindEvidenceCardModel : Equatable, Identifiable, Sendable`

The small, metadata-only card shown for a task/workstream reference that can be resolved to a
frame in this Mac's local Rewind database. A card is intentionally stricter than the backend
evidence enum: an opaque or future reference must stay text-only rather than becoming a
plausible-looking link to another owner's SQLite row.

## struct `RewindEvidenceCardLease : Equatable, Sendable`

## enum `RewindEvidenceCardAvailability : Equatable, Sendable`

## enum `RewindEvidenceCardPresentationPolicy`

## enum `RewindEvidenceCardResolutionPolicy`

## enum `RewindEvidenceCardPolicy`

## struct `RewindEvidenceCardView : View`

A metadata-only Rewind source card. Pixels remain in the local Rewind store and are loaded by
Rewind after the navigation handoff; task/thread rendering never fetches or embeds an image.
