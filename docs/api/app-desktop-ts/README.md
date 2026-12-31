# Windows/Linux desktop (Electron) — API reference

The Electron client under `desktop/windows/src/`.

## Architecture overview

The Windows/Linux desktop client is an Electron + React + TypeScript app built
with electron-vite. One codebase ships both platforms.

Layout under `src/`:

- **`main/`** — the Electron main process: window management (including the
  top-edge companion bar), tray, auto-updater, permissions, OCR/native helper
  orchestration.
- **`renderer/`** — the React UI.
- **`preload/`** — the context-isolated bridge surface.
- **`shared/`** — types and logic common to main and renderer.

Notable design docs in the repo: `docs/bar-gotchas.md` (the companion bar's
non-obvious pathologies), `docs/conversation-sync.md` (offline-retry outbox),
`docs/multi-worktree-dev.md`.

**742 modules · 1925 classes/types · 1541 public functions**

## Modules

### `main/`

- [`main/appSettings.ts`](api/app-desktop-ts/main_appSettings_ts.md) — 2 classes/types, 8 functions
- [`main/betaRouting.test.ts`](api/app-desktop-ts/main_betaRouting_test_ts.md) — 0 classes/types, 1 functions
- [`main/childProcessGone.ts`](api/app-desktop-ts/main_childProcessGone_ts.md) — 2 classes/types, 0 functions
- [`main/contextMenu.test.ts`](api/app-desktop-ts/main_contextMenu_test_ts.md) — 1 classes/types, 1 functions
- [`main/contextMenuTemplate.ts`](api/app-desktop-ts/main_contextMenuTemplate_ts.md) — 1 classes/types, 1 functions
- [`main/crashSentinel.test.ts`](api/app-desktop-ts/main_crashSentinel_test_ts.md) — 0 classes/types, 1 functions
- [`main/crashSentinel.ts`](api/app-desktop-ts/main_crashSentinel_ts.md) — 2 classes/types, 1 functions
- [`main/devInstance.ts`](api/app-desktop-ts/main_devInstance_ts.md) — 1 classes/types, 4 functions
- [`main/env.d.ts`](api/app-desktop-ts/main_env_d_ts.md) — 3 classes/types, 0 functions
- [`main/hotkeyNotice.ts`](api/app-desktop-ts/main_hotkeyNotice_ts.md) — 2 classes/types, 0 functions
- [`main/index.ts`](api/app-desktop-ts/main_index_ts.md) — 0 classes/types, 5 functions
- [`main/mainLog.test.ts`](api/app-desktop-ts/main_mainLog_test_ts.md) — 0 classes/types, 1 functions
- [`main/mainLog.ts`](api/app-desktop-ts/main_mainLog_ts.md) — 2 classes/types, 0 functions
- [`main/portDerivation.ts`](api/app-desktop-ts/main_portDerivation_ts.md) — 1 classes/types, 0 functions
- [`main/rendererServer.ts`](api/app-desktop-ts/main_rendererServer_ts.md) — 0 classes/types, 3 functions
- [`main/shortcuts.ts`](api/app-desktop-ts/main_shortcuts_ts.md) — 2 classes/types, 8 functions
- [`main/startupScheduler.test.ts`](api/app-desktop-ts/main_startupScheduler_test_ts.md) — 0 classes/types, 1 functions
- [`main/startupScheduler.ts`](api/app-desktop-ts/main_startupScheduler_ts.md) — 1 classes/types, 0 functions
- [`main/thothTrayWindow.test.ts`](api/app-desktop-ts/main_thothTrayWindow_test_ts.md) — 2 classes/types, 1 functions
- [`main/thothTrayWindow.ts`](api/app-desktop-ts/main_thothTrayWindow_ts.md) — 0 classes/types, 8 functions
- [`main/tray.ts`](api/app-desktop-ts/main_tray_ts.md) — 1 classes/types, 2 functions
- [`main/trayState.test.ts`](api/app-desktop-ts/main_trayState_test_ts.md) — 1 classes/types, 0 functions
- [`main/trayState.ts`](api/app-desktop-ts/main_trayState_ts.md) — 2 classes/types, 0 functions
- [`main/updater.test.ts`](api/app-desktop-ts/main_updater_test_ts.md) — 0 classes/types, 1 functions
- [`main/updater.ts`](api/app-desktop-ts/main_updater_ts.md) — 1 classes/types, 3 functions
- [`main/whatsNew.test.ts`](api/app-desktop-ts/main_whatsNew_test_ts.md) — 0 classes/types, 1 functions
- [`main/whatsNew.ts`](api/app-desktop-ts/main_whatsNew_ts.md) — 0 classes/types, 1 functions
- [`main/windowShortcuts.ts`](api/app-desktop-ts/main_windowShortcuts_ts.md) — 1 classes/types, 0 functions
- [`main/windowsUpdateFeed.test.ts`](api/app-desktop-ts/main_windowsUpdateFeed_test_ts.md) — 0 classes/types, 2 functions
- [`main/windowsUpdateFeed.ts`](api/app-desktop-ts/main_windowsUpdateFeed_ts.md) — 2 classes/types, 1 functions

### `main/agentKernel/`

