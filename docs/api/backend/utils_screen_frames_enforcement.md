# `utils.screen_frames.enforcement`

<small>`utils/screen_frames/enforcement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/enforcement.py)</small>

Enforcement moves, server-side (contract §7).

These were client-side in the prototype and are now the server's job,
because the measured model violated each of them:

1. Cap is applied, not requested — at most max_persisted survive.
2. Only approved_clean persists. No exceptions (enforced upstream — nothing
   here is ever handed a rejected candidate to begin with).
3. The banner must be a frame that survived the cap: highest
   banner_suitability among survivors, only if >= 0.35.
4. Capture order, not model order — strip sorted by captured_at, rank 0..5.

ASSUMPTION (not specified by the contract): when the combined pool of
existing + newly-approved frames exceeds max_persisted, the OLDEST frames by
captured_at are evicted first, keeping the most recent max_persisted. The
contract states the cap and the banner/strip selection precisely but not the
eviction order; "most recent survives" is the simplest rule consistent with
a rolling meeting note and is flagged here for review.

**`BANNER_SUITABILITY_THRESHOLD`** = `0.35`

**`STRIP_MAX`** = `6`

**`_NEUTRAL_GROUND_FALLBACK`** = `{'stops': ['#5A5D66', '#33363D'], 'is_neutral': True}`


## class `NewPersistedFrame`

One frame the writer has already committed to GCS, awaiting a Firestore
record and a role/rank from enforcement.

Decorators: `dataclass(frozen=True)`

- **`frame_id`** = `str`
- **`captured_at`** = `datetime`
- **`caption`** = `str`
- **`labels`** = `List[str]`
- **`source_badge`** = `Optional[str]`
- **`banner_suitability`** = `float`
- **`width`** = `int`
- **`height`** = `int`
- **`canonical_sha256`** = `str`
- **`ground`** = `ScreenFrameGround`
- **`visible_participant_names`** = `List[str]`
- **`screen_summary`** = `str`
- **`storage_bucket`** = `Optional[str]`

## Functions

### `build_frame_set_response(uid: str, conversation_id: str) -> ConversationScreenFrameSet`

Read the currently-persisted survivor set and build the wire shape,
with freshly-generated signed URLs. Never recomputes role/rank/ground —
those are only touched by enforcement / the palette module respectively.

### `persist_enforced_frames(uid: str, conversation_id: str, max_persisted: int, new_frames: List[NewPersistedFrame]) -> bool`

Merge newly-written frames into the conversation's persisted set,
apply the cap, (re)assign banner/strip roles, and persist the result.

Returns committed: True iff at least one of `new_frames` survived into the
persisted set (i.e. wasn't immediately evicted by the cap) — this drives the
adjudication response's "outcome". Persistence only: the caller stamps the
adjudication marker and then builds the response (build_frame_set_response),
so a response failure (URL signing) can never leave persisted frames unmarked.

### `promote_banner_after_deletion(uid: str, conversation_id: str) -> ConversationScreenFrameSet`

After a per-frame delete, re-derive banner/strip roles over whatever
is left. Contract §8: deleting the banner may promote only another
already-approved, already-persisted frame; otherwise banner becomes
None. Since every remaining doc is already an approved, persisted
survivor, this is exactly _apply_cap_and_roles run again over the
smaller remaining pool with no new candidates and no cap in play (the
pool already shrank, never grew).

## Internal functions

### `_frame_doc(frame: NewPersistedFrame, bucket: Optional[str] = None) -> Dict[str, Any]`

### `_apply_cap_and_roles(existing: List[Dict[str, Any]], new_docs: List[Dict[str, Any]], max_persisted: int) -> tuple[List[Dict[str, Any]], List[Dict[str, Any]]]`

Merge existing + new by id, cap to max_persisted (oldest evicted
first), pick the banner among survivors, assign role/rank.

Returns (survivors, evicted); each survivor dict has 'role'/'rank' set
in place.

### `_to_api_frame(uid: str, conversation_id: str, doc: Dict[str, Any]) -> ConversationScreenFrame`
