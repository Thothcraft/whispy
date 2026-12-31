# `byok.ts`

<small>`shared/byok.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/shared/byok.ts)</small>

## interface `ByokKeyValidation`

A (possibly partial) map of provider → raw provider key.
Why a key failed live validation — distinct kinds so the UI can phrase copy.
Outcome of validating one provider key. `ok` mirrors a 2xx auth check.

## interface `ByokEnrollResult`

Per-provider validation results.
Provider → SHA-256 fingerprint, as accepted by the backend enrollment.
Outcome of an enrollment attempt, returned to the renderer Settings UI.
