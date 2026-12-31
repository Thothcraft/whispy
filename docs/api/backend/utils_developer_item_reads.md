# `utils.developer_item_reads`

<small>`utils/developer_item_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/developer_item_reads.py)</small>

Authorized developer conversation detail reads, including bounded 404 reuse.

The router resolves auth, scope and query validation before this helper.
Transcript grant checks still precede cache reads. Source behavior and audit
outcomes stay shared by origin and cache paths.

## Functions

### `read_conversation_item(conversation_id: str, include_transcript: bool, auth: Any, request: Any, *, conversations_db: Any, cache_client: Callable[[], Any], check_transcript: Callable[..., Any], populate_speaker_names: Callable[..., Any], populate_folder_names: Callable[..., Any], audit: Callable[..., Any]) -> dict[str, Any]`
