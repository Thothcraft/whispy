# `utils.conversations.share_email`

<small>`utils/conversations/share_email.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/share_email.py)</small>

Meeting-summary share email: recipient detection + one-click send.

Recipient detection mirrors Granola's follow-up-email rule: recipients come
from the calendar meeting context attached to the conversation (system
calendar / Google Calendar / on-device meeting identity), never from guessing
at transcript content. The proposal exists only when the owner's own address
is known (so it can be excluded), at least one other participant has both a
name and an email, and no more than MAX_MEETING_PARTICIPANTS people attended.

Sending goes through Resend from Omi's verified domain with the owner's
address as reply-to; the recipient list a client may send to is validated
against the detected set so this endpoint can never relay to arbitrary
addresses.

**`MAX_MEETING_PARTICIPANTS`** = `10`

**`MAX_RECIPIENTS`** = `5`

**`CALENDAR_BACKED_SOURCES`** = `frozenset({'system_calendar', 'macos_calendar', 'google', 'google_calendar', 'outlook_calendar'})`

**`DAILY_SEND_QUOTA`** = `30`

**`RESEND_API_URL`** = `'https://api.resend.com/emails'`

**`SHARE_EMAIL_FROM_ADDRESS`** = `os.getenv('SHARE_EMAIL_FROM_ADDRESS', 'notes@mail.omi.me')`


## class `AmbiguousDeliveryError(RuntimeError)`

Transport failed after the provider may have accepted the message.

A read timeout (or any failure after the request body was sent) leaves
delivery status unknown: the recipient may already hold the email, so the
published link must stand — unpublishing could turn a delivered email into
a dead link.

## Functions

### `normalized_recipient_emails(values: List[str]) -> List[str]`

Valid, lowercased, order-preserving, deduplicated recipient list.

Request payloads can repeat an address; without dedup one request would
send the same participant duplicate emails.

### `extract_share_recipients(conversation: Dict[str, Any], owner_emails: List[str]) -> List[Dict[str, Optional[str]]]`

Detected share recipients: meeting participants minus the owner.

Only participants whose name *and* address the calendar actually recorded
are proposed. A one-click send to a half-identified attendee is a mistake
the user cannot take back, so an unnamed address is treated as an unknown
person rather than a guess.

Pure so it is unit-testable; returns [] whenever the proposal should not
exist (no calendar identity, owner-only meeting, no fully identified
participant, or a meeting too large for a blanket proposal).

### `get_share_recipients(uid: str, conversation: Dict[str, Any]) -> List[Dict[str, Optional[str]]]`

Recipients to propose, or [] when the owner cannot be identified.

Owner exclusion is what keeps the proposal from offering to mail the notes
back to the person who just recorded them, so an unresolved owner address
disqualifies the whole proposal instead of degrading it: without a known
owner address every attendee — including the user — looks like a valid
recipient (issue #12017).

### `build_summary_email(*, sender_name: str, conversation_title: str, overview: str, share_url: str) -> Dict[str, str]`

Subject + HTML body for the shared-summary email. Pure for tests.

### `consume_daily_send_quota(uid: str, recipient_count: int) -> bool`

Redis daily counter for outbound summary emails; False when exhausted.

### `refund_daily_send_quota(uid: str, recipient_count: int) -> None`

Return quota consumed by a dispatch that definitively did not happen.

### `publish_then_send(*, publish: Any, unpublish: Any, send: Any) -> Dict[str, Any]`

Ordering contract for the one-click share email.

The link must be live before the email can reach the recipient (no dead
links), and a failed send must not leave a never-shared conversation
publicly link-visible — so: publish, send, and roll the publish back if
the send raises. Injected callables keep this unit-testable.

### `send_summary_email(*, uid: str, conversation: Dict[str, Any], recipient_emails: List[str]) -> Dict[str, Any]`

Send the meeting summary to already-validated recipients via Resend.

Callers must have validated `recipient_emails` against
`get_share_recipients` — this function trusts its input on membership and
only re-checks shape. Raises ValueError on config/shape problems and
RuntimeError when the provider rejects the send.

## Internal functions

### `_normalized_email(value: Any) -> Optional[str]`

### `_participants_from_conversation(conversation: Dict[str, Any]) -> List[Dict[str, Optional[str]]]`

All {name, email} pairs a *calendar* recorded for this conversation.

Screen-derived identity is excluded on purpose. It is inferred from whatever
the conferencing window happened to show, which includes calendar tiles for
other meetings — one such tile put a later meeting's guest on this card and
offered to email him (issue #12036). An address the user actually invited is
the only basis for a one-click send.

### `_attendee_count(participants: List[Dict[str, Optional[str]]]) -> int`

How many distinct people the sources describe.

An address is the only stable identity here. The same meeting can arrive as
both `calendar_meeting_context` and `calendar_event`, and each source may
spell one person differently ("Nik" vs "Nik Shevchenko"), so counting names
alongside addresses would make one attendee look like two. Conversations
stored before attendees were paired also carry a person's name and address
as separate entries, so names are counted only when no address accompanies
them, and the two tallies are compared rather than summed.

The gate errs toward proposing: it exists to stop a blanket proposal for a
large meeting, and every proposed recipient still needs a name *and* an
address, so a slight undercount cannot address anyone new — while an
overcount silently drops a legitimate proposal.

### `_is_captured_name(name: str, email: str) -> bool`

Whether `name` is a real captured name rather than a stand-in address.

Google attendees without a `displayName` reach us as `name = email`
(`calendar_utils.extract_attendees`), so a non-empty name alone does not
prove we know who the person is.

### `_sender_display_name(owner: Dict[str, Any]) -> str`

Who the recipient sees the notes came from.

An account without a display name still has an address; showing its local
part beats an anonymous "Someone", which reads like spam to the recipient.

### `_escape_html(value: str) -> str`
