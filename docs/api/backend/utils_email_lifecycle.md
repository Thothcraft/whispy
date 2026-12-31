# `utils.email.lifecycle`

<small>`utils/email/lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/email/lifecycle.py)</small>

Consent, suppression, and sending for lifecycle (non-transactional) email.

Omi's only existing Resend integration is
``utils/conversations/share_email.py``: the user presses a button and their own
meeting summary goes to people they just met with. That is transactional mail,
and it needs no consent surface because the send *is* the user's action.

Lifecycle mail is the opposite: nobody asked for it. A day-3 re-engagement
nudge arrives unbidden, which changes the obligations rather than the plumbing.
Every send through this module therefore has to clear three gates that the
share path does not have:

1. **Suppression is re-read immediately before each send**, never cached across
   a batch. A user who unsubscribes at 09:00 must not receive the message a job
   selected them for at 08:59.
2. **Every message carries a working unsubscribe** — a one-click link and the
   ``List-Unsubscribe`` / ``List-Unsubscribe-Post`` headers that make Gmail and
   Apple Mail render their native unsubscribe control.
3. **A send is recorded before it is attempted**, so a retried job cannot mail
   the same person twice. Duplicate lifecycle mail is the failure users
   punish hardest, and a batch job is exactly the thing that retries.

Unsubscribe tokens are unexpiring by construction. An expiring unsubscribe link
is a dark pattern and an accessibility failure: mail lives in archives for
years, and the person clicking a two-year-old link is precisely the person most
entitled to be removed.

**`RESEND_API_URL`** = `'https://api.resend.com/emails'`

**`LIFECYCLE_FROM_ADDRESS`** = `os.getenv('LIFECYCLE_EMAIL_FROM_ADDRESS', 'hello@mail.omi.me')`

**`LIFECYCLE_PURPOSE`** = `'lifecycle'`


## class `LifecycleEmailSuppressed(RuntimeError)`

The recipient must not receive this message (opted out, or already sent).

## class `LifecycleEmailNotConfigured(RuntimeError)`

Sending credentials or signing secret are absent.

## class `LifecycleEmailDeliveryUnknown(RuntimeError)`

The request reached the provider and the outcome was never read.

Distinct from a plain failure because the claim must be treated
differently: a caller may not release it, because the message may well have
been sent. A miss is recoverable; a duplicate is not.

## Functions

### `mint_unsubscribe_token(uid: str, *, purpose: str = LIFECYCLE_PURPOSE) -> str`

Sign ``uid:purpose`` so the unsubscribe endpoint needs no session.

Deliberately unexpiring: see the module docstring.

### `verify_unsubscribe_token(token: str, *, purpose: str = LIFECYCLE_PURPOSE) -> Optional[str]`

Return the uid a token authorizes, or None. Never raises on bad input.

### `unsubscribe_url(uid: str, *, purpose: str = LIFECYCLE_PURPOSE) -> str`

Absolute URL of the unsubscribe endpoint, on the API that serves it.

Deliberately ``BASE_API_URL`` and **not** ``share_base_url()``: the share
origin (``h.omi.me``) is the conversation-share web frontend and has no
``/email/unsubscribe`` route, so a link built from it 404s — taking the
``List-Unsubscribe`` header down with it, since that carries the same URL.
An unsubscribe that does not work is the one defect this whole module
exists to prevent.

Raises rather than defaulting: a lifecycle send with no working opt-out
must not happen, so this failure has to reach ``send_lifecycle_email`` and
stop it.

### `is_lifecycle_opted_out(uid: str, *, firestore_client: Any | None = None) -> bool`

True when the user has opted out. Fails **closed**: on any read error we
decline to send, because an unwanted send is unrecoverable and a skipped
one is merely a missed nudge.

### `set_lifecycle_opted_out(uid: str, opted_out: bool, *, firestore_client: Any | None = None) -> None`

### `claim_lifecycle_send(uid: str, campaign: str, *, firestore_client: Any | None = None) -> bool`

Reserve the one send of ``campaign`` for ``uid``.

Uses ``create()``, which fails when the document already exists — so the
claim is atomic against a concurrent or retried job run without needing a
transaction. False means somebody already holds the claim.

### `release_lifecycle_send(uid: str, campaign: str, *, firestore_client: Any | None = None) -> None`

Release a claim whose send definitively did not happen, so a later run
can retry. Never called for an ambiguous delivery.

### `mark_lifecycle_send_delivered(uid: str, campaign: str, *, firestore_client: Any | None = None) -> None`

### `send_lifecycle_email(*, uid: str, campaign: str, to_email: str, subject: str, html: str, firestore_client: Any | None = None) -> Dict[str, Any]`

Send one lifecycle message, re-checking consent at the last moment.

Raises ``LifecycleEmailSuppressed`` when the user opted out. The caller is
responsible for having claimed the send; this function marks it delivered
on success and releases it on a definitive failure.

## Internal functions

### `_signing_secret() -> str`

### `_b64url(raw: bytes) -> str`

### `_send_ledger_ref(client: Any, uid: str, campaign: str) -> Any`
