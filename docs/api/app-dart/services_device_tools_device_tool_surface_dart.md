# `device_tool_surface.dart`

<small>`services/device_tools/device_tool_surface.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/device_tools/device_tool_surface.dart)</small>

## class `DeviceToolResult`

The mobile on-device tool surface.

Tool names and result shapes deliberately mirror the macOS desktop surface
(`search_contacts`, `propose_message`) so one model-facing contract covers
both platforms. What differs is the capability set, and that difference is
declared rather than discovered: iOS cannot send a message without the user
confirming it in the system compose sheet, and it cannot read message
history or run scripts at all.

Every result carries `ok`, and every failure carries `reason`. When the
failure is a missing permission the result also carries `permission` and
`next_tool`, matching what the desktop executors return so the model handles
both platforms identically.

## class `DeviceToolDescriptor`

A tool the model may call on this device.

## class `DeviceToolSurface`

### `availableTools()`

The tools this specific device can actually run, as opposed to the ones
the platform defines.

`tools` describes iOS; this asks the device. A simulator, an iPod touch, or
an iPad with no messaging service reports `can_send_text: false`, and
offering `propose_message` there would send the model on a round trip that
can only come back `messaging_unavailable`. The per-request contract says
the client declares what it can run, so the check belongs here rather than
in the model's error handling.

### `capabilities()`

### `execute(String toolName, Map<String, dynamic> arguments)`

Executes one tool call by name. Unknown names fail closed rather than
silently doing nothing, so a model hallucinating a desktop-only tool such
as `run_applescript` gets a result it can reason about.

### `_recipients(dynamic raw)`

### `_invoke(String method, Map<String, dynamic>? arguments)`
