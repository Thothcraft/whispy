# `thoth.ai_services`

<small>`thoth/ai_services.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/ai_services.py)</small>

Local AI services on the node (D-12): smallest practical models.

- **STT** — faster-whisper (CTranslate2 int8), variant from
  ``ai.stt.model`` (default ``base.en``). Runs in-process under a
  memory-gated lock; refuses to load under memory pressure.
- **TTS** — piper binary (``ai.tts.bin`` + ``ai.tts.voice``), wav out.
- **LLM** — llama.cpp ``llama-server`` managed subprocess
  (``ai.llm.bin`` + ``ai.llm.model``, OpenAI-compatible endpoint on
  ``ai.llm.port``, default 127.0.0.1:8081). Auto-starts on first chat
  and unloads after ``ai.llm.idle_s`` (default 30 min) — the 8 GB
  budget cannot hold everything at once.

Every service degrades to ``{"status": "not_installed", ...}`` when its
binary/model is absent, so the API surface is stable before the Room1
image ships the binaries.

**`_LLM_IDLE_S`** = `1800.0`

**`_LLM_START_TIMEOUT_S`** = `60.0`


## class `AIServices`

Owns STT/TTS/LLM lifecycles; one instance per daemon.

### `__init__(self, config: Callable[[], Dict[str, Any]], state_dir: Path)`

### `stt(self, wav_bytes: bytes, language: Optional[str] = None) -> Dict[str, Any]`

WAV bytes → transcript (offline, local only).

### `tts(self, text: str) -> Dict[str, Any]`

text → WAV bytes (base64) via piper.

### `stop_llm(self) -> None`

### `chat(self, messages: List[Dict[str, str]], max_tokens: int = 512, temperature: float = 0.7) -> Dict[str, Any]`

OpenAI-compatible chat via local llama-server.

### `status(self) -> Dict[str, Any]`

### `close(self) -> None`

**Internal methods**

### `_cfg(self) -> Dict[str, Any]`

### `_load_stt(self) -> bool`

### `_tts_paths(self)`

### `_llm_cfg(self) -> Dict[str, Any]`

### `_llm_port(self) -> int`

### `_llm_url(self) -> str`

### `_llm_up(self) -> bool`

### `_start_llm(self) -> Optional[str]`

### `_ensure_reaper(self) -> None`

### `_reap_loop(self) -> None`

### `_stt_backend_available() -> bool`

`@staticmethod`

## Internal functions

### `_free_mb() -> Optional[float]`
