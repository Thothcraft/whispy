# `EnvironmentalSpeakerContext.swift`

<small>`ProactiveAssistants/Core/EnvironmentalSpeakerContext.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/EnvironmentalSpeakerContext.swift)</small>

## struct `EnvironmentalSpeakerSignal : Equatable, Sendable`

Environmental analysis of ambient audio: detects multi-party calls, meetings,
active speaker count, and identified participant names from live diarization.

Bridges raw diarization segments into a structured context signal for the
assistant and director prompt, enabling awareness of other people in the
conversation (e.g. "I noticed another person in your call").

## enum `EnvironmentalSpeakerAnalyzer`

Pure analyzer for extracting environmental speaker context from live segments
