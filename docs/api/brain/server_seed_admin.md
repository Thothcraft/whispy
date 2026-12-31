# `server.seed_admin`

<small>`server/seed_admin.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/seed_admin.py)</small>

Seed script to create the default admin user (admin/password).

Run this after database migrations to ensure an admin account exists.

## Functions

### `get_password_hash(password: str) -> str`

Hash a password using bcrypt.

### `main()`

Create admin user if it doesn't exist.
