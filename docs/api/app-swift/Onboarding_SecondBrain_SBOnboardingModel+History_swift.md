# `SBOnboardingModel+History.swift`

<small>`Onboarding/SecondBrain/SBOnboardingModel+History.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBOnboardingModel+History.swift)</small>

## struct `SBOnboardingProgress : Equatable`

Where the progress band stands: `current` of `total` steps this run will show.

## extension `SBOnboardingModel`

Back and the progress dots both read the steps a person actually sees, not `Step.allCases`.

`advance` skips permission steps that are already granted (`firstUnaskedStep`), so a raw-value
walk would put Back on a step the person never saw and draw a dot for every skipped step. The
model keeps `shownStepHistory` (every step shown before the current one, oldest first), Back pops
it, and the band counts it plus the steps still ahead that will not be skipped.

### `wouldSkip(_ candidate: Step)`

True when `advance` would jump over this step because its permission is already granted.
Mirrors `firstUnaskedStep`: a pre-granted Files step still shows once to run the scan.

### `predictedShownSteps(before target: Step)`

The steps before `target` that a run reaching it would have shown. Seeds the history when
onboarding resumes mid-way, and stands in for it when nothing was recorded.

### `recordShownStep(movingTo target: Step)`

Record that `step` was shown and the run is moving on to `target`.

### `popShownStep()`

Pop the history and return the step Back lands on.
