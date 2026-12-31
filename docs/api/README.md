# API reference

Complete class- and function-level reference for every first-party module in
the Thothcraft platform, generated directly from the source at `main`.
Each page lists every class (with methods, attributes, and inheritance) and
every function (with full signatures and docstrings) in that module, and links
back to the exact source file on GitHub.

> Generated from source — internal (`_`-prefixed) symbols are included but
> marked, since firmware and daemon internals are part of the platform's
> documented surface.

## Repositories

| Section | Repo | Language(s) | What lives there |
|---|---|---|---|
| [whispy SDK](api/whispy.md) | [Thothcraft/whispy](https://github.com/Thothcraft/whispy) | Python | Sensor/actuator drivers, streams, processors, ML models — the hardware abstraction SDK every node builds on |
| [Brain cloud](api/brain.md) | [Thothcraft/thothcraft-brain](https://github.com/Thothcraft/thothcraft-brain) | Python | Edge/cloud brain: ingestion, coordination, LLM context inference, fleet API |
| [Room node daemon](api/iot-node.md) | [Thothcraft/thothcraft-iot](https://github.com/Thothcraft/thothcraft-iot) | Python | `thoth` sense-node daemon running on each room's Raspberry Pi |
| [ESP32 CSI firmware](api/esp32.md) | [Thothcraft/thothcraft-iot](https://github.com/Thothcraft/thothcraft-iot) | C | ESP32-C6 WiFi CSI firmware (rx/tx/zb roles) feeding the room nodes |
| [Mobile app](api/app-dart.md) | [Thothcraft/thothcraft-apps](https://github.com/Thothcraft/thothcraft-apps) | Dart | Flutter companion app (Android/iOS) |
| [macOS desktop](api/app-swift.md) | [Thothcraft/thothcraft-apps](https://github.com/Thothcraft/thothcraft-apps) | Swift | Native macOS desktop app |
| [Windows/Linux desktop](api/app-desktop-ts.md) | [Thothcraft/thothcraft-apps](https://github.com/Thothcraft/thothcraft-apps) | TypeScript | Electron desktop client |
| [Backend](api/backend.md) | [Thothcraft/thothcraft-apps](https://github.com/Thothcraft/thothcraft-apps) | Python | FastAPI cloud backend: routers, services, models, persistence |

## How to read these pages

- **Python sections** are extracted with a full AST parse — signatures,
  type annotations, decorators, and docstrings are exact.
- **Dart/Swift/TypeScript/C sections** are extracted with a documentation-oriented
  parser: every declaration is captured, but complex generic signatures may be
  simplified. The source link on each page is always authoritative.
- Symbols are listed in source order within each file.
- Generated files (`*.g.dart`, pigeon output, l10n) and vendored third-party
  code (lvgl, upstream InfiniTime, node_modules) are excluded by design.
