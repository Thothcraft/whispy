# `utils.pusher_finalization`

<small>`utils/pusher_finalization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_finalization.py)</small>

**`FINALIZATION_RESULT_PROTOCOL_LEGACY`** = `1`

**`FINALIZATION_RESULT_PROTOCOL_V2`** = `2`


## Functions

### `async process_conversation_task(uid: str, conversation_id: str, language: str, websocket: WebSocket, byok_keys: Optional[Dict[str, str]] = None, finalization_job_id: Optional[str] = None, dispatch_generation: Optional[int] = None, client_kind: str = 'unknown', finalization_result_protocol: int = FINALIZATION_RESULT_PROTOCOL_LEGACY) -> None`

Process a leased conversation job and send a minimal result to listen.

`byok_keys` is forwarded from the listen service. When present, LLM and
STT calls made inside process_conversation route through the user's own
provider keys instead of Omi's env keys.

## Internal functions

### `_processing_attempt_number(failed_processing_attempts: int) -> int`

Return the 1-based attempt index for this processing try.

``claim_finalization_job`` no longer burns the budget on lease handoffs;
``attempt_count`` is failed processing so far. This try is the next one.

### `_finalization_attempt_decision(attempt_count: int, *, reason: str)`
