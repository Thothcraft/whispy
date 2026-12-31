# `dev_api_key_list_item.dart`

<small>`pages/settings/widgets/dev_api_key_list_item.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/dev_api_key_list_item.dart)</small>

## class `DevApiKeyListItem extends StatelessWidget`

One developer API key: name, prefix and creation date, its scopes, and Revoke.

A row inside the Developer API group (the group draws the card and the separators).

### `_buildScopeChips(BuildContext context, List<String>? scopes)`

### `_buildChip(String label)`

### `build(BuildContext context)`

### `_confirmRevoke(BuildContext context)`

Revoking a key cannot be undone, so it is confirmed every time (docs/ux-contract.md §4).
