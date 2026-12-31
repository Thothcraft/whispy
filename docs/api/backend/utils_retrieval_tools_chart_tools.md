# `utils.retrieval.tools.chart_tools`

<small>`utils/retrieval/tools/chart_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/chart_tools.py)</small>

Tool for creating inline chart visualizations in chat responses.

## Functions

### `create_chart_tool(chart_type: str, title: str, labels: List[str], values: List[float], dataset_label: str = 'Data', color: Optional[str] = None, x_label: Optional[str] = None, y_label: Optional[str] = None) -> str`

`@tool`

Create an inline chart visualization in the chat response.

Use this tool AFTER retrieving data with other tools (e.g. Apple Health, Whoop, conversations)
when the user asks to "show", "graph", "chart", "plot", or "visualize" data.

The chart will be rendered inline in the chat message on the user's device.

IMPORTANT: You must first fetch the data using the appropriate tool (e.g. get_apple_health_sleep_tool,
get_apple_health_steps_tool, get_whoop_sleep_tool), then extract the numerical values and call this tool.

Args:
    chart_type: Type of chart - "line" or "bar"
    title: Chart title displayed above the chart (e.g. "Sleep - Last 7 Days")
    labels: X-axis labels in order (e.g. ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    values: Y-axis values corresponding to each label (e.g. [7.2, 6.8, 8.1, 7.5, 6.9, 8.5, 7.8])
    dataset_label: Label for this data series (e.g. "Sleep Hours", "Steps", "Heart Rate")
    color: Optional hex color for the data series (e.g. "#4CAF50" for green). Default: blue
    x_label: Optional x-axis label (e.g. "Day")
    y_label: Optional y-axis label (e.g. "Hours")

Returns:
    Confirmation message. The chart data is automatically attached to the response.

## Internal functions

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.
