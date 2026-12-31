# `whisper_pcm.dart`

<small>`utils/audio/whisper_pcm.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/audio/whisper_pcm.dart)</small>

## class `WhisperPcm`

Canonical PCM input from app transcoders: validates before entering native
code, downmixes and resamples to Whisper's mandatory 16 kHz / 16-bit mono.

### `normalize(Uint8List bytes)`

### `sample(int frame)`
