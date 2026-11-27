# NOMAD Hyper — Offline Knowledge & AI Server

NOMAD Hyper is an Apache-2.0 offline-first, self-hosted, air-gapped knowledge and education server forked from Project NOMAD v1.35.1. It runs local AI, offline Wikipedia and medical libraries, maps, courses, IoT, LoRa mesh, SDR, solar monitoring and Unsloth LoRA training on hardware you own. It has no built-in telemetry and needs internet only for installation and content downloads.

## Facts (measured from the repository, 2026-11-27)
- 49 services in docker-compose.v2.yml.
- 10 UI locales with key-parity checks.
- 14 curated locations in the multi-location catalog.
- 19 topics in the LLM wiki with a SQLite knowledge DB.
- 6/6 location unit tests passing; 5/5 OpenSpec specs validated.

## Capabilities
- AI agents: Claude Agent SDK orchestrator with medical, survival, repair, navigation and comms skills.
- Models: Qwen3.5 / 3.6 / 3.8 via Ollama, Qdrant RAG, Unsloth LoRA training with an OpenAI-compatible endpoint.
- Knowledge: Kiwix ZIM libraries, survival sources from public-domain manuals, PDF/DOCX/EPUB ingestion.
- Communications: Meshtastic and MeshCore LoRa, RTL-SDR, Starlink Mini, Garmin inReach, Matrix, ntfy.
- Power: LiFePO4 + MPPT monitoring, battery-aware survival mode.
- Multi-location: choose one or more regions; content, maps and LoRa frequency follow the choice.

## Getting started
git clone https://github.com/homgorn/nomad-hyper.git
cp .env.example .env
docker compose -f docker-compose.v2.yml up -d

## FAQ
Does it need internet? Only for initial install and content downloads.
Authentication? None by design — use a trusted LAN and never expose it directly.
Raspberry Pi? Upstream is x86-64; ARM64 is on the roadmap. Edge nodes use small Qwen models and Needle 2.
Can I train models? Yes — Unsloth Desktop and a FastAPI training API are included; QLoRA fits a 4GB GPU.

Source: https://github.com/homgorn/nomad-hyper
