# `whispy-actuator-speaker.whispy_actuator_speaker`

<small>`whispy-actuator-speaker/whispy_actuator_speaker/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-actuator-speaker/whispy_actuator_speaker/__init__.py)</small>

Speaker actuator adapter — TTS + audio playback for Whispy.

Exposes the host's speaker as an actuator with operations::

    speak(text, rate?, volume?)   — text-to-speech
    play(audio, encoding, sample_rate) — raw PCM playback
    stop()                        — stop in-flight output
    set_volume(level)             — output volume 0..1

Backends (first available wins):

- Windows: ``System.Speech`` via PowerShell (zero Python deps) or
  ``pyttsx3`` when installed; PCM playback via ``winsound``.
- Linux/macOS: ``pyttsx3``/``espeak`` for TTS, ``aplay`` for PCM.

``succeeded`` requires the backend to confirm the utterance was
submitted to the audio device — never a config-parse success.

**`_IS_WINDOWS`** = `platform.system() == 'Windows'`

**`_IS_LINUX`** = `platform.system() == 'Linux'`

**`_NO_WINDOW`** = `subprocess.CREATE_NO_WINDOW if _IS_WINDOWS else 0`


## class `_SpeakerHandle(ActuatorHandle)` *(internal)*

### `__init__(self, descriptor: ActuatorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self) -> ActuatorDescriptor`

`@property`

### `descriptor(self) -> ActuatorDescriptor`

`@property`

### `execute(self, command: ActuatorCommand) -> ActionResult`

### `close(self) -> None`

**Internal methods**

### `_tts_engine(self)`

### `_speak_windows_sapi(self, text: str, rate: int = 0, volume: int = 100) -> ActionResult`

System.Speech via PowerShell — no Python deps required.

### `_speak_pyttsx3(self, text: str, rate: Optional[int], volume: Optional[float]) -> ActionResult`

### `_speak_espeak(self, text: str) -> ActionResult`

### `_speak(self, params: Dict[str, Any]) -> ActionResult`

### `_play(self, params: Dict[str, Any]) -> ActionResult`

### `_pcm_to_wav(pcm: bytes, rate: int) -> bytes`

`@staticmethod`

### `_play_winsound(self, pcm: bytes, rate: int) -> ActionResult`

### `_play_aplay(self, pcm: bytes, rate: int) -> ActionResult`

### `_stop(self) -> ActionResult`

### `_set_volume(self, params: Dict[str, Any]) -> ActionResult`

## class `SpeakerActuatorAdapter(ActuatorAdapter)`

Discovers the host speaker/output device.

One descriptor per host (``speaker-<hash>``); the underlying output
device is the OS default. A host with no audio stack still reports
the actuator — operations then return ``unsupported`` explicitly.

### `__init__(self)`

### `metadata(self) -> ActuatorMeta`

### `discover(self) -> List[ActuatorDescriptor]`

### `connect(self, descriptor: ActuatorDescriptor, config: Optional[Dict[str, Any]] = None) -> _SpeakerHandle`

### `close(self) -> None`

## Internal functions

### `_pyttsx3_engine()`
