# `database.audio_file_projection`

<small>`database/audio_file_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/audio_file_projection.py)</small>

Pure AudioFile grouping projection, independent of storage discovery.

## Functions

### `finalize_audio_file_group(uid: str, conversation_id: str, chunk_group: List[dict], existing_files: List[AudioFile]) -> Optional[AudioFile]`

Create an AudioFile record that references chunks (no merging).

Args:
    uid: User ID
    conversation_id: Conversation ID
    chunk_group: List of chunk dicts to reference
    existing_files: List of existing audio files

Returns:
    AudioFile object or None if failed
