# `utils.mcp_server.constants`

<small>`utils/mcp_server/constants.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/constants.py)</small>

Shared bounds for hosted MCP tool inputs, schemas, and the POST transport.

**`MCP_MEMORY_LIST_DEFAULT_LIMIT`** = `20`

**`MCP_MEMORY_LIST_MAX_LIMIT`** = `100`

**`MCP_MEMORY_LIST_MAX_SCAN`** = `5000`

**`MCP_CONVERSATION_LIST_MAX_LIMIT`** = `100`

**`MCP_CONVERSATION_FETCH_DEFAULT_MAX_SEGMENTS`** = `500`

**`MCP_CONVERSATION_FETCH_MAX_SEGMENTS`** = `500`

**`MCP_CONVERSATION_FETCH_DEFAULT_MAX_CHARS`** = `24000`

**`MCP_CONVERSATION_FETCH_MAX_CHARS`** = `100000`

**`MCP_CONVERSATION_SEARCH_SNIPPET_CHARS`** = `240`

**`MCP_CONVERSATION_BATCH_MAX_IDS`** = `20`

**`MCP_CONVERSATION_ID_MAX_BYTES`** = `1500`

**`MCP_CONVERSATION_BATCH_RESPONSE_MAX_CHARS`** = `120000`

**`MCP_MEMORY_BATCH_MAX_ITEMS`** = `25`

**`MCP_SCREEN_ACTIVITY_OBSERVATION_GAP_SECONDS`** = `300`

**`MCP_SCREEN_ACTIVITY_TOP_TITLES`** = `10`

**`MCP_REST_CONVERSATION_MAX_SEGMENTS`** = `4096`

**`MCP_REST_CONVERSATION_MAX_CHARS`** = `500000`

**`MCP_MAX_BATCH_MESSAGES`** = `20`


## Functions

### `conversation_fetch_default_max_segments() -> int`

Request-time default; set the env to 120 to roll back the default raise.
