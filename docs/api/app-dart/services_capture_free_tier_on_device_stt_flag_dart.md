# `free_tier_on_device_stt_flag.dart`

<small>`services/capture/free_tier_on_device_stt_flag.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/free_tier_on_device_stt_flag.dart)</small>

## class `FreeTierOnDeviceSttFlag`

Client gate for plan-authoritative on-device STT (S17): once the server says a plan's cloud
minutes are spent (`transcription_allowance.mode == on_device`), the phone transcribes live.

Default on (David 2026-11-16). Operational kill switch: the PostHog flag
`mobile-free-tier-on-device-stt-disabled` set true turns it off on the next socket; false, missing, offline or an
error keeps it on. Lifecycle: ops_kill; owner: free-tier-on-device.

The env var and the prefs key remain local overrides for dogfood and tests: a truthy env
forces on; prefs set false forces off.

### `isTruthy(String? raw)`
