# `utils.log_sanitizer`

<small>`utils/log_sanitizer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/log_sanitizer.py)</small>

Log sanitization utilities.

Masks sensitive tokens and PII in log output while preserving enough context
for debugging.

- Token-like strings (8+ chars with digits): partially masked (first 4 + last 4 visible)
- Email addresses: local part masked, domain preserved (j***n@example.com)

Usage:
    from utils.log_sanitizer import sanitize, sanitize_pii

    logger.error(f"Token exchange failed: {sanitize(response.text)}")
    logger.info(f"Found contact: {sanitize_pii(name)} -> {sanitize_pii(email)}")

**`_EMAIL_PATTERN`** = `re.compile('(?<![A-Za-z0-9._%+\\-])[A-Za-z0-9._%+\\-]++@(?:[A-Za-z0-9\\-]++\\.)+[A-Za-z]{2,}(?![A-Za-z0-9\\-])')`

**`_TOKEN_CHARS`** = `re.compile('[A-Za-z0-9+/_\\-]{8,}')`

**`_PROVIDER_DIAGNOSTIC_PHRASES`** = `('organization_balance_exhausted', 'organization_monthly_budget_exhausted', 'project_monthly_budget_exhausted', 'invalid`

**`_PROVIDER_CODE_KEYS`** = `('error_code', 'status_code', 'code')`

**`_PROVIDER_RESPONSE_CODE_KEYS`** = `('status_code', 'code', 'status')`

**`_PROVIDER_DIAGNOSTIC_KEYS`** = `('message', 'error_message', 'error', 'description')`

**`_PROVIDER_ERROR_MAX_LENGTH`** = `160`

**`_PROVIDER_TEXT_SCAN_LENGTH`** = `2000`

**`_PROVIDER_EXCEPTION_TYPE_NAMES`** = `frozenset({'RuntimeError', 'ValueError', 'TypeError', 'KeyError', 'IndexError', 'AssertionError', 'TimeoutError', 'OSErr`


## class `_ValidationErrorLike(Protocol)` *(internal)*

### `errors(self, *, include_input: bool = True) -> Sequence[Mapping[str, object]]`

## Functions

### `hash_log_identifier(value: object) -> str`

Bounded correlation for opaque IDs without exposing their private text.

### `sanitize(value: object) -> str`

Mask token-like strings and emails while keeping enough for search.

Tokens:
- Pure-alpha strings (no digits) are kept as-is (JSON keys, error codes).
- Strings 8-12 chars with digits: first 3 + *** + last 3.
- Strings 13+ chars with digits: first 4 + *** + last 4.

Emails:
- Local part masked: john.doe@example.com -> j***e@example.com

Preserves structure (JSON keys, punctuation, short values) so the log
is still useful for debugging.

### `sanitize_validation_error(error: _ValidationErrorLike) -> str`

Return validation diagnostics without logging raw input values.

Pydantic's default ``ValidationError.__str__`` includes ``input_value``;
for LLM/user-derived payloads that can expose private text. Keep only the
structural fields needed to debug malformed payloads.

### `sanitize_provider_error(value: object, *, code: object = None) -> str`

Return a bounded diagnostic for a provider error without echoing raw text.

Provider and user payloads can carry secrets, paths, or transcript text even
when purely alphabetic, so nothing from ``value`` is copied to the output.
Only a canonical diagnostic phrase matched against the provider text, a
validated numeric status code, and a closed-set exception type name are
emitted; anything else is redacted.

### `sanitize_pii(value: object) -> str`

Mask a known PII value (name, email, user text).

Use this instead of sanitize() when the value is KNOWN to be personal data.
Always masks regardless of content (unlike sanitize() which skips pure-alpha words).

- Emails: local part masked, domain preserved.
- Short values (<=4 chars): replaced with ***
- Medium values (5-8 chars): first 1 + *** + last 1
- Long values (9+ chars): first 2 + *** + last 2

## Internal functions

### `_provider_code(candidate: object) -> str`

Return a bounded numeric provider status, or '' when unusable.

### `_provider_field(value: object, key: str) -> object`

### `_provider_code_candidate(value: object) -> object`

### `_provider_diagnostic_text(value: object) -> str`

### `_provider_normalized_text(text: str) -> str`

### `_mask_email(match: re.Match[str]) -> str`

Mask email local part, keep domain: john.doe@example.com -> j***e@example.com.

### `_mask_token(match: re.Match[str]) -> str`

Replace the middle of a long token-like string with ***.

Only masks strings that contain at least one digit or base64 special char (+/).
Pure-alpha strings like 'access_token' or 'exchange' are left intact.
