# `audio_transcoder.dart`

<small>`utils/audio/audio_transcoder.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/audio/audio_transcoder.dart)</small>

## class `IAudioTranscoder`

## class `PassThroughTranscoder implements IAudioTranscoder`

### `transcodeFrames(List<Uint8List> frames)`

## class `PcmToWavTranscoder implements IAudioTranscoder`

### `transcode(Uint8List pcmData)`

### `transcodeFrames(List<Uint8List> frames)`

## class `OpusToWavTranscoder implements IAudioTranscoder`

### `transcode(Uint8List opusData)`

### `transcodeFrames(List<Uint8List> frames)`

## class `RawPcmTranscoder implements IAudioTranscoder`

Transcoder that outputs raw PCM bytes (no WAV header)
Used for streaming WebSocket APIs that expect raw audio

### `transcodeFrames(List<Uint8List> frames)`

## class `OpusToRawPcmTranscoder implements IAudioTranscoder`

Transcoder that decodes Opus to raw PCM bytes (no WAV header)
Used for streaming WebSocket APIs that expect raw audio

### `transcode(Uint8List opusData)`

### `transcodeFrames(List<Uint8List> frames)`

## class `OpusFramesToWavTranscoder implements IAudioTranscoder`

### `transcode(Uint8List opusFramesData)`

### `transcodeFrames(List<Uint8List> frames)`

## class `AudioTranscoderFactory`

## extension `AudioSourceClock on IAudioTranscoder`

Source time, without decoding (which would mutate the Opus decoder).
Opus TOC duration follows RFC 6716 section 3.1; padding is not audio time.

### `sourceSeconds(Uint8List frame)`

## Functions

### `opusPacketSeconds(Uint8List packet)`
