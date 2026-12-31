# `LocalServerInferenceAdapter.swift`

<small>`LocalInference/LocalServerInferenceAdapter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalServerInferenceAdapter.swift)</small>

## protocol `LocalInferenceHTTPClient : Sendable`

### `send(_ request: URLRequest) async throws -> (Data, URLResponse)`

## class `LocalInferenceRedirectPolicy : NSObject, URLSessionTaskDelegate, Sendable`

Refuses every HTTP redirect.

`requireLoopback` validates the *configured* base URL. `URLSession` with no
delegate follows up to 20 redirects on its own, and a 307/308 preserves the
method and body — so a process answering on the configured loopback port
could reply `307 Location: https://<anywhere>` and the POST, prompt and
transcript included, would be re-sent there under the user's network
identity. `requireLoopback` never sees that URL, because the redirect is
resolved below the adapter.

A local OpenAI-compatible server has no legitimate reason to redirect, so
the policy is refusal rather than re-validation: there is no correct
redirect for this adapter to follow, and refusing is the only rule with no
second URL to get wrong.

## struct `URLSessionLocalInferenceHTTPClient : LocalInferenceHTTPClient`

### `send(_ request: URLRequest) async throws -> (Data, URLResponse)`

## enum `LocalInferenceLoopback`

## struct `LocalServerInferenceSampling : Sendable, Equatable`

Qwen3.5 defaults to thinking on; temperature zero also looped inside strings
in 3/19 measured calls. The model-card non-thinking settings had 0/51 loops
(2026-09-20). Send them explicitly so server launch flags do not pick behavior.

## struct `LocalServerInferenceConfiguration : Sendable, Equatable`

## struct `LocalServerInferenceAdapter : LocalInferenceService`

OpenAI-compatible localhost client. Does not start or bundle a runtime.

### `elapsedMs()`

### `runToolLoop(prompt _: String, tools _: [LocalInferenceToolSpec], budget _: ToolLoopBudget)`

## struct `Usage : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `Choice : Decodable`

## enum `CodingKeys : String, CodingKey`

## struct `Choice : Decodable`

## struct `Message : Decodable`
