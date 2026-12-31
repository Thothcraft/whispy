# `progressive_tts_audio_source.dart`

<small>`services/voice_playback/progressive_tts_audio_source.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/voice_playback/progressive_tts_audio_source.dart)</small>

## enum `ProgressiveTtsTransferState`

## class `ProgressiveTtsTransferResult`

## class `ProgressiveTtsStallException implements Exception`

## class `ProgressiveTtsAudioSource`

Replays the bytes already received, then follows the live HTTP body.

The upstream subscription starts immediately, so later text chunks can be
prefetched while the current chunk plays. Cancellation tears down both the
HTTP request and every downstream reader.

### `_start()`

### `_onData(List<int> bytes)`

### `_armStallTimer()`

### `_finish(ProgressiveTtsTransferResult result)`

### `openRead()`

### `collectBytes()`

### `cancel()`

## class `ProgressiveTtsPlaybackResult`

## class `_DecodedMp3Prefix`

## class `_NativeMp3Decoder`

### `decode(Uint8List bytes)`

## class `NativePcmStreamPlayer`

Thin Dart owner for the app's AVAudioEngine / AudioTrack PCM stream.

### `open()`

### `feed(Uint8List bytes)`

### `pause()`

### `resume()`

### `drain()`

### `stop()`

## class `ProgressiveTtsPcmPlayer`

Decodes growing MP3 prefixes and feeds only newly available PCM samples to
the platform player. Re-decoding from the beginning makes frame boundaries
deterministic even when HTTP chunks split an MP3 frame.
