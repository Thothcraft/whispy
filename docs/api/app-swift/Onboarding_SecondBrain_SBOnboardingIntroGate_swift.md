# `SBOnboardingIntroGate.swift`

<small>`Onboarding/SecondBrain/SBOnboardingIntroGate.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBOnboardingIntroGate.swift)</small>

## enum `SBOnboardingIntroGate`

Decides whether the cinematic intro plays for this launch.

The intro is a first-impression, not a loading screen: it plays on a genuine first
run, and after that only when someone asks for it. Two situations must not see it:

- **A resume.** Granting Screen Recording restarts the process by design, and the
permission steps persist `SBOnboardingModel.resumeStepKey` so the user returns
where they left off. Replaying an 8.6s intro on the way back to step 9 would read
as the app having forgotten them.
- **A re-auth.** A session expired, or someone signed back in. That is involuntary;
they want back into their app, not 8.6 seconds of cinema. `AuthService.signOut`
clears the rest of onboarding and deliberately leaves `playedKey` set.

Settings → Restart and Reset Onboarding is the exception, and the reason `reset`
exists: choosing to walk first run again is choosing to watch the intro again.
`AppState.resetOnboardingAndRestart` clears the flag through
`OnboardingFlow.armIntroReplayForOnboardingReset`, last, just before the relaunch.

Reduce Motion deliberately does *not* suppress it — `OmiCinematicTiming.current`
already swaps in a cross-fade table, so the intro stays but stops moving.
