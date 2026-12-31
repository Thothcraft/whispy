# `aiagent.context.page`

<small>`aiagent/context/page.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/context/page.py)</small>

Webpage Content Processing Module

This module handles the processing of webpage content for the AI Agent.
It provides functions to save, retrieve, and analyze webpage content.

## Functions

### `save_page_content(html_content: Optional[str] = None) -> bool`

Save webpage content to the references directory.

This function stores HTML content of a webpage for context.
It also extracts structured data and saves it separately.
This file provides context to the AI for answering queries about the current page.

Args:
    
    html_content (str, optional): The HTML content of the webpage for structured extraction.

Returns:
    bool: True if operation was successful, False otherwise

Example:
    >>> success = save_page_content("This is page text", "<html><body>This is page text</body></html>")
    >>> print(f"Page content saved: {success}")
    Page content saved: True
