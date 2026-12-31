# `zkr_share.dart`

<small>`services/agent_connect/zkr_share.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/agent_connect/zkr_share.dart)</small>

## class `ZkrShare`

## class `PreparedZkrShare`

## class `ZkrShareException implements Exception`

## Functions

### `base64UrlToBytes(String value)`

### `zkrEncryptEnvelope(Map<String, Object> envelope, List<int> key, List<int> nonce)`

AES-256-GCM over the UTF-8 JSON envelope with the fixed v1 AAD; returns ciphertext then tag.
