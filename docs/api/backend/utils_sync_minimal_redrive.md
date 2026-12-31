# `utils.sync.minimal_redrive`

<small>`utils/sync/minimal_redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/minimal_redrive.py)</small>

Operator-only minimal redrive of preserved legacy sync audio.

A Cloud Tasks payload carrying ``redrive_mode: 'minimal'`` (written only by
operator redrive tooling, never parsed from a client request) runs the normal
sync job with three cost cuts: Parakeet-only STT with no paid recovery, an
attach-first explicit target, and one cheap title call per newly created row
instead of full post-processing. The ledger, dedupe and receipts are unchanged.

**`MINIMAL`** = `'minimal'`

**`TITLE_FEATURE`** = `'sync_redrive_title'`

**`PROVIDER_UNAVAILABLE`** = `'sync_minimal_provider_unavailable'`

**`ATTACH_WINDOW_SECONDS`** = `600`

**`_TRANSCRIPT_CHARS`** = `8000`

**`_FENCED_IDS`** = `'_fenced_conversation_ids'`

**`_PROMPT`** = `'Write a short title (at most 8 words) and a one- or two-sentence overview for this recorded conversation, in the langua`


## class `ProviderUnavailable(TranscriptionFailure)`

Typed retryable job failure; segment and gather boundaries re-raise it to the task handler.

### `__init__(self) -> None`

## Functions

### `parse_mode(payload: Any) -> Optional[str]`

Only the exact value ``'minimal'`` selects this mode; anything else is the normal path.

### `enabled() -> bool`

Kill switch: unset means on. Off refuses minimal jobs retryably at the task boundary.

### `parakeet_service(req_language: str) -> tuple[str, str, str]`

Pin Parakeet, or fail retryably. Never select a paid provider.

Falling back to the owner's paid language provider would be a later,
explicit operator opt-in; this mode never makes that choice itself.

### `select_service(redrive_mode: Optional[str], req_language: str, dispatch: dict, select: Callable[[str], tuple]) -> tuple`

Minimal pins Parakeet into ``dispatch['selected_service']``; otherwise the normal selection.

### `segment_target(redrive_mode: Optional[str], target_id: Optional[str], lineage_binding: Optional[str], uid: str, start: float, end: float, source: Any, client_device_id: Optional[str], is_locked: bool, clock_run: Optional[str] = None) -> Optional[str]`

The caller's explicit target wins; minimal mode adds an attach-first target.

### `attach_target(uid: str, start: float, end: float, capture: dict) -> Optional[str]`

Closest same-partition, non-deleted completed row within 10 minutes of the segment.

A hint only: the assignment transaction re-reads the explicit target and
owns deletion and provenance. Reuses the indexed temporal query shape.

### `generate_title(uid: str, transcript: str) -> tuple[str, str]`

### `finalize(uid: str, response: dict) -> None`

Replace post-processing: updated rows keep the intake append; new rows get one cheap title.

No memories, action items, apps, goals, folders, vectors, webhooks or notifications.

## Internal functions

### `_company_title_call(uid: str, prompt: str) -> Any`

### `_title_new_conversation(uid: str, conversation_id: str) -> str`
