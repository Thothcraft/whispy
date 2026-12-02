# Thothcraft Docs

**Local-first ambient computing** — sense nodes & wearables · a private edge brain · a thin cloud · apps on every platform.

> New architecture (Dec 2026): see the [project overview](project/README.md), [system requirements](project/requirements.md) and [system design](project/design.md).

Thothcraft turns any machine into a local-first sensor that can see, reason,
and act on its environment.

<div class="hero-actions">
  <a href="#/guide/quickstart" class="btn brand">Get started</a>
  <a href="#/guide/architecture" class="btn">Architecture</a>
</div>

## The platform

| Piece | What it is |
|---|---|
| **[Whispy](whispy/README.md)** | The standalone sensing SDK — sensors, streams, synchronization, windows, processors, datasets, actuators. |
| **[Thoth](thoth/README.md)** | The room sense node — daemon + drivers on Raspberry Pi ([thothcraft-iot](https://github.com/Thothcraft/thothcraft-iot)). |
| **[Brain](brain/README.md)** | Edge brain (private data + AI, mini PC) and cloud brain (auth, relay) — [thothcraft-brain](https://github.com/Thothcraft/thothcraft-brain). |
| **[thothHUB](hub.md)** | The web portal for devices, models, captures, and fleet. |

## Start here

- [Introduction](guide/README.md) — the mental model and the four pieces.
- [Quickstart](guide/quickstart.md) — install and run your first sensor.
- [Architecture](guide/architecture.md) — how it all fits together.
- [Whispy SDK](whispy/README.md) — the programmable sensing API.
- [Brain v1 API](brain/README.md) — the cloud control plane.
