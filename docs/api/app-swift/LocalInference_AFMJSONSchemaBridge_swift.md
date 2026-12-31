# `AFMJSONSchemaBridge.swift`

<small>`LocalInference/AFMJSONSchemaBridge.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/AFMJSONSchemaBridge.swift)</small>

## enum `AFMJSONSchemaBridge`

JSON Schema → `DynamicGenerationSchema` subset used by AFM guided generation.

Supported (exactly the shapes `LocalInferenceJSONSchema` construction sites emit):
- root `type: object`
- `properties` maps of nested nodes
- `required` string arrays (property must already be declared)
- `type: string | integer | boolean | object | array`
- `items` as a single schema object (arrays of objects or primitives)
- nested objects / arrays (the W1 draft: sections, events, action_items)
- optional `description` (passed through, never required)

Call sites covered: `LocalSummaryDraft.jsonSchema` (nested object/array/string/
integer/boolean + required) and the probe schemas in LocalInference tests
(`{"type":"object"}` and a required `title` string). Anything else — `enum`,
`anyOf`/`oneOf`/`allOf`, `$ref`, `number`, `null`, union `type` arrays,
tuple `items`, `additionalProperties`, unknown keywords — throws
`LocalInferenceError.capabilityUnavailable` with the keyword/path. No silent
degradation.

## struct `ObjectProperty : Sendable, Equatable`
