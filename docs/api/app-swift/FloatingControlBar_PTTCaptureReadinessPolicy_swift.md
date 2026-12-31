# `PTTCaptureReadinessPolicy.swift`

<small>`FloatingControlBar/PTTCaptureReadinessPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PTTCaptureReadinessPolicy.swift)</small>

## enum `PTTWarmCaptureAdmission`

Whether a microphone capture may be opened *before* the user presses
push-to-talk, so the press adopts a running IOProc instead of paying
CoreAudio's start latency inside the hold.

Pure and clock-free on purpose: the interesting part is the admission rule,
not the CoreAudio call it guards, and the rule is what regresses. A prewarm
turns on the system microphone indicator without the user having asked for
anything, so every gate here is load-bearing — this must never be the reason
a permission prompt appears, never run for a signed-out or un-onboarded
install, and never open a second capture beside one that already exists.

## enum `Trigger : String`

Why a warm capture was requested. Recorded in the log line so a warm mic
in the wild can be traced to the moment that asked for it.

## struct `Input : Equatable`

## enum `PTTTurnDiscardJudgement : Equatable`

Why a push-to-talk turn ended with too little audio to commit.

The minimum-audio gate is measured on *delivered* audio, so a hold whose
capture only became operational near the end of the press looks identical to
a tap: 0.01 s of audio from a 947 ms hold, discarded, and the user told to
"Hold longer to record". Charging capture-start latency to the press is the
single largest new-user failure class on macOS, and this is the rule that
stops doing it.

## struct `PTTDiscardedTurnResolution : Equatable`

How a discarded push-to-talk turn is reported and ended. Resolved once per
turn from its judgement, so the four discard paths (hub, buffered hub,
omni/batch, warm-wait fallback) cannot drift apart in what they tell the user
and what they tell PostHog — a `capture_never_operational` turn whose hint
still reads "Hold longer to record" is the exact defect this fixes.