- [`main/agentKernel/adapterRegistry.test.ts`](api/app-desktop-ts/main_agentKernel_adapterRegistry_test_ts.md) — 0 classes/types, 6 functions
- [`main/agentKernel/adapterRegistry.ts`](api/app-desktop-ts/main_agentKernel_adapterRegistry_ts.md) — 1 classes/types, 1 functions
- [`main/agentKernel/agentThreadCards.test.ts`](api/app-desktop-ts/main_agentKernel_agentThreadCards_test_ts.md) — 0 classes/types, 3 functions
- [`main/agentKernel/agentThreadCards.ts`](api/app-desktop-ts/main_agentKernel_agentThreadCards_ts.md) — 5 classes/types, 3 functions
- [`main/agentKernel/artifactStorage.ts`](api/app-desktop-ts/main_agentKernel_artifactStorage_ts.md) — 3 classes/types, 9 functions
- [`main/agentKernel/backendTools.test.ts`](api/app-desktop-ts/main_agentKernel_backendTools_test_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/backendTools.ts`](api/app-desktop-ts/main_agentKernel_backendTools_ts.md) — 3 classes/types, 2 functions
- [`main/agentKernel/byokEnroll.test.ts`](api/app-desktop-ts/main_agentKernel_byokEnroll_test_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/byokEnroll.ts`](api/app-desktop-ts/main_agentKernel_byokEnroll_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/byokStore.ts`](api/app-desktop-ts/main_agentKernel_byokStore_ts.md) — 2 classes/types, 0 functions
- [`main/agentKernel/byokValidator.test.ts`](api/app-desktop-ts/main_agentKernel_byokValidator_test_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/captureScreenExecutor.ts`](api/app-desktop-ts/main_agentKernel_captureScreenExecutor_ts.md) — 1 classes/types, 0 functions
- [`main/agentKernel/controlMcpBridge.e2e.test.ts`](api/app-desktop-ts/main_agentKernel_controlMcpBridge_e2e_test_ts.md) — 1 classes/types, 0 functions
- [`main/agentKernel/controlMcpBridge.test.ts`](api/app-desktop-ts/main_agentKernel_controlMcpBridge_test_ts.md) — 2 classes/types, 3 functions
- [`main/agentKernel/controlMcpBridge.ts`](api/app-desktop-ts/main_agentKernel_controlMcpBridge_ts.md) — 5 classes/types, 5 functions
- [`main/agentKernel/controlPlane.pimono.test.ts`](api/app-desktop-ts/main_agentKernel_controlPlane_pimono_test_ts.md) — 0 classes/types, 2 functions
- [`main/agentKernel/controlPlane.ts`](api/app-desktop-ts/main_agentKernel_controlPlane_ts.md) — 1 classes/types, 0 functions
- [`main/agentKernel/controlToolManifest.ts`](api/app-desktop-ts/main_agentKernel_controlToolManifest_ts.md) — 2 classes/types, 0 functions
- [`main/agentKernel/controlTools.test.ts`](api/app-desktop-ts/main_agentKernel_controlTools_test_ts.md) — 1 classes/types, 17 functions
- [`main/agentKernel/controlTools.ts`](api/app-desktop-ts/main_agentKernel_controlTools_ts.md) — 2 classes/types, 19 functions
- [`main/agentKernel/conversationTurns.test.ts`](api/app-desktop-ts/main_agentKernel_conversationTurns_test_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/conversationTurns.ts`](api/app-desktop-ts/main_agentKernel_conversationTurns_ts.md) — 3 classes/types, 1 functions
- [`main/agentKernel/desktopActionQueue.ts`](api/app-desktop-ts/main_agentKernel_desktopActionQueue_ts.md) — 7 classes/types, 6 functions
- [`main/agentKernel/desktopChatPrompt.ts`](api/app-desktop-ts/main_agentKernel_desktopChatPrompt_ts.md) — 3 classes/types, 3 functions
- [`main/agentKernel/desktopContextPacket.ts`](api/app-desktop-ts/main_agentKernel_desktopContextPacket_ts.md) — 3 classes/types, 5 functions
- [`main/agentKernel/desktopCoordinator.test.ts`](api/app-desktop-ts/main_agentKernel_desktopCoordinator_test_ts.md) — 0 classes/types, 2 functions
- [`main/agentKernel/desktopIntentRouter.ts`](api/app-desktop-ts/main_agentKernel_desktopIntentRouter_ts.md) — 3 classes/types, 3 functions
- [`main/agentKernel/desktopToolPolicy.ts`](api/app-desktop-ts/main_agentKernel_desktopToolPolicy_ts.md) — 5 classes/types, 4 functions
- [`main/agentKernel/kernel.test.ts`](api/app-desktop-ts/main_agentKernel_kernel_test_ts.md) — 2 classes/types, 11 functions
- [`main/agentKernel/kernel.ts`](api/app-desktop-ts/main_agentKernel_kernel_ts.md) — 3 classes/types, 0 functions
- [`main/agentKernel/kernelArtifacts.ts`](api/app-desktop-ts/main_agentKernel_kernelArtifacts_ts.md) — 1 classes/types, 0 functions
- [`main/agentKernel/kernelCore.ts`](api/app-desktop-ts/main_agentKernel_kernelCore_ts.md) — 2 classes/types, 0 functions
- [`main/agentKernel/kernelRuns.ts`](api/app-desktop-ts/main_agentKernel_kernelRuns_ts.md) — 1 classes/types, 0 functions
- [`main/agentKernel/kernelSessions.ts`](api/app-desktop-ts/main_agentKernel_kernelSessions_ts.md) — 1 classes/types, 0 functions
- [`main/agentKernel/kernelSupport.ts`](api/app-desktop-ts/main_agentKernel_kernelSupport_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/kernelTypes.ts`](api/app-desktop-ts/main_agentKernel_kernelTypes_ts.md) — 29 classes/types, 0 functions
- [`main/agentKernel/omiMcpEntry.test.ts`](api/app-desktop-ts/main_agentKernel_omiMcpEntry_test_ts.md) — 1 classes/types, 1 functions
- [`main/agentKernel/omiToolManifest.ts`](api/app-desktop-ts/main_agentKernel_omiToolManifest_ts.md) — 10 classes/types, 6 functions
- [`main/agentKernel/productToolExecutors.test.ts`](api/app-desktop-ts/main_agentKernel_productToolExecutors_test_ts.md) — 0 classes/types, 2 functions
- [`main/agentKernel/productToolExecutors.ts`](api/app-desktop-ts/main_agentKernel_productToolExecutors_ts.md) — 11 classes/types, 24 functions
- [`main/agentKernel/productToolExecutorsTierB.test.ts`](api/app-desktop-ts/main_agentKernel_productToolExecutorsTierB_test_ts.md) — 0 classes/types, 2 functions
- [`main/agentKernel/screenCapture.test.ts`](api/app-desktop-ts/main_agentKernel_screenCapture_test_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/screenCapture.ts`](api/app-desktop-ts/main_agentKernel_screenCapture_ts.md) — 1 classes/types, 3 functions
- [`main/agentKernel/store.test.ts`](api/app-desktop-ts/main_agentKernel_store_test_ts.md) — 3 classes/types, 3 functions
- [`main/agentKernel/store.ts`](api/app-desktop-ts/main_agentKernel_store_ts.md) — 6 classes/types, 47 functions
- [`main/agentKernel/surfaceSession.test.ts`](api/app-desktop-ts/main_agentKernel_surfaceSession_test_ts.md) — 0 classes/types, 1 functions
- [`main/agentKernel/surfaceSession.ts`](api/app-desktop-ts/main_agentKernel_surfaceSession_ts.md) — 5 classes/types, 1 functions
- [`main/agentKernel/toolInstructionCoverage.test.ts`](api/app-desktop-ts/main_agentKernel_toolInstructionCoverage_test_ts.md) — 0 classes/types, 7 functions
- [`main/agentKernel/toolInstructionCoverage.ts`](api/app-desktop-ts/main_agentKernel_toolInstructionCoverage_ts.md) — 7 classes/types, 1 functions
- [`main/agentKernel/toolRelayBridge.test.ts`](api/app-desktop-ts/main_agentKernel_toolRelayBridge_test_ts.md) — 1 classes/types, 3 functions
- [`main/agentKernel/toolRelayBridge.ts`](api/app-desktop-ts/main_agentKernel_toolRelayBridge_ts.md) — 8 classes/types, 5 functions
- [`main/agentKernel/turnContext.ts`](api/app-desktop-ts/main_agentKernel_turnContext_ts.md) — 6 classes/types, 10 functions
- [`main/agentKernel/types.ts`](api/app-desktop-ts/main_agentKernel_types_ts.md) — 24 classes/types, 0 functions
- [`main/agentKernel/workerPool.test.ts`](api/app-desktop-ts/main_agentKernel_workerPool_test_ts.md) — 0 classes/types, 9 functions
- [`main/agentKernel/workerPool.ts`](api/app-desktop-ts/main_agentKernel_workerPool_ts.md) — 4 classes/types, 0 functions

### `main/apps/`

- [`main/apps/checkAppSetup.test.ts`](api/app-desktop-ts/main_apps_checkAppSetup_test_ts.md) — 0 classes/types, 1 functions

### `main/assistants/`

- [`main/assistants/aiUserProfile/service.test.ts`](api/app-desktop-ts/main_assistants_aiUserProfile_service_test_ts.md) — 1 classes/types, 3 functions
- [`main/assistants/aiUserProfile/service.ts`](api/app-desktop-ts/main_assistants_aiUserProfile_service_ts.md) — 4 classes/types, 10 functions
- [`main/assistants/core/coordinator.test.ts`](api/app-desktop-ts/main_assistants_core_coordinator_test_ts.md) — 1 classes/types, 2 functions
- [`main/assistants/core/coordinator.ts`](api/app-desktop-ts/main_assistants_core_coordinator_ts.md) — 3 classes/types, 3 functions
- [`main/assistants/core/distributionGate.ts`](api/app-desktop-ts/main_assistants_core_distributionGate_ts.md) — 1 classes/types, 0 functions
- [`main/assistants/core/notify.ts`](api/app-desktop-ts/main_assistants_core_notify_ts.md) — 4 classes/types, 0 functions
- [`main/assistants/core/readOnlySql.test.ts`](api/app-desktop-ts/main_assistants_core_readOnlySql_test_ts.md) — 0 classes/types, 2 functions
- [`main/assistants/core/readOnlySql.ts`](api/app-desktop-ts/main_assistants_core_readOnlySql_ts.md) — 1 classes/types, 16 functions
- [`main/assistants/core/session.test.ts`](api/app-desktop-ts/main_assistants_core_session_test_ts.md) — 0 classes/types, 3 functions
- [`main/assistants/core/session.ts`](api/app-desktop-ts/main_assistants_core_session_ts.md) — 1 classes/types, 3 functions
- [`main/assistants/core/tokenPull.test.ts`](api/app-desktop-ts/main_assistants_core_tokenPull_test_ts.md) — 0 classes/types, 3 functions
- [`main/assistants/core/tokenPull.ts`](api/app-desktop-ts/main_assistants_core_tokenPull_ts.md) — 0 classes/types, 2 functions
- [`main/assistants/focus/context.ts`](api/app-desktop-ts/main_assistants_focus_context_ts.md) — 2 classes/types, 5 functions
- [`main/assistants/focus/focusAssistant.ts`](api/app-desktop-ts/main_assistants_focus_focusAssistant_ts.md) — 1 classes/types, 0 functions
- [`main/assistants/focus/gating.ts`](api/app-desktop-ts/main_assistants_focus_gating_ts.md) — 2 classes/types, 0 functions
- [`main/assistants/focus/gemini.test.ts`](api/app-desktop-ts/main_assistants_focus_gemini_test_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/focus/gemini.ts`](api/app-desktop-ts/main_assistants_focus_gemini_ts.md) — 1 classes/types, 3 functions
- [`main/assistants/focus/models.ts`](api/app-desktop-ts/main_assistants_focus_models_ts.md) — 1 classes/types, 1 functions
- [`main/assistants/focus/persist.ts`](api/app-desktop-ts/main_assistants_focus_persist_ts.md) — 0 classes/types, 2 functions
- [`main/assistants/focus/prompt.ts`](api/app-desktop-ts/main_assistants_focus_prompt_ts.md) — 1 classes/types, 1 functions
- [`main/assistants/focus/promptStore.ts`](api/app-desktop-ts/main_assistants_focus_promptStore_ts.md) — 1 classes/types, 3 functions
- [`main/assistants/goals/context.ts`](api/app-desktop-ts/main_assistants_goals_context_ts.md) — 4 classes/types, 4 functions
- [`main/assistants/goals/generate.ts`](api/app-desktop-ts/main_assistants_goals_generate_ts.md) — 5 classes/types, 6 functions
- [`main/assistants/goals/schedule.ts`](api/app-desktop-ts/main_assistants_goals_schedule_ts.md) — 0 classes/types, 2 functions
- [`main/assistants/goals/staleCleanup.ts`](api/app-desktop-ts/main_assistants_goals_staleCleanup_ts.md) — 3 classes/types, 3 functions
- [`main/assistants/memory/gemini.test.ts`](api/app-desktop-ts/main_assistants_memory_gemini_test_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/memory/gemini.ts`](api/app-desktop-ts/main_assistants_memory_gemini_ts.md) — 1 classes/types, 3 functions
- [`main/assistants/memory/memoryAssistant.ts`](api/app-desktop-ts/main_assistants_memory_memoryAssistant_ts.md) — 1 classes/types, 0 functions
- [`main/assistants/memory/models.ts`](api/app-desktop-ts/main_assistants_memory_models_ts.md) — 2 classes/types, 2 functions
- [`main/assistants/memory/persist.ts`](api/app-desktop-ts/main_assistants_memory_persist_ts.md) — 1 classes/types, 0 functions
- [`main/assistants/tasks/appLists.ts`](api/app-desktop-ts/main_assistants_tasks_appLists_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/tasks/create.test.ts`](api/app-desktop-ts/main_assistants_tasks_create_test_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/tasks/create.ts`](api/app-desktop-ts/main_assistants_tasks_create_ts.md) — 3 classes/types, 7 functions
- [`main/assistants/tasks/models.ts`](api/app-desktop-ts/main_assistants_tasks_models_ts.md) — 1 classes/types, 7 functions
- [`main/assistants/tasks/promotionService.test.ts`](api/app-desktop-ts/main_assistants_tasks_promotionService_test_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/tasks/promotionService.ts`](api/app-desktop-ts/main_assistants_tasks_promotionService_ts.md) — 0 classes/types, 3 functions
- [`main/assistants/tasks/register.ts`](api/app-desktop-ts/main_assistants_tasks_register_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/tasks/screenTaskPipeline.test.ts`](api/app-desktop-ts/main_assistants_tasks_screenTaskPipeline_test_ts.md) — 0 classes/types, 1 functions
- [`main/assistants/tasks/screenTaskPipeline.ts`](api/app-desktop-ts/main_assistants_tasks_screenTaskPipeline_ts.md) — 8 classes/types, 7 functions
- [`main/assistants/tasks/taskAssistant.ts`](api/app-desktop-ts/main_assistants_tasks_taskAssistant_ts.md) — 1 classes/types, 2 functions
- [`main/assistants/tasks/toolBackends.test.ts`](api/app-desktop-ts/main_assistants_tasks_toolBackends_test_ts.md) — 0 classes/types, 2 functions
- [`main/assistants/tasks/toolBackends.ts`](api/app-desktop-ts/main_assistants_tasks_toolBackends_ts.md) — 6 classes/types, 0 functions

### `main/audio/`

- [`main/audio/systemAudioMute.test.ts`](api/app-desktop-ts/main_audio_systemAudioMute_test_ts.md) — 1 classes/types, 3 functions
- [`main/audio/systemAudioMute.ts`](api/app-desktop-ts/main_audio_systemAudioMute_ts.md) — 2 classes/types, 0 functions

### `main/auth/`

- [`main/auth/firebaseIdToken.ts`](api/app-desktop-ts/main_auth_firebaseIdToken_ts.md) — 0 classes/types, 4 functions
- [`main/auth/omiAuth.test.ts`](api/app-desktop-ts/main_auth_omiAuth_test_ts.md) — 0 classes/types, 1 functions
- [`main/auth/omiAuth.ts`](api/app-desktop-ts/main_auth_omiAuth_ts.md) — 1 classes/types, 1 functions
- [`main/auth/signInFlow.test.ts`](api/app-desktop-ts/main_auth_signInFlow_test_ts.md) — 0 classes/types, 5 functions
- [`main/auth/signInFlow.ts`](api/app-desktop-ts/main_auth_signInFlow_ts.md) — 1 classes/types, 0 functions

### `main/automation/`

- [`main/automation/bridge.test.ts`](api/app-desktop-ts/main_automation_bridge_test_ts.md) — 0 classes/types, 1 functions
- [`main/automation/bridge.ts`](api/app-desktop-ts/main_automation_bridge_ts.md) — 2 classes/types, 0 functions
- [`main/automation/capabilities.ts`](api/app-desktop-ts/main_automation_capabilities_ts.md) — 1 classes/types, 2 functions
- [`main/automation/foregroundTarget.ts`](api/app-desktop-ts/main_automation_foregroundTarget_ts.md) — 0 classes/types, 1 functions
- [`main/automation/planner.e2e.test.ts`](api/app-desktop-ts/main_automation_planner_e2e_test_ts.md) — 1 classes/types, 2 functions
- [`main/automation/protocol.ts`](api/app-desktop-ts/main_automation_protocol_ts.md) — 0 classes/types, 3 functions

### `main/bar/`

- [`main/bar/barContextMenuTemplate.test.ts`](api/app-desktop-ts/main_bar_barContextMenuTemplate_test_ts.md) — 1 classes/types, 0 functions
- [`main/bar/barContextMenuTemplate.ts`](api/app-desktop-ts/main_bar_barContextMenuTemplate_ts.md) — 1 classes/types, 0 functions
- [`main/bar/gesture.ts`](api/app-desktop-ts/main_bar_gesture_ts.md) — 3 classes/types, 0 functions
- [`main/bar/keyState.ts`](api/app-desktop-ts/main_bar_keyState_ts.md) — 1 classes/types, 1 functions
- [`main/bar/placement.ts`](api/app-desktop-ts/main_bar_placement_ts.md) — 2 classes/types, 1 functions
- [`main/bar/watchdog.ts`](api/app-desktop-ts/main_bar_watchdog_ts.md) — 2 classes/types, 0 functions
- [`main/bar/window.ts`](api/app-desktop-ts/main_bar_window_ts.md) — 0 classes/types, 24 functions

### `main/billing/`

- [`main/billing/checkoutWindow.ts`](api/app-desktop-ts/main_billing_checkoutWindow_ts.md) — 0 classes/types, 1 functions

### `main/codingAgent/`

- [`main/codingAgent/acp.test.ts`](api/app-desktop-ts/main_codingAgent_acp_test_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/acp.testkit.ts`](api/app-desktop-ts/main_codingAgent_acp_testkit_ts.md) — 2 classes/types, 0 functions
- [`main/codingAgent/acp.ts`](api/app-desktop-ts/main_codingAgent_acp_ts.md) — 5 classes/types, 3 functions
- [`main/codingAgent/adapterRegistry.ts`](api/app-desktop-ts/main_codingAgent_adapterRegistry_ts.md) — 1 classes/types, 0 functions
- [`main/codingAgent/claudeCode.ts`](api/app-desktop-ts/main_codingAgent_claudeCode_ts.md) — 2 classes/types, 0 functions
- [`main/codingAgent/claudeOAuth.test.ts`](api/app-desktop-ts/main_codingAgent_claudeOAuth_test_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/claudeOAuth.ts`](api/app-desktop-ts/main_codingAgent_claudeOAuth_ts.md) — 6 classes/types, 2 functions
- [`main/codingAgent/codex.ts`](api/app-desktop-ts/main_codingAgent_codex_ts.md) — 2 classes/types, 0 functions
- [`main/codingAgent/codexAuth.test.ts`](api/app-desktop-ts/main_codingAgent_codexAuth_test_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/codexAuth.ts`](api/app-desktop-ts/main_codingAgent_codexAuth_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/failures.ts`](api/app-desktop-ts/main_codingAgent_failures_ts.md) — 2 classes/types, 5 functions
- [`main/codingAgent/hermes.ts`](api/app-desktop-ts/main_codingAgent_hermes_ts.md) — 2 classes/types, 0 functions
- [`main/codingAgent/interface.test.ts`](api/app-desktop-ts/main_codingAgent_interface_test_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/interface.ts`](api/app-desktop-ts/main_codingAgent_interface_ts.md) — 18 classes/types, 0 functions
- [`main/codingAgent/invariants.test.ts`](api/app-desktop-ts/main_codingAgent_invariants_test_ts.md) — 0 classes/types, 2 functions
- [`main/codingAgent/openclaw.ts`](api/app-desktop-ts/main_codingAgent_openclaw_ts.md) — 2 classes/types, 0 functions
- [`main/codingAgent/pi-mono-extension/index.test.ts`](api/app-desktop-ts/main_codingAgent_pi-mono-extension_index_test_ts.md) — 2 classes/types, 7 functions
- [`main/codingAgent/pi-mono-extension/index.ts`](api/app-desktop-ts/main_codingAgent_pi-mono-extension_index_ts.md) — 3 classes/types, 14 functions
- [`main/codingAgent/pi-mono-extension/relayWire.integration.test.ts`](api/app-desktop-ts/main_codingAgent_pi-mono-extension_relayWire_integration_test_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/piMono.test.ts`](api/app-desktop-ts/main_codingAgent_piMono_test_ts.md) — 3 classes/types, 6 functions
- [`main/codingAgent/piMono.ts`](api/app-desktop-ts/main_codingAgent_piMono_ts.md) — 17 classes/types, 2 functions
- [`main/codingAgent/piMonoSession.test.ts`](api/app-desktop-ts/main_codingAgent_piMonoSession_test_ts.md) — 0 classes/types, 1 functions
- [`main/codingAgent/piMonoSession.ts`](api/app-desktop-ts/main_codingAgent_piMonoSession_ts.md) — 2 classes/types, 2 functions
- [`main/codingAgent/taskRunner.test.ts`](api/app-desktop-ts/main_codingAgent_taskRunner_test_ts.md) — 1 classes/types, 3 functions
- [`main/codingAgent/taskRunner.ts`](api/app-desktop-ts/main_codingAgent_taskRunner_ts.md) — 1 classes/types, 1 functions
- [`main/codingAgent/toolPolicyStub.ts`](api/app-desktop-ts/main_codingAgent_toolPolicyStub_ts.md) — 4 classes/types, 0 functions

### `main/dev/`

- [`main/dev/bench.ts`](api/app-desktop-ts/main_dev_bench_ts.md) — 0 classes/types, 1 functions
- [`main/dev/startupProfiler.ts`](api/app-desktop-ts/main_dev_startupProfiler_ts.md) — 0 classes/types, 1 functions

### `main/fileIndex/`

- [`main/fileIndex/indexer.ts`](api/app-desktop-ts/main_fileIndex_indexer_ts.md) — 0 classes/types, 5 functions
- [`main/fileIndex/scanPlan.test.ts`](api/app-desktop-ts/main_fileIndex_scanPlan_test_ts.md) — 0 classes/types, 2 functions
- [`main/fileIndex/scanPlan.ts`](api/app-desktop-ts/main_fileIndex_scanPlan_ts.md) — 5 classes/types, 0 functions
- [`main/fileIndex/scanRoots.ts`](api/app-desktop-ts/main_fileIndex_scanRoots_ts.md) — 2 classes/types, 0 functions

### `main/files/`

- [`main/files/fileServer.ts`](api/app-desktop-ts/main_files_fileServer_ts.md) — 0 classes/types, 7 functions

### `main/glow/`

- [`main/glow/glowGeometry.test.ts`](api/app-desktop-ts/main_glow_glowGeometry_test_ts.md) — 0 classes/types, 1 functions
- [`main/glow/glowGeometry.ts`](api/app-desktop-ts/main_glow_glowGeometry_ts.md) — 5 classes/types, 2 functions
- [`main/glow/glowWindow.ts`](api/app-desktop-ts/main_glow_glowWindow_ts.md) — 1 classes/types, 8 functions

### `main/insight/`

- [`main/insight/deliveryHooks.ts`](api/app-desktop-ts/main_insight_deliveryHooks_ts.md) — 1 classes/types, 0 functions
- [`main/insight/state.ts`](api/app-desktop-ts/main_insight_state_ts.md) — 0 classes/types, 1 functions
- [`main/insight/toastWindow.ts`](api/app-desktop-ts/main_insight_toastWindow_ts.md) — 0 classes/types, 4 functions

### `main/integrations/`

- [`main/integrations/driveSession.ts`](api/app-desktop-ts/main_integrations_driveSession_ts.md) — 0 classes/types, 11 functions
- [`main/integrations/gmailSession.ts`](api/app-desktop-ts/main_integrations_gmailSession_ts.md) — 0 classes/types, 3 functions
- [`main/integrations/gmailSessionParse.test.ts`](api/app-desktop-ts/main_integrations_gmailSessionParse_test_ts.md) — 0 classes/types, 1 functions
- [`main/integrations/gmailSessionParse.ts`](api/app-desktop-ts/main_integrations_gmailSessionParse_ts.md) — 1 classes/types, 5 functions
- [`main/integrations/gmailSessionReader.test.ts`](api/app-desktop-ts/main_integrations_gmailSessionReader_test_ts.md) — 0 classes/types, 2 functions
- [`main/integrations/gmailSessionReader.ts`](api/app-desktop-ts/main_integrations_gmailSessionReader_ts.md) — 3 classes/types, 2 functions
- [`main/integrations/googleAccounts.ts`](api/app-desktop-ts/main_integrations_googleAccounts_ts.md) — 2 classes/types, 5 functions
- [`main/integrations/signLanguage.ts`](api/app-desktop-ts/main_integrations_signLanguage_ts.md) — 2 classes/types, 0 functions
- [`main/integrations/stickyNotes.ts`](api/app-desktop-ts/main_integrations_stickyNotes_ts.md) — 0 classes/types, 5 functions
- [`main/integrations/stickyNotesPath.ts`](api/app-desktop-ts/main_integrations_stickyNotesPath_ts.md) — 1 classes/types, 0 functions
- [`main/integrations/stickyNotesText.ts`](api/app-desktop-ts/main_integrations_stickyNotesText_ts.md) — 1 classes/types, 0 functions
- [`main/integrations/xConnector.test.ts`](api/app-desktop-ts/main_integrations_xConnector_test_ts.md) — 0 classes/types, 2 functions
- [`main/integrations/xConnector.ts`](api/app-desktop-ts/main_integrations_xConnector_ts.md) — 0 classes/types, 3 functions

### `main/ipc/`

- [`main/ipc/agentCards.ts`](api/app-desktop-ts/main_ipc_agentCards_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/aiUserProfile.ts`](api/app-desktop-ts/main_ipc_aiUserProfile_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/auth.ts`](api/app-desktop-ts/main_ipc_auth_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/authStore.ts`](api/app-desktop-ts/main_ipc_authStore_ts.md) — 1 classes/types, 2 functions
- [`main/ipc/automation.ts`](api/app-desktop-ts/main_ipc_automation_ts.md) — 1 classes/types, 1 functions
- [`main/ipc/byok.ts`](api/app-desktop-ts/main_ipc_byok_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/captureBridge.ts`](api/app-desktop-ts/main_ipc_captureBridge_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/chatFiles.ts`](api/app-desktop-ts/main_ipc_chatFiles_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/codingAgent.ts`](api/app-desktop-ts/main_ipc_codingAgent_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/conversationFolders.test.ts`](api/app-desktop-ts/main_ipc_conversationFolders_test_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/conversationFolders.ts`](api/app-desktop-ts/main_ipc_conversationFolders_ts.md) — 2 classes/types, 2 functions
- [`main/ipc/db.ts`](api/app-desktop-ts/main_ipc_db_ts.md) — 4 classes/types, 18 functions
- [`main/ipc/dbMigrations.test.ts`](api/app-desktop-ts/main_ipc_dbMigrations_test_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/dbMigrations.ts`](api/app-desktop-ts/main_ipc_dbMigrations_ts.md) — 2 classes/types, 1 functions
- [`main/ipc/dbRecovery.test.ts`](api/app-desktop-ts/main_ipc_dbRecovery_test_ts.md) — 0 classes/types, 7 functions
- [`main/ipc/dbRecovery.ts`](api/app-desktop-ts/main_ipc_dbRecovery_ts.md) — 8 classes/types, 21 functions
- [`main/ipc/dbSchema.track4.test.ts`](api/app-desktop-ts/main_ipc_dbSchema_track4_test_ts.md) — 0 classes/types, 4 functions
- [`main/ipc/dbTasks.test.ts`](api/app-desktop-ts/main_ipc_dbTasks_test_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/dbTrack3.test.ts`](api/app-desktop-ts/main_ipc_dbTrack3_test_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/dbWipe.test.ts`](api/app-desktop-ts/main_ipc_dbWipe_test_ts.md) — 0 classes/types, 4 functions
- [`main/ipc/dbWipe.ts`](api/app-desktop-ts/main_ipc_dbWipe_ts.md) — 1 classes/types, 1 functions
- [`main/ipc/filesProxy.ts`](api/app-desktop-ts/main_ipc_filesProxy_ts.md) — 1 classes/types, 0 functions
- [`main/ipc/insightStore.test.ts`](api/app-desktop-ts/main_ipc_insightStore_test_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/insightStore.ts`](api/app-desktop-ts/main_ipc_insightStore_ts.md) — 1 classes/types, 0 functions
- [`main/ipc/integrations.ts`](api/app-desktop-ts/main_ipc_integrations_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/kg.ts`](api/app-desktop-ts/main_ipc_kg_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/kgWorker.ts`](api/app-desktop-ts/main_ipc_kgWorker_ts.md) — 2 classes/types, 0 functions
- [`main/ipc/kgWriteQueue.test.ts`](api/app-desktop-ts/main_ipc_kgWriteQueue_test_ts.md) — 1 classes/types, 1 functions
- [`main/ipc/kgWriteQueue.ts`](api/app-desktop-ts/main_ipc_kgWriteQueue_ts.md) — 2 classes/types, 0 functions
- [`main/ipc/legacyProfileTable.ts`](api/app-desktop-ts/main_ipc_legacyProfileTable_ts.md) — 2 classes/types, 1 functions
- [`main/ipc/liveNotesStore.test.ts`](api/app-desktop-ts/main_ipc_liveNotesStore_test_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/liveNotesStore.ts`](api/app-desktop-ts/main_ipc_liveNotesStore_ts.md) — 3 classes/types, 1 functions
- [`main/ipc/localConversationIndex.test.ts`](api/app-desktop-ts/main_ipc_localConversationIndex_test_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/mainChat.test.ts`](api/app-desktop-ts/main_ipc_mainChat_test_ts.md) — 3 classes/types, 10 functions
- [`main/ipc/mainChat.ts`](api/app-desktop-ts/main_ipc_mainChat_ts.md) — 1 classes/types, 5 functions
- [`main/ipc/mainChatPersonalization.ts`](api/app-desktop-ts/main_ipc_mainChatPersonalization_ts.md) — 0 classes/types, 4 functions
- [`main/ipc/mcpExports.ts`](api/app-desktop-ts/main_ipc_mcpExports_ts.md) — 0 classes/types, 12 functions
- [`main/ipc/memoryCleanup.ts`](api/app-desktop-ts/main_ipc_memoryCleanup_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/memoryExport.ts`](api/app-desktop-ts/main_ipc_memoryExport_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/micPermission.ts`](api/app-desktop-ts/main_ipc_micPermission_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/omiListen.finalize.test.ts`](api/app-desktop-ts/main_ipc_omiListen_finalize_test_ts.md) — 1 classes/types, 1 functions
- [`main/ipc/omiListen.signLanguage.test.ts`](api/app-desktop-ts/main_ipc_omiListen_signLanguage_test_ts.md) — 1 classes/types, 1 functions
- [`main/ipc/omiListen.ts`](api/app-desktop-ts/main_ipc_omiListen_ts.md) — 1 classes/types, 13 functions
- [`main/ipc/pimono.test.ts`](api/app-desktop-ts/main_ipc_pimono_test_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/pttTranscribe.e2e.test.ts`](api/app-desktop-ts/main_ipc_pttTranscribe_e2e_test_ts.md) — 1 classes/types, 5 functions
- [`main/ipc/rewind.ts`](api/app-desktop-ts/main_ipc_rewind_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/rewindActivityDenylist.test.ts`](api/app-desktop-ts/main_ipc_rewindActivityDenylist_test_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/rewindEmbeddingSchema.test.ts`](api/app-desktop-ts/main_ipc_rewindEmbeddingSchema_test_ts.md) — 0 classes/types, 2 functions
- [`main/ipc/rewindEmbeddingSchema.ts`](api/app-desktop-ts/main_ipc_rewindEmbeddingSchema_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/rewindSampleSql.test.ts`](api/app-desktop-ts/main_ipc_rewindSampleSql_test_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/screen.ts`](api/app-desktop-ts/main_ipc_screen_ts.md) — 0 classes/types, 3 functions
- [`main/ipc/screenSynth.ts`](api/app-desktop-ts/main_ipc_screenSynth_ts.md) — 2 classes/types, 12 functions
- [`main/ipc/screenSynthSql.ts`](api/app-desktop-ts/main_ipc_screenSynthSql_ts.md) — 1 classes/types, 0 functions
- [`main/ipc/stmtCache.test.ts`](api/app-desktop-ts/main_ipc_stmtCache_test_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/taskStore.ts`](api/app-desktop-ts/main_ipc_taskStore_ts.md) — 2 classes/types, 11 functions
- [`main/ipc/tasks.ts`](api/app-desktop-ts/main_ipc_tasks_ts.md) — 1 classes/types, 4 functions
- [`main/ipc/voiceHub.test.ts`](api/app-desktop-ts/main_ipc_voiceHub_test_ts.md) — 0 classes/types, 4 functions
- [`main/ipc/voiceHub.ts`](api/app-desktop-ts/main_ipc_voiceHub_ts.md) — 1 classes/types, 2 functions
- [`main/ipc/voiceTool.geminiSchema.test.ts`](api/app-desktop-ts/main_ipc_voiceTool_geminiSchema_test_ts.md) — 0 classes/types, 1 functions
- [`main/ipc/voiceTool.test.ts`](api/app-desktop-ts/main_ipc_voiceTool_test_ts.md) — 1 classes/types, 2 functions
- [`main/ipc/voiceTool.ts`](api/app-desktop-ts/main_ipc_voiceTool_ts.md) — 1 classes/types, 4 functions
- [`main/ipc/voiceTurnOutbox.ts`](api/app-desktop-ts/main_ipc_voiceTurnOutbox_ts.md) — 2 classes/types, 1 functions

