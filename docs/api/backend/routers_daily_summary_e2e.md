# `routers.daily_summary_e2e`

<small>`routers/daily_summary_e2e.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/daily_summary_e2e.py)</small>

Local/offline-only daily-summary fixture for the desktop memory-review flow.

The desktop's "Things I learned today" review rows are rendered only from a
daily summary's ``memories_learned``, and the only producer of that record is
the scheduled nightly job: it needs a day of conversations and a model call, so
a hermetic bundle can never reach one. That left the whole review card —
projection, row state machine, and the three mutations — unreachable from an
E2E flow, which is why ``memory-review.yaml`` did not exist.

This writes the record the job would have written, and nothing else. It does
**not** create memories: the flow creates those through the production
``POST /v3/memories`` so the ids it hands over address real rows that
``/v3/memories/{id}/review`` and ``PATCH /v3/memories/{id}`` really mutate. A
fixture that minted its own memory rows would prove the card can render and
prove nothing about whether a vote lands.

Local/offline only, by the same stage boundary as the Chat-first E2E fixture:
the router is not registered elsewhere, and the handler repeats the check.

**`MAX_FIXTURE_MEMORIES`** = `8`

**`MAX_FIXTURE_CONTENT_CHARS`** = `400`


## class `DailySummaryFixtureMemory(BaseModel)`

- **`memory_id`** = `str`
- **`content`** = `str`
- **`category`** = `str`

## class `DailySummaryFixtureRequest(BaseModel)`

- **`memories`** = `List[DailySummaryFixtureMemory]`
- **`date`** = `Optional[str]`
- **`headline`** = `str`
- **`overview`** = `str`

## class `DailySummaryFixtureResponse(BaseModel)`

- **`status`** = `str`
- **`summary_id`** = `str`
- **`date`** = `str`
- **`memories_learned`** = `int`

## Functions

### `seed_daily_summary_fixture(request: DailySummaryFixtureRequest, uid: str = Depends(auth.get_current_user_uid)) -> DailySummaryFixtureResponse`

`@router.post('/seed', response_model=DailySummaryFixtureResponse)`

## Internal functions

### `_require_local_harness() -> None`

### `_resolved_date(raw: Optional[str]) -> str`

### `_learned_refs(memories: List[DailySummaryFixtureMemory]) -> List[LearnedMemoryRef]`

Type the entries through the model production writes, so the two cannot drift.

A blank id or blank content is rejected rather than trimmed away: the flow
asserts row identity, and a row whose ✓ / ✗ / Fix addresses no memory would
make the fixture look richer than it is.
