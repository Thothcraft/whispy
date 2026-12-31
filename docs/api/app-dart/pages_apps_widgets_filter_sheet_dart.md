# `filter_sheet.dart`

<small>`pages/apps/widgets/filter_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/widgets/filter_sheet.dart)</small>

## class `FilterBottomSheet extends StatelessWidget`

The app store's filter sheet: authorship, rating, category, sort and capability filters, with
Reset and Apply at the bottom.

Present it with [FilterBottomSheet.show]; the sheet shell owns the handle, title and close X.

### `show(BuildContext context)`

### `build(BuildContext context)`

### `_buildSectionTitle(String title)`

### `_buildRatingSelector(AppProvider provider)`

### `_buildAuthorshipChip(BuildContext context, AppProvider provider)`

### `_buildCategoryChips(BuildContext context, AppProvider provider)`

### `_buildSortOptions(BuildContext context, AppProvider provider)`

### `_buildCapabilities(BuildContext context, AppProvider provider)`