### `main/mcp/`

- [`main/mcp/atomicWrite.test.ts`](api/app-desktop-ts/main_mcp_atomicWrite_test_ts.md) — 0 classes/types, 1 functions
- [`main/mcp/claudeConfig.test.ts`](api/app-desktop-ts/main_mcp_claudeConfig_test_ts.md) — 2 classes/types, 4 functions
- [`main/mcp/claudeConfig.ts`](api/app-desktop-ts/main_mcp_claudeConfig_ts.md) — 3 classes/types, 5 functions
- [`main/mcp/cliConnectors.test.ts`](api/app-desktop-ts/main_mcp_cliConnectors_test_ts.md) — 0 classes/types, 1 functions
- [`main/mcp/cliConnectors.ts`](api/app-desktop-ts/main_mcp_cliConnectors_ts.md) — 1 classes/types, 13 functions
- [`main/mcp/cloudConnectors.ts`](api/app-desktop-ts/main_mcp_cloudConnectors_ts.md) — 0 classes/types, 2 functions
- [`main/mcp/entryScan.ts`](api/app-desktop-ts/main_mcp_entryScan_ts.md) — 1 classes/types, 0 functions
- [`main/mcp/mcpExportsService.test.ts`](api/app-desktop-ts/main_mcp_mcpExportsService_test_ts.md) — 0 classes/types, 6 functions
- [`main/mcp/mcpExportsService.ts`](api/app-desktop-ts/main_mcp_mcpExportsService_ts.md) — 2 classes/types, 0 functions
- [`main/mcp/mcpKeyStore.ts`](api/app-desktop-ts/main_mcp_mcpKeyStore_ts.md) — 3 classes/types, 0 functions
- [`main/mcp/mcpMintClient.test.ts`](api/app-desktop-ts/main_mcp_mcpMintClient_test_ts.md) — 0 classes/types, 1 functions
- [`main/mcp/mcpMintClient.ts`](api/app-desktop-ts/main_mcp_mcpMintClient_ts.md) — 2 classes/types, 3 functions

