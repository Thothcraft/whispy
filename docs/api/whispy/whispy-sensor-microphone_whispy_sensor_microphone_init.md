# `whispy-sensor-microphone.whispy_sensor_microphone`

<small>`whispy-sensor-microphone/whispy_sensor_microphone/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-microphone/whispy_sensor_microphone/__init__.py)</small>

Microphone sensor adapter — normalized PCM audio for Whispy.

Enumerates real capture devices via ``sounddevice`` (PortAudio: WASAPI
on Windows, ALSA on Linux/Pi, CoreAudio on macOS) and exports each input
device as a :class:`SensorDescriptor` with a stable id derived from the
host-API + device name.

Every stream is normalized to the Whispy audio contract::

    16 kHz · mono · signed 16-bit PCM · 100 ms samples

    payload = {"encoding": "pcm_s16le", "sample_rate": 16000,
               "channels": 1, "data": "<base64 pcm>"}

The adapter knows nothing about STT — the same stream can feed Whisper,
a VAD, a recorder, or a LAN client simultaneously.

**`SAMPLE_RATE`** = `16000`

**`CHANNELS`** = `1`

**`CHUNK_MS`** = `100`


## class `_MicrophoneHandle(SensorHandle)` *(internal)*

Streams 100 ms PCM chunks from one input device.

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_open(self) -> None`

### `_to_pcm(self, chunk, rate: int) -> bytes`

float32 native-rate chunk → int16 PCM at the contract rate.

Resampling is stateful: the fractional input position and the
unconsumed tail of the previous chunk carry over, so the output
stream is continuous — naive per-chunk interpolation clicks every
100 ms and garbles speech.

## class `SoundDeviceMicrophoneAdapter(SensorAdapter)`

Discovers audio capture devices via sounddevice/PortAudio.

Works for ALSA, USB audio, I²S HATs, and Windows WASAPI devices —
the Pi 3B+ needs nothing heavier than this package.

- **`_HOSTAPI_PRIORITY`** = `{'windows wasapi': 0, 'alsa': 0, 'core audio': 0, 'windows directsound': 1, 'pulseaudio': 1, 'mme': 2, 'windows wdm-ks':`
- **`_ALIAS_NAMES`** = `{'microsoft sound mapper - input', 'primary sound capture driver', 'sound mapper', 'default', 'sysdefault', 'pulse'}`
- **`_DROP_NAMES`** = `('stereo mix', 'what u hear', 'wave out mix', 'pc speaker', 'line in', 'microsoft sound mapper', 'primary sound capture'`

### `__init__(self)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> _MicrophoneHandle`

### `health(self) -> HealthReport`

### `close(self) -> None`

**Internal methods**

### `_norm_name(name: str) -> str`

`@staticmethod`

Collapse API decorations to a physical-device key.

'Microphone Array 1 (Realtek HD Audio Mic input with SST)' and
'Microphone Array (Realtek(R) Audio)' are the same array through
different host APIs / channel segments — same key.

### `_priority(self, index: int, dev: Dict[str, Any], hostapi: str) -> int`
