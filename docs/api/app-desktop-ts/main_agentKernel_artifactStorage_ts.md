# `artifactStorage.ts`

<small>`main/agentKernel/artifactStorage.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/artifactStorage.ts)</small>

## interface `ArtifactStorageScope`

## interface `ArtifactStorageOptions`

## class `OmiArtifactStorage`

### `prepareRunDirectory(scope: ArtifactStorageScope)`

### `isRootDirectory(path: string | undefined | null)`

### `directoryFor(scope: ArtifactStorageScope)`

## Functions

### `shouldKeepExternalLocation(artifact: AdapterArtifactReference)`

### `sanitizePathComponent(value: string)`

### `sanitizeFileName(value: string)`

### `uniqueDestinationPath(directory: string, fileName: string)`

### `isInside(path: string, root: string)`

### `fileHash(path: string)`

### `kindForFileName(fileName: string)`

### `mimeTypeForFileName(fileName: string)`

### `extension(fileName: string)`
