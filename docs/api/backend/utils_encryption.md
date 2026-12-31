# `utils.encryption`

<small>`utils/encryption.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/encryption.py)</small>

**`ENCRYPTION_SECRET`** = `os.getenv('ENCRYPTION_SECRET', '').encode('utf-8')`

**`_DERIVED_KEY_LOCK`** = `threading.Lock()`


## Functions

### `derive_key(uid: str) -> bytes`

Derives a user-specific 32-byte key from the master secret and user ID (salt).

### `clear_derived_key_cache() -> None`

### `encrypt(data: str, uid: str) -> str`

Encrypts a string using a user-specific key.
Returns a base64 encoded string containing nonce + ciphertext + tag.

### `decrypt(encrypted_data: str, uid: str) -> str`

Decrypts a base64 encoded string using a user-specific key.

### `encrypt_audio_chunk(data: bytes, uid: str) -> bytes`

Encrypt audio chunk and return length-prefixed binary format.
Format: [4 bytes length][12 bytes nonce][ciphertext + tag]

This format allows concatenating multiple encrypted chunks without decryption.

### `decrypt_audio_chunk(encrypted_data: bytes, uid: str, offset: int = 0)`

Decrypt a single length-prefixed chunk.
Returns: (decrypted_data, bytes_consumed)

### `decrypt_audio_file(encrypted_data: bytes, uid: str) -> bytes`

Decrypt an entire merged audio file (multiple concatenated chunks).
Each chunk is length-prefixed, allowing simple concatenation during merge.
