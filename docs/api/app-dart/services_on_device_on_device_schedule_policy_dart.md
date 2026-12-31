# `on_device_schedule_policy.dart`

<small>`services/on_device/on_device_schedule_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_schedule_policy.dart)</small>

## enum `OnDeviceRunReason`

Why the policy decided to run or wait.

## class `OnDeviceRunInputs`

## class `OnDeviceRunDecision`

## class `OnDeviceSchedulePolicy`

Decides whether on-device transcription should run now.

A charger always wins: on power, every schedule runs. On battery, "While charging" waits,
"Every few hours" runs once per [interval] above [minBatteryPercent], and "As you talk" runs
above [minBatteryPercent]. Transcribe Now runs on battery down to [criticalBatteryPercent].
An unknown battery level is treated as enough: the platform, not the policy, protects a dying
phone.

### `decide(OnDeviceRunInputs inputs)`
