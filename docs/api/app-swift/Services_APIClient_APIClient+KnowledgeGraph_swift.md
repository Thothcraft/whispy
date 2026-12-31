# `APIClient+KnowledgeGraph.swift`

<small>`Services/APIClient/APIClient+KnowledgeGraph.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/APIClient+KnowledgeGraph.swift)</small>

## enum `KnowledgeGraphNodeType : String, Codable, Sendable`

Node type in the knowledge graph

## struct `KnowledgeGraphNode : Codable, Equatable, Identifiable, Sendable`

A node in the knowledge graph representing an entity

## enum `CodingKeys : String, CodingKey`

## struct `KnowledgeGraphEdge : Codable, Equatable, Identifiable, Sendable`

An edge in the knowledge graph representing a relationship

## enum `CodingKeys : String, CodingKey`

## struct `KnowledgeGraphResponse : Codable, Equatable, Sendable`

A page or complete response containing the knowledge graph.

Legacy `/v1/knowledge-graph` responses omit the pagination fields and are
decoded as a single, complete page. The alias below gives page-oriented
callers an explicit contract without duplicating the node/edge wire models.

## enum `CodingKeys : String, CodingKey`

## struct `KnowledgeGraphAccumulator : Sendable`

Order-independent graph union used only for the in-memory canonical fetch.
It deliberately has no storage side effects: canonical pages are never
written to `KnowledgeGraphStorage`.

### `response()`

## struct `RebuildGraphResponse : Codable`

Response for rebuild operation

## enum `CodingKeys : String, CodingKey`

## extension `APIClient`

### `deleteKnowledgeGraphImpl()`

Delete the knowledge graph

## struct `Body : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `KnowledgeGraphExtractResponse : Codable, Equatable, Sendable`
