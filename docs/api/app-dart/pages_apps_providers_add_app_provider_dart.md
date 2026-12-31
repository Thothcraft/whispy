# `add_app_provider.dart`

<small>`pages/apps/providers/add_app_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/providers/add_app_provider.dart)</small>

## class `AddAppProvider extends ChangeNotifier`

### `setAppProvider(AppProvider provider)`

### `setIsLoading(bool loading)`

### `setIsPaid(bool paid)`

### `setIsUpdating(bool updating)`

### `setIsSubmitting(bool submitting)`

### `prepareUpdate(App app)`

### `clear()`

### `_ensureChangeListeners()`

### `addSpecificAction(String actionTypeId)`

### `removeActionByType(String actionTypeId)`

### `getActionTypes()`

### `getActionTypeById(String id)`

### `setPaymentPlan(String? plan)`

### `getPaymentPlans()`

### `getCategories()`

### `mapCategoryIdToName(String? id)`

### `mapTriggerEventIdToName(String? id)`

### `mapPaymentPlanIdToName(String? id)`

### `getAppCapabilities()`

### `hasDataChanged(App app, String category)`

### `checkValidity()`

### `isFormValid()`

### `validateForm()`

### `updateApp()`

### `setIsRefreshingManifest(bool value)`

### `refreshManifest()`

### `submitApp()`

### `pickImage()`

### `pickThumbnail()`

### `setIsUploadingThumbnail(bool uploading)`

### `removeThumbnail(int index)`

### `updateImage()`

### `addOrRemoveCapability(AppCapability capability)`

### `isCapabilitySelected(AppCapability capability)`

### `addOrRemoveScope(NotificationScope scope)`

### `isScopesSelected(NotificationScope scope)`

### `isCapabilitySelectedById(String capability)`

### `getTriggerEvents()`

### `getNotificationScopes()`

### `capabilitySelected()`

### `setTriggerEvent(String? event)`

### `setTermsAgreed(bool? agreed)`

### `setIsPrivate(bool? value)`

### `setAppCategory(String? category)`

### `generateDescription()`

### `setIsGenratingDescription(bool genrating)`

### `loadApiKeys(String appId)`

### `createApiKey(String appId)`

### `deleteApiKey(String appId, String keyId)`
