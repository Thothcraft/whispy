# `server.utils.crypto_utils`

<small>`server/utils/crypto_utils.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/utils/crypto_utils.py)</small>

Cryptographic utility functions.

This module provides cryptographic helper functions used throughout the application.

## Functions

### `compute_sha256(data: Union[str, bytes]) -> str`

Compute SHA-256 hash of the input data.

Args:
    data: Input data as string or bytes
    
Returns:
    str: Hexadecimal string representation of the SHA-256 hash
