# `AudioCodecDecoder.swift`

<small>`Audio/AudioCodecDecoder.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/AudioCodecDecoder.swift)</small>

## protocol `AudioCodecDecoder : AnyObject`

Protocol for audio codec decoders
Converts encoded audio data to PCM samples

### `decode(_ data: Data)`

Decode a single frame of audio data
- Parameter data: Encoded audio frame
- Returns: PCM samples as Int16 array, or nil if decoding failed

### `decodeFrames(_ frames: [Data])`

Decode multiple frames of audio data
- Parameter frames: Array of encoded audio frames
- Returns: Combined PCM samples as Int16 array

### `reset()`

Reset decoder state (call when starting new audio stream)

## extension `AudioCodecDecoder`

### `decodeFrames(_ frames: [Data])`

## class `PCMPassthroughDecoder : AudioCodecDecoder`

Passthrough decoder for PCM audio (no decoding needed)

### `decode(_ data: Data)`

### `reset()`

## class `OpusAudioDecoder : AudioCodecDecoder`

Opus audio decoder using AudioToolbox
Supports both standard Opus (100fps) and OpusFS320 (50fps)

### `decode(_ data: Data)`

### `reset()`

## class `AACAudioDecoder : AudioCodecDecoder`

AAC audio decoder using AudioToolbox
Handles ADTS-framed AAC audio from Bee devices

### `decode(_ data: Data)`

### `reset()`

## class `MulawAudioDecoder : AudioCodecDecoder`

µ-law audio decoder
Converts µ-law encoded audio to linear PCM
Uses standard ITU-T G.711 µ-law expansion

### `decode(_ data: Data)`

### `reset()`

## class `LC3AudioDecoder : AudioCodecDecoder`

LC3 audio decoder placeholder
LC3 (Low Complexity Communication Codec) is used by Friend Pendant
Full implementation requires liblc3 external library

To implement LC3 decoding:
1. Add liblc3 as a Swift Package dependency or include as bridging header
2. Initialize LC3 decoder with: lc3_setup_decoder(frame_duration_us, sample_rate, sr_pcm, mem)
3. Decode frames with: lc3_decode(decoder, input, input_size, format, output, stride)

Frame parameters for Friend Pendant:
- Frame duration: 10ms (10000 µs)
- Sample rate: 16000 Hz
- Frame size: 30 bytes
- Output samples per frame: 160 (16000 * 0.01)

### `decode(_ data: Data)`

### `reset()`

## enum `AudioDecoderFactory`

Factory for creating audio decoders based on codec type
