# `utils.screen_frames.approval`

<small>`utils/screen_frames/approval.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/approval.py)</small>

Approval minting and verification — the boundary in front of the writer.

Structured behind one `ScreenFrameSigner` interface so switching from HMAC to
Cloud KMS is a config change (set `SCREEN_FRAME_KMS_KEY`), not a rewrite
(contract §5). The approval object this module produces is a compact,
signed, base64url token; `ScreenFrameApprovalClaims` itself never appears in
any response model and never leaves the process.

**`_HMAC_ALG`** = `'HS256-screen-frame'`

**`_KMS_ALG`** = `'KMS-EC256-screen-frame'`

**`APPROVAL_MAX_TTL_SECONDS`** = `600`

**`_CLOCK_SKEW_SLACK_SECONDS`** = `30`


## class `ApprovalSignatureError(Exception)`

The approval token is missing, malformed, expired, or fails signature verification.

The writer (utils/screen_frames/writer.py) treats any of these as an
unusable approval — it must never write bytes when this is raised.

## class `ScreenFrameSigner(Protocol)`

Decorators: `runtime_checkable`

- **`alg`** = `str`

### `sign(self, signing_input: bytes) -> bytes`

### `verify(self, signing_input: bytes, signature: bytes) -> bool`

## class `HmacSigner`

HMAC-SHA256 signer — the default, used whenever SCREEN_FRAME_KMS_KEY is unset.

- **`alg`** = `_HMAC_ALG`

### `__init__(self, secret: str)`

### `sign(self, signing_input: bytes) -> bytes`

### `verify(self, signing_input: bytes, signature: bytes) -> bool`

## class `KmsSigner`

Cloud KMS asymmetric-signing backend (EC_SIGN_P256_SHA256), used when
SCREEN_FRAME_KMS_KEY is set.

DEPLOY PREREQUISITE (contract §5): the writer must run under a separate
service account with write access to BUCKET_SCREEN_FRAMES only, granted
only to that writer identity — distinct from whatever identity mints
approvals. This class does not and cannot provision that IAM split; it
is infrastructure that must exist before this signer is used for real
traffic, not something this PR can create.

UNTESTED in this change: the `google-cloud-kms` client library is not
installed in the environment this was built in (no package, no
credentials). The HMAC-vs-KMS *dispatch* (`get_signer()` picking this
class when the env var is set) is unit-tested with the KMS client
mocked; the actual sign/verify RPCs against a real Cloud KMS key are
not exercised anywhere in this test suite.

- **`alg`** = `_KMS_ALG`

### `__init__(self, key_resource_name: str)`

### `sign(self, signing_input: bytes) -> bytes`

### `verify(self, signing_input: bytes, signature: bytes) -> bool`

**Internal methods**

### `_get_client(self)`

### `_get_public_key_pem(self) -> str`

## Functions

### `get_signer() -> ScreenFrameSigner`

### `reset_signer_cache() -> None`

Test-only: force the next get_signer() call to rebuild from current env.

### `mint_approval(claims: ScreenFrameApprovalClaims, *, signer: ScreenFrameSigner | None = None) -> str`

Sign an already-built claims object into a compact approval token.

### `verify_approval(token: str, *, signer: ScreenFrameSigner | None = None) -> ScreenFrameApprovalClaims`

Verify signature, structure, and expiry. Does NOT check jti consumption —
that is the writer's job (atomic Redis SETNX), kept out of this pure
verification step so it can be unit-tested without Redis.

### `build_approval_claims(*, uid: str, purpose: str, subject_id: str, canonical_sha256: str, model: str, policy_version: str, prompt_version: str, retention: str, judgement: ScreenFrameJudgement) -> ScreenFrameApprovalClaims`

Build claims for an approved_clean judgement. Refuses anything else.

This is the enforcement point for "only approved_clean may mint an
approval" (contract §4) — it is not merely documented, it is the only
code path that constructs a ScreenFrameApprovalClaims object.

## Internal functions

### `_build_signer() -> ScreenFrameSigner`

### `_b64url_encode(data: bytes) -> str`

### `_b64url_decode(data: str) -> bytes`

### `_canonical_json(value: object) -> bytes`
