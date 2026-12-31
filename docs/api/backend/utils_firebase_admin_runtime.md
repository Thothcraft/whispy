# `utils.firebase_admin_runtime`

<small>`utils/firebase_admin_runtime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/firebase_admin_runtime.py)</small>

Runtime fences for Firebase Admin in isolated local QA stacks.

**`_AUTH_MUTATORS`** = `frozenset({'create_custom_token', 'create_oidc_provider_config', 'create_saml_provider_config', 'create_session_cookie',`


## Functions

### `firebase_verify_only_enabled(environ: Mapping[str, str] | None = None) -> bool`

### `firebase_verify_only_credential(environ: Mapping[str, str] | None = None) -> Any | None`

Return an anonymous Admin credential for ID-token verification only.

Firebase ID-token verification downloads public certificates and uses the
explicit project ID; it does not need an OAuth access token. Returning
AnonymousCredentials prevents the Admin client from borrowing development
ADC for an Auth mutation.

### `install_firebase_auth_mutation_guard(environ: Mapping[str, str] | None = None, *, auth_module: Any | None = None) -> bool`

Mechanically deny every Firebase Auth mutation in an isolated local stack.

### `install_google_adc_guard(environ: Mapping[str, str] | None = None, *, google_auth_module: Any | None = None) -> bool`

Deny ADC discovery in isolated local backend processes.

The separate loopback Vertex broker deliberately does not set
``OMI_ISOLATED_LOCAL_STACK`` and is therefore the only child that can use the
host's development ADC.