### `main/meeting/`

- [`main/meeting/detector.test.ts`](api/app-desktop-ts/main_meeting_detector_test_ts.md) — 0 classes/types, 1 functions
- [`main/meeting/detector.ts`](api/app-desktop-ts/main_meeting_detector_ts.md) — 3 classes/types, 0 functions
- [`main/meeting/meetingMonitor.ts`](api/app-desktop-ts/main_meeting_meetingMonitor_ts.md) — 1 classes/types, 14 functions
- [`main/meeting/micConsentStore.ts`](api/app-desktop-ts/main_meeting_micConsentStore_ts.md) — 3 classes/types, 1 functions
- [`main/meeting/patterns.ts`](api/app-desktop-ts/main_meeting_patterns_ts.md) — 6 classes/types, 1 functions
- [`main/meeting/processSnapshot.ts`](api/app-desktop-ts/main_meeting_processSnapshot_ts.md) — 1 classes/types, 2 functions

### `main/memoryCleanup/`

- [`main/memoryCleanup/bulkDelete.ts`](api/app-desktop-ts/main_memoryCleanup_bulkDelete_ts.md) — 5 classes/types, 1 functions

### `main/memoryExport/`

- [`main/memoryExport/notion.test.ts`](api/app-desktop-ts/main_memoryExport_notion_test_ts.md) — 0 classes/types, 2 functions
- [`main/memoryExport/notion.ts`](api/app-desktop-ts/main_memoryExport_notion_ts.md) — 0 classes/types, 1 functions

### `main/memoryImport/`

- [`main/memoryImport/parse.ts`](api/app-desktop-ts/main_memoryImport_parse_ts.md) — 0 classes/types, 4 functions

### `main/observability/`

- [`main/observability/backendDegraded.ts`](api/app-desktop-ts/main_observability_backendDegraded_ts.md) — 0 classes/types, 2 functions
- [`main/observability/fallback.ts`](api/app-desktop-ts/main_observability_fallback_ts.md) — 1 classes/types, 0 functions
- [`main/observability/rateLimitDegraded.ts`](api/app-desktop-ts/main_observability_rateLimitDegraded_ts.md) — 3 classes/types, 0 functions

### `main/ocr/`

- [`main/ocr/helperProcess.test.ts`](api/app-desktop-ts/main_ocr_helperProcess_test_ts.md) — 1 classes/types, 1 functions
- [`main/ocr/helperProcess.ts`](api/app-desktop-ts/main_ocr_helperProcess_ts.md) — 2 classes/types, 0 functions
- [`main/ocr/helperProtocol.ts`](api/app-desktop-ts/main_ocr_helperProtocol_ts.md) — 1 classes/types, 0 functions
- [`main/ocr/linuxHelper.integration.test.ts`](api/app-desktop-ts/main_ocr_linuxHelper_integration_test_ts.md) — 0 classes/types, 1 functions

### `main/rewind/`

- [`main/rewind/captureDecision.test.ts`](api/app-desktop-ts/main_rewind_captureDecision_test_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/captureDecision.ts`](api/app-desktop-ts/main_rewind_captureDecision_ts.md) — 1 classes/types, 2 functions
- [`main/rewind/captureDirective.ts`](api/app-desktop-ts/main_rewind_captureDirective_ts.md) — 1 classes/types, 1 functions
- [`main/rewind/captureService.ts`](api/app-desktop-ts/main_rewind_captureService_ts.md) — 1 classes/types, 1 functions
- [`main/rewind/embedQueue.ts`](api/app-desktop-ts/main_rewind_embedQueue_ts.md) — 5 classes/types, 0 functions
- [`main/rewind/embedVector.ts`](api/app-desktop-ts/main_rewind_embedVector_ts.md) — 3 classes/types, 0 functions
- [`main/rewind/embeddingClient.ts`](api/app-desktop-ts/main_rewind_embeddingClient_ts.md) — 3 classes/types, 2 functions
- [`main/rewind/embeddingService.test.ts`](api/app-desktop-ts/main_rewind_embeddingService_test_ts.md) — 0 classes/types, 3 functions
- [`main/rewind/embeddingService.ts`](api/app-desktop-ts/main_rewind_embeddingService_ts.md) — 0 classes/types, 10 functions
- [`main/rewind/foregroundCaptureTrigger.test.ts`](api/app-desktop-ts/main_rewind_foregroundCaptureTrigger_test_ts.md) — 1 classes/types, 3 functions
- [`main/rewind/foregroundCaptureTrigger.ts`](api/app-desktop-ts/main_rewind_foregroundCaptureTrigger_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/frameFile.ts`](api/app-desktop-ts/main_rewind_frameFile_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/frameHash.test.ts`](api/app-desktop-ts/main_rewind_frameHash_test_ts.md) — 0 classes/types, 2 functions
- [`main/rewind/ocrPersist.ts`](api/app-desktop-ts/main_rewind_ocrPersist_ts.md) — 1 classes/types, 0 functions
- [`main/rewind/ocrService.test.ts`](api/app-desktop-ts/main_rewind_ocrService_test_ts.md) — 0 classes/types, 2 functions
- [`main/rewind/ocrService.ts`](api/app-desktop-ts/main_rewind_ocrService_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/orphanSelection.test.ts`](api/app-desktop-ts/main_rewind_orphanSelection_test_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/orphanSelection.ts`](api/app-desktop-ts/main_rewind_orphanSelection_ts.md) — 1 classes/types, 0 functions
- [`main/rewind/orphanSweep.ts`](api/app-desktop-ts/main_rewind_orphanSweep_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/rebuildIndex.test.ts`](api/app-desktop-ts/main_rewind_rebuildIndex_test_ts.md) — 0 classes/types, 3 functions
- [`main/rewind/rebuildIndex.ts`](api/app-desktop-ts/main_rewind_rebuildIndex_ts.md) — 0 classes/types, 2 functions
- [`main/rewind/rebuildSelection.test.ts`](api/app-desktop-ts/main_rewind_rebuildSelection_test_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/rebuildSelection.ts`](api/app-desktop-ts/main_rewind_rebuildSelection_ts.md) — 1 classes/types, 0 functions
- [`main/rewind/rewindFtsSearch.test.ts`](api/app-desktop-ts/main_rewind_rewindFtsSearch_test_ts.md) — 0 classes/types, 3 functions
- [`main/rewind/rewindGrouping.test.ts`](api/app-desktop-ts/main_rewind_rewindGrouping_test_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/rewindGrouping.ts`](api/app-desktop-ts/main_rewind_rewindGrouping_ts.md) — 1 classes/types, 2 functions
- [`main/rewind/rewindSearchOrdering.test.ts`](api/app-desktop-ts/main_rewind_rewindSearchOrdering_test_ts.md) — 0 classes/types, 2 functions
- [`main/rewind/rewindSearchQuery.ts`](api/app-desktop-ts/main_rewind_rewindSearchQuery_ts.md) — 0 classes/types, 5 functions
- [`main/rewind/rewindSettings.ts`](api/app-desktop-ts/main_rewind_rewindSettings_ts.md) — 0 classes/types, 2 functions
- [`main/rewind/sourceId.test.ts`](api/app-desktop-ts/main_rewind_sourceId_test_ts.md) — 0 classes/types, 1 functions
- [`main/rewind/sourceId.ts`](api/app-desktop-ts/main_rewind_sourceId_ts.md) — 2 classes/types, 5 functions
- [`main/rewind/vectorSearchMerge.ts`](api/app-desktop-ts/main_rewind_vectorSearchMerge_ts.md) — 1 classes/types, 0 functions

### `main/screenSynth/`

- [`main/screenSynth/state.ts`](api/app-desktop-ts/main_screenSynth_state_ts.md) — 0 classes/types, 2 functions

### `main/tasks/`

- [`main/tasks/parityWire.test.ts`](api/app-desktop-ts/main_tasks_parityWire_test_ts.md) — 2 classes/types, 0 functions
- [`main/tasks/taskEmbeddingService.test.ts`](api/app-desktop-ts/main_tasks_taskEmbeddingService_test_ts.md) — 0 classes/types, 1 functions
- [`main/tasks/taskEmbeddingService.ts`](api/app-desktop-ts/main_tasks_taskEmbeddingService_ts.md) — 2 classes/types, 10 functions
- [`main/tasks/taskSyncEngine.test.ts`](api/app-desktop-ts/main_tasks_taskSyncEngine_test_ts.md) — 1 classes/types, 2 functions
- [`main/tasks/taskSyncEngine.ts`](api/app-desktop-ts/main_tasks_taskSyncEngine_ts.md) — 3 classes/types, 22 functions

### `main/usage/`

- [`main/usage/activityReporter.ts`](api/app-desktop-ts/main_usage_activityReporter_ts.md) — 1 classes/types, 8 functions
- [`main/usage/foregroundMonitor.ts`](api/app-desktop-ts/main_usage_foregroundMonitor_ts.md) — 0 classes/types, 2 functions
- [`main/usage/linuxForeground.ts`](api/app-desktop-ts/main_usage_linuxForeground_ts.md) — 0 classes/types, 3 functions
- [`main/usage/nativeForeground.ts`](api/app-desktop-ts/main_usage_nativeForeground_ts.md) — 4 classes/types, 1 functions
- [`main/usage/usageAccumulator.ts`](api/app-desktop-ts/main_usage_usageAccumulator_ts.md) — 2 classes/types, 0 functions
- [`main/usage/usageDay.ts`](api/app-desktop-ts/main_usage_usageDay_ts.md) — 0 classes/types, 1 functions
- [`main/usage/usageSettings.ts`](api/app-desktop-ts/main_usage_usageSettings_ts.md) — 0 classes/types, 2 functions
- [`main/usage/userAssist.ts`](api/app-desktop-ts/main_usage_userAssist_ts.md) — 2 classes/types, 1 functions
- [`main/usage/userAssistRegistry.ts`](api/app-desktop-ts/main_usage_userAssistRegistry_ts.md) — 2 classes/types, 1 functions
- [`main/usage/userAssistSeed.ts`](api/app-desktop-ts/main_usage_userAssistSeed_ts.md) — 0 classes/types, 1 functions

