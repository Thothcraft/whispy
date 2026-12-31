# `MemoryAdmissionGate.swift`

<small>`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAdmissionGate.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/MemoryExtraction/MemoryAdmissionGate.swift)</small>

## enum `MemorySubjectScope : String, Codable, Sendable`

## enum `MemorySubjectEvidence : String, Codable, Sendable`

## enum `MemoryAdmissionGate`

Default-deny admission for screen-derived memories. Missing labels refuse.

## enum `MemoryHostExclusion`

Label-boundary host match, the same rule ContextCore `DomainPattern` uses.
Duplicated here so Desktop does not take a ContextCore dependency.
