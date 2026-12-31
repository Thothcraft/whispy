# `utils.retrieval.tools.omi_tools`

<small>`utils/retrieval/tools/omi_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/omi_tools.py)</small>

Tools for answering questions about the Omi/Friend product.

**`MAX_DOC_SECTIONS`** = `100`


## Functions

### `get_omi_product_info_tool(query: Optional[str] = None) -> str`

`@tool`

Get information about the Omi/Friend product to answer questions about features, functionality, setup, or purchasing.

Use this tool when the user asks about:
- How Omi/Friend works
- What features the app/device has
- How to set up or use Omi
- Where to buy the device or pricing information
- Technical specifications (battery life, connectivity, etc.)
- App capabilities and functionality
- Firmware updates or device management
- Troubleshooting product issues

DO NOT use this tool for:
- Questions about the user's personal conversations or memories
- Questions about what the user said or did
- Action items or reminders
- Personal data queries

Args:
    query: The specific question about Omi/Friend product (e.g., "How does the device connect to my phone?", "What is the battery life?")

Returns:
    Product documentation content from GitHub that can help answer the question

Example:
    query="How do I update the firmware on my Omi device?"
    Returns documentation about firmware updates and device management
