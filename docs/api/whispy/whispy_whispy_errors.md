# `whispy.whispy.errors`

<small>`whispy/whispy/errors.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/errors.py)</small>

Whispy error hierarchy.

## class `WhispyError(Exception)`

Base error for all whispy failures.

## class `AuthError(WhispyError)`

Authentication/authorization failure (401).

## class `EntitlementError(WhispyError)`

Plan/scope does not permit the operation (403).

## class `NotFoundError(WhispyError)`

Resource does not exist (404).

## class `APIError(WhispyError)`

General API/transport failure.

### `__init__(self, message: str, status_code: int = 0, detail: str = '')`

## class `SourceError(WhispyError)`

Base class for observation-source resolution failures.

## class `SourceNotFoundError(SourceError, KeyError)`

No source matches the requested id/name/modality (404-ish).

### `__init__(self, key: str, available = None)`

## class `AmbiguousSourceError(SourceError, KeyError)`

A modality/name matched more than one source; a stable id is required.

### `__init__(self, key: str, candidates = None)`

## class `SourceUnavailableError(SourceError)`

The source exists but cannot be opened right now (offline, busy).
