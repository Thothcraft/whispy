# `template_creation_outcome.dart`

<small>`pages/conversation_detail/widgets/template_creation_outcome.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/template_creation_outcome.dart)</small>

## enum `TemplateCreationOutcome`

Terminal outcomes of the quick-template creation flow, classified by whether
the user should see a success or an error message.

10074/#10100: a template that was created on the server but whose install
did not stick must be surfaced as an error — never reported as a successful
install. The sheet derives its snackbar polarity from
[templateCreationOutcomeIsError] so that regression cannot be silently
reintroduced (it is the one place this decision lives, and it is tested).

## Functions

### `templateCreationOutcomeIsError(TemplateCreationOutcome outcome)`

Whether [outcome] must be shown to the user as an error rather than success.
