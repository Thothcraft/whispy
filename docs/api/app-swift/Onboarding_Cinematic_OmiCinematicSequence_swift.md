# `OmiCinematicSequence.swift`

<small>`Onboarding/Cinematic/OmiCinematicSequence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/Cinematic/OmiCinematicSequence.swift)</small>

## enum `OmiCinematicBeat : Int, CaseIterable, Comparable, Sendable`

The six beats, in the only order they ever run.

## enum `OmiCinematicEnd : Equatable, Sendable`

How the run ended. Every case is terminal, and every case hands off to onboarding — there is
deliberately no "failed" outcome, because a cinematic that fails still owes the user their
onboarding.

## enum `OmiCinematicStage : Equatable, Sendable`

Where the run is. `idle` before `start()`, `ended` after exactly one terminal transition.

## struct `OmiCinematicSequence : Equatable, Sendable`

The beat order, as a value, with no clock and no view attached.

Separate from `OmiCinematicDirector` because ordering and abort are the two things worth
asserting and neither needs a display: a test walks this the same way the director does.

## struct `OmiCinematicTiming : Equatable, Sendable`

Seconds per beat, plus the sub-beat divisions beats 2, 4 and 5 need.

A table rather than constants scattered through the director, because Reduce Motion is a
*different table* and not a set of `if` statements: `reduced` collapses every beat to one
cross-fade, and the director reads whichever table it was handed without knowing which it got.

### `duration(of beat: OmiCinematicBeat)`

## enum `OmiCinematicCue`

Which cue belongs to which beat.

A table, so "every beat has a sound" is a fact a test can check rather than a claim in a
comment. The bed is not in here: it is started by beat 1 and stopped once, at the end, and is
therefore lifecycle rather than a cue.

## struct `OmiCinematicMarkDraw : Equatable, Sendable`

How far beat 2 has got. The director walks this from all-zero to `.complete`.

## enum `OmiCinematicForm : Equatable, Sendable`

What the mark-and-wordmark object currently *is*. One object through all three: the views never
change identity, so SwiftUI interpolates the geometry itself and there is nothing to match.
