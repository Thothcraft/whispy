# `utils.retrieval.tools.calendar_tools`

<small>`utils/retrieval/tools/calendar_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/calendar_tools.py)</small>

Tools for accessing Google Calendar events.

## Functions

### `async search_google_contacts(access_token: str, query: str) -> Optional[str]`

Search Google Contacts (People API) for a contact by name and return email address.
Searches both "My Contacts" and "Other Contacts" (auto-created from emails, calendar, etc.).

Args:
    access_token: Google access token (can be from Calendar or Contacts)
    query: Name to search for (e.g., "Riddhi Gupta")

Returns:
    Email address if found, None otherwise

### `async resolve_attendee_to_email(access_token: str, attendee: str) -> Optional[str]`

Resolve an attendee string to an email address.
If it's already an email, return it. If it's a name, search Google Contacts.

Args:
    access_token: Google access token
    attendee: Either an email address or a name

Returns:
    Email address or None if not found

### `async create_google_calendar_event(access_token: str, summary: str, start_time: datetime, end_time: datetime, description: Optional[str] = None, location: Optional[str] = None, attendees: Optional[List[str]] = None) -> Dict[str, Any]`

Create a new event in Google Calendar.

Args:
    access_token: Google Calendar access token
    summary: Event title/summary
    start_time: Event start time (datetime with timezone)
    end_time: Event end time (datetime with timezone)
    description: Optional event description
    location: Optional event location
    attendees: Optional list of attendee email addresses

Returns:
    Created event data

### `async get_google_calendar_event(access_token: str, event_id: str) -> Dict[str, Any]`

Get a single calendar event by event ID.

Args:
    access_token: Google Calendar access token
    event_id: Event ID to retrieve

Returns:
    Event data

### `async update_google_calendar_event(access_token: str, event_id: str, summary: Optional[str] = None, start_time: Optional[datetime] = None, end_time: Optional[datetime] = None, description: Optional[str] = None, location: Optional[str] = None, attendees: Optional[List[str]] = None) -> Dict[str, Any]`

Update an existing calendar event.

Args:
    access_token: Google Calendar access token
    event_id: Event ID to update
    summary: Optional new event title/summary
    start_time: Optional new start time (datetime with timezone)
    end_time: Optional new end time (datetime with timezone)
    description: Optional new description
    location: Optional new location
    attendees: Optional new list of attendee email addresses (replaces existing attendees)

Returns:
    Updated event data

### `async delete_google_calendar_event(access_token: str, event_id: str) -> bool`

Delete a calendar event by event ID.

Args:
    access_token: Google Calendar access token
    event_id: Event ID to delete

Returns:
    True if deleted successfully, False otherwise

### `async get_google_calendar_events(access_token: str, time_min: Optional[datetime] = None, time_max: Optional[datetime] = None, max_results: int = 10, search_query: Optional[str] = None, *, uid: Optional[str] = None, selections: Optional[Dict[str, Any]] = None, on_degraded: Optional[Callable[[], None]] = None) -> List[Dict[str, Any]]`

### `async get_calendar_events_tool(start_date: Optional[str] = None, end_date: Optional[str] = None, max_results: int = 10, search_query: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Retrieve calendar events from the user's Google Calendar.

Use this tool when:
- User asks "what's on my calendar?" or "show me my events"
- User asks about upcoming meetings or appointments
- User wants to know what they have scheduled for a specific day/week
- User asks "do I have anything scheduled?" or "what's coming up?"
- User mentions checking their calendar or schedule
- **ALWAYS use this tool when the user asks about their calendar or events**
- **When user asks about a specific person (e.g., "when did I meet with Andy?") or topic, use search_query parameter**

Date formatting:
- Dates should be in ISO format with timezone: YYYY-MM-DDTHH:MM:SS+HH:MM
- Example: "2024-01-20T00:00:00-08:00" for January 20, 2024 at midnight in PST
- If start_date is not provided, defaults to now
- If end_date is not provided, defaults to 7 days from start_date

Search query:
- Use search_query when user asks about a specific person, company, or topic
- Examples: "Andy", "Deepgram", "project review", "team meeting"
- Searches in event title, description, and attendees
- For person names, use just the first name or full name (e.g., "Andy" or "Andy Smith")

Args:
    start_date: Start date/time for events in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-20T00:00:00-08:00"). Defaults to now if not provided.
    end_date: End date/time for events in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-27T23:59:59-08:00"). Defaults to 7 days from start_date if not provided.
    max_results: Maximum number of events to return (default: 10, max: 50)
    search_query: Optional search term to filter events (e.g., person name like "Andy", company name like "Deepgram", or topic). Searches in event title, description, and attendees.

Returns:
    Formatted list of calendar events with their details.

### `async create_calendar_event_tool(title: str, start_time: str, end_time: str, description: Optional[str] = None, location: Optional[str] = None, attendees: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Create a new calendar event in the user's Google Calendar.

Use this tool when:
- User asks to "create a calendar event" or "schedule a meeting"
- User says "add to my calendar" or "put this on my calendar"
- User wants to "book a meeting" or "set up an appointment"
- User mentions creating an event, meeting, or appointment
- **ALWAYS use this tool when the user wants to create or schedule a calendar event**

Date/time formatting:
- Times should be in ISO format with timezone: YYYY-MM-DDTHH:MM:SS+HH:MM
- Example: "2024-01-20T14:00:00-08:00" for January 20, 2024 at 2:00 PM PST
- Both start_time and end_time are required

Attendees:
- Attendees can be provided as email addresses OR names (e.g., "john@example.com" or "John Smith")
- If names are provided, the system will automatically search Google Contacts to find their email addresses
- Multiple attendees should be comma-separated: "email1@example.com,John Smith,email2@example.com"
- If no attendees, leave as None or empty string

Args:
    title: Event title/summary (required)
    start_time: Event start time in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-20T14:00:00-08:00")
    end_time: Event end time in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-20T15:00:00-08:00")
    description: Optional event description
    location: Optional event location (address or venue name)
    attendees: Optional comma-separated list of attendee names or email addresses (e.g., "user1@example.com,John Smith,Riddhi Gupta")

Returns:
    Confirmation message with event details if successful, or error message if failed.

### `async delete_calendar_event_tool(event_title: Optional[str] = None, start_date: Optional[str] = None, end_date: Optional[str] = None, event_id: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Delete calendar events from the user's Google Calendar.

Use this tool when:
- User asks to "delete" or "remove" a calendar event
- User says "cancel" a meeting or event
- User wants to "clear" events from their calendar
- User mentions deleting or removing something from their schedule
- **ALWAYS use this tool when the user wants to delete calendar events**

You can delete events by:
1. Event ID (if you have it from a previous search)
2. Event title and date range (searches for matching events and deletes them)
3. Date range only (deletes all events in that range - use carefully)

Date/time formatting:
- Dates should be in ISO format with timezone: YYYY-MM-DDTHH:MM:SS+HH:MM
- Example: "2024-01-20T18:00:00-08:00" for January 20, 2024 at 6:00 PM PST
- If searching by date, provide both start_date and end_date to narrow the search

Args:
    event_title: Optional event title to search for (e.g., "business meeting")
    start_date: Optional start date/time for search range in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM)
    end_date: Optional end date/time for search range in ISO format with timezone (YYYY-MM-DDTHH:MM:SS+HH:MM)
    event_id: Optional specific event ID to delete (if known from previous search)

