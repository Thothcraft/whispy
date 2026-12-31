# `utils.retrieval.tools.gmail_tools`

<small>`utils/retrieval/tools/gmail_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/gmail_tools.py)</small>

Tools for accessing Gmail messages.

## Functions

### `async get_gmail_messages(access_token: str, query: Optional[str] = None, max_results: int = 10, label_ids: Optional[List[str]] = None) -> List[Dict[str, Any]]`

Fetch messages from Gmail API.

Args:
    access_token: Google access token (from google_calendar integration)
    query: Optional Gmail search query (e.g., "from:example@gmail.com", "subject:meeting")
    max_results: Maximum number of messages to return
    label_ids: Optional list of label IDs to filter by (e.g., ['INBOX', 'UNREAD'])

Returns:
    List of message metadata

### `parse_gmail_message(message: Dict[str, Any], clock: Optional[DisplayClock] = None) -> Dict[str, Any]`

Parse a Gmail message object into a readable format.

Args:
    message: Gmail API message object

Returns:
    Parsed message dict with subject, from, to, date, snippet, body

### `async get_gmail_messages_tool(query: Optional[str] = None, max_results: int = 10, label: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Retrieve emails from the user's Gmail inbox.

Use this tool when:
- User asks "show me my emails" or "what emails do I have?"
- User asks about emails from a specific person (e.g., "emails from John")
- User asks about emails with a specific subject (e.g., "emails about meeting")
- User asks "do I have any unread emails?" or "show me unread emails"
- User mentions checking their email or inbox
- **ALWAYS use this tool when the user asks about their Gmail or emails**

Query examples:
- "from:example@gmail.com" - emails from a specific sender
- "subject:meeting" - emails with "meeting" in subject
- "is:unread" - unread emails
- "is:read" - read emails
- "has:attachment" - emails with attachments
- "after:2024/1/1" - emails after a date
- "before:2024/1/31" - emails before a date
- "from:john subject:meeting" - combination of filters

Label examples:
- "INBOX" - inbox emails
- "SENT" - sent emails
- "DRAFT" - draft emails
- "UNREAD" - unread emails (will be converted to "is:unread" query)

Args:
    query: Optional Gmail search query (e.g., "from:example@gmail.com", "subject:meeting", "is:unread")
    max_results: Maximum number of emails to return (default: 10, max: 50)
    label: Optional label to filter by (e.g., "INBOX", "SENT", "DRAFT"). "UNREAD" is handled as a query operator. Can be combined with query.

Returns:
    Formatted list of emails with their details.

## Internal functions

### `_format_gmail_messages(messages: List[Dict[str, Any]], clock: DisplayClock, *, max_results: int, query: Optional[str], label: Optional[str]) -> str`

Render Gmail search results with source text fenced and page caps explained.
