# `aiagent.tools.voice`

<small>`aiagent/tools/voice.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/tools/voice.py)</small>

Voice transcription module using OpenAI's Whisper model.

## class `Whisper`

A wrapper around OpenAI's Whisper model for audio transcription.

This class handles loading the Whisper model and transcribing audio files.
The model is loaded once during initialization for better performance.

Attributes:
    model: The loaded Whisper model
    model_size: Size of the Whisper model (e.g., 'tiny', 'base', 'small', 'medium', 'large')
    device: The device (CPU/GPU) where the model is loaded

### `__init__(self, model_size: str = 'tiny')`

Initialize the Whisper transcriber with the specified model size.

Args:
    model_size: Size of the Whisper model to use. Options are:
              'tiny', 'base', 'small', 'medium', 'large'

### `transcribe(self, audio_file: str) -> Tuple[str, str]`

Transcribe an audio file to text.

Args:
    audio_file: Path to the audio file to transcribe
    
Returns:
    Tuple containing (transcribed_text, detected_language)
    
Raises:
    FileNotFoundError: If the audio file doesn't exist
    RuntimeError: If transcription fails

### `transcribe_audio_data(self, audio_data: bytes, language: Optional[str] = None) -> str`

Transcribe raw audio data to text.

Args:
    audio_data: Raw audio data as bytes
    language: Optional language code (e.g., 'en', 'es', 'fr'). 
             If None, the model will auto-detect the language.
             
Returns:
    str: The transcribed text
    
Raises:
    RuntimeError: If transcription fails

## Functions

### `download_audio(recording_url: str, local_path: str = 'temp_audio.mp3') -> str`

Download audio file from a URL (e.g., Twilio RecordingUrl).

Args:
    recording_url: URL of the audio file to download
    local_path: Local path where the file should be saved
    
Returns:
    str: Path to the downloaded file
    
Raises:
    Exception: If download fails or returns non-200 status
