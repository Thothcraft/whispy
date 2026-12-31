# `database.firestore_document_probe`

<small>`database/firestore_document_probe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_document_probe.py)</small>

Collection-level accounting for every Firestore document read.

Cloud Monitoring's ``firestore.googleapis.com/document/read_count`` carries no
collection or caller dimension for server SDKs (``module="__unknown__"``), so a
read-volume regression is visible in the bill but not attributable. This probe
wraps the SDK methods that issue a read RPC. Methods that only delegate
(``Query.get`` → ``Query.stream``, ``Transaction.get`` → ``Client.get_all`` or
``Query.stream``, and the collection/async twins of those) are left alone:
wrapping them would count the same read twice.

Billing assumptions (Cloud Firestore Standard pricing, encoded here, not measured
per call):

* One read per document a lookup or query yields, including a NOT_FOUND lookup.
* A query that yields nothing bills one read. The same floor is applied when the
  caller closes the stream early or the stream raises before the first document.
  A transport failure that never reached Firestore is therefore over-counted by
  one; that is accepted so a dropped stream cannot hide a billed read.
* An ``offset`` is added once per query. Pricing charges one read per skipped
  document. The SDK does not say how many documents actually existed, so the
  configured offset is the count. A short collection over-states that offset.
* Aggregation ``count()`` bills one read per batch of up to 1000 index entries.
  The count value is treated as that entry count (the pricing-page example).
  ``sum()`` / ``avg()`` values are not entry counts; those bill the one-read
  minimum because the SDK does not expose entries read. Query Explain would,
  and turning it on changes the RPC, so it is not enabled.
* Queries with two or more range fields, and kNN vector search, also bill index
  entries the stream does not report. Those reads stay outside this probe.
* ``list_documents`` bills one read per yielded document name (a keys-only
  query), plus the empty-query minimum. ``DocumentReference.collections`` is
  ListCollectionIds: one read per RPC, not per id. ``get_partitions`` is not
  itemized on the pricing page; one read per yielded partition, else the
  one-read minimum. Product code does not call ``get_partitions``.
* Explain is not its own method on google-cloud-firestore 2.20.0. It is the
  ``explain_options`` argument of ``get`` / ``stream``. Explain-only (analyze
  off) yields no documents and bills one read, which the empty floor covers.
  Analyze bills the query itself and is counted from the documents yielded.

The class patch is installed when ``database._client`` is imported, before any
client is constructed. It patches the SDK classes, so every client created in
that process is covered, including a later ``firestore.Client()``. A process
that never imports ``database._client`` is not covered.

Cardinality: collection patterns are an allowlist (anything else is ``other``).
The caller label is ``module:function`` from the first product frame on the
stack. Plumbing frames (this probe, ``database._client``, ``database.helpers``,
``database.read_boundary``, ``utils.other.list_budget``, ``utils.executors``,
and ``google`` / ``asyncio`` / ``threading`` / ``contextlib`` /
``concurrent``) are skipped. The label matches a fixed grammar. At most
``MAX_CALLERS`` distinct values are kept; a later new label is ``other`` and
``omi_firestore_caller_label_overflow_total`` increments, so a full set is
visible instead of a silent collapse. No uid, document id, or query text is a
label. Recording never raises.

**`FIRESTORE_DOCUMENT_READS`** = `Counter('omi_firestore_document_reads_total', 'Firestore document reads by collection pattern, outcome, and request-owne`

**`FIRESTORE_QUERY_OPERATIONS`** = `Counter('omi_firestore_query_operations_total', 'Firestore RunQuery operations by collection pattern and request-owner t`

**`FIRESTORE_BILLED_READS`** = `Counter('omi_firestore_billed_reads_total', 'Billed-equivalent Firestore reads by collection, kind, and request-owner ti`

**`FIRESTORE_BILLED_READS_BY_CALLER`** = `Counter('omi_firestore_billed_reads_by_caller_total', 'Billed-equivalent Firestore reads by collection, kind, and bounde`

**`FIRESTORE_BILLED_READS_BY_ORIGIN`** = `Counter('omi_firestore_billed_reads_by_origin_total', 'Billed-equivalent Firestore reads by bounded route template or jo`

**`FIRESTORE_CALLER_LABEL_OVERFLOW`** = `Counter('omi_firestore_caller_label_overflow_total', 'Firestore read caller labels dropped because the bounded caller se`

**`_AGGREGATION_INDEX_ENTRIES_PER_READ`** = `1000`

**`MAX_CALLERS`** = `1536`

**`_CALLER_RE`** = `re.compile('^[a-z_][a-z0-9_]*(\\.[a-z_][a-z0-9_]*){0,6}:[A-Za-z_][A-Za-z0-9_]{0,60}$')`

**`_PLUMBING_MODULES`** = `frozenset({'database._client', 'database.read_boundary', 'database.helpers', 'database.released_memory_projection', 'uti`

**`_PLUMBING_PREFIXES`** = `('google.', 'concurrent.', 'asyncio.', 'threading.', 'contextlib.')`

**`_PLUMBING_EXACT`** = `frozenset({'asyncio', 'threading', 'contextlib'})`

**`_LEDGER_ENABLED`** = `os.environ.get('FIRESTORE_READ_LEDGER') == '1'`

**`_LEDGER_EPOCH`** = `secrets.token_hex(8)`

**`_LEDGER_SERVICE`** = `_ledger_service_name()`

**`_LEDGER_LOCK`** = `threading.Lock()`

**`_KNOWN_PATTERNS`** = `frozenset({'users', 'users/conversations', 'users/deleted_conversations', 'batch_pipeline_privacy', 'legal_holds', 'lega`

**`_COLLECTION_GROUP_PATTERNS`** = `{key: values[0] for key, values in _group_candidates.items() if len(values) == 1}`

**`_OTHER`** = `'other'`

**`_UNKNOWN`** = `'unknown'`

**`_PROBE_MARK`** = `'_omi_read_probe'`


## class `_ObservedSync` *(internal)*

Iterator whose close() counts even when the caller never pulls a row.

A fresh generator's close() does not run the generator body, so a stream
abandoned before the first document would miss the empty-query read.
Generators also cannot carry ``get_explain_metrics``.

### `__init__(self, inner: Any, on_item: Callable[[Any], None], on_finish: Callable[[], None]) -> None`

### `__iter__(self) -> '_ObservedSync'`

### `__next__(self) -> Any`

### `close(self) -> None`

### `__del__(self) -> None`

**Internal methods**

### `_finish(self) -> None`

## class `_ObservedAsync` *(internal)*

Async twin of ``_ObservedSync``. ``aclose`` counts an unpulled stream.

### `__init__(self, inner: Any, on_item: Callable[[Any], None], on_finish: Callable[[], None]) -> None`

### `__aiter__(self) -> '_ObservedAsync'`

### `async __anext__(self) -> Any`

### `async aclose(self) -> None`

### `__del__(self) -> None`

**Internal methods**

### `_finish(self) -> None`

## Functions

### `collection_pattern(path_parts: Any) -> str`

Reduce a Firestore document path to its collection pattern.

``('users', 'abc123', 'conversations', 'def456')`` -> ``'users/conversations'``.
Document ids sit at the odd indices and are dropped, so no user-derived value
survives into a label. A one-segment collection-group parent such as
``('memory_items',)`` maps to the single known pattern that ends with that
segment; two matches (``photos``) stay ``other``.

### `bound_caller(label: str) -> str`

Accept a ``module:function`` label, or ``other`` once the cap is full.

A well-formed label that does not fit increments the overflow counter.
A label that fails the grammar is ``other`` and does not, so garbage
cannot page the saturation signal.

### `call_site() -> str`

First product frame, as a bounded ``module:function`` label.

Skips this probe, Firestore plumbing wrappers, and runtime frames so the
label names the function that asked for the read.

### `install_document_read_probe() -> None`

Wrap SDK read entry points. Idempotent. ImportError skips the install.

Unit-test harnesses stub the ``google`` namespace, so a missing SDK is not
an error. A wrapper that is already installed is not wrapped again.

## Internal functions

### `_ledger_service_name() -> str`

Name this process on the bill.

An explicit setting wins. Cloud Run injects ``K_SERVICE`` or
``CLOUD_RUN_JOB``. GKE listen and pusher already publish different
``DD_SERVICE`` values, and the co-host gate allows that split, so the
ledger reuses it instead of adding a second name that would have to differ.

### `_ledger_emit_locked(day: str) -> None`

### `_ledger_record(amount: float, kind: str, project: str | None, tier: str = 'unattributed', origin: str = 'unset') -> None`

### `_sdk_project(obj: Any) -> str | None`

Read the project's SDK client field; None means identity was unavailable.

### `_ledger_atexit() -> None`

### `_is_plumbing_module(module: str) -> bool`

### `_record(path_parts: Any, exists: bool, amount: float = 1, *, kind: str | None = None, caller: str | None = None, outcome: str | None = None, sdk_object: Any = None) -> None`

Count billed reads on every counter. Never raises.

### `_record_operation(path_parts: Any) -> None`

Count one RunQuery operation. Never raises.

### `_parent_path(query: Any) -> Any`

### `_offset_of(query: Any) -> int`

### `_counts_as_document(item: Any) -> bool`

### `_snapshot_path(snapshot: Any, fallback: Any) -> Any`

### `_finish_query(path: Any, caller: str, yielded: int, offset: int, query: Any = None) -> None`

### `_copy_explain(wrapper: Any, inner: Any) -> None`

### `_listen_documents(payload: Any) -> int`

### `_aggregation_amount(query: Any, result: Any) -> list[tuple[int, int]]`

Return (matched, billed reads) per aggregation row.

count() uses ceil(value/1000) with a floor of 1. sum/avg bill 1 because the
numeric result is not an index-entry count.

### `_patch(cls: Any, name: str, factory: Callable[[Any], Any]) -> None`

### `_wrap_lookup_get(original: Any) -> Any`

### `_wrap_async_lookup_get(original: Any) -> Any`

### `_wrap_get_all(original: Any) -> Any`

### `_wrap_async_get_all(original: Any) -> Any`

### `_wrap_query_stream(original: Any) -> Any`

### `_wrap_async_query_stream(original: Any) -> Any`

### `_wrap_aggregation_stream(original: Any) -> Any`

### `_wrap_async_aggregation_stream(original: Any) -> Any`

### `_wrap_list_documents(original: Any) -> Any`

### `_wrap_async_list_documents(original: Any) -> Any`

### `_wrap_collections(original: Any) -> Any`

### `_wrap_async_collections(original: Any) -> Any`

### `_wrap_partitions(original: Any) -> Any`

### `_wrap_async_partitions(original: Any) -> Any`

### `_wrap_on_snapshot(original: Any, path_of: Callable[[Any], Any]) -> Any`
