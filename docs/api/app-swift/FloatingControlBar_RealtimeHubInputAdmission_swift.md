# `RealtimeHubInputAdmission.swift`

<small>`FloatingControlBar/RealtimeHubInputAdmission.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubInputAdmission.swift)</small>

## struct `RealtimeReplacementAudioBuffer`

Physical PCM held while a replacement socket authenticates. Logical turn
state remains in `VoiceTurnCoordinator`.

## struct `RealtimeReconnectAudioBuffer`

Captures one PTT turn while a non-barge-in realtime session is reconnecting
or its kernel context is being refreshed. Keeping it separate from the
barge-in buffer prevents a fresh turn from being accidentally coalesced with
a replaced response's input.

## enum `RealtimePTTAdmission : Equatable`

The physical realtime transport is intentionally narrower than logical PTT
state. A connected socket is only an optimization; input may be admitted
immediately only when its immutable context binding still matches the
kernel's current requirement.

## enum `RealtimePTTAdmissionPolicy`

## enum `RealtimeHubSessionHandoffReason : String, Equatable`

Every ordinary maintenance cause shares this one handoff vocabulary. Keeping
it typed prevents a key-down prefetch, a post-turn refresh, and a cancelled
turn from independently deciding to tear down the physical session.

## enum `RealtimeHubSessionHandoffDecision : Equatable`

## enum `RealtimeHubSessionHandoffPolicy`

Pure lifecycle oracle for the controller's single physical-session handoff
owner. The reducer remains the lifecycle owner of the logical voice turn.

## enum `RealtimeInputPreparationResult : Equatable`

## enum `RealtimeInputAdmissionDecision : Equatable`

## enum `RealtimeInputAdmissionPolicy`

Pure fail-closed oracle used by production replay and deterministic race
tests. Physical transport readiness alone can never return `.admit`.

## enum `RealtimeVoiceContextRefreshPolicy`

## enum `HandoffDecision : Equatable`

## enum `RealtimeWarmSessionStartPolicy`

A physical realtime socket is useful only after the kernel supplies the
owner-bound context identity it must carry. Starting one earlier creates an
empty session which has to be torn down just as the first PTT capture starts.

## enum `RealtimePersistedVoiceContextRefreshPolicy`

Gemini's completed-turn boundary already schedules a persistence-fenced context refresh.
Starting a second refresh from journal finalization tears down the newly warming session and
makes the next PTT press buffer behind redundant reconnects.
