# `phone_mic_source.dart`

<small>`services/audio_sources/phone_mic_source.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/audio_sources/phone_mic_source.dart)</small>

## class `PhoneMicSource implements AudioSource`

Audio source for the phone's built-in microphone.

Phone mic records PCM16 audio at 16kHz mono. Raw bytes arrive in
variable-sized chunks from the platform microphone API. This source
buffers incoming bytes and splits them into fixed 320-byte frames
(10ms at 16kHz, 16-bit mono = 160 samples x 2 bytes).

Each frame gets a monotonic index (0-255 wrapping) as its sync key.

### `processBytes(List<int> rawBytes)`

### `getSocketPayload(List<int> rawBytes)`

### `flush()`
