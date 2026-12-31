# `screenSynth.ts`

<small>`main/ipc/screenSynth.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/screenSynth.ts)</small>

## type `SpatialRow =`

## type `DistanceBand =`

## Functions

### `normalizedLine(value: unknown)`

### `parseStoredOcrLines(raw: string | null)`

### `coverageTokens(text: string)`

### `hasCompleteTextCoverage(lineText: string, plainText: string)`

### `chromeEdgePx(height: number)`

### `denormalizeOcrLines(lines: OcrLine[], width: number, height: number)`

Production OCR stores boxes as 0..1 fractions of frame width/height (Program.cs).

### `clusterRows(lines: OcrLine[])`

### `bandValue(band: DistanceBand, index: number, outside: number)`

### `hasAlignedEditScriptWithin(left: string, right: string, maxDistance: number)`

### `isWithinLevenshteinDistance(left: string, right: string, maxDistance: number)`

### `normalizeForSimilarity(text: string)`

### `sameContext(previous: ScreenFrameLite, next: ScreenFrameLite)`
