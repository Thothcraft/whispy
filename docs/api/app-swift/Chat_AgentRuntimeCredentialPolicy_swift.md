# `AgentRuntimeCredentialPolicy.swift`

<small>`Chat/AgentRuntimeCredentialPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimeCredentialPolicy.swift)</small>

## enum `AgentRuntimeCredentialPolicy`

Firebase credentials are mandatory for every production and model runtime
start. The sole exception is a non-production journal-control start, whose
owner-bound RPCs deliberately operate without a model credential. The
fault suite supplies a separate, inert model token so its named test bundle
can reach the local 5xx endpoint without contacting Firebase.
