# `utils.stt.owner_profile`

<small>`utils/stt/owner_profile.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/owner_profile.py)</small>

Plan-independent owner acquisition; recovery uses enrolled audio, never predictions.

**`_UNREAD`** = `object()`


## Functions

### `validated_embedding(value: Any) -> Optional[np.ndarray]`

### `read_profile_file(path: str) -> bytes`

### `load_owner_embedding(uid: str, *, users: Any = users_db, stored_embedding: Any = _UNREAD, allow_audio_repair: bool = True, audio_loader: Any = get_profile_audio_if_exists, read_file: Any = read_profile_file, extractor: Any = extract_embedding_from_bytes) -> Optional[np.ndarray]`
