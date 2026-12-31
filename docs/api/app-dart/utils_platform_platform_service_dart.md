# `platform_service.dart`

<small>`utils/platform/platform_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/platform/platform_service.dart)</small>

## class `PlatformService`

A utility class to handle platform-specific service availability.
The app targets mobile only (iOS/Android). Desktop lives in desktop/.

### `iosMajorVersion(String operatingSystemVersion)`

iOS reports `Version 18.2 (Build 22C150)` (NSProcessInfo's version
string, which always leads with `Version`), so the major version is the
integer following that prefix. Splitting at `.` would capture
`Version 18` and fail int.tryParse. Darwin `uname` strings (e.g.
`Darwin Kernel Version 24.5.0...`) are deliberately NOT parsed: they
also contain the word `Version`, but the following integer is the
kernel major, not the iOS major (Darwin 21 is iOS 15), so treating it
as the marketing version over-reports and lets devices pass gates like
`isIOSAtLeast(16)`/`isIOSAtLeast(27)` they do not satisfy. Anchoring on
the leading `Version` keeps those hosts unrecognized, and unrecognized
formats fail closed to 0.
