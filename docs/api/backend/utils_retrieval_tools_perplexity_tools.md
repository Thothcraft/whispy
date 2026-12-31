# `utils.retrieval.tools.perplexity_tools`

<small>`utils/retrieval/tools/perplexity_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/perplexity_tools.py)</small>

Tools for performing web searches using Perplexity AI.

**`WEB_SEARCH_RETRIEVAL_APPENDIX`** = `'\n\nGo beyond the product\'s own marketing and documentation pages: search for primary sources such as founder intervie`

**`_THIN_MISS_PHRASES`** = `("couldn't find", 'couldn’t find', 'could not find', "can't find", 'can’t find', 'cannot find', 'unable to find', "could`

**`_THIN_MISS_PATTERN`** = `re.compile('|'.join((re.escape(phrase) for phrase in _THIN_MISS_PHRASES)), re.IGNORECASE)`


## Functions

### `async perplexity_web_search_tool(query: str) -> str`

`@tool`

Search the web for current information using Perplexity AI's search capabilities.

Use this tool when:
- User asks about current events, news, or recent information
- User asks questions that require up-to-date web information
- User asks "what is the latest on X" or "tell me about X"
- User asks factual questions that may require web search
- User asks about topics not in your training data or memory

DO NOT use this tool for:
- Questions about the user's personal conversations or memories (use get_memories_tool instead)
- Questions about the user's action items (use get_action_items_tool instead)
- Questions about conversations the user had (use get_conversations_tool or search_conversations_tool instead)
- Questions about Omi/Friend product information (use get_omi_product_info_tool instead)

Args:
    query: The search query or question to search for on the web

Returns:
    Formatted search results with citations from Perplexity AI

Example:
    query="What are the latest developments in AI in 2025?"
    Returns web search results with citations about recent AI developments

## Internal functions

### `async _perplexity_gateway_search(query: str) -> str`

### `async _post_gateway_chat_completion(content: str) -> httpx.Response`

### `_looks_like_thin_miss(text: str) -> bool`

### `_model_text(result: dict[str, Any]) -> str`

### `_format_perplexity_response(result: dict[str, Any]) -> str`

### `_extract_citations(result: dict[str, Any]) -> list[Any]`
