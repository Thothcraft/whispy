# `gmail_service.dart`

<small>`services/integrations/gmail_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/integrations/gmail_service.dart)</small>

## class `GmailService extends BaseIntegrationService`

Gmail rides the same Google OAuth grant as Google Calendar, so it starts the
`google_calendar` OAuth flow but tracks its own connection status — the grant
only counts as connected for Gmail once the Gmail scope was approved.
