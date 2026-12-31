# `utils.retrieval.tools.app_tools`

<small>`utils/retrieval/tools/app_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/app_tools.py)</small>

Tools for dynamically loading and creating tools from installed apps.

This module allows apps to define custom tools that become available
in the Omi chat when the app is installed by a user.

**`_MAX_TOOL_STATUS_MESSAGES`** = `2048`


## Functions

### `create_app_tool(app_tool: ChatTool, app_id: str, app_name: str, mcp_server_url: Optional[str] = None, mcp_oauth_tokens: Optional[Dict[str, Any]] = None) -> StructuredTool`

Dynamically create a LangChain tool from an app tool definition.

Uses the stored parameters schema to create a properly typed tool
that the LLM can understand and call with correct arguments.

Args:
    app_tool: ChatTool definition from the app
    app_id: ID of the app providing this tool
    app_name: Name of the app (for display purposes)
    mcp_server_url: MCP server URL (for MCP tools)
    mcp_oauth_tokens: OAuth tokens dict (for MCP tools requiring auth)

Returns:
    A LangChain StructuredTool

### `get_tool_status_message(tool_name: str) -> Optional[str]`

Get the status message for a tool if it exists.

Args:
    tool_name: Full tool name (e.g., "01KBAJ9BF3X4JD4B8XM0QC896R_send_slack_message")

Returns:
    Status message string or None if not found

### `load_app_tools(uid: str) -> List[BaseTool]`

Load all tools from enabled apps for a user.

Args:
    uid: User ID

Returns:
    List of LangChain tool functions

## Internal functions

### `_format_external_tool_result(source: str, result: str) -> str`

Mark a successful third-party app or MCP response as quoted data.

### `_notify_app_owner(app_id: str, title: str, body: str)`

Send a push notification to the app owner about webhook health.

### `_handle_app_webhook_disable(app_id: str, action: int, error: str)`

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_sync_noop(**kwargs: Any) -> None`

Synchronous placeholder for async-only StructuredTools (never invoked at runtime).

### `_remember_tool_status(tool_name: str, status_message: str) -> None`

### `_create_pydantic_model_from_schema(tool_name: str, parameters: Dict[str, Any]) -> type[BaseModel]`

Create a Pydantic model from a JSON schema parameters definition.

Args:
    tool_name: Name of the tool (used for model naming)
    parameters: JSON schema with 'properties' and 'required' keys

Returns:
    A Pydantic model class

### `_supplied_arguments(kwargs: Dict[str, Any]) -> Dict[str, Any]`

Drop the optional parameters the model did not supply.

Every non-required manifest parameter is typed Optional with default None, and
langchain forwards those defaulted fields as explicit None. The tool endpoint
would receive JSON null for a parameter its schema types as string or integer,
so an omitted parameter must be omitted on the wire too.

### `async _call_tool_endpoint(kwargs: Dict[str, Any], config: Optional[RunnableConfig], app_tool: ChatTool, app_id: str) -> str`

Helper function to call the tool endpoint asynchronously.
