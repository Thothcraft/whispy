# `database.conversation_terminal_title`

<small>`database/conversation_terminal_title.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_terminal_title.py)</small>

Relevance decisions and deterministic titles for server failure terminals.

Every terminal that closes a ``processing`` conversation as kept and visible
(finalization dead-letter, BYOK abandonment, crash-orphan recovery) must leave
it titled, so no client ever renders a bare "Untitled Conversation" for a row
the server chose to show. The title is only ever the model-free
``deterministic_minimum_title``: the first transcript sentence, else
``"Recording · 3:14 PM"``. The dead-letter alone may also mark a row
``summary_retryable``, and only when a user reprocess can still succeed.

These helpers run inside Firestore transactions, including direct SDK runners.
Inline transcript decode is local CPU work; lake references are memo-only under
a local transaction guard. A cold pointer uses the existing conservative title
fallback without fetching from the lake. The user's time zone is a plain
non-transactional read that cannot fail the terminal write.

A terminal must always be able to commit. The title and retry marker only ever
grow the document, so they are added only when the estimated post-write size
stays under Firestore's 1 MiB ceiling; a row at the ceiling still terminalizes
outside the default list with a shrinking failed-status write when the mandatory decision cannot fit.

**`SUMMARY_RETRYABLE_FAILURE_CODES`** = `frozenset({'processing_failed', 'final_attempt_failed', 'durable_attempts_exhausted'})`

**`TERMINAL_SIZE_HEADROOM_BYTES`** = `65536`

**`PHOTO_DESCRIPTION_PROBE_LIMIT`** = `64`


## Functions

### `transcript_texts(uid: str, conversation: Mapping[str, Any]) -> tuple[list[str], bool]`

``(non-blank segment texts, decoded)`` for the transactional snapshot.

Strict: an encrypted blob must actually decrypt. ``encryption.decrypt``
returns its input when authentication fails, and a tolerant decode would
then parse attacker- or corruption-controlled plaintext into a title and a
Retry offer. Any failure yields ``([], False)``: the caller degrades to the
time title with no Retry, and never aborts the terminal write.

### `kept_row_terminal_update(uid: str, conversation: Mapping[str, Any], conversation_ref: Any, base_update: Mapping[str, Any], time_zone_for_uid: Callable[[str], str | None] | None, *, path: str = 'orphan_terminal', transaction: Any = None, assess_empty_transcript: bool = True) -> dict[str, Any]`

``base_update`` plus the deterministic title when the document can hold it.

Shared by BYOK abandonment and orphan recovery. Callers recovering rows
whose audio never reached the transcriber (the crash-window orphan sweeps)
pass ``assess_empty_transcript=False``: an absent transcript is not
evidence the user said nothing, so the path's policy keep applies instead
of the deterministic rules.

### `dead_letter_conversation_updates(uid: str, conversation: Mapping[str, Any], conversation_ref: Any, transaction: Any, failure_code: str, time_zone_for_uid: Callable[[str], str | None] | None, calendar_probe: Callable[[Mapping[str, Any]], bool | None] | None = None) -> dict[str, Any]`

Close a still-bound row with relevance and an optional deterministic title.

Content-free audio can be discarded by rule with calendar/photo protection;
ambiguous content stays kept. A full document that cannot hold a decision
fails outside the default list instead of publishing an undecided keep.

``summary_retryable=True`` is written only when a user reprocess can
succeed: the retry budget ran out on a transient failure, the summarizer
has usable input (decoded transcript text, or a photo with a description;
it reads descriptions, never pixels), and the row holds no earlier summary
that the failure chip would misdescribe.

### `prepare_calendar_probe(uid: str, conversation: Mapping[str, Any]) -> Callable[[Mapping[str, Any]], bool | None]`

Resolve provider evidence before entering a retryable transaction.

Changed windows cannot reuse negative evidence from the preliminary read.
Current inline calendar context always protects the transactional snapshot.

### `with_terminal_relevance(uid: str, conversation: Mapping[str, Any], base: Mapping[str, Any], texts: list[str], decoded: bool, path: str, conversation_ref: Any, transaction: Any, *, calendar_probe: Callable[[Mapping[str, Any]], bool | None] | None = None) -> dict[str, Any]`

### `fit_document_limit(conversation: Mapping[str, Any], conversation_ref: Any, base_update: Mapping[str, Any], extras: Mapping[str, Any]) -> dict[str, Any]`

``base_update`` with ``extras`` merged in, unless that could exceed 1 MiB.

``base_update`` is the terminal's own status write, which the caller has
always committed. ``extras`` (title, retry marker) are optional growth: an
oversized update aborts the whole transaction and would strand the row on
``processing``, so they are dropped rather than risk that.

### `user_time_zone(client: Any, uid: str) -> str | None`

The user's IANA zone for the photo-only fallback title; ``None`` on any miss.

A plain read, not a transactional one: the zone only renders the
``"Recording · 3:14 PM"`` label, so it must neither join the transaction's
read set nor be able to fail the terminal write.

### `recover_deferred_processing_failure_txn(transaction: Any, conversation_ref: Any) -> bool`

Atomically publish a retryable terminal after deferred enrichment fails.

### `uid_from_conversation_path(path: str) -> str | None`

Return the uid from a ``users/{uid}/conversations/{conversation_id}`` path.

## Internal functions

### `_title_update(uid: str, conversation: Mapping[str, Any], texts: list[str], time_zone_for_uid: Callable[[str], str | None] | None) -> dict[str, Any]`

``{'structured': ...}`` giving an untitled row its deterministic title, or ``{}``.

Only the title changes; the rest of the stored ``structured`` map
survives. A real generated title or a non-blank ``user_title`` is never
touched (a blank ``user_title`` is no override; see
``conversations_db.effective_user_title``).

### `_has_described_photo(conversation: Mapping[str, Any], conversation_ref: Any, transaction: Any, *, accept_undescribed: bool = False) -> bool`

Whether the summarizer would receive at least one photo description.

### `_described(photo: Any) -> bool`
