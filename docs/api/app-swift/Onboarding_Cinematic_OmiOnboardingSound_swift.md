# `OmiOnboardingSound.swift`

<small>`Onboarding/Cinematic/OmiOnboardingSound.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/Cinematic/OmiOnboardingSound.swift)</small>

## enum `OmiSoundAsset : String, CaseIterable, Sendable`

The four generated assets, named after their files.

## enum `OmiSoundEffect : String, CaseIterable, Sendable`

A one-shot cue.

`pad` is deliberately not a case here. It is the looping bed, driven through
`OmiOnboardingSound.music`, which has fades and a mute control that a one-shot has no use for —
and firing the 24-second bed as an effect is a mistake worth making unrepresentable.

## struct `OmiSoundAssetLocator : Sendable`

Finds `<asset>.m4a` on disk.

`Resources/Sounds` is bundled by the executable target's `.process("Resources")` rule, so
SwiftPM emits it inside `Omi Computer_Omi Computer.bundle` and the build script copies that
bundle into `Contents/Resources`. `.process` may or may not preserve the `Sounds/`
subdirectory, exactly as `OmiFontRegistration` documents for `Fonts/`, so both shapes are
searched.

`Bundle.module` is deliberately not used, and neither is `Bundle.resourceBundle`: the former
looks beside `Bundle.main.bundleURL` — wrong for an `.app`, where the bundle lands one level
down under `Contents/Resources` — and both `fatalError` when the lookup fails. A missing sound
must cost silence, not the launch.

### `url(for asset: OmiSoundAsset)`

### `add(_ url: URL)`

## enum `OmiSystemUISoundSetting`

"Play user interface sound effects", from Sound settings.

There is no public API for it; the preference lives in `com.apple.systemsound` and is read
straight out of it. An absent key means on, which is the shipped default — a machine whose owner
has never touched the switch must still hear the interface.

## enum `OmiSoundFade`

The shape of a volume ramp.

Equal power, not linear: a linear ramp on amplitude is heard as arriving late and leaving early,
because loudness is not linear in amplitude. `sin` over the quarter turn is the same curve a
crossfade uses, so a fade-out into a fade-in holds a constant perceived level.

## protocol `OmiSoundOutput : AnyObject, Sendable`

Everything the layer above needs from CoreAudio.

One protocol so the decisions worth testing — chrome gating, missing assets, the bed's mute
control, fade defaults — run without an audio device. Every method returns immediately; the
implementation does its work on its own queue.

### `preload(_ assets: [OmiSoundAsset: URL])`

Decode each asset once and hold the PCM. Assets already loaded are left alone.

### `startLoop(_ asset: OmiSoundAsset, fadeIn: TimeInterval)`

Loop `asset` from its single decoded buffer, ramping up from silence over `fadeIn`.

### `stopLoop(fadeOut: TimeInterval)`

Ramp the loop down over `fadeOut`, then stop it. Never a hard cut.

### `playOneShot(_ asset: OmiSoundAsset)`

Play `asset` once on a free voice.

## enum `OmiAVSoundPlayback`

Whether `AVAudioPlayerNode.play()` may be called.

`play()` raises `NSException` ("player did not see an IO cycle") when the engine
is not running or has not completed an IO cycle. A silenced output never plays.

## class `OmiAVSoundOutput : OmiSoundOutput, @unchecked Sendable`

`OmiSoundOutput` on `AVAudioEngine`.

`@unchecked Sendable` because every stored property below is touched only from `queue`, a serial
queue this type owns: the AV graph types are not `Sendable` and cannot be made so, and confining
them to one queue is the guarantee the compiler cannot see.

### `preload(_ assets: [OmiSoundAsset: URL])`

### `startLoop(_ asset: OmiSoundAsset, fadeIn: TimeInterval)`

### `stopLoop(fadeOut: TimeInterval)`

### `playOneShot(_ asset: OmiSoundAsset)`

## class `OmiSoundController`

### `prepare()`

Resolves every asset and hands the files over to be decoded. Idempotent, and cheap enough to
call from a cue: the file checks are `stat`s and the decoding happens off this thread.

### `allows(_ effect: OmiSoundEffect)`

Whether `effect` is allowed to be heard right now. The app's own mute silences everything;
past it, chrome answers to the system setting and content always plays.

### `play(_ effect: OmiSoundEffect)`

### `startMusic(fadeIn: TimeInterval)`

### `stopMusic(fadeOut: TimeInterval)`

## class `OmiOnboardingMusic`

### `start(fadeIn: TimeInterval = OmiOnboardingMusic.defaultFadeIn)`

### `stop(fadeOut: TimeInterval = OmiOnboardingMusic.defaultFadeOut)`

## enum `OmiOnboardingSound`

## Functions

### `next(_ outStatus: UnsafeMutablePointer<AVAudioConverterInputStatus>)`