### `main/voice/`

- [`main/voice/flightRecorder.test.ts`](api/app-desktop-ts/main_voice_flightRecorder_test_ts.md) — 0 classes/types, 1 functions
- [`main/voice/flightRecorder.ts`](api/app-desktop-ts/main_voice_flightRecorder_ts.md) — 3 classes/types, 0 functions
- [`main/voice/invariants.ts`](api/app-desktop-ts/main_voice_invariants_ts.md) — 2 classes/types, 0 functions
- [`main/voice/voicePlaneIpc.ts`](api/app-desktop-ts/main_voice_voicePlaneIpc_ts.md) — 0 classes/types, 1 functions

### `preload/`

- [`preload/index.d.ts`](api/app-desktop-ts/preload_index_d_ts.md) — 1 classes/types, 0 functions

### `renderer/src/`

- [`renderer/src/App.tsx`](api/app-desktop-ts/renderer_src_App_tsx.md) — 0 classes/types, 4 functions
- [`renderer/src/capture/AudioSessionHost.ts`](api/app-desktop-ts/renderer_src_capture_AudioSessionHost_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/capture/MeetingSessionHost.test.tsx`](api/app-desktop-ts/renderer_src_capture_MeetingSessionHost_test_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/capture/MeetingSessionHost.tsx`](api/app-desktop-ts/renderer_src_capture_MeetingSessionHost_tsx.md) — 1 classes/types, 2 functions
- [`renderer/src/capture/PttCaptureHost.ts`](api/app-desktop-ts/renderer_src_capture_PttCaptureHost_ts.md) — 1 classes/types, 8 functions
- [`renderer/src/capture/ScreenSessionHost.tsx`](api/app-desktop-ts/renderer_src_capture_ScreenSessionHost_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/capture/assistantGate.ts`](api/app-desktop-ts/renderer_src_capture_assistantGate_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/capture/liveMicSession.test.ts`](api/app-desktop-ts/renderer_src_capture_liveMicSession_test_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/capture/liveMicSession.ts`](api/app-desktop-ts/renderer_src_capture_liveMicSession_ts.md) — 1 classes/types, 2 functions
- [`renderer/src/capture/liveRescue.ts`](api/app-desktop-ts/renderer_src_capture_liveRescue_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/capture/liveStore.ts`](api/app-desktop-ts/renderer_src_capture_liveStore_ts.md) — 0 classes/types, 6 functions
- [`renderer/src/capture/meetingSession.test.ts`](api/app-desktop-ts/renderer_src_capture_meetingSession_test_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/capture/meetingSession.ts`](api/app-desktop-ts/renderer_src_capture_meetingSession_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/capture/pttGraph.rebuild.test.ts`](api/app-desktop-ts/renderer_src_capture_pttGraph_rebuild_test_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/capture/pttGraph.test.ts`](api/app-desktop-ts/renderer_src_capture_pttGraph_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/capture/pttGraph.ts`](api/app-desktop-ts/renderer_src_capture_pttGraph_ts.md) — 3 classes/types, 10 functions
- [`renderer/src/components/Markdown.tsx`](api/app-desktop-ts/renderer_src_components_Markdown_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/SandboxBadge.tsx`](api/app-desktop-ts/renderer_src_components_SandboxBadge_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/apps/AddReviewDialog.tsx`](api/app-desktop-ts/renderer_src_components_apps_AddReviewDialog_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/apps/AppDetailSheet.test.tsx`](api/app-desktop-ts/renderer_src_components_apps_AppDetailSheet_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/apps/AppDetailSheet.tsx`](api/app-desktop-ts/renderer_src_components_apps_AppDetailSheet_tsx.md) — 1 classes/types, 2 functions
- [`renderer/src/components/bar/AgentPillView.tsx`](api/app-desktop-ts/renderer_src_components_bar_AgentPillView_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/bar/BarApp.test.tsx`](api/app-desktop-ts/renderer_src_components_bar_BarApp_test_tsx.md) — 1 classes/types, 3 functions
- [`renderer/src/components/bar/BarApp.tsx`](api/app-desktop-ts/renderer_src_components_bar_BarApp_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/bar/BarChatSurface.test.tsx`](api/app-desktop-ts/renderer_src_components_bar_BarChatSurface_test_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/bar/BarChatSurface.tsx`](api/app-desktop-ts/renderer_src_components_bar_BarChatSurface_tsx.md) — 2 classes/types, 3 functions
- [`renderer/src/components/bar/agentPillTranscript.ts`](api/app-desktop-ts/renderer_src_components_bar_agentPillTranscript_ts.md) — 1 classes/types, 3 functions
- [`renderer/src/components/bar/agentPills.ts`](api/app-desktop-ts/renderer_src_components_bar_agentPills_ts.md) — 2 classes/types, 4 functions
- [`renderer/src/components/bar/barDisplay.ts`](api/app-desktop-ts/renderer_src_components_bar_barDisplay_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/components/bar/barSend.ts`](api/app-desktop-ts/renderer_src_components_bar_barSend_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/components/chat/AgentThreadCard.tsx`](api/app-desktop-ts/renderer_src_components_chat_AgentThreadCard_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/chat/ChatAppPicker.test.tsx`](api/app-desktop-ts/renderer_src_components_chat_ChatAppPicker_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/chat/ChatAppPicker.tsx`](api/app-desktop-ts/renderer_src_components_chat_ChatAppPicker_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/chat/ChatEvidenceCard.tsx`](api/app-desktop-ts/renderer_src_components_chat_ChatEvidenceCard_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/chat/ChatMessages.perf.test.tsx`](api/app-desktop-ts/renderer_src_components_chat_ChatMessages_perf_test_tsx.md) — 0 classes/types, 3 functions
- [`renderer/src/components/chat/HistorySessionRow.tsx`](api/app-desktop-ts/renderer_src_components_chat_HistorySessionRow_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/chat/HubChatHeader.tsx`](api/app-desktop-ts/renderer_src_components_chat_HubChatHeader_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/consent/BackgroundConsentControls.tsx`](api/app-desktop-ts/renderer_src_components_consent_BackgroundConsentControls_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/conversations/ConversationListRow.test.tsx`](api/app-desktop-ts/renderer_src_components_conversations_ConversationListRow_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/ConversationListRow.tsx`](api/app-desktop-ts/renderer_src_components_conversations_ConversationListRow_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/ConversationRowContextMenu.tsx`](api/app-desktop-ts/renderer_src_components_conversations_ConversationRowContextMenu_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/DateFilterButton.tsx`](api/app-desktop-ts/renderer_src_components_conversations_DateFilterButton_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/conversations/FolderTabsStrip.tsx`](api/app-desktop-ts/renderer_src_components_conversations_FolderTabsStrip_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/ModalShell.test.tsx`](api/app-desktop-ts/renderer_src_components_conversations_ModalShell_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/ModalShell.tsx`](api/app-desktop-ts/renderer_src_components_conversations_ModalShell_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/MoveToFolderMenu.test.tsx`](api/app-desktop-ts/renderer_src_components_conversations_MoveToFolderMenu_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/conversations/SelectionActionBar.test.tsx`](api/app-desktop-ts/renderer_src_components_conversations_SelectionActionBar_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/conversations/TranscriptDrawer.tsx`](api/app-desktop-ts/renderer_src_components_conversations_TranscriptDrawer_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/edge/Companion.test.ts`](api/app-desktop-ts/renderer_src_components_edge_Companion_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/components/edge/Companion.tsx`](api/app-desktop-ts/renderer_src_components_edge_Companion_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/edge/DayTimeline.tsx`](api/app-desktop-ts/renderer_src_components_edge_DayTimeline_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/edge/DeviceDetail.tsx`](api/app-desktop-ts/renderer_src_components_edge_DeviceDetail_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/edge/DeviceSignals.tsx`](api/app-desktop-ts/renderer_src_components_edge_DeviceSignals_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/edge/EdgeSettings.tsx`](api/app-desktop-ts/renderer_src_components_edge_EdgeSettings_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/edge/LiveDesktop.test.tsx`](api/app-desktop-ts/renderer_src_components_edge_LiveDesktop_test_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/edge/LiveDesktop.tsx`](api/app-desktop-ts/renderer_src_components_edge_LiveDesktop_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/edge/TaskDesk.tsx`](api/app-desktop-ts/renderer_src_components_edge_TaskDesk_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/edge/TaskGraphs.tsx`](api/app-desktop-ts/renderer_src_components_edge_TaskGraphs_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/edge/useResource.ts`](api/app-desktop-ts/renderer_src_components_edge_useResource_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/components/goals/GoalCelebration.tsx`](api/app-desktop-ts/renderer_src_components_goals_GoalCelebration_tsx.md) — 2 classes/types, 2 functions
- [`renderer/src/components/goals/GoalInsightPanel.test.tsx`](api/app-desktop-ts/renderer_src_components_goals_GoalInsightPanel_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/goals/GoalInsightPanel.tsx`](api/app-desktop-ts/renderer_src_components_goals_GoalInsightPanel_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/graph/BrainGraph.tsx`](api/app-desktop-ts/renderer_src_components_graph_BrainGraph_tsx.md) — 2 classes/types, 5 functions
- [`renderer/src/components/home/HomeGoalsChips.tsx`](api/app-desktop-ts/renderer_src_components_home_HomeGoalsChips_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/home/QuickGoalsWidget.tsx`](api/app-desktop-ts/renderer_src_components_home_QuickGoalsWidget_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/home/QuickTaskWidget.tsx`](api/app-desktop-ts/renderer_src_components_home_QuickTaskWidget_tsx.md) — 0 classes/types, 3 functions
- [`renderer/src/components/home/hub/HomeHub.test.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HomeHub_test_tsx.md) — 2 classes/types, 0 functions
- [`renderer/src/components/home/hub/HomeHub.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HomeHub_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/home/hub/HubChatPanel.test.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HubChatPanel_test_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/home/hub/HubConnectPanel.test.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HubConnectPanel_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/home/hub/HubConnectPanel.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HubConnectPanel_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/home/hub/HubHeader.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HubHeader_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/home/hub/HubPanelsRibbon.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HubPanelsRibbon_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/home/hub/HubStatRibbon.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_HubStatRibbon_tsx.md) — 2 classes/types, 0 functions
- [`renderer/src/components/home/hub/connections/ConnectTray.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_connections_ConnectTray_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/home/hub/connections/ConnectionsPanel.test.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_connections_ConnectionsPanel_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/home/hub/connections/ConnectorBrandMark.tsx`](api/app-desktop-ts/renderer_src_components_home_hub_connections_ConnectorBrandMark_tsx.md) — 0 classes/types, 6 functions
- [`renderer/src/components/home/hub/connections/xConnectorView.ts`](api/app-desktop-ts/renderer_src_components_home_hub_connections_xConnectorView_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/components/home/hub/hubConnectSlot.ts`](api/app-desktop-ts/renderer_src_components_home_hub_hubConnectSlot_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/components/home/hub/hubHomeWidgetsSlot.ts`](api/app-desktop-ts/renderer_src_components_home_hub_hubHomeWidgetsSlot_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/components/home/hub/hubStatsCache.ts`](api/app-desktop-ts/renderer_src_components_home_hub_hubStatsCache_ts.md) — 1 classes/types, 3 functions
- [`renderer/src/components/insight/InsightToast.test.tsx`](api/app-desktop-ts/renderer_src_components_insight_InsightToast_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/layout/AppChrome.test.tsx`](api/app-desktop-ts/renderer_src_components_layout_AppChrome_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/layout/DevicePresence.tsx`](api/app-desktop-ts/renderer_src_components_layout_DevicePresence_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/layout/MainViews.test.tsx`](api/app-desktop-ts/renderer_src_components_layout_MainViews_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/layout/MainViews.tsx`](api/app-desktop-ts/renderer_src_components_layout_MainViews_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/memories/MemoryCard.memo.test.tsx`](api/app-desktop-ts/renderer_src_components_memories_MemoryCard_memo_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/memories/MemoryCard.tsx`](api/app-desktop-ts/renderer_src_components_memories_MemoryCard_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/memories/MemoryDetailSheet.tsx`](api/app-desktop-ts/renderer_src_components_memories_MemoryDetailSheet_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/memories/MemoryFilterBar.tsx`](api/app-desktop-ts/renderer_src_components_memories_MemoryFilterBar_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/memories/UndoDeleteToast.tsx`](api/app-desktop-ts/renderer_src_components_memories_UndoDeleteToast_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/orb/Orb.parked.test.tsx`](api/app-desktop-ts/renderer_src_components_orb_Orb_parked_test_tsx.md) — 0 classes/types, 9 functions
- [`renderer/src/components/orb/Orb.test.tsx`](api/app-desktop-ts/renderer_src_components_orb_Orb_test_tsx.md) — 0 classes/types, 6 functions
- [`renderer/src/components/orb/Orb.tsx`](api/app-desktop-ts/renderer_src_components_orb_Orb_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/recording/LiveMirrorHost.test.tsx`](api/app-desktop-ts/renderer_src_components_recording_LiveMirrorHost_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/recording/LiveMirrorHost.tsx`](api/app-desktop-ts/renderer_src_components_recording_LiveMirrorHost_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/recording/LiveNotesPanel.tsx`](api/app-desktop-ts/renderer_src_components_recording_LiveNotesPanel_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/rewind/RewindCaptureHost.test.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindCaptureHost_test_tsx.md) — 1 classes/types, 7 functions
- [`renderer/src/components/rewind/RewindCaptureHost.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindCaptureHost_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/rewind/RewindDatePicker.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindDatePicker_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/rewind/RewindPlayer.loading.test.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindPlayer_loading_test_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/rewind/RewindThumbnailStrip.test.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindThumbnailStrip_test_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/rewind/RewindTimelineBar.test.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindTimelineBar_test_tsx.md) — 1 classes/types, 2 functions
- [`renderer/src/components/rewind/RewindTimelineBar.tsx`](api/app-desktop-ts/renderer_src_components_rewind_RewindTimelineBar_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/rewind/SearchResultsFilmstrip.tsx`](api/app-desktop-ts/renderer_src_components_rewind_SearchResultsFilmstrip_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/settings/GoogleCalendarSelectionPanel.test.tsx`](api/app-desktop-ts/renderer_src_components_settings_GoogleCalendarSelectionPanel_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/settings/SettingsTabRail.test.tsx`](api/app-desktop-ts/renderer_src_components_settings_SettingsTabRail_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/settings/controls/sliderMath.ts`](api/app-desktop-ts/renderer_src_components_settings_controls_sliderMath_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/components/settings/searchContext.ts`](api/app-desktop-ts/renderer_src_components_settings_searchContext_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/components/settings/tabs/AboutTab.tsx`](api/app-desktop-ts/renderer_src_components_settings_tabs_AboutTab_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/settings/tabs/AgentsTab.tsx`](api/app-desktop-ts/renderer_src_components_settings_tabs_AgentsTab_tsx.md) — 4 classes/types, 0 functions
- [`renderer/src/components/settings/tabs/GeneralTab.tsx`](api/app-desktop-ts/renderer_src_components_settings_tabs_GeneralTab_tsx.md) — 0 classes/types, 6 functions
- [`renderer/src/components/settings/tabs/PlanUsageTab.cancelPending.test.tsx`](api/app-desktop-ts/renderer_src_components_settings_tabs_PlanUsageTab_cancelPending_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/settings/tabs/PlanUsageTab.test.tsx`](api/app-desktop-ts/renderer_src_components_settings_tabs_PlanUsageTab_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/settings/tabs/PlanUsageTab.tsx`](api/app-desktop-ts/renderer_src_components_settings_tabs_PlanUsageTab_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/signLanguage/SignAvatar.tsx`](api/app-desktop-ts/renderer_src_components_signLanguage_SignAvatar_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/signLanguage/SignOverlay.test.tsx`](api/app-desktop-ts/renderer_src_components_signLanguage_SignOverlay_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/signLanguage/SignVideo.tsx`](api/app-desktop-ts/renderer_src_components_signLanguage_SignVideo_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/signLanguage/SignWritingView.tsx`](api/app-desktop-ts/renderer_src_components_signLanguage_SignWritingView_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/tasks/RoutineLauncher.tsx`](api/app-desktop-ts/renderer_src_components_tasks_RoutineLauncher_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/tray/ThothQuickPanel.tsx`](api/app-desktop-ts/renderer_src_components_tray_ThothQuickPanel_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/ui/AppCrashScreen.test.tsx`](api/app-desktop-ts/renderer_src_components_ui_AppCrashScreen_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/components/ui/Badge.tsx`](api/app-desktop-ts/renderer_src_components_ui_Badge_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/ui/BrandImage.tsx`](api/app-desktop-ts/renderer_src_components_ui_BrandImage_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/ui/Button.tsx`](api/app-desktop-ts/renderer_src_components_ui_Button_tsx.md) — 1 classes/types, 1 functions
- [`renderer/src/components/ui/Card.tsx`](api/app-desktop-ts/renderer_src_components_ui_Card_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/ui/DbRecoveryNotice.test.tsx`](api/app-desktop-ts/renderer_src_components_ui_DbRecoveryNotice_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/ui/DbRecoveryNotice.tsx`](api/app-desktop-ts/renderer_src_components_ui_DbRecoveryNotice_tsx.md) — 2 classes/types, 1 functions
- [`renderer/src/components/ui/DegradedModeNotice.test.tsx`](api/app-desktop-ts/renderer_src_components_ui_DegradedModeNotice_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/ui/ErrorBoundary.tsx`](api/app-desktop-ts/renderer_src_components_ui_ErrorBoundary_tsx.md) — 3 classes/types, 0 functions
- [`renderer/src/components/ui/Modal.tsx`](api/app-desktop-ts/renderer_src_components_ui_Modal_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/ui/Pill.tsx`](api/app-desktop-ts/renderer_src_components_ui_Pill_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/ui/RewindCaptureNotice.test.tsx`](api/app-desktop-ts/renderer_src_components_ui_RewindCaptureNotice_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/components/ui/Toggle.tsx`](api/app-desktop-ts/renderer_src_components_ui_Toggle_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/components/voice/VoiceSessionSurface.tsx`](api/app-desktop-ts/renderer_src_components_voice_VoiceSessionSurface_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/env.d.ts`](api/app-desktop-ts/renderer_src_env_d_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/hooks/useAgentPills.test.tsx`](api/app-desktop-ts/renderer_src_hooks_useAgentPills_test_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/hooks/useAgentPills.ts`](api/app-desktop-ts/renderer_src_hooks_useAgentPills_ts.md) — 1 classes/types, 6 functions
- [`renderer/src/hooks/useChat.persona.test.tsx`](api/app-desktop-ts/renderer_src_hooks_useChat_persona_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/hooks/useChat.pimono.test.tsx`](api/app-desktop-ts/renderer_src_hooks_useChat_pimono_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/hooks/useChat.test.tsx`](api/app-desktop-ts/renderer_src_hooks_useChat_test_tsx.md) — 0 classes/types, 3 functions
- [`renderer/src/hooks/useChat.ts`](api/app-desktop-ts/renderer_src_hooks_useChat_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/hooks/useChatSessions.test.ts`](api/app-desktop-ts/renderer_src_hooks_useChatSessions_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/hooks/useChatSessions.ts`](api/app-desktop-ts/renderer_src_hooks_useChatSessions_ts.md) — 2 classes/types, 1 functions
- [`renderer/src/hooks/useChordRecorder.ts`](api/app-desktop-ts/renderer_src_hooks_useChordRecorder_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/hooks/useHubWarmLifecycle.test.tsx`](api/app-desktop-ts/renderer_src_hooks_useHubWarmLifecycle_test_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/hooks/useIsVisible.test.ts`](api/app-desktop-ts/renderer_src_hooks_useIsVisible_test_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/hooks/useKnowledgeGraph.rebuild.test.tsx`](api/app-desktop-ts/renderer_src_hooks_useKnowledgeGraph_rebuild_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/hooks/useKnowledgeGraph.ts`](api/app-desktop-ts/renderer_src_hooks_useKnowledgeGraph_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/hooks/useMemories.test.ts`](api/app-desktop-ts/renderer_src_hooks_useMemories_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/hooks/useMemories.ts`](api/app-desktop-ts/renderer_src_hooks_useMemories_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/hooks/usePushToTalk.test.tsx`](api/app-desktop-ts/renderer_src_hooks_usePushToTalk_test_tsx.md) — 2 classes/types, 2 functions
- [`renderer/src/hooks/usePushToTalk.ts`](api/app-desktop-ts/renderer_src_hooks_usePushToTalk_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/hooks/useRecorder.ts`](api/app-desktop-ts/renderer_src_hooks_useRecorder_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/hooks/useRewind.test.ts`](api/app-desktop-ts/renderer_src_hooks_useRewind_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/hooks/useRewind.ts`](api/app-desktop-ts/renderer_src_hooks_useRewind_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/hooks/useVoicePlaneSupervisor.ts`](api/app-desktop-ts/renderer_src_hooks_useVoicePlaneSupervisor_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/actionPlanner.ts`](api/app-desktop-ts/renderer_src_lib_actionPlanner_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/agentLLM.ts`](api/app-desktop-ts/renderer_src_lib_agentLLM_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/agentTask.ts`](api/app-desktop-ts/renderer_src_lib_agentTask_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/aiProfileHost.test.ts`](api/app-desktop-ts/renderer_src_lib_aiProfileHost_test_ts.md) — 1 classes/types, 4 functions
- [`renderer/src/lib/aiProfileHost.ts`](api/app-desktop-ts/renderer_src_lib_aiProfileHost_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/analytics.ts`](api/app-desktop-ts/renderer_src_lib_analytics_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/apiClient.test.ts`](api/app-desktop-ts/renderer_src_lib_apiClient_test_ts.md) — 2 classes/types, 1 functions
- [`renderer/src/lib/apiClient.ts`](api/app-desktop-ts/renderer_src_lib_apiClient_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/appCatalog.ts`](api/app-desktop-ts/renderer_src_lib_appCatalog_ts.md) — 4 classes/types, 0 functions
- [`renderer/src/lib/appInstall.ts`](api/app-desktop-ts/renderer_src_lib_appInstall_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/appLifetimeJobs.test.tsx`](api/app-desktop-ts/renderer_src_lib_appLifetimeJobs_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/appMemories.test.ts`](api/app-desktop-ts/renderer_src_lib_appMemories_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/appRanking.ts`](api/app-desktop-ts/renderer_src_lib_appRanking_ts.md) — 1 classes/types, 2 functions
- [`renderer/src/lib/appSelection.test.ts`](api/app-desktop-ts/renderer_src_lib_appSelection_test_ts.md) — 0 classes/types, 4 functions
- [`renderer/src/lib/appSelection.ts`](api/app-desktop-ts/renderer_src_lib_appSelection_ts.md) — 0 classes/types, 5 functions
- [`renderer/src/lib/authSession.test.ts`](api/app-desktop-ts/renderer_src_lib_authSession_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/automationPlan.ts`](api/app-desktop-ts/renderer_src_lib_automationPlan_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/billing.test.ts`](api/app-desktop-ts/renderer_src_lib_billing_test_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/billing.ts`](api/app-desktop-ts/renderer_src_lib_billing_ts.md) — 3 classes/types, 3 functions
- [`renderer/src/lib/billingPlans.ts`](api/app-desktop-ts/renderer_src_lib_billingPlans_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/byokKeys.test.ts`](api/app-desktop-ts/renderer_src_lib_byokKeys_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/calendarConnect.ts`](api/app-desktop-ts/renderer_src_lib_calendarConnect_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/capture/captureEngine.ts`](api/app-desktop-ts/renderer_src_lib_capture_captureEngine_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/capture/loopbackClassifier.ts`](api/app-desktop-ts/renderer_src_lib_capture_loopbackClassifier_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/capture/loopbackMusicFilter.ts`](api/app-desktop-ts/renderer_src_lib_capture_loopbackMusicFilter_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/capture/musicGate.test.ts`](api/app-desktop-ts/renderer_src_lib_capture_musicGate_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/capture/musicGate.ts`](api/app-desktop-ts/renderer_src_lib_capture_musicGate_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/capture/pcmCore.test.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmCore_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/capture/pcmPipeline.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmPipeline_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/capture/pcmRing.test.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmRing_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/capture/pcmRing.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmRing_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/capture/pcmWorklet.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmWorklet_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/capture/pcmWorkletCore.test.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmWorkletCore_test_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/capture/pcmWorkletCore.ts`](api/app-desktop-ts/renderer_src_lib_capture_pcmWorkletCore_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/capture/pipelineHandle.test.ts`](api/app-desktop-ts/renderer_src_lib_capture_pipelineHandle_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/capture/pipelineHandle.ts`](api/app-desktop-ts/renderer_src_lib_capture_pipelineHandle_ts.md) — 5 classes/types, 0 functions
- [`renderer/src/lib/capture/speechTicker.ts`](api/app-desktop-ts/renderer_src_lib_capture_speechTicker_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/capture/vadGate.test.ts`](api/app-desktop-ts/renderer_src_lib_capture_vadGate_test_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/capture/vadGate.ts`](api/app-desktop-ts/renderer_src_lib_capture_vadGate_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/capture/vadModel.ts`](api/app-desktop-ts/renderer_src_lib_capture_vadModel_ts.md) — 1 classes/types, 3 functions
- [`renderer/src/lib/capture/yamnetClassifier.ts`](api/app-desktop-ts/renderer_src_lib_capture_yamnetClassifier_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/chatApps.test.ts`](api/app-desktop-ts/renderer_src_lib_chatApps_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/chatApps.ts`](api/app-desktop-ts/renderer_src_lib_chatApps_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/chatAttachmentUpload.ts`](api/app-desktop-ts/renderer_src_lib_chatAttachmentUpload_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/chatAttachments.test.ts`](api/app-desktop-ts/renderer_src_lib_chatAttachments_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/chatAttachments.ts`](api/app-desktop-ts/renderer_src_lib_chatAttachments_ts.md) — 3 classes/types, 1 functions
- [`renderer/src/lib/chatConversation.test.ts`](api/app-desktop-ts/renderer_src_lib_chatConversation_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/chatConversation.ts`](api/app-desktop-ts/renderer_src_lib_chatConversation_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/chatQuotaGate.ts`](api/app-desktop-ts/renderer_src_lib_chatQuotaGate_ts.md) — 2 classes/types, 1 functions
- [`renderer/src/lib/chatSessionsClient.ts`](api/app-desktop-ts/renderer_src_lib_chatSessionsClient_ts.md) — 6 classes/types, 2 functions
- [`renderer/src/lib/chatSessionsView.ts`](api/app-desktop-ts/renderer_src_lib_chatSessionsView_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/claudeSignIn.test.ts`](api/app-desktop-ts/renderer_src_lib_claudeSignIn_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/claudeSignIn.ts`](api/app-desktop-ts/renderer_src_lib_claudeSignIn_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/clientDevice.test.ts`](api/app-desktop-ts/renderer_src_lib_clientDevice_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/clientDevice.ts`](api/app-desktop-ts/renderer_src_lib_clientDevice_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/connectorSynthesis.ts`](api/app-desktop-ts/renderer_src_lib_connectorSynthesis_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/conversations/filtering.ts`](api/app-desktop-ts/renderer_src_lib_conversations_filtering_ts.md) — 4 classes/types, 1 functions
- [`renderer/src/lib/conversations/optimistic.test.ts`](api/app-desktop-ts/renderer_src_lib_conversations_optimistic_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/conversations/speakers.ts`](api/app-desktop-ts/renderer_src_lib_conversations_speakers_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/dev/animBench.ts`](api/app-desktop-ts/renderer_src_lib_dev_animBench_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/encryptedAuthPersistence.test.ts`](api/app-desktop-ts/renderer_src_lib_encryptedAuthPersistence_test_ts.md) — 1 classes/types, 2 functions
- [`renderer/src/lib/encryptedAuthPersistence.ts`](api/app-desktop-ts/renderer_src_lib_encryptedAuthPersistence_ts.md) — 2 classes/types, 2 functions
- [`renderer/src/lib/fileEndpoint.ts`](api/app-desktop-ts/renderer_src_lib_fileEndpoint_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/floorContext.ts`](api/app-desktop-ts/renderer_src_lib_floorContext_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/fontScale.ts`](api/app-desktop-ts/renderer_src_lib_fontScale_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/geminiClient.test.ts`](api/app-desktop-ts/renderer_src_lib_geminiClient_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/geminiClient.ts`](api/app-desktop-ts/renderer_src_lib_geminiClient_ts.md) — 2 classes/types, 1 functions
- [`renderer/src/lib/goalVisuals.ts`](api/app-desktop-ts/renderer_src_lib_goalVisuals_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/googleCalendarSelection.ts`](api/app-desktop-ts/renderer_src_lib_googleCalendarSelection_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/graphDisplay.ts`](api/app-desktop-ts/renderer_src_lib_graphDisplay_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/kgGraph.ts`](api/app-desktop-ts/renderer_src_lib_kgGraph_ts.md) — 3 classes/types, 1 functions
- [`renderer/src/lib/kgSynthesis.ts`](api/app-desktop-ts/renderer_src_lib_kgSynthesis_ts.md) — 2 classes/types, 3 functions
- [`renderer/src/lib/knowledgeGraphClient.ts`](api/app-desktop-ts/renderer_src_lib_knowledgeGraphClient_ts.md) — 3 classes/types, 1 functions
- [`renderer/src/lib/knowledgeGraphMap.ts`](api/app-desktop-ts/renderer_src_lib_knowledgeGraphMap_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/languages.ts`](api/app-desktop-ts/renderer_src_lib_languages_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/liveConversation.ts`](api/app-desktop-ts/renderer_src_lib_liveConversation_ts.md) — 0 classes/types, 14 functions
- [`renderer/src/lib/liveNotes/liveNotesAccumulator.test.ts`](api/app-desktop-ts/renderer_src_lib_liveNotes_liveNotesAccumulator_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/liveNotes/liveNotesAccumulator.ts`](api/app-desktop-ts/renderer_src_lib_liveNotes_liveNotesAccumulator_ts.md) — 3 classes/types, 1 functions
- [`renderer/src/lib/liveNotes/liveNotesMonitor.test.ts`](api/app-desktop-ts/renderer_src_lib_liveNotes_liveNotesMonitor_test_ts.md) — 0 classes/types, 4 functions
- [`renderer/src/lib/liveNotes/liveNotesMonitor.ts`](api/app-desktop-ts/renderer_src_lib_liveNotes_liveNotesMonitor_ts.md) — 3 classes/types, 2 functions
- [`renderer/src/lib/localAgent.ts`](api/app-desktop-ts/renderer_src_lib_localAgent_ts.md) — 1 classes/types, 4 functions
- [`renderer/src/lib/localAgentProtocol.ts`](api/app-desktop-ts/renderer_src_lib_localAgentProtocol_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/localTasks.ts`](api/app-desktop-ts/renderer_src_lib_localTasks_ts.md) — 4 classes/types, 0 functions
- [`renderer/src/lib/mcpConnect.ts`](api/app-desktop-ts/renderer_src_lib_mcpConnect_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/memoriesBulk.test.ts`](api/app-desktop-ts/renderer_src_lib_memoriesBulk_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/memoriesBulk.ts`](api/app-desktop-ts/renderer_src_lib_memoriesBulk_ts.md) — 4 classes/types, 1 functions
- [`renderer/src/lib/memoryCleanup.test.ts`](api/app-desktop-ts/renderer_src_lib_memoryCleanup_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/memoryCleanup.ts`](api/app-desktop-ts/renderer_src_lib_memoryCleanup_ts.md) — 2 classes/types, 2 functions
- [`renderer/src/lib/memoryExport.test.ts`](api/app-desktop-ts/renderer_src_lib_memoryExport_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/memoryExtract.ts`](api/app-desktop-ts/renderer_src_lib_memoryExtract_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/memoryFilters.test.ts`](api/app-desktop-ts/renderer_src_lib_memoryFilters_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/memoryFilters.ts`](api/app-desktop-ts/renderer_src_lib_memoryFilters_ts.md) — 1 classes/types, 2 functions
- [`renderer/src/lib/memoryRank.ts`](api/app-desktop-ts/renderer_src_lib_memoryRank_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/messagesSse.ts`](api/app-desktop-ts/renderer_src_lib_messagesSse_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/omiApi.generated.ts`](api/app-desktop-ts/renderer_src_lib_omiApi_generated_ts.md) — 819 classes/types, 0 functions
- [`renderer/src/lib/omiListenClient.test.ts`](api/app-desktop-ts/renderer_src_lib_omiListenClient_test_ts.md) — 1 classes/types, 4 functions
- [`renderer/src/lib/omiListenClient.ts`](api/app-desktop-ts/renderer_src_lib_omiListenClient_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/onboardingImportCounts.ts`](api/app-desktop-ts/renderer_src_lib_onboardingImportCounts_ts.md) — 2 classes/types, 3 functions
- [`renderer/src/lib/overlayShortcut.ts`](api/app-desktop-ts/renderer_src_lib_overlayShortcut_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/pageCache.ts`](api/app-desktop-ts/renderer_src_lib_pageCache_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/parityContracts.test.ts`](api/app-desktop-ts/renderer_src_lib_parityContracts_test_ts.md) — 3 classes/types, 1 functions
- [`renderer/src/lib/pasteImport.test.ts`](api/app-desktop-ts/renderer_src_lib_pasteImport_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/pendingConversations.ts`](api/app-desktop-ts/renderer_src_lib_pendingConversations_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/persistentCache.ts`](api/app-desktop-ts/renderer_src_lib_persistentCache_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/piMonoAuthHost.test.ts`](api/app-desktop-ts/renderer_src_lib_piMonoAuthHost_test_ts.md) — 1 classes/types, 4 functions
- [`renderer/src/lib/piMonoAuthHost.ts`](api/app-desktop-ts/renderer_src_lib_piMonoAuthHost_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/preferences.ts`](api/app-desktop-ts/renderer_src_lib_preferences_ts.md) — 1 classes/types, 2 functions
- [`renderer/src/lib/presence.ts`](api/app-desktop-ts/renderer_src_lib_presence_ts.md) — 7 classes/types, 1 functions
- [`renderer/src/lib/ptt/capture.ts`](api/app-desktop-ts/renderer_src_lib_ptt_capture_ts.md) — 2 classes/types, 2 functions
- [`renderer/src/lib/ptt/captureClient.test.ts`](api/app-desktop-ts/renderer_src_lib_ptt_captureClient_test_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/ptt/deadMicPolicy.ts`](api/app-desktop-ts/renderer_src_lib_ptt_deadMicPolicy_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/ptt/gate.test.ts`](api/app-desktop-ts/renderer_src_lib_ptt_gate_test_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/ptt/gate.ts`](api/app-desktop-ts/renderer_src_lib_ptt_gate_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/ptt/machine.ts`](api/app-desktop-ts/renderer_src_lib_ptt_machine_ts.md) — 4 classes/types, 0 functions
- [`renderer/src/lib/ptt/systemAudioMute.test.ts`](api/app-desktop-ts/renderer_src_lib_ptt_systemAudioMute_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/ptt/systemAudioMute.ts`](api/app-desktop-ts/renderer_src_lib_ptt_systemAudioMute_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/ptt/transport.test.ts`](api/app-desktop-ts/renderer_src_lib_ptt_transport_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/ptt/transport.ts`](api/app-desktop-ts/renderer_src_lib_ptt_transport_ts.md) — 2 classes/types, 2 functions
- [`renderer/src/lib/ptt/userVocabulary.ts`](api/app-desktop-ts/renderer_src_lib_ptt_userVocabulary_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/ptt/vocabulary.test.ts`](api/app-desktop-ts/renderer_src_lib_ptt_vocabulary_test_ts.md) — 1 classes/types, 2 functions
- [`renderer/src/lib/ptt/vocabulary.ts`](api/app-desktop-ts/renderer_src_lib_ptt_vocabulary_ts.md) — 2 classes/types, 4 functions
- [`renderer/src/lib/retentionRules.ts`](api/app-desktop-ts/renderer_src_lib_retentionRules_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/retentionSweep.ts`](api/app-desktop-ts/renderer_src_lib_retentionSweep_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/rewindEmbedHost.ts`](api/app-desktop-ts/renderer_src_lib_rewindEmbedHost_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/rewindHighlight.ts`](api/app-desktop-ts/renderer_src_lib_rewindHighlight_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/rewindOverlay.ts`](api/app-desktop-ts/renderer_src_lib_rewindOverlay_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/room1.ts`](api/app-desktop-ts/renderer_src_lib_room1_ts.md) — 5 classes/types, 2 functions
- [`renderer/src/lib/screenContext.test.ts`](api/app-desktop-ts/renderer_src_lib_screenContext_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/screenGrouping.ts`](api/app-desktop-ts/renderer_src_lib_screenGrouping_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/screenSynthesis.ts`](api/app-desktop-ts/renderer_src_lib_screenSynthesis_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/screenSynthesisPrompt.ts`](api/app-desktop-ts/renderer_src_lib_screenSynthesisPrompt_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/signal.ts`](api/app-desktop-ts/renderer_src_lib_signal_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/stickyNotesExtract.ts`](api/app-desktop-ts/renderer_src_lib_stickyNotesExtract_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/stickyNotesImport.test.ts`](api/app-desktop-ts/renderer_src_lib_stickyNotesImport_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/sync/backfill.test.ts`](api/app-desktop-ts/renderer_src_lib_sync_backfill_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/sync/backfill.ts`](api/app-desktop-ts/renderer_src_lib_sync_backfill_ts.md) — 2 classes/types, 2 functions
- [`renderer/src/lib/sync/convSync.e2e.test.ts`](api/app-desktop-ts/renderer_src_lib_sync_convSync_e2e_test_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/sync/conversationSync.test.ts`](api/app-desktop-ts/renderer_src_lib_sync_conversationSync_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/sync/conversationSync.ts`](api/app-desktop-ts/renderer_src_lib_sync_conversationSync_ts.md) — 0 classes/types, 3 functions
- [`renderer/src/lib/sync/conversationsReconcile.test.ts`](api/app-desktop-ts/renderer_src_lib_sync_conversationsReconcile_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/sync/mergeLanes.ts`](api/app-desktop-ts/renderer_src_lib_sync_mergeLanes_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/sync/outbox.test.ts`](api/app-desktop-ts/renderer_src_lib_sync_outbox_test_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/sync/outbox.ts`](api/app-desktop-ts/renderer_src_lib_sync_outbox_ts.md) — 6 classes/types, 1 functions
- [`renderer/src/lib/sync/outboxSweep.ts`](api/app-desktop-ts/renderer_src_lib_sync_outboxSweep_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/sync/segmentRetention.ts`](api/app-desktop-ts/renderer_src_lib_sync_segmentRetention_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/taskRoutines.ts`](api/app-desktop-ts/renderer_src_lib_taskRoutines_ts.md) — 7 classes/types, 7 functions
- [`renderer/src/lib/thoth.ts`](api/app-desktop-ts/renderer_src_lib_thoth_ts.md) — 5 classes/types, 4 functions
- [`renderer/src/lib/thothTasks.ts`](api/app-desktop-ts/renderer_src_lib_thothTasks_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/thothTrayVoice.ts`](api/app-desktop-ts/renderer_src_lib_thothTrayVoice_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/toast.ts`](api/app-desktop-ts/renderer_src_lib_toast_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/transcriptionClient.test.ts`](api/app-desktop-ts/renderer_src_lib_transcriptionClient_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/transcriptionClient.ts`](api/app-desktop-ts/renderer_src_lib_transcriptionClient_ts.md) — 3 classes/types, 4 functions
- [`renderer/src/lib/useGraphSimulation.ts`](api/app-desktop-ts/renderer_src_lib_useGraphSimulation_ts.md) — 4 classes/types, 0 functions
- [`renderer/src/lib/useWebglRecovery.test.ts`](api/app-desktop-ts/renderer_src_lib_useWebglRecovery_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/voice/aboutUser.ts`](api/app-desktop-ts/renderer_src_lib_voice_aboutUser_ts.md) — 2 classes/types, 3 functions
- [`renderer/src/lib/voice/autoModelSelector.ts`](api/app-desktop-ts/renderer_src_lib_voice_autoModelSelector_ts.md) — 0 classes/types, 4 functions
- [`renderer/src/lib/voice/echoGate.ts`](api/app-desktop-ts/renderer_src_lib_voice_echoGate_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/voice/geminiSession.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_geminiSession_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/voice/hub/geminiHubSession.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_geminiHubSession_test_ts.md) — 1 classes/types, 3 functions
- [`renderer/src/lib/voice/hub/geminiHubSession.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_geminiHubSession_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/voice/hub/hubClose.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_hubClose_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/voice/hub/hubController.seed.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_hubController_seed_test_ts.md) — 2 classes/types, 2 functions
- [`renderer/src/lib/voice/hub/hubController.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_hubController_test_ts.md) — 2 classes/types, 3 functions
- [`renderer/src/lib/voice/hub/hubController.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_hubController_ts.md) — 8 classes/types, 0 functions
- [`renderer/src/lib/voice/hub/hubSession.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_hubSession_test_ts.md) — 2 classes/types, 4 functions
- [`renderer/src/lib/voice/hub/hubSession.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_hubSession_ts.md) — 7 classes/types, 0 functions
- [`renderer/src/lib/voice/hub/openaiHubSession.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_openaiHubSession_test_ts.md) — 1 classes/types, 3 functions
- [`renderer/src/lib/voice/hub/openaiHubSession.ts`](api/app-desktop-ts/renderer_src_lib_voice_hub_openaiHubSession_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/voice/pcmPlayer.ts`](api/app-desktop-ts/renderer_src_lib_voice_pcmPlayer_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/voice/playerCore.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_playerCore_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/voice/playerCore.ts`](api/app-desktop-ts/renderer_src_lib_voice_playerCore_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/voice/playerWorklet.ts`](api/app-desktop-ts/renderer_src_lib_voice_playerWorklet_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/voice/providerSession.ts`](api/app-desktop-ts/renderer_src_lib_voice_providerSession_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/voice/sessionMachine.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_sessionMachine_test_ts.md) — 0 classes/types, 1 functions
- [`renderer/src/lib/voice/supervisor/voicePlaneSupervisor.ts`](api/app-desktop-ts/renderer_src_lib_voice_supervisor_voicePlaneSupervisor_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/voice/systemInstruction.ts`](api/app-desktop-ts/renderer_src_lib_voice_systemInstruction_ts.md) — 0 classes/types, 4 functions
- [`renderer/src/lib/voice/taskCounts.ts`](api/app-desktop-ts/renderer_src_lib_voice_taskCounts_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/voice/tokenMint.ts`](api/app-desktop-ts/renderer_src_lib_voice_tokenMint_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/voice/ttsChunker.ts`](api/app-desktop-ts/renderer_src_lib_voice_ttsChunker_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/voice/turn/voiceHubTurnDriver.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceHubTurnDriver_test_ts.md) — 2 classes/types, 4 functions
- [`renderer/src/lib/voice/turn/voiceHubTurnDriver.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceHubTurnDriver_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/voice/turn/voiceOutputCoordinator.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceOutputCoordinator_ts.md) — 3 classes/types, 1 functions
- [`renderer/src/lib/voice/turn/voiceTurnCoordinator.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceTurnCoordinator_test_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/lib/voice/turn/voiceTurnCoordinator.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceTurnCoordinator_ts.md) — 7 classes/types, 0 functions
- [`renderer/src/lib/voice/turn/voiceTurnHost.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceTurnHost_ts.md) — 5 classes/types, 0 functions
- [`renderer/src/lib/voice/turn/voiceTurnMachine.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceTurnMachine_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/lib/voice/turn/voiceTurnMachine.ts`](api/app-desktop-ts/renderer_src_lib_voice_turn_voiceTurnMachine_ts.md) — 10 classes/types, 8 functions
- [`renderer/src/lib/voice/usageReport.ts`](api/app-desktop-ts/renderer_src_lib_voice_usageReport_ts.md) — 1 classes/types, 1 functions
- [`renderer/src/lib/voice/voiceController.pipeline.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_voiceController_pipeline_test_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/lib/voice/voiceController.test.ts`](api/app-desktop-ts/renderer_src_lib_voice_voiceController_test_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/lib/voice/voiceController.ts`](api/app-desktop-ts/renderer_src_lib_voice_voiceController_ts.md) — 1 classes/types, 12 functions
- [`renderer/src/lib/workspace.ts`](api/app-desktop-ts/renderer_src_lib_workspace_ts.md) — 3 classes/types, 0 functions
- [`renderer/src/orb/amplitudeMapper.test.ts`](api/app-desktop-ts/renderer_src_orb_amplitudeMapper_test_ts.md) — 0 classes/types, 2 functions
- [`renderer/src/orb/amplitudeMapper.ts`](api/app-desktop-ts/renderer_src_orb_amplitudeMapper_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/orb/choreography.ts`](api/app-desktop-ts/renderer_src_orb_choreography_ts.md) — 5 classes/types, 0 functions
- [`renderer/src/orb/orbAnimator.ts`](api/app-desktop-ts/renderer_src_orb_orbAnimator_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/orb/orbRenderer.ts`](api/app-desktop-ts/renderer_src_orb_orbRenderer_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/orb/waveform.ts`](api/app-desktop-ts/renderer_src_orb_waveform_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/pages/AgentTasks.tsx`](api/app-desktop-ts/renderer_src_pages_AgentTasks_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Apps.cacheFirst.test.tsx`](api/app-desktop-ts/renderer_src_pages_Apps_cacheFirst_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Apps.errorToast.test.tsx`](api/app-desktop-ts/renderer_src_pages_Apps_errorToast_test_tsx.md) — 0 classes/types, 3 functions
- [`renderer/src/pages/Apps.focusRefresh.test.tsx`](api/app-desktop-ts/renderer_src_pages_Apps_focusRefresh_test_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/pages/Apps.setupGrant.test.tsx`](api/app-desktop-ts/renderer_src_pages_Apps_setupGrant_test_tsx.md) — 0 classes/types, 4 functions
- [`renderer/src/pages/Apps.tsx`](api/app-desktop-ts/renderer_src_pages_Apps_tsx.md) — 1 classes/types, 3 functions
- [`renderer/src/pages/ConversationDetail.tsx`](api/app-desktop-ts/renderer_src_pages_ConversationDetail_tsx.md) — 1 classes/types, 0 functions
- [`renderer/src/pages/Conversations.tsx`](api/app-desktop-ts/renderer_src_pages_Conversations_tsx.md) — 0 classes/types, 5 functions
- [`renderer/src/pages/Devices.tsx`](api/app-desktop-ts/renderer_src_pages_Devices_tsx.md) — 0 classes/types, 2 functions
- [`renderer/src/pages/EdgeHome.tsx`](api/app-desktop-ts/renderer_src_pages_EdgeHome_tsx.md) — 4 classes/types, 0 functions
- [`renderer/src/pages/Files.tsx`](api/app-desktop-ts/renderer_src_pages_Files_tsx.md) — 1 classes/types, 2 functions
- [`renderer/src/pages/Goals.test.tsx`](api/app-desktop-ts/renderer_src_pages_Goals_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Goals.tsx`](api/app-desktop-ts/renderer_src_pages_Goals_tsx.md) — 0 classes/types, 3 functions
- [`renderer/src/pages/LiveConversation.tsx`](api/app-desktop-ts/renderer_src_pages_LiveConversation_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Memories.editDelete.test.tsx`](api/app-desktop-ts/renderer_src_pages_Memories_editDelete_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Memories.focusRefresh.test.tsx`](api/app-desktop-ts/renderer_src_pages_Memories_focusRefresh_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Memories.graphPreview.test.tsx`](api/app-desktop-ts/renderer_src_pages_Memories_graphPreview_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Notes.tsx`](api/app-desktop-ts/renderer_src_pages_Notes_tsx.md) — 1 classes/types, 2 functions
- [`renderer/src/pages/Onboarding.tsx`](api/app-desktop-ts/renderer_src_pages_Onboarding_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Room.tsx`](api/app-desktop-ts/renderer_src_pages_Room_tsx.md) — 2 classes/types, 0 functions
- [`renderer/src/pages/Settings.backNav.test.tsx`](api/app-desktop-ts/renderer_src_pages_Settings_backNav_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Settings.tsx`](api/app-desktop-ts/renderer_src_pages_Settings_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Tasks.test.tsx`](api/app-desktop-ts/renderer_src_pages_Tasks_test_tsx.md) — 0 classes/types, 1 functions
- [`renderer/src/pages/Tasks.tsx`](api/app-desktop-ts/renderer_src_pages_Tasks_tsx.md) — 1 classes/types, 5 functions
- [`renderer/src/pages/Timeline.tsx`](api/app-desktop-ts/renderer_src_pages_Timeline_tsx.md) — 4 classes/types, 2 functions
- [`renderer/src/routes/manifest.ts`](api/app-desktop-ts/renderer_src_routes_manifest_ts.md) — 2 classes/types, 0 functions
- [`renderer/src/state/appState.ts`](api/app-desktop-ts/renderer_src_state_appState_ts.md) — 1 classes/types, 0 functions
- [`renderer/src/types/custom-elements.d.ts`](api/app-desktop-ts/renderer_src_types_custom-elements_d_ts.md) — 4 classes/types, 0 functions
- [`renderer/src/types/d3-force-3d.d.ts`](api/app-desktop-ts/renderer_src_types_d3-force-3d_d_ts.md) — 3 classes/types, 0 functions

### `shared/`

- [`shared/byok.ts`](api/app-desktop-ts/shared_byok_ts.md) — 2 classes/types, 0 functions
- [`shared/chatContent.ts`](api/app-desktop-ts/shared_chatContent_ts.md) — 5 classes/types, 0 functions
- [`shared/chatSessions.ts`](api/app-desktop-ts/shared_chatSessions_ts.md) — 5 classes/types, 0 functions
- [`shared/chatTimestamp.ts`](api/app-desktop-ts/shared_chatTimestamp_ts.md) — 0 classes/types, 2 functions
- [`shared/geminiProxy.ts`](api/app-desktop-ts/shared_geminiProxy_ts.md) — 1 classes/types, 0 functions
- [`shared/knowledgeLedger.ts`](api/app-desktop-ts/shared_knowledgeLedger_ts.md) — 4 classes/types, 19 functions
- [`shared/mcpExports.ts`](api/app-desktop-ts/shared_mcpExports_ts.md) — 8 classes/types, 0 functions
- [`shared/perf.ts`](api/app-desktop-ts/shared_perf_ts.md) — 1 classes/types, 1 functions
- [`shared/sentryScrub.ts`](api/app-desktop-ts/shared_sentryScrub_ts.md) — 1 classes/types, 0 functions
- [`shared/sqlGuard.ts`](api/app-desktop-ts/shared_sqlGuard_ts.md) — 0 classes/types, 1 functions
- [`shared/thothTray.ts`](api/app-desktop-ts/shared_thothTray_ts.md) — 5 classes/types, 0 functions
- [`shared/timelineGeometry.ts`](api/app-desktop-ts/shared_timelineGeometry_ts.md) — 3 classes/types, 0 functions
- [`shared/types.ts`](api/app-desktop-ts/shared_types_ts.md) — 133 classes/types, 0 functions
