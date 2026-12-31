# `payment_issue_row.dart`

<small>`pages/home/widgets/payment_issue_row.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/widgets/payment_issue_row.dart)</small>

## class `PaymentIssueRow extends StatefulWidget`

Home's one row for a declined renewal: a red dot, what happened, and Update.

Shown only while the subscription response carries a payment issue (the plan's Stripe
subscription is past_due or unpaid with an open invoice) and subscription UI is allowed.
Update opens Stripe's billing portal, where the card is changed and the invoice paid; on
return the subscription is fetched again, so a paid invoice removes the row. A declined yearly
renewal also offers Switch to Monthly: the same plan at its monthly price, confirmed in a sheet.

## class `_PaymentIssueRowState extends State<PaymentIssueRow>`

### `build(BuildContext context)`
