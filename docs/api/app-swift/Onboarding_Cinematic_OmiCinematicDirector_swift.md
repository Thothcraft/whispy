# `OmiCinematicDirector.swift`

<small>`Onboarding/Cinematic/OmiCinematicDirector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/Cinematic/OmiCinematicDirector.swift)</small>

## protocol `OmiCinematicCues : AnyObject`

### `prepare()`

Warm the decoders so the first click of the cinematic is not the one that pays for them.

### `startMusic()`

### `stopMusic(fadeOut: TimeInterval)`

### `play(_ effect: OmiSoundEffect)`

### `setMusicEnabled(_ enabled: Bool)`

## class `OmiSystemCinematicCues : OmiCinematicCues`

### `prepare()`

### `startMusic()`

### `stopMusic(fadeOut: TimeInterval)`

### `play(_ effect: OmiSoundEffect)`

### `setMusicEnabled(_ enabled: Bool)`

Turning it off fades the bed out (`OmiSoundController` does that itself); turning it back on
has to restart it, because nothing else is going to.

## extension `OmiCinematicTiming`

## class `OmiCinematicDirector : ObservableObject`

### `start(onFinish: @escaping (OmiCinematicEnd) -> Void)`

Starts the run. `onFinish` is called exactly once, on the main actor, whatever happens.

### `skip()`

Esc, or the "Skip intro" button.

### `toggleMusic()`

The bed's mute control. Muting fades it out; unmuting picks it back up where the run is.

## enum `OmiCinematicCurve`

The two curves the cinematic uses, named so `animate` reads as intent.

### `animation(duration: Double)`