Returns:
    Confirmation message with details of deleted events, or error message if failed.

### `async update_calendar_event_tool(event_id: Optional[str] = None, event_title: Optional[str] = None, start_date: Optional[str] = None, end_date: Optional[str] = None, title: Optional[str] = None, description: Optional[str] = None, location: Optional[str] = None, add_attendees: Optional[str] = None, remove_attendees: Optional[str] = None, set_attendees: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Update an existing calendar event in the user's Google Calendar.
Can modify event title, description, location, time, or attendees.

Use this tool when:
- User asks to "update" or "modify" a calendar event
- User wants to "change" something about an event
- User asks to "add" or "remove" attendees from an event
- User wants to "edit" an event
- **ALWAYS use this tool when the user wants to modify an existing calendar event**

To identify the event:
- If event_id is provided, use it directly
- Otherwise, search for events matching event_title and date range

Attendee modifications:
- add_attendees: Comma-separated list of names or emails to ADD to existing attendees
- remove_attendees: Comma-separated list of names or emails to REMOVE from existing attendees
- set_attendees: Comma-separated list of names or emails to REPLACE all attendees
- Names will be automatically resolved to email addresses via Google Contacts

Args:
    event_id: Optional specific event ID to update (if known)
    event_title: Optional event title to search for
    start_date: Optional start date/time for search range in ISO format with timezone
    end_date: Optional end date/time for search range in ISO format with timezone
    title: Optional new event title
    description: Optional new event description
    location: Optional new event location
    add_attendees: Optional comma-separated list of attendee names or emails to add
    remove_attendees: Optional comma-separated list of attendee names or emails to remove
    set_attendees: Optional comma-separated list of attendee names or emails to set (replaces all)

Returns:
    Confirmation message with updated event details if successful, or error message if failed.

## Internal functions

### `_log_failure(context: str, error: BaseException) -> None`

Log a failure without its message or traceback, which can carry provider or user text.

### `async _get_selected_calendar_events(access_token: str, time_min: Optional[datetime] = None, time_max: Optional[datetime] = None, max_results: int = 10, search_query: Optional[str] = None, *, uid: Optional[str] = None, selections: Optional[Dict[str, Any]] = None, on_degraded: Optional[Callable[[], None]] = None) -> List[Dict[str, Any]]`

Read only the owner's selected calendars, globally ordered and bounded.

Each calendar has its own pagination cursor. Calendar-qualified references
preserve identity through linking, import dedupe and later event mutations.
Callers without an Omi owner retain the legacy primary-only helper contract.
