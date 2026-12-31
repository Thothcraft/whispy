# `utils.conversations.meeting_evidence_admission`

<small>`utils/conversations/meeting_evidence_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_evidence_admission.py)</small>

Bounded wait for a desktop meeting's screen evidence before its notes are written.

When a cloud-STT desktop meeting stops, the Mac closes the listen socket first
and only then runs its pre-notes evidence pass (screenshot adjudication, the
on-device meeting identity upload, the OCR flush). Socket teardown admits
finalization at once, so without a wait the notes are written before that
evidence lands and the one-pass design never engages.

This admission step runs in the shared persisted-conversation finalizer (pusher
and Cloud Tasks workers alike, which also covers POST /finalize). It is an async
wait: each poll borrows a db_executor thread for one Firestore read and the
sleep holds no thread, so no pool slot is held for the bound. It proceeds as
soon as this environment's adjudication marker for the conversation is set for
its current content window (same fingerprint the Mac's pass stamped), otherwise after MEETING_NOTES_EVIDENCE_WAIT_SECONDS. It never fails
finalization: every error proceeds without evidence.

**`EVIDENCE_WAIT_ENV`** = `'MEETING_NOTES_EVIDENCE_WAIT_SECONDS'`

**`MAX_EVIDENCE_WAIT_SECONDS`** = `60.0`

**`EVIDENCE_POLL_SECONDS`** = `2.0`

**`_WAITING_TRIGGERS`** = `frozenset({ProcessingTrigger.CAPTURE_END, ProcessingTrigger.CLIENT_FINALIZE})`


## Functions

### `evidence_wait_seconds() -> float`

The configured bound; 0 (no wait) unless a deployment opts in.

### `is_desktop_meeting_capture(conversation_data: Mapping[str, Any]) -> bool`

A desktop meeting whose client declared it runs the pre-notes evidence pass.

The declaration (listen query ``screen_evidence=enabled``, persisted as
``external_data.screen_evidence_pass``) keeps released desktop builds, which
never run the pass, from waiting on evidence that will not come.

### `async await_meeting_evidence(uid: str, conversation_id: str, conversation_data: Mapping[str, Any], *, trigger: ProcessingTrigger, sleep: Callable[[float], Awaitable[Any]] = asyncio.sleep, monotonic: Callable[[], float] = time.monotonic) -> str`

Wait (bounded) for the Mac's evidence pass; returns the outcome label.

``not_applicable``: not a waiting trigger, not a desktop meeting, the wait
is disabled, this host has no screen-frame bucket, or the account's
screenshot setting is off (no evidence will come). ``present``: already
there. ``arrived``: landed during the wait. ``no_window``: the conversation has
no trusted content window, so no pass can be stamped; proceeded at once.
``timed_out``: proceeded without.

## Internal functions

### `async _current_pass_state(uid: str, conversation_id: str, bucket: str, remaining: Callable[[], float]) -> str`

``landed``: this bucket's marker covers the conversation's CURRENT trusted
content window. ``no_window``: the conversation has no trusted window, so no
pass can be stamped for it. ``waiting``: otherwise.

A marker stamped mid-meeting for an earlier window is stale once the
transcript extends: the Mac then runs a fresh pass for the new fingerprint,
and the notes must wait for that one. Both reads are re-done each poll.

### `async _bounded(fn: Callable[..., Any], *args: Any, budget: float, **kwargs: Any) -> Any`

One Firestore read within what is left of the bound: the await is cut at
the deadline and the RPC itself gets one attempt with that timeout.
