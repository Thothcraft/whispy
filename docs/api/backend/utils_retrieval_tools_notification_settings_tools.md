# `utils.retrieval.tools.notification_settings_tools`

<small>`utils/retrieval/tools/notification_settings_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/notification_settings_tools.py)</small>

Tools for managing user notification settings.

## Functions

### `manage_daily_summary_tool(action: str, hour: Optional[int] = None, config: RunnableConfig = None) -> str`

`@tool`

Manage the user's daily summary/reflection notification settings.

The daily summary is a notification sent at a specific time each day with a reflection
on the user's conversations and activities. Also known as "reflection" notification.

Use this tool when user asks to:
- Enable or disable daily summary/reflection notifications
- Change the time of their daily summary notification
- Check their current notification settings

Args:
    action: One of:
        - "enable" - Turn on daily summary notifications
        - "disable" - Turn off daily summary notifications
        - "set_time" - Change the notification time (requires hour parameter)
        - "get_settings" - Get current settings
    hour: Hour in 24-hour format (0-23) for "set_time" action.
          Examples: 21 = 9 PM, 22 = 10 PM, 8 = 8 AM, 9 = 9 AM

Returns:
    Confirmation message about the change or current settings.

Examples:
    - "disable reflection notifications" → action="disable"
    - "change daily summary to 10pm" → action="set_time", hour=22
    - "enable the reflection" → action="enable"
    - "what time is my daily summary?" → action="get_settings"
    - "set reflection to 9pm" → action="set_time", hour=21

## Internal functions

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_format_hour(hour: int) -> str`

Convert 24-hour format to friendly 12-hour format.
