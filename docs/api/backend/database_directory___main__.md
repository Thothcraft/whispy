# `database.directory.__main__`

<small>`database/directory/__main__.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/directory/__main__.py)</small>

Direct IAM migration operator; never prints connection settings.

Run from backend/: ``python -m database.directory migrate|status`` (``--help`` for usage).
Set ``DIRECTORY_PG_HOST`` to the direct Cloud SQL private IP, never a pooler endpoint;
the connection uses port 5432. Set ``DIRECTORY_PG_DATABASE`` and ``DIRECTORY_PG_USER``
to the target database and migration-owner IAM database user (service account email
without ``.gserviceaccount.com``). Run with that identity's application default
credentials (ADC); the password is a fresh short-lived IAM token. Both commands use
one direct connection, with no pool or fallback. No additional flags or password env vars.

## Functions

### `main() -> None`
