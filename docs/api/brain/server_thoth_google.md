# `server.thoth.google`

<small>`server/thoth/google.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/google.py)</small>

Google Drive for Thoth tasks: OAuth (loopback code flow) + Drive v3 REST.

Docs and Sheets go through Drive conversion/export so a single ``drive`` scope
covers every template. Defaults to the same public rclone Drive client the
room node uses; set THOTH_GOOGLE_CLIENT_ID/SECRET to use your own.

**`CLIENT_ID`** = `os.getenv('THOTH_GOOGLE_CLIENT_ID', '202264815644.apps.googleusercontent.com')`

**`CLIENT_SECRET`** = `os.getenv('THOTH_GOOGLE_CLIENT_SECRET', 'X4Z3ca8xfWDb1Voo-F9a7ZxJ')`

**`REDIRECT`** = `'http://127.0.0.1:53682/'`

**`SCOPE`** = `'https://www.googleapis.com/auth/drive https://www.googleapis.com/auth/calendar'`

**`API`** = `'https://www.googleapis.com/drive/v3/files'`

**`UPLOAD`** = `'https://www.googleapis.com/upload/drive/v3/files'`

**`DOC`** = `'application/vnd.google-apps.document'`

**`SHEET`** = `'application/vnd.google-apps.spreadsheet'`

**`FOLDER`** = `'application/vnd.google-apps.folder'`


## class `NeedsGoogle(Exception)`

## class `Drive`

### `__init__(self, token)`

### `folder(self, name)`

### `find(self, query)`

### `meta(self, file_id)`

### `upload(self, name, data, mime = 'application/octet-stream', parent = None, convert_to = None, file_id = None)`

### `download(self, file_id, export = None)`

**Internal methods**

### `_auth(self)`

### `_call(self, method, url, **kw)`

## Functions

### `auth_url(state)`

### `exchange(code)`

### `account(store)`
