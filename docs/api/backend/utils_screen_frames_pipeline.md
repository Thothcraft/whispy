# `utils.screen_frames.pipeline`

<small>`utils/screen_frames/pipeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/pipeline.py)</small>

Per-candidate adjudication pipeline (contract §4).

canonicalize -> judge -> (if approved_clean) mint approval -> write -> derive
palette ground.

This module owns candidate-level fail-closed handling: canonicalization
failures and judge failures both produce `written=None` (nothing stored, no
approval minted) without raising — one bad candidate in an up-to-8-candidate
batch must not sink the rest. Writer failures DO raise, because by the time
the writer is called the candidate has already been judged approved_clean by
this same process moments earlier; a failure there is an infrastructure
problem (Redis down, GCS unavailable), not a fresh quality judgement about
the candidate, so the router surfaces it as 503 rather than silently
dropping the frame.

## class `ScreenFrameDigestMismatch(Exception)`

The client-declared sha256_base64 does not match the decoded bytes,
or the base64 payload itself is undecodable (contract §4 step 1 — a
transport check only, confers no authority). The router treats this as
a request-level 400.

## class `CandidateOutcome`

Decorators: `dataclass(frozen=True)`

- **`client_frame_id`** = `str`
- **`written`** = `Optional[NewPersistedFrame]`

## Functions

### `decode_and_verify_transport_digest(candidate: ScreenFrameCandidateIn) -> bytes`

Step 1 of contract §4. Raises ScreenFrameDigestMismatch on any
mismatch or undecodable input.

### `canonicalize_for_judging(*, uid: str, candidate: ScreenFrameCandidateIn, raw_bytes: bytes) -> Optional[CanonicalFrame]`

Step 2 (CPU): the exact bytes the judge will see, or None (fail closed, nothing stored).

### `judge_canonical(*, uid: str, candidate: ScreenFrameCandidateIn, canonical: CanonicalFrame) -> Optional[ScreenFrameJudgement]`

Steps 3-4 (the model call, the only step that belongs on the LLM pool).

Returns the judgement only when it is approved_clean; any failure fails closed to None.

### `commit_approved(*, uid: str, purpose: str, subject_id: str, policy: ScreenFramePurposePolicy, candidate: ScreenFrameCandidateIn, canonical: CanonicalFrame, judgement: ScreenFrameJudgement) -> NewPersistedFrame`

Mint the approval and hand it to the writer (signing, Redis, GCS). Raises ScreenFrameWriteError.

### `adjudicate_candidate(*, uid: str, purpose: str, subject_id: str, policy: ScreenFramePurposePolicy, candidate: ScreenFrameCandidateIn, raw_bytes: bytes) -> CandidateOutcome`

The three steps in sequence for one candidate.
