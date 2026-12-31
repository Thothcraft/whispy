# `aiagent.memory.loader`

<small>`aiagent/memory/loader.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/memory/loader.py)</small>

Memory Loading Module

This module handles loading memory data from storage files.
It provides functions to safely load memory data and handle errors.
:noindex:

## Functions

### `load_memory(memory_type: str) -> Dict[str, Any]`

Load memory data from a JSON file.

Args:
    memory_type (str): Type of memory to load. Must be either 'short-term' or 'long-term'.

Returns:
    dict: Dictionary containing the memory data

Example:
    >>> memory = load_memory("short-term")
    >>> if "conversations" in memory:
    ...     print(f"Loaded {len(memory['conversations'])} conversations")

:noindex:
