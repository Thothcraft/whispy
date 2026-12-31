# `routers.agent_tools`

<small>`routers/agent_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/agent_tools.py)</small>

Agent tools router — exposes Python backend tools to agents.

Endpoints:
- GET  /v1/agent/tools         — returns tool definitions (name, description, parameters)
- POST /v1/agent/execute-tool  — executes a named tool and returns the result

## class `AgentToolSchema(BaseModel)`

- **`name`** = `str`
- **`description`** = `str`
- **`parameters`** = `dict[str, Any]`

## class `AgentToolsResponse(BaseModel)`

- **`tools`** = `list[AgentToolSchema]`

## class `ExecuteToolRequest(BaseModel)`

- **`tool_name`** = `str`
- **`params`** = `dict`

## class `ExecuteToolResponse(BaseModel)`

- **`result`** = `str | None`
- **`error`** = `str | None`

## Functions

### `list_tools(uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/agent/tools', response_model=AgentToolsResponse)`

Return all available tool definitions for a user.

### `async execute_tool(body: ExecuteToolRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'agent:execute_tool')))`

`@router.post('/v1/agent/execute-tool', response_model=ExecuteToolResponse)`

Execute a named tool and return its result.

### `async execute_tool_for_principal(body: ExecuteToolRequest, principal: Principal)`

Internal broker seam. The caller authenticates the task token before entry.

## Internal functions

### `_tool_schema(t) -> dict`

Extract a clean JSON schema from a LangChain tool.
