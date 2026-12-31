# `LocalTranscriptionDuplicatePolicy.swift`

<small>`AppState/LocalTranscriptionDuplicatePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/LocalTranscriptionDuplicatePolicy.swift)</small>

## enum `LocalTranscriptionDuplicateDecision : Equatable`

Identifies a narrow class of duplicate STT segments caused by the same
playback being present in both the system-audio tap and the microphone input.

This deliberately requires exact normalized text, or the mic segment's entire
normalized word run appearing contiguously inside a system-audio segment, plus
tight timing. Arbitrary fuzzy matching would risk deleting legitimate speech
where two people happen to say similar words at the same time.

The containment rule exists because both recognizers run rolling windows
with different boundaries: the same playback re-transcribes as a *partial*
overlap (measured 2026-09-04: every spoken reply appeared 2-4× across the two
lanes, none of the duplicate pairs exactly equal). Containment is strictly
one-directional — only a mic row that is *entirely* an echo fragment of a
system-audio row may be dropped. A mic row that mixes human speech with echo
(rolling windows routinely fuse "user question + reply onset" into one row)
is kept whole, because row-level suppression cannot separate the two; the
same measurement showed bidirectional containment deleting the user's own
questions from the ambient record.

## enum `LocalTranscriptionDuplicatePolicy`
