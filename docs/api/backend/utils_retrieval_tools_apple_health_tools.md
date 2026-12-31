# `utils.retrieval.tools.apple_health_tools`

<small>`utils/retrieval/tools/apple_health_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/apple_health_tools.py)</small>

Tools for accessing Apple Health data synced from the user's iOS device.

Unlike Whoop which uses OAuth and live API calls, Apple Health data is synced
from the device to our backend and stored in Firestore.

## Functions

### `get_apple_health_data(uid: str, data_type: Optional[str] = None) -> Optional[Dict[str, Any]]`

Retrieve stored Apple Health data for a user.

Args:
    uid: User ID
    data_type: Optional specific data type to retrieve ('steps', 'sleep', 'heart_rate', 'workouts', 'active_energy')

Returns:
    Health data dict or None if not found

### `prepare_apple_health_access(config: Optional[Dict[str, Any]]) -> Tuple[Optional[str], Optional[Dict[str, Any]], Optional[str]]`

Prepare access for Apple Health tools.

Returns:
    Tuple of (uid, integration, error_or_none)

### `get_apple_health_steps_tool(config: RunnableConfig = None) -> str`

`@tool`

Retrieve step count data from the user's Apple Health.

Use this tool when:
- User asks about their steps, step count, or walking activity
- User asks "how many steps did I take?" or "what's my step count?"
- User asks about steps on a specific day like "yesterday" or "Monday"
- User wants to know about their daily walking or activity level
- User asks about their fitness or activity data from iPhone/Apple Watch
- **ALWAYS use this tool when the user asks about step information from Apple Health**

Returns:
    Formatted step count data with daily breakdown, averages and totals.

### `get_apple_health_sleep_tool(config: RunnableConfig = None) -> str`

`@tool`

Retrieve sleep data from the user's Apple Health.

Use this tool when:
- User asks about their sleep from Apple Health or iPhone/Apple Watch
- User asks "how did I sleep?" or "what's my sleep data?"
- User asks about sleep on a specific day like "yesterday" or "last night"
- User wants to know about their sleep duration, sleep quality, or sleep patterns
- User asks about sleep stages (REM, deep sleep, core sleep)
- **ALWAYS use this tool when the user asks about sleep information from Apple Health**

Note: If the user has Whoop connected, they may want Whoop sleep data instead.
Apple Health sleep data comes from iPhone or Apple Watch.

Returns:
    Formatted sleep data with daily breakdown, total hours and session details.

### `get_apple_health_heart_rate_tool(config: RunnableConfig = None) -> str`

`@tool`

Retrieve heart rate data from the user's Apple Health.

Use this tool when:
- User asks about their heart rate from Apple Health or Apple Watch
- User asks "what's my heart rate?" or "what's my resting heart rate?"
- User wants to know about their average, minimum, or maximum heart rate
- **ALWAYS use this tool when the user asks about heart rate from Apple Health**

Note: If the user has Whoop connected, they may want Whoop heart rate data instead.
Apple Health heart rate data typically comes from Apple Watch.

Returns:
    Formatted heart rate data with average, min, and max values.

### `get_apple_health_workouts_tool(config: RunnableConfig = None) -> str`

`@tool`

Retrieve workout data from the user's Apple Health.

Use this tool when:
- User asks about their workouts or exercises from Apple Health
- User asks "what workouts did I do?" or "show my exercises"
- User wants to know about their workout history from iPhone/Apple Watch
- User asks about calories burned, workout duration, or workout types
- **ALWAYS use this tool when the user asks about workout information from Apple Health**

Note: If the user has Whoop connected, they may want Whoop workout data instead.
Apple Health workout data comes from Apple Watch or manually logged workouts.

Returns:
    Formatted workout data with activity types, duration, and calories.

### `get_apple_health_summary_tool(config: RunnableConfig = None) -> str`

`@tool`

Retrieve a comprehensive health summary from the user's Apple Health.

Use this tool when:
- User asks for an overall health summary or health overview
- User asks "how am I doing health-wise?" or "give me my health stats"
- User wants a general picture of their health data from Apple Health
- User asks about their overall fitness or wellness metrics
- **ALWAYS use this tool when the user asks for a general health overview from Apple Health**

This provides steps, sleep, heart rate, workouts, and active energy all in one response.

Returns:
    Comprehensive health summary with all available Apple Health data.

## Internal functions

### `_health_period_context(integration: Dict[str, Any], clock: DisplayClock, period_days: Any) -> str`

Describe the HealthKit window relative to its last successful sync.

### `_workout_timestamp(workout: Dict[str, Any]) -> float`

Return a sortable epoch value for HealthKit's millisecond startDate.

### `_format_health_date(value: Any, clock: DisplayClock) -> str`

Format HealthKit's local YYYY-MM-DD buckets without shifting their calendar day.
