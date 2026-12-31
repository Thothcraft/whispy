# `utils.trial_reminder`

<small>`utils/trial_reminder.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/trial_reminder.py)</small>

Trial-ending reminder and checkout trial terms.

Readers who start a free trial are charged the full plan price when it ends. Support saw
customers surprised by that first charge, and the in-app trial offer promises a reminder
before anything is charged. Stripe sends `customer.subscription.trial_will_end` three days
before a trial ends; this module decides whether that event earns a reminder push and
what it says. Pure functions over Stripe dicts, so the webhook stays thin.

**`TRIAL_ENDING_NOTIFICATION_TITLE`** = `'Your Omi Pro free trial ends soon'`


## Functions

### `recurring_terms(amount_minor: int, currency: str, interval: str) -> str`

`US$269.91 a year` / `US$29.99 a month`.

### `trial_ending_reminder_body(uid: str, subscription: Mapping[str, Any], now: int) -> Optional[str]`

Push body for a trial that will convert to a paid charge, or None when no reminder applies.

No reminder when the trial is already set to cancel, belongs to another account, has a
discount (an included-year code makes the next charge something other than the list price),
or is not a paid Omi plan.

### `checkout_trial_terms(trial_days: int, amount_minor: Optional[int], currency: str, interval: Optional[str]) -> str`

The line shown above Stripe Checkout's button for a free-trial session.

## Internal functions

### `_when(trial_end: int, now: int) -> str`
