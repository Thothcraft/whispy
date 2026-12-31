# `wav_bytes.dart`

<small>`utils/audio/wav_bytes.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/audio/wav_bytes.dart)</small>

## class `WavBytes`

A class to handle WAV file format conversion

### `asBytes()`

Convert to WAV format bytes

## class `WavBytesUtil`

### `storeFramePacket(value)`

### `listFiles(Directory? directory)`

### `_getDirectorySize(Directory dir)`

### `clearTempWavFiles()`

### `tempWavExists()`

### `deleteTempWav()`

### `getUInt8ListBytes(List<int> audioBytes, int sampleRate)`

### `convertToLittleEndianBytes(List<int> audioData)`

### `getPcmSamples(List<List<int>> frames)`

### `getMulawSamples(List<List<int>> frames)`

## class `ImageBytesUtil`

### `processChunk(List<int> data)`

## class `StorageBytesUtil extends WavBytesUtil`

### `getFileNum()`

### `storeFrameStoragePacket(value)`
