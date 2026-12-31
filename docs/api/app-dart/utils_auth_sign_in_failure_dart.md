# `sign_in_failure.dart`

<small>`utils/auth/sign_in_failure.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/auth/sign_in_failure.dart)</small>

## class `AppleIdentityTokenMissing implements Exception`

Apple returned a credential without an identity token.

## Functions

### `signInProvider(String provider)`

### `signInFailedProvider(String provider)`

### `signInFailureDetailProvider(String provider)`

### `classifySignInFailure(Object error)`

Closed class for `Sign In Failed`. Raw exception text never leaves this function.

### `classifySignInFailureCode(Object error)`

Closed code for `Sign In Failure Detail`: the Apple or Firebase error code,
never the raw message. Firebase only puts the server reason for
`invalid-credential` in the message, so three known reasons are split out.
