# `RealtimeVoicePhraseAssets.swift`

<small>`FloatingControlBar/RealtimeVoicePhraseAssets.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeVoicePhraseAssets.swift)</small>

## enum `RealtimeVoicePhraseProfile : String, CaseIterable, Sendable`

The exact native realtime voice for which a shipped acknowledgement clip was generated.

This is intentionally separate from the shared `AssistantVoiceStore` picker: that picker
controls the cloud TTS output, while these clips bridge the native realtime provider's voice
during a slow-tool handoff. Keeping the two identities distinct prevents a Charon clip from
being claimed by a turn actually speaking Kore.

## struct `RealtimeVoicePhraseAsset : Equatable, Sendable`

A deterministic identity for one generated realtime acknowledgement clip.

## struct `RealtimeVoicePhraseAssetLocator : Sendable`

Locates provider-keyed, pre-recorded acknowledgement clips in the app's processed resources.

`Package.swift` processes the complete `Resources` directory. Depending on whether the caller
is an installed app, a SwiftPM test host, or a local executable, the resource bundle may expose
`VoicePhrases/` as a directory or flatten its contents next to the bundle. Search both forms;
a missing clip is a normal fallback condition, never a launch failure.

### `url(for asset: RealtimeVoicePhraseAsset)`

### `add(_ url: URL)`

## enum `RealtimeVoicePhraseAudioSelection : Equatable, Sendable`

Production selection policy for slow-tool acknowledgements. Keeping the
resource read behind this small seam makes the bundled-first guarantee and
malformed-asset fallback directly testable without driving AVFoundation.
