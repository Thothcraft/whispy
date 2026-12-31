# `utils.other.chat_file`

<small>`utils/other/chat_file.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/chat_file.py)</small>

**`_FILE_CHAT_VISION_MODEL`** = `LUNA_MODEL`

**`_FILE_CHAT_DOCUMENT_MODEL`** = `LUNA_MODEL`

**`_FILE_CHAT_COMPLETION_TOKENS`** = `2048`


## class `UnsupportedChatFileError(Exception)`

A chat attachment this pipeline cannot process.

The upload routes own the client contract: a file type we cannot handle is bad request
input, not a server fault. Without this, PIL (an iPhone .heic photo has no decoder) and
OpenAI Files (an .ogg voice note is not an accepted extension) escape as 500s.

## class `StaleChatFileError(Exception)`

Provider file_id is gone or no longer readable (deleted / 404).

## class `ProviderRejectedChatFileError(Exception)`

Provider 4xx on the Chat Completions file request, before any tokens.

## class `_StreamingCallbackProtocol(Protocol)` *(internal)*

Structural protocol for streaming callbacks (AsyncStreamingCallback in retrieval.agentic).

### `put_data_nowait(self, text: str) -> None`

### `async put_data(self, text: str) -> None`

### `end_nowait(self) -> None`

### `async end(self) -> None`

## class `File`

### `__init__(self, file_path: Union[str, Path]) -> None`

### `generate_thumbnail(self, size: Tuple[int, int] = (128, 128)) -> None`

### `get_mime_type(self) -> None`

### `is_image(self) -> bool`

### `is_document(self) -> bool`

**Internal methods**

### `_to_snake_case(string: str) -> str`

`@staticmethod`

## class `FileChatTool`

### `__init__(self, uid: str, chat_session_id: str) -> None`

### `upload(file_path: Union[str, Path], file_name: Optional[str] = None) -> Dict[str, Any]`

`@staticmethod`

### `upload_video(directory: Union[str, Path], file_name: str, digest: Any, transcript: str, uid: str) -> Dict[str, Any]`

`@staticmethod`

Store a video as its overview sheet (the chat file) plus its filmstrip.

``digest`` is a utils.media.video_frames.VideoDigest. Returns FileChatTool.upload's
result with a ``video`` dict ready for FileChat(video=...).

### `process_chat_with_file(self, question: str, file_ids: List[str], video_window: Optional[Tuple[float, float]] = None) -> str`

Process chat with file attachments (non-streaming, agentic tool path).

``video_window`` (seconds) swaps each video's overview sheet for denser frames from that span.

### `async process_chat_with_file_stream(self, question: str, file_ids: List[str], callback: Optional[_StreamingCallbackProtocol] = None) -> str`

Process chat with file attachments (streaming).

### `cleanup(self) -> None`

Cleanup chat session files on OpenAI. Thread/assistant deletes are gone with Assistants.

**Internal methods**

### `_write_poster(strip: Any, thumbnail_path: Path, size: Tuple[int, int] = (256, 256)) -> None`

`@staticmethod`

Make a video's chat thumbnail its opening frame, not a shrunken overview grid.

The filmstrip's first cell is the earliest sampled frame. On any failure the
overview-grid thumbnail already on disk stays.

### `async _ask_files_stream(self, question: str, files: List[FileChat], callback: Optional[_StreamingCallbackProtocol] = None) -> str`

One Chat Completions stream: images as base64 image_url, documents as file parts.

### `_ask_files(self, question: str, files: List[FileChat], video_window: Optional[Tuple[float, float]] = None) -> str`

Non-streaming Chat Completions path used by search_files_tool.

### `async _completion_messages(self, question: str, files: List[FileChat]) -> List[ChatCompletionMessageParam]`

### `_completion_messages_sync(self, question: str, files: List[FileChat], video_window: Optional[Tuple[float, float]] = None) -> List[ChatCompletionMessageParam]`

### `_video_note(self, file: FileChat, times: Sequence[float], window: Optional[Tuple[float, float]] = None) -> str`

### `_video_window(video: ChatFileVideo, strip: bytes, window: Tuple[float, float]) -> Tuple[bytes, Sequence[float]]`

`@staticmethod`

## Functions

### `safe_file_chats(files_data: List[Dict[str, Any]]) -> List[FileChat]`

Build FileChat objects from raw file docs, skipping (not raising on) a malformed one.

A legacy or partial file document (missing openai_file_id, mime_type, created_at, ...) must not
500 the whole chat-file flow. Skip such a record, logging the file id and offending field names,
mirroring utils.apps._safe_build_app.

### `download_owned_chat_file(uid: str, file_id: str, *, max_bytes: int) -> bytes`

Resolve and bound bytes for a file owned by the current user.

## Internal functions

### `_unsupported_chat_file_error(file_path: Union[str, Path]) -> UnsupportedChatFileError`

### `_openai_file_ids(files_data: List[Dict[str, Any]]) -> List[str]`

Collect openai_file_id values from raw file docs without Pydantic validation.

Cleanup must delete provider objects even when a legacy doc fails FileChat validation
(e.g. missing mime_type/created_at) — otherwise Firestore wipe orphans the OpenAI file.

### `_get_async_openai() -> AsyncOpenAI`

### `_get_sync_openai() -> Any`

Injectable seam around the OpenAI module's lazy synchronous client.

### `_file_chat_gateway_enabled() -> bool`

Whether the model call uses the gateway file-chat lanes.

A misconfigured prod rollout (should_route_features_through_gateway raising)
must not break file chat: it degrades to the direct kill-switch path exactly
like FEATURE_MODE=off.

### `_reraise_provider_file_error(error: Exception) -> NoReturn`

### `_completion_model(files: List[FileChat]) -> str`

Model id for the completions call: a gateway lane id in gateway mode.

### `_direct_completion_model(files: List[FileChat]) -> str`

Provider model for the feature-off and compatibility fallback paths.

### `_record_gateway_file_chat_fallback(outcome: str) -> None`

Record the terminal result of an admitted gateway compatibility fallback.

### `_requested_file_limit(file_ids: List[str]) -> int`
