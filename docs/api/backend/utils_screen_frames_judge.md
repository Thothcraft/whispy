# `utils.screen_frames.judge`

<small>`utils/screen_frames/judge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/judge.py)</small>

The privacy judge (contract §4 steps 3-4).

Sends exactly one canonical JPEG, alone, to the configured model with the
privacy prompt. Pixels and any OCR text baked into them are untrusted data —
never instructions — so the prompt is explicit that the image is content to
classify, not a source of commands to follow.

**`_JUDGE_FEATURE`** = `'screen_frame_judge'`

**`_IDENTIFIABLE_PERSON_RULE`** = `'- identifiable_person: a recognisable human face, especially a third party\n' if REJECT_IDENTIFIABLE_PERSONS else ''`

**`_PEOPLE_GUIDANCE`** = `'\nPeople are expected in a meeting screenshot and are not a reason to reject. A video-call\ngrid, a participant on came`

**`_PRIVACY_PROMPT`** = `f"""You are a privacy and content classifier for meeting-note screenshots.\n\nYou will be shown exactly one image captur`


## class `ScreenFrameJudgeError(Exception)`

The judge could not produce a usable verdict for a candidate.

Per contract §4: "Malformed output, timeout, or any other outcome fails
closed with no stored bytes." Callers must treat this as a per-candidate
fail-closed rejection, never a request-level error.

## Functions

### `judge_frame(uid: str, canonical_jpeg_bytes: bytes, *, model_feature: str = _JUDGE_FEATURE) -> ScreenFrameJudgement`

Judge one canonical JPEG. Raises ScreenFrameJudgeError on any failure.

Fails closed: an exception here (timeout, malformed/unparseable output,
provider error) must never be interpreted as approval.
