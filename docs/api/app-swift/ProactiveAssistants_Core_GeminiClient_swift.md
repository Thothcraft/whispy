# `GeminiClient.swift`

<small>`ProactiveAssistants/Core/GeminiClient.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/GeminiClient.swift)</small>

## struct `ThinkingConfig : Encodable`

Controls how many tokens Gemini 2.5 spends on internal reasoning.
Budget 0 disables thinking (cheapest). Budget -1 = dynamic (model decides).
Flash range: 0–24576. Pro range: 128–32768.

## enum `CodingKeys : String, CodingKey`

## struct `GeminiRequest : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Content : Encodable`

## struct `Part : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `InlineData : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `SystemInstruction : Encodable`

## struct `TextPart : Encodable`

## struct `GenerationConfig : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `ResponseSchema : Encodable`

## struct `Property : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Items : Encodable`

## struct `GeminiResponse : Decodable`

## struct `Candidate : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `Content : Decodable`

## struct `Part : Decodable`

## struct `PromptFeedback : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `GeminiError : Decodable`

## actor `GeminiClient`

Low-level client for communicating with the Gemini API via backend proxy.
All requests route through the Rust backend (/v1/proxy/gemini/*) which adds
the Gemini API key server-side. Auth uses Firebase Bearer token.

## struct `AnyCodable : Decodable`

Wrapper for dynamic JSON values in function arguments

## struct `GeminiTool : Encodable`

Tool definition for Gemini function calling

## enum `CodingKeys : String, CodingKey`

## struct `FunctionDeclaration : Encodable`

## struct `Parameters : Encodable`

## struct `Property : Encodable`

## struct `Items : Encodable`

## struct `ToolChatResult`

Result of a tool-enabled chat (may include tool calls)

## struct `ToolCall : @unchecked Sendable`

A function call from the model

## struct `GeminiImageToolRequest : Encodable`

Request type combining image analysis with tool calling

## enum `CodingKeys : String, CodingKey`

## struct `GenerationConfig : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `Content : Encodable`

## struct `Part : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `InlineData : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `FunctionCallPart : Encodable`

## struct `FunctionResponsePart : Encodable`

## struct `ResponseContent : Encodable`

## struct `SystemInstruction : Encodable`

## struct `TextPart : Encodable`

## struct `ToolConfig : Encodable`

## enum `CodingKeys : String, CodingKey`

## struct `FunctionCallingConfig : Encodable`

## struct `GeminiToolLoopTransport : Sendable`

Transport ports keep offline boundary tests on the production response/tool path.

## extension `GeminiClient`

## struct `GeminiToolResponse : Decodable`

Response type for tool-enabled requests

## struct `Candidate : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `Content : Decodable`

## struct `Part : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `PromptFeedback : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `FunctionCall : Decodable`

## struct `GeminiError : Decodable`
