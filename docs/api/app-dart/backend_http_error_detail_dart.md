# `error_detail.dart`

<small>`backend/http/error_detail.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/error_detail.dart)</small>

## Functions

### `errorDetailMessage(String body)`

Human-readable reason out of a FastAPI error body, or null when the body
carries none.

``detail`` is deliberately untyped on the wire: most endpoints answer with a
plain string, but some answer with a map, such as the phone-call quota error
(see ``check_call_access`` in ``backend/utils/phone_calls.py``). Reading it as
a string crashes on that map, so both shapes are handled here once. A list
(request validation errors) carries no reason a person can act on.
