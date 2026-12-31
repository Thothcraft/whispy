# `share_to_contacts_sheet.dart`

<small>`pages/conversation_detail/widgets/share_to_contacts_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/share_to_contacts_sheet.dart)</small>

## class `ShareableContact`

Contact with phone number for sharing

## class `ShareToContactsBottomSheet extends StatefulWidget`

Bottom sheet for selecting contacts and sharing conversation via native SMS

## class `_ShareToContactsBottomSheetState extends State<ShareToContactsBottomSheet>`

### `initState()`

### `dispose()`

### `_loadContacts()`

### `setState(()`

### `_cleanPhoneNumber(String phone)`

Clean phone number for SMS URI (remove spaces, dashes, etc.)

### `_filterContacts(String query)`

### `_toggleContactSelection(ShareableContact contact)`

### `_openNativeSms()`

### `build(BuildContext context)`

### `_buildContactsList(ScrollController? scrollController)`

### `_buildContactTile(ShareableContact contact)`

## Functions

### `showShareToContactsBottomSheet(BuildContext context, ServerConversation conversation)`

Show the share to contacts bottom sheet
