# `driveSession.ts`

<small>`main/integrations/driveSession.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/integrations/driveSession.ts)</small>

## Functions

### `parseFlipEntries(html: string, files: Map<string, DriveFileInfo>)`

Parse the `flip-entry` markup used by embedded folder views.

### `parseEmbeddedTuples(html: string, files: Map<string, DriveFileInfo>)`

Parse file tuples out of Drive's embedded AF data (`["<id>",...,"<name>"`).

### `parseDataIds(html: string, files: Map<string, DriveFileInfo>)`

`data-id` + aria/tooltip markup seen on the new search grid.

### `decodeEntities(s: string)`

### `filenameFromDisposition(headers: Record<string, string | string[]>)`

### `extractConfirmLink(html: string)`

The confirm hop Google serves for large / virus-scanned files.

### `exportUrlsFor(mime: string | undefined, id: string)`

Google-native (docs/sheets/slides) export endpoints keyed by mime family.

### `firstHeader(v: string | string[] | undefined)`

### `sanitizeFilename(name: string)`

### `extForMime(mime: string | undefined)`

### `writeBufferToFile(path: string, buf: Buffer)`
