# `ChatFirstBlockValidation.swift`

<small>`Chat/ChatFirstBlockValidation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFirstBlockValidation.swift)</small>

## struct `ChatFirstBlockValidationRequest : Encodable, @unchecked Sendable`

Wire-only adapter for the server-authoritative structured-block validator.
The server receives snake_case Pydantic contracts; the local journal keeps
the established camelCase `ChatContentBlockCodec` contract.
The block collection originates from a freshly validated JSON payload and
is never retained or mutated after this request is constructed.

## enum `CodingKeys : String, CodingKey`

## struct `ChatFirstBlockValidationReceipt : Decodable, @unchecked Sendable`

The receipt is immutable, decoded JSON that stays on the main actor until
it is encoded again for the kernel-owned journal operation.

## enum `ChatFirstBlockWire`
