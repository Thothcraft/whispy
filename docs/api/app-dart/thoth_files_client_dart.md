# `files_client.dart`

<small>`thoth/files_client.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/files_client.dart)</small>

## class `FileRoot`

## class `FileEntry`

## class `FileSourceException implements Exception`

## class `FileSource`

## class `LanFileSource extends FileSource`

room1 (`apiPrefix=/api/v1`) and the desktop file server (`apiPrefix=''`).

### `_maybeRelay(Object error)`

### `roots()`

### `list(String root, String path)`

### `read(String root, String path)`

### `write(String root, String path, List<int> data)`

### `mkdir(String root, String path)`

## class `PhoneFileSource extends FileSource`

The phone's own app documents — recordings, exports, anything the app
or the user dropped here.

### `absPath(String rel)`

Lexical resolve inside the documents dir — escapes are rejected.

### `list(String root, String path)`

### `write(String root, String path, List<int> data)`

## class `CloudFileSource extends FileSource`

Brain's uploaded-file store — flat (no folders), shown as a single
root. Upload goes through the simple JSON endpoint (base64).

### `list(String root, String path)`

### `_clean(String name)`

### `read(String root, String path)`

### `write(String root, String path, List<int> data)`
