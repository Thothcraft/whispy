# `utils.chat_session_target`

<small>`utils/chat_session_target.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/chat_session_target.py)</small>

Which chat session a request targets, and which app that session belongs to.

Split out of `routers/chat.py`: this is the resolution contract every `/v2/messages`
handler shares, and it is worth reading and testing without a router around it.

## class `ResolvedChatTarget(NamedTuple)`

The session a request addresses, plus the app identity that session owns.

A session is created under one app and every message in it carries that
app's id. When the caller names a session explicitly, the session — not the
query string — is the authority on which app the turn belongs to: clients
address a thread by id and are not required to restate its app. Deriving the
app id from the query string instead let a request read, write, and delete
against the wrong app: history queries and the `plugin_id` delete filter are
both app-scoped, and the chat flow picks the persona from it.

- **`session`** = `Optional[dict]`
- **`app_id`** = `Optional[str]`

### `session_id(self) -> Optional[str]`

`@property`

## Functions

### `resolve_chat_session(uid: str, app_id: Optional[str], chat_session_id: Optional[str]) -> Optional[dict]`

Pick the chat session a request targets.

With an explicit `chat_session_id` the caller is addressing one specific
session, so a missing or foreign id is an error rather than a silent
fallback to the current session — writing a message into a different
conversation than the client asked for is worse than failing. Without one,
behaviour is unchanged: the user's current session for the app.

### `resolve_chat_target(uid: str, app_id: Optional[str], chat_session_id: Optional[str]) -> ResolvedChatTarget`
