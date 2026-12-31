# `services.conversation_frame_evidence`

<small>`services/conversation_frame_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/conversation_frame_evidence.py)</small>

Conversation-lifetime frame evidence reads and deletion convergence.

## Functions

### `read_conversation_frame(uid: str, conversation_id: str, photo_id: str) -> tuple[bytes, str]`

### `delete_conversation_and_frame_evidence(uid: str, conversation_id: str, *, delete_conversation: Callable[[str, str], object] | None = None) -> None`

Outbox objects before metadata deletion, then converge best-effort.

The default deleter is ``delete_conversation_with_sync_sources``. Resolve it
lazily so this module stays off the merge/memory import graph: stubbed-import
tests that load ``routers.conversations`` (and therefore this module) do not
need a complete ``utils.memory.retraction_scope``.
