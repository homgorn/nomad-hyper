# NOMAD Hyper

NOMAD Hyper is an Apache-2.0 offline-first knowledge and education server forked from Project NOMAD v1.35.1: local AI, Kiwix libraries, maps, courses, IoT, LoRa, SDR, solar monitoring and Unsloth LoRA training on hardware you own, with no built-in telemetry. The Command Center runs in a browser; the project needs internet only for installation and content downloads. [Site: nomad-hyper.r00m.ru](https://nomad-hyper.r00m.ru) · [Русская версия](README.ru.md)

## Facts measured from this repository (2026-11-27)
| Metric | Value | Artifact |
|---|---|---|
| Container services | 49 | `docker-compose.v2.yml` |
| UI locales | 10 with key-parity check | `admin/public/locales/` |
| Curated locations | 14 | `admin/constants/locations.ts` |
| LLM wiki topics | 19 + SQLite DB | `brain/` |
| Location unit tests | 6/6 passing | `admin/tests/unit/location_selection.spec.ts` |
| OpenSpec specs | 5/5 validated | `openspec/specs/` |
| License | Apache-2.0, commercial use allowed | `LICENSE` |

## What is included
- **AI agents** — Claude Agent SDK orchestrator with medical, survival, repair, navigation and comms skills (`.claude/skills/`).
- **Local models** — Qwen3.5 / 3.6 / 3.8 via Ollama, Qdrant RAG, Whisper + Piper voice stack, NoteDiscovery MCP notes.
- **LoRA training** — Unsloth Desktop training backend (`agents/training_api.py`, profile `training`).
- **Knowledge** — Kiwix ZIM libraries, survival sources from public-domain manuals (`collections/survival-sources.json`).
- **IoT and power** — ESP32 sensors, MQTT, Home Assistant, Grafana, LiFePO4 + MPPT, battery-aware `scripts/survival_mode.py`.
- **Communications** — Meshtastic and MeshCore, RTL-SDR, Starlink Mini, Garmin inReach, Matrix, ntfy.
- **Multi-location** — `GET/PUT /api/locations`, multi-select catalog, content and LoRa frequency per region.
- **SDD** — OpenSpec: proposals, spec deltas, designs and tasks live in `openspec/`.

## Quick start
```bash
git clone https://github.com/homgorn/nomad-hyper.git
cd nomad-hyper
cp .env.example .env
docker compose -f docker-compose.v2.yml up -d
```
Open `http://localhost:8080`. Install on a trusted LAN only; there is no authentication by design. See [SECURITY.md](SECURITY.md).

Optional profiles: `media`, `office`, `sdr`, `weather`, `tactical`, `3dprint`, `training`, `health`, `notes`.

## Documentation
- [LLM wiki index](brain/INDEX.md) and [handoff](brain/HANDOFF.md) — for humans and agents.
- [TODO](TODO.md) — current work, including known gaps.
- [Hyper Specification v2.0](docs/hyper/hyperspec.md), [module deep research](docs/hyper/modules-deep-research.md), [docs index](docs/hyper/README.md).
- [Site sources](site/) — Astro static site deployed to Cloudflare.
- Upstream README preserved at [docs/README.upstream.md](docs/README.upstream.md).

## Development notes
`npm install` inside `admin/` fails on Windows because `@openzim/libzim` has no Windows prebuilt binaries. Use WSL2/Docker, or `npm install --ignore-scripts` for typecheck and tests that do not touch ZIM. Verified commands: `tsc --noEmit` (clean), `node --import ts-node-maintained/register/esm --test tests/unit/location_selection.spec.ts` (6/6).

## License
Apache License 2.0 — see [LICENSE](LICENSE).
