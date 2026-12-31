# `models.tts`

<small>`models/tts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/tts.py)</small>

Pydantic models for the TTS (text-to-speech) proxy endpoint.

Defines the request shape shared by mobile and desktop clients.

**`DEFAULT_VOICE_ID`** = `'BAMYoBHLZM7lJgJAmFz0'`

**`DEFAULT_MODEL_ID`** = `'eleven_turbo_v2_5'`

**`DEFAULT_OUTPUT_FORMAT`** = `'mp3_44100_128'`


## class `TtsVoiceSettings(BaseModel)`

- **`stability`** = `Optional[float]`
- **`similarity_boost`** = `Optional[float]`
- **`style`** = `Optional[float]`
- **`use_speaker_boost`** = `Optional[bool]`

## class `TtsSynthesizeRequest(BaseModel)`

- **`model_config`** = `ConfigDict(protected_namespaces=())`
- **`text`** = `str`
- **`voice_id`** = `str`
- **`model_id`** = `str`
- **`output_format`** = `str`
- **`voice_settings`** = `Optional[TtsVoiceSettings]`

## class `TtsVoice(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`

## class `TtsVoiceCatalog(BaseModel)`

- **`voices`** = `list[TtsVoice]`
- **`default_voice_id`** = `str`

## class `AssistantVoicePreference(BaseModel)`

- **`voice_id`** = `str`

## class `AssistantVoicePreferenceUpdate(BaseModel)`

- **`voice_id`** = `str`
