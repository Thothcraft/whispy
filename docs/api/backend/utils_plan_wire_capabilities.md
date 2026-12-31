# `utils.plan_wire_capabilities`

<small>`utils/plan_wire_capabilities.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/plan_wire_capabilities.py)</small>

Decoder capability selects labels only; it never selects entitlements.

X-Omi-Plan-Identity: 1 declares the six catalog IDs and lossless unknown-plan
handling without inferring paid access. Missing capabilities use release floors.

**`MIN_MOBILE_VERSION`** = `os.getenv('PLUS_UNLIMITED_V2_MIN_MOBILE_VERSION', '99.0.0')`

**`MIN_MACOS_VERSION`** = `os.getenv('PLUS_UNLIMITED_V2_MIN_DESKTOP_VERSION', '0.12.197')`

**`MIN_WINDOWS_VERSION`** = `os.getenv('PLUS_UNLIMITED_V2_MIN_WINDOWS_VERSION', '99.0.0')`


## Functions

### `understands_plan_identity(platform: Optional[str], app_version: Optional[str], identity_version: Optional[str], compare_versions: Callable[[str, str], int]) -> bool`
