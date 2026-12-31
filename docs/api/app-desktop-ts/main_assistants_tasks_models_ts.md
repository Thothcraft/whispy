# `models.ts`

<small>`main/assistants/tasks/models.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/tasks/models.ts)</small>

## type `ExtractedTask =`

## Functions

### `parsePriority(v: unknown)`

### `parseNumber(v: unknown, fallback: number | null)`

### `nonEmptyString(v: unknown)`

### `optionalString(v: unknown)`

Mac `as? String` (no empty collapse) — keeps "" as-is; non-string → nil.

### `optionalBool(v: unknown)`

Mac `as? Bool` — a real boolean or nil.

### `parseTags(v: unknown)`

Mac `as? [Any]` → `compactMap { $0 as? String }`, else [].

### `isRecord(v: unknown)`
