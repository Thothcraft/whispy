# `jwt_expiry.dart`

<small>`utils/jwt_expiry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/jwt_expiry.dart)</small>

## Functions

### `jwtExpiry(String token)`

Reads `exp` out of a JWT, or null when the token cannot be read.

The token carries its own expiry, so a second copy of it kept beside the
token can only ever drift: a stored expiry that advances while the stored
token does not leaves the client certain a dead credential is fresh.
