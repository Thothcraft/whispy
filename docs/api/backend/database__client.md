# `database._client`

<small>`database/_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/_client.py)</small>

**`_EXPIRED_TRANSACTION_MARKER`** = `'transaction has expired'`

**`_DOCUMENT_SIZE_LIMIT_MARKER`** = `'exceeds the maximum allowed size'`

**`_PERMANENT_WRITE_CODE_MARKERS`** = `(_DOCUMENT_SIZE_LIMIT_MARKER, 'the request must be modified', 'permission denied', 'caller does not have permission', 'f`

**`_SDK_COMMIT_EXHAUSTED_PREFIX`** = `'failed to commit transaction'`

**`_RETRYABLE_FIRESTORE_REASONS`** = `frozenset({'expired_transaction', 'contention', 'deadline_exceeded', 'unavailable', 'resource_exhausted'})`

**`_ERROR_DOCUMENT_PATH`** = `re.compile('/documents/([^\'\\"\\s]+)')`

**`FIRESTORE_DOCUMENT_KINDS`** = `frozenset({'conversation', 'sync_day_index', 'sync_recent', 'donor', 'other', 'none'})`


## class `_LazyFirestoreClient` *(internal)*

### `__getattr__(self, name: str) -> Any`

## class `_LazyDataPlaneFirestoreClient` *(internal)*

### `__getattr__(self, name: str) -> Any`

## Functions

### `get_firestore_client() -> Any`

### `get_customer_firestore_client() -> Any`

### `get_pinned_data_plane_firestore_client(project: str) -> Any`

Use an explicit customer project without retargeting legacy client seams.

### `get_data_plane_firestore_client() -> Any`

### `is_expired_transaction_error(error: BaseException) -> bool`

True when Firestore has retired the transaction id mid-flight.

A commit reports that as ``InvalidArgument`` 400. A streaming read
(``BatchGetDocuments`` / ``RunQuery``) reports the same retirement as
``Aborted`` 409, raised from ``google.api_core.grpc_helpers``. The SDK
retries ``Aborted`` only when ``_commit`` raises it, and that retry reuses
the dead id, so the read-path ``Aborted`` has to be recognized here.

### `is_document_size_limit_error(error: BaseException) -> bool`

True for the Firestore 400 rejecting a write that would exceed the 1 MiB document ceiling.

Unlike contention or an expired transaction, this is permanent: retrying the
same growing write can never succeed, so callers must take a different path
rather than loop.

### `is_permanent_firestore_write_rejection(error: BaseException) -> bool`

True when Firestore refused the write itself, not this attempt at it.

The document-size 400 is the volume case, but the same permanence holds for
a permission-denied row and for failed-precondition policy refusals: no
retry of the same write can succeed, so callers must move the payload to
storage that still accepts it (or a different row) instead of looping.
Transient classes — contention (``Aborted``), an expired transaction id,
availability faults — return False; callers keep their retry.

### `firestore_failure_reason(error: BaseException) -> str`

Bounded, loggable token for why a Firestore call failed; never the message itself.

Firestore error text names the rejected document by path, which carries the
uid, so callers log this token (and ``firestore_document_kind``) instead.
``document_size_limit`` is permanent; ``expired_transaction``,
``contention``, ``deadline_exceeded``, ``unavailable``, and
``resource_exhausted`` are transient and succeed on a later attempt.
``resource_exhausted`` is retried only by the ``transient=True`` path.

### `is_retryable_firestore_transaction_error(error: BaseException) -> bool`

True when a new transaction can succeed and the write itself is not refused.

Composes ``firestore_failure_reason`` and ``is_permanent_firestore_write_rejection``.
Expired transaction ids, contention (including the SDK's exhausted-commit
wrapper), ``DeadlineExceeded``, ``ServiceUnavailable``, and
``ResourceExhausted`` are retryable. Any other ``InvalidArgument`` is not.
The cause chain is walked because the SDK wraps a spent ``Aborted`` retry
in ``ValueError``. Callers that do not pass ``transient=True`` do not use
this predicate.

### `firestore_error_document_path(error: BaseException) -> tuple[str, ...] | None`

The relative document path a Firestore ``InvalidArgument`` names, or ``None``.

For in-process decisions only. The segments contain uids and document ids,
so callers must never log them; log ``firestore_document_kind`` instead.

### `firestore_document_kind(error: BaseException) -> str`

Bounded token for the document a Firestore ``InvalidArgument`` names.

Derived from the collection segments only (plus the fixed ``recent`` index
name), never from ids: ``conversation``, ``sync_day_index``, ``sync_recent``,
``other`` for any other document, and ``none`` when the error is not an
``InvalidArgument`` or names no document. ``donor`` is a refinement only the
sync assignment boundary can make, because it alone knows which
conversation was the write's canonical.

### `in_transaction_body() -> bool`

### `transaction_body() -> Iterator[None]`

`@contextmanager`

### `run_transactional(client: Any, transactional_callable: Any, *args: Any, attempts: int = 3, initial_transaction: Any = None, transient: bool = False, sleep: Callable[[float], None] | None = None, random_value: Callable[[], float] | None = None, outcome: dict[str, str] | None = None, **kwargs: Any) -> Any`

Run a ``@firestore.transactional`` callable, restarting it on an expired transaction.

``_Transactional.__call__`` retries contention by replaying the *same* transaction id,
which is exactly what cannot work once Firestore has retired that id. The commit comes
back ``400 The referenced transaction has expired or is no longer valid``; a streaming
read comes back ``409`` ``Aborted`` with the same message, and the SDK does not retry
that read. Nothing was written. Recovery requires a brand-new transaction and belongs
to this boundary rather than to every caller — callers that own a live WebSocket
session have no way to distinguish it from a real write failure.
``initial_transaction`` lets an outer contention budget own the first transaction;
expiry still replaces it with a new transaction under the existing attempt limit.
A nested contention budget that owns the attempts too passes ``attempts=1``:
the expiry restart then happens as one bounded outer retry instead of
inner restarts, so a single budget bounds the whole chain count.

``transient=True`` is the idempotent-caller opt-in. It also restarts on contention,
``DeadlineExceeded``, ``ServiceUnavailable``, and ``ResourceExhausted``, with
equal-jitter backoff between fresh transactions. A deadline or a throttle at
commit can be ambiguous, so the callable must re-read and refuse a second
increment. Backoff runs in this helper, after the callable has returned, so a
lock held only inside the callable is not held during the sleep. The default
path still retries only an expired transaction id, now with the same
equal-jitter backoff so an inner restart does not land inside the same
contention spike that retired the previous id.
``outcome`` receives ``retried_ok`` or ``exhausted`` when set.

### `delete_collection_recursive(collection_ref: Any, *, client: Any, batch_size: int = 450) -> None`

Delete every document under a collection, descending into nested subcollections first.

Firestore does not cascade: deleting a document leaves its subcollections in
place as data no query can reach (the parent no longer exists, so it is not
returned by a collection query either). Any caller that deletes a parent
document must purge its children through this helper.

### `get_users_uid() -> list[str]`

## Internal functions

### `_run_query_retry(transport: Any) -> Any`

The RunQuery retry policy, resolved from wherever the transport exposes it.

``transport.run_query`` is the RAW gRPC stub (``_UnaryStreamMultiCallable``); the
policy lives on the wrapped method the transport built for it.

### `_retry_query_after_exception(self: Any, exc: BaseException, retry: Any, transaction: Any) -> bool`

Decide whether a query stream resumes after a retryable error.

Replaces ``Query._retry_query_after_exception``, which reads the retry policy off
``transport.run_query`` — the raw stub, which carries no ``_retry``. Every
mid-stream ``ServiceUnavailable``/``DeadlineExceeded`` therefore died with
``AttributeError: '_UnaryStreamMultiCallable' object has no attribute '_retry'``
instead of resuming, surfacing as a 500 on any read that streams a collection.

### `_install_query_stream_retry_compat() -> None`

Bind the replacement onto the SDK's Query class.

``firestore_v1.query`` and ``gapic_v1`` are imported here, not at module scope:
both pull in ``google.auth``, which unit-test harnesses that stub the ``google``
namespace package (``testing.import_isolation.stub_modules``) cannot resolve.
Under those stubs there is no real Query to patch, so skipping is correct.

### `_install_document_read_probe() -> None`

Count every Firestore read on the SDK classes, for every client in-process.

The patch is on the classes, not on one instance, so a later ``firestore.Client()``
or ``AsyncClient()`` in this process is covered. A process that never imports
this module does not install it. Same lazy-import discipline as the query retry
shim above: the probe wraps SDK classes that do not exist under the unit-test
import stubs.

### `_install_document_write_probe() -> None`

Count every committed Firestore write by collection, caller and origin.

Installed before the commit-boundary patches below, so the transport wrapper
sees each request as sent, including the writes those patches append.

### `_install_memory_change_heads() -> None`

### `_install_batch_privacy_write_fence() -> None`

### `_firestore_database_id(project: str | None = None) -> str | None`

Reject named database overrides outside the emulator, except staging's own DB.

The staging deployment (contract (i)) reads and writes the named database
``staging`` in ``based-hardware-dev``. That is allowed only when
``OMI_DEPLOYMENT=staging`` and the client's project is ``based-hardware-dev``;
the staging isolation fence runs first, so a staging process pointed at prod
never gets this far.

### `_client_kwargs(credentials: Any, project: str) -> dict[str, Any]`

Client kwargs for a pinned project; ``None`` credentials mean the runtime identity (ADC).

### `_build_firestore_client() -> Any`

### `_build_customer_firestore_client() -> Any`

Identity, subscription, and usage — production customer project.

Compute-local state (``agentVm``, GCE) keeps using ``get_firestore_client()``
so development Cloud Run ADC can stay on ``based-hardware-dev``.

### `_build_data_plane_firestore_client() -> Any`

The customer data plane for services whose compute project differs from it.

Some deployments (desktop-backend in dev) run their compute on one GCP
project via bare ADC (``GOOGLE_CLOUD_PROJECT``) while the user's actual
Firestore data — the memory ledger, retained proactivity history, screen-activity
sync — lives in a different project (see ``backend/deploy/runtime_env``'s
``data_plane_project``). ``OMI_FIRESTORE_DATA_PLANE_PROJECT`` names that
project explicitly so ADC can be pinned to it instead of silently
resolving to the compute project's empty Firestore.

Compute-local state (``agentVm``, GCE) must keep using
``get_firestore_client()`` directly rather than this seam.

### `_build_pinned_data_plane_firestore_client(data_plane_project: str) -> Any`

### `_pinned_data_plane_firestore_client(project: str) -> Any`

`@lru_cache(maxsize=1)`
