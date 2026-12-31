# `knowledgeLedger.ts`

<small>`shared/knowledgeLedger.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/shared/knowledgeLedger.ts)</small>

## type `KnowledgeLedgerEvidence =`

## type `KnowledgeLedgerMemory =`

## type `ChatEvidenceReference =`

## type `ChatEvidenceReferenceEnvelope =`

## Functions

### `isRecord(value: unknown)`

### `asRecord(value: unknown)`

### `asString(value: unknown)`

### `boundedString(value: unknown, maxLength?: number)`

### `asNumber(value: unknown)`

### `asFiniteNumber(value: unknown)`

### `asFiniteInteger(value: unknown)`

### `asBoolean(value: unknown)`

### `asStringArray(value: unknown)`

### `asStrictStringArray(value: unknown)`

### `boundedMetadataValue(value: unknown, depth: number)`

### `boundedRecordCopy(value: unknown)`

### `parseEnum(value: unknown, allowed: ReadonlySet<T>, unknownValue: T)`

### `parseKnowledgeLedgerEvidence(value: unknown)`

### `parseEvidenceKind(value: unknown)`

### `parseEvidenceState(value: unknown)`

### `readEvidenceString(value: unknown, maxLength?: number)`

### `readEvidenceInt(value: unknown)`

### `parseSchemaVersion(value: unknown)`
