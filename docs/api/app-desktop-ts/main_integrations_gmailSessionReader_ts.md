# `gmailSessionReader.ts`

<small>`main/integrations/gmailSessionReader.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/integrations/gmailSessionReader.ts)</small>

## interface `GmailHttpResponse`

Response shape from the injected HTTP getter. `status: null` means transport error.

## interface `GmailReaderDeps`

## interface `GmailReadOutcome`

## Functions

### `fail(errorClass: GmailFailureClass, detail?: string)`

### `mergeByLatest(emails: GmailSessionEmail[], maxResults: number)`

Dedupe by id (keeping the newest date), sort newest-first, cap at maxResults.
