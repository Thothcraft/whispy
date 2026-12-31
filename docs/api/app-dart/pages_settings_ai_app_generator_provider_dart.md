# `ai_app_generator_provider.dart`

<small>`pages/settings/ai_app_generator_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/ai_app_generator_provider.dart)</small>

## enum `GenerationState`

State enum for the AI app generation process

## enum `GenerationStep`

Enum for generation steps (for UI progress)

## class `AiAppGeneratorProvider extends ChangeNotifier`

Provider for the AI App Generator feature

### `setAppProvider(AppProvider provider)`

### `fetchSamplePrompts()`

Fetch AI-generated sample prompts

### `_updateStep(GenerationStep step, String message)`

Helper to update step progress

### `generateApp(String prompt)`

Generate app configuration from a prompt

### `regenerateIcon()`

Regenerate just the icon

### `submitGeneratedApp()`

Submit the generated app to create it
Returns the appId if successful, null otherwise

### `updateName(String name)`

Update generated field

### `updateDescription(String description)`

### `updateCategory(String category)`

### `updateChatPrompt(String prompt)`

### `updateMemoryPrompt(String prompt)`

### `setMakePublic(bool value)`

### `setIsPaid(bool value)`

### `setPrice(double value)`

### `clear()`

Clear all generated data

### `getCategoryDisplayName()`

Get category display name

### `getCapabilityDisplayNames()`

Get capability display names
