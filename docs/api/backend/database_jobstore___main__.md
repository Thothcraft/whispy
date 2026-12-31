# `database.jobstore.__main__`

<small>`database/jobstore/__main__.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/__main__.py)</small>

Operator entry against Cloud SQL (IAM auth, private IP).

- ``python -m database.jobstore migrate|status``: schema migrations; prints versions only.
- ``python -m database.jobstore backfill <namespace> [--apply] [--tables a,b]``: the A6 backfill (staging only
  until A6 proper). The default is a dry run (census only); ``--apply`` copies missing and differing documents.
  Prints one JSON object of per-table counts; never a key, id or value.

Environment: ``JOBSTORE_PG_HOST`` (private IP), ``JOBSTORE_PG_DATABASE``, ``JOBSTORE_PG_USER`` (IAM database
user). Backfill also needs the batch worker's Firestore settings (``OMI_ENV_STAGE`` matching the namespace,
``OMI_DEPLOYMENT=staging``, ``FIRESTORE_DATABASE_ID=staging``). Never prints a DSN or token. Run it as a Cloud Run
job with direct VPC egress.

## Functions

### `backfill_main(argv: list[str]) -> int`

### `main(argv: list[str]) -> int`

## Internal functions

### `_pg_target() -> tuple[str, str, str]`
