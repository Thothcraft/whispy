# `utils.beta_breakglass_evidence`

<small>`utils/beta_breakglass_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/beta_breakglass_evidence.py)</small>

Read-only, fail-closed evidence builder for an emergency Beta candidate.

**`EXPECTED_TEAM_ID`** = `'9536L8KLMP'`

**`REQUIRED_STRUCTURAL_SMOKE_CHECKS`** = `frozenset({'Launch + identity metadata is aligned', 'Auth persistence prerequisites: signing identity and Keychain-compa`

**`REQUIRED_BETA_BEHAVIORAL_SMOKE_CHECKS`** = `frozenset({'Signed app launches and remains alive', 'Signed artifact Keychain write/read/delete canary passed', 'Signed `


## Functions

### `async build_signed_beta_manifest(tag: str, *, reader: Any | None = None, now: Any | None = None) -> dict[str, Any]`

Derive the normal Beta manifest directly from Codemagic signed-smoke evidence.

### `async build_emergency_beta_manifest(tag: str, *, reader: Any | None = None, now: Any | None = None) -> dict[str, Any]`

Derive a higher emergency candidate while preserving false normal T2 truth.

## Internal functions

### `_smoke_evidence(payload: bytes, *, tag: str, source_sha: str, bundle_id: str, version: str, build: str, require_behavioral_checks: bool = False, expected_artifacts: dict[str, str] | None = None, label: str = 'emergency target') -> None`
