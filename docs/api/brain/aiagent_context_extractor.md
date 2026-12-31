# `aiagent.context.extractor`

<small>`aiagent/context/extractor.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/context/extractor.py)</small>

HTML Extraction Utilities Module

This module provides functions for extracting structured data from HTML content.
It can identify form fields, search results, and other webpage elements.
It also includes functionality for performing web searches.

## Functions

### `extract_fields_from_page(html_content: str) -> Dict[str, Any]`

Extract form fields and structured data from a webpage's HTML content.

This function identifies and extracts important elements from webpages such as:
- Form fields (inputs, textareas, selects)
- Search results (when on search engine pages)
- Article content and key sections
- Structured data (tables, lists)

Args:
    html_content (str): The HTML content of the webpage.

Returns:
    Dict[str, Any]: A dictionary containing structured information about the page:
        - form_fields: List of input elements and their attributes
        - search_results: If the page appears to be a search results page, the list of results
        - page_type: Detected type of page (e.g., "search", "article", "form", etc.)
        - key_elements: Important elements on the page

Example:
    >>> html = "<html><body><form><input type='text' name='username'></form></body></html>"
    >>> fields = extract_fields_from_page(html)
    >>> print(f"Found {len(fields.get('form_fields', []))} form fields")
    Found 1 form fields

### `fill_fields(html_content: str, fields: List[Dict]) -> str`

Fill in the form fields with the provided values.

Args:
    html_content (str): The HTML content of the page
    fields (List[Dict]): List of form fields with their values

Returns:
    str: HTML content with form fields filled in

### `beautifulJsonPrint(json_data: Dict) -> None`

Print JSON data in a formatted, human-readable format.

This utility function formats JSON data with proper indentation
for improved readability during debugging and development.

Args:
    json_data (Dict): The JSON data to format and print
    
Returns:
    None: This function prints to stdout but does not return a value
