# `vocabulary.ts`

<small>`renderer/src/lib/ptt/vocabulary.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/ptt/vocabulary.ts)</small>

## type `ContextBridge =`

## class `KeywordCollector`

### `constructor(private readonly limit: number)`

### `add(raw: string)`

### `addExtractedTerms(text: string)`

Proper nouns (1–3 capitalized words) and acronyms.

### `addVisibleTerms(text: string)`

Every visible word (2–32 chars) — lower-priority fill after proper nouns.

## Functions

### `contextBridge()`

### `withTimeout(work: Promise<T>, ms: number, fallback: T)`

### `immediateScreenText()`

### `recentActivityFrames(now: number)`
