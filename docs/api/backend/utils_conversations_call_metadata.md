# `utils.conversations.call_metadata`

<small>`utils/conversations/call_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/call_metadata.py)</small>

Project call identity from the wave-1 boundary authority, never window titles.

Old boundary payloads without positive call evidence abstain. In particular a
screen/chat roster or a calendar html page is not proof of a remote call.

**`FLAG_ENV`** = `'CALLS_RECAP_MODE'`

**`FLAG`** = `FLAG_ENV`

**`_PLATFORM_HOSTS`** = `{'meet.google.com': 'google_meet', 'zoom.us': 'zoom', 'teams.microsoft.com': 'teams', 'teams.live.com': 'teams', 'webex.`


## Functions

### `meeting_platform(link)`

### `call_fields(signals, context = None)`

Pure projection; extra signal fields can be added by the boundary owner.

Calendar context is accepted only for the exact boundary event, with a real
meeting link. Desktop/screen events require explicit control evidence; an
app name or roster alone never qualifies. media_playback is ignored.

### `apply_call_metadata(uid, conversation)`
