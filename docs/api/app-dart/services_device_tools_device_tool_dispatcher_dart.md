# `device_tool_dispatcher.dart`

<small>`services/device_tools/device_tool_dispatcher.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/device_tools/device_tool_dispatcher.dart)</small>

## class `DeviceToolRequest`

One device tool request, as the backend announced it on the chat stream.

### `tryParse(String raw)`

Returns null when the frame is not a well-formed request. A malformed
frame is dropped rather than guessed at: executing a tool call whose
arguments did not parse could send the wrong text to the wrong person.

### `recoverCallId(String raw)`

The call id alone, recovered from a frame too malformed to execute.

Refusing to run such a frame is right; staying silent about it is not.
The server is blocked on this call id, so when the id itself survived we
answer with a failure instead of making the user wait out the timeout.

## class `DeviceToolDispatcher`

Executes device tool requests arriving on the chat stream and returns the
results to the backend.

The turn stays open on the server while this runs, so the reply the user
eventually sees already accounts for what happened on the device — including
them cancelling the compose sheet.

### `declaredToolNames()`

The tool names to declare when opening a chat turn. The backend offers the
model only what appears here, so a device that cannot message never gets
asked to.

Asynchronous because it asks the device what it can do rather than assuming
the platform's full capability set.

### `handleFrame(String rawFrame)`

Handles one `tool:` frame end to end. Never throws: a failure here has to
come back to the model as a result, or the turn hangs until the server's
timeout.

### `_postResult(String callId, DeviceToolResult result)`
