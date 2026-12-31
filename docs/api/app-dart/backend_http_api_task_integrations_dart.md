# `task_integrations.dart`

<small>`backend/http/api/task_integrations.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/task_integrations.dart)</small>

## class `TaskIntegrationsResponse`

Response model for task integrations

## Functions

### `setDefaultTaskIntegration(String appKey)`

Set the user's default task integration app

### `saveTaskIntegration(String appKey, Map<String, dynamic> details)`

Save task integration connection details

### `deleteTaskIntegration(String appKey)`

Delete task integration connection

### `getOAuthUrl(String appKey)`

Get OAuth URL for a task integration

### `getAsanaWorkspaces()`

Get Asana workspaces

### `getAsanaProjects(String workspaceGid)`

Get Asana projects

### `getClickUpTeams()`

Get ClickUp teams

### `getClickUpSpaces(String teamId)`

Get ClickUp spaces

### `getClickUpLists(String spaceId)`

Get ClickUp lists
