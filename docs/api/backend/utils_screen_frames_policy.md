# `utils.screen_frames.policy`

<small>`utils/screen_frames/policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/policy.py)</small>

Purpose registry for screen-frame egress.

The limits here live server-side, never in the request. A client cannot ask
for a bigger cap, a different model, or a looser policy version — it can only
name a purpose, and the server looks up everything else.

**`REJECT_IDENTIFIABLE_PERSONS`** = `False`


## class `ScreenFramePurposePolicy`

Decorators: `dataclass(frozen=True)`

- **`subject_kind`** = `str`
- **`retention`** = `ScreenFrameRetentionClass`
- **`max_candidates`** = `int`
- **`max_persisted`** = `int`
- **`setting_key`** = `str`
- **`share_default`** = `bool`
- **`model`** = `str`
- **`policy_version`** = `str`
- **`prompt_version`** = `str`

## Functions

### `get_purpose_policy(purpose: str) -> ScreenFramePurposePolicy | None`

Look up the server-side policy for a purpose string from the wire.

Returns None for any purpose not in the registry — callers must treat
that as an unknown/unsupported purpose (400), never fall back to a
default policy.
