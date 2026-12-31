# `ClientProcessingContract.swift`

<small>`LocalInference/ClientProcessingContract.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/ClientProcessingContract.swift)</small>

## enum `ClientProcessingContract`

Wire contract for S4 `ClientProcessing`. Schema version is `Literal[1]` on
the Pydantic model (`CLIENT_PROCESSING_SCHEMA_VERSION`); a float or bool is
rejected server-side. Use the generated `OmiAPI` types — do not hand-wire a
parallel DTO (plan correction 2026-09-06: S4 already regenerated them).
