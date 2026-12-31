# `ConversationEvidence.swift`

<small>`Chat/ConversationEvidence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ConversationEvidence.swift)</small>

## enum `ConversationEvidenceKind : String, Codable, Equatable, Sendable`

The metadata contract shared by every journal surface. The runtime owns the
schema and strips `bodyText` before backend delivery; Swift keeps the bounded
body locally so an authorized evidence read can recover the original text.

## enum `ConversationEvidenceAvailability : String, Codable, Equatable, Sendable`

## enum `ConversationEvidenceExtractionCompleteness : String, Codable, Equatable, Sendable`

## struct `ConversationEvidence : Codable, Equatable, Identifiable, Sendable`

## struct `ConversationEvidenceEnvelope : Codable, Equatable, Sendable`

## enum `ConversationEvidenceMetadataCodec`

JSON metadata codec. It preserves unrelated journal metadata and uses the
exact `evidence` namespace consumed by the Node runtime.
