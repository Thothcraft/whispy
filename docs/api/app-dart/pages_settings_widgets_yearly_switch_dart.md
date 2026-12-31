# `yearly_switch.dart`

<small>`pages/settings/widgets/yearly_switch.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/yearly_switch.dart)</small>

## enum `YearlySwitchSurface`

Monthly to yearly on the same plan, at the plan's yearly price (backend `utils/yearly_switch.py`).
Offered in Plans & Billing. The confirm sheet shows Stripe's preview: what is charged today, the
plan and the renewal date.

## class `YearlySwitchSheet extends StatefulWidget`

The confirm step. Loads Stripe's preview, then switches at the previewed proration date for the
previewed amount only, so the charge is the one on screen. A declined card changes nothing: the
reader stays on monthly. After any failure the next tap re-previews before it charges.

## class `_YearlySwitchSheetState extends State<YearlySwitchSheet>`

### `initState()`

### `_load()`

### `setState(()`

### `_switch()`

### `build(BuildContext context)`

### `_content(BuildContext context)`

## enum `_Outcome`

What a switch attempt did: [unknown] when neither the response nor a re-read of Stripe says.

## class `PlanSwitchFactRow extends StatelessWidget`

One line of a plan-switch preview: what it is on the left, its value on the right, aligned with
the title. Shared by the yearly and monthly switch sheets.

### `build(BuildContext context)`

## class `YearlySwitchRow extends StatelessWidget`

The offer row: an icon tile, the saving and one quiet line, like a Home conversation row.

### `build(BuildContext context)`

## class `YearlySwitchPlansRow extends StatefulWidget`

Plans & Billing: "Switch to yearly · Save $89.97 a year" for an eligible monthly subscriber.

## class `_YearlySwitchPlansRowState extends State<YearlySwitchPlansRow>`

### `_load(String candidate)`

### `_open()`

### `build(BuildContext context)`

## Functions

### `yearlySwitchCandidate(UsageProvider? provider)`

A paid, renewing Stripe subscription the offer could apply to; null hides every entry point
(also when no [UsageProvider] is in scope).
