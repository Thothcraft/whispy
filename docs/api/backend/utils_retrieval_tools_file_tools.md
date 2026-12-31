# `utils.retrieval.tools.file_tools`

<small>`utils/retrieval/tools/file_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/file_tools.py)</small>

File search tools for the agentic chat system.

These tools allow the LLM to search and query files uploaded to chat sessions.

**`_REQUEST_FIELD_400_MARKERS`** = `('model', 'messages', 'max_completion_tokens', 'stream')`

**`_REQUEST_SHAPE_400_CODES`** = `frozenset({'model_not_found'})`

**`_REQUEST_SHAPE_PROVIDER_REJECTIONS`** = `frozenset({'model_not_found', 'invalid_model', 'invalid_messages', 'invalid_output_limit', 'invalid_stream', 'invalid_re`

**`_ATTACHMENT_PARAM_SUFFIXES`** = `('.file.file_id', '.file', '.file_id', '.image_url', '.image_url.url')`


## Functions

### `search_files_tool(question: str, file_ids: Optional[List[str]] = None, start_seconds: Optional[float] = None, end_seconds: Optional[float] = None, config: RunnableConfig = None) -> str`

`@tool`

Search and ask questions about files attached to the current chat session.
Use this when the user asks about documents, images, videos, PDFs, or any files they've uploaded.

A video is stored as one numbered image of a few frames plus its audio transcript. To look
closer at part of a video (what happened at 0:12, a detail that changes), pass
start_seconds and end_seconds; that answers from up to six frames inside the span.

The conversation history shows which files are attached to which messages in the format:
[Files attached: X file(s), IDs: file_id_1, file_id_2, ...]

You can specify which files to search by providing their IDs, or omit file_ids to search all files.

Examples:
- User asks "what does the document say?" → Use file_ids from the most recent message with files
- User asks "compare the two PDFs I uploaded" → Use file_ids from messages with PDFs
- User asks "summarize all my files" → Don't specify file_ids (searches all)

Args:
    question: The specific question to ask about the files
    file_ids: Optional list of specific file IDs to search. If not provided, searches all session files.
    start_seconds: Optional start of a video span to look at closely.
    end_seconds: Optional end of that span (defaults to start_seconds + 5).

Returns:
    Answer based on the file contents

## Internal functions

### `_names_request_field(param: object, code: object, provider_rejection: object = None) -> bool`

Whether one (param, code, provider_rejection) triple from a provider 400 names our request shape.

### `_provider_400_names_request_field(cause: object) -> bool`

Whether a ProviderRejectedChatFileError's cause 400 is about our request shape.

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.
