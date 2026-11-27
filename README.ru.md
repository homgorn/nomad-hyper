# NOMAD Hyper

NOMAD Hyper — офлайн-сервер знаний и образования под Apache-2.0, форк Project NOMAD v1.35.1: локальный AI, библиотеки Kiwix, карты, курсы, IoT, LoRa, SDR, мониторинг солнечной энергии и обучение LoRA через Unsloth на твоём железе. Встроенной телеметрии нет; интернет нужен только для установки и загрузки контента. Command Center открывается в браузере. [Сайт: nomad-hyper.r00m.ru](https://nomad-hyper.r00m.ru) · [English](README.md)

## Факты, измеренные в репозитории (27.11.2026)
| Метрика | Значение | Источник |
|---|---|---|
| Контейнерных сервисов | 49 | `docker-compose.v2.yml` |
| Локалей UI | 10 с проверкой парности ключей | `admin/public/locales/` |
| Локаций в каталоге | 14 | `admin/constants/locations.ts` |
| Топиков LLM вики | 19 + SQLite БД | `brain/` |
| Юнит-тесты локаций | 6/6 проходят | `admin/tests/unit/location_selection.spec.ts` |
| Спеки OpenSpec | 5/5 валидированы | `openspec/specs/` |
| Лицензия | Apache-2.0, коммерческое использование | `LICENSE` |

## Что внутри
- **AI-агенты** — оркестратор Claude Agent SDK и навыки медицины, выживания, ремонта, навигации и связи (`.claude/skills/`).
- **Локальные модели** — Qwen3.5 / 3.6 / 3.8 через Ollama, RAG на Qdrant, голос Whisper + Piper, заметки NoteDiscovery с MCP.
- **Обучение LoRA** — бэкенд Unsloth Desktop (`agents/training_api.py`, профиль `training`).
- **Знания** — ZIM-библиотеки Kiwix, источники выживания из общественного достояния (`collections/survival-sources.json`).
- **IoT и питание** — датчики ESP32, MQTT, Home Assistant, Grafana, LiFePO4 + MPPT, режим выживания (`scripts/survival_mode.py`).
- **Связь** — Meshtastic и MeshCore, RTL-SDR, Starlink Mini, Garmin inReach, Matrix, ntfy.
- **Мультилокации** — `GET/PUT /api/locations`, множественный выбор, контент и частота LoRa по региону.
- **SDD** — OpenSpec: proposal, spec delta, design и tasks в `openspec/`.

## Быстрый старт
```bash
git clone https://github.com/homgorn/nomad-hyper.git
cd nomad-hyper
cp .env.example .env
docker compose -f docker-compose.v2.yml up -d
```
Открой `http://localhost:8080`. Используй только доверенную LAN: авторизации нет по дизайну. См. [SECURITY.md](SECURITY.md).

Необязательные профили: `media`, `office`, `sdr`, `weather`, `tactical`, `3dprint`, `training`, `health`, `notes`.

## Документация
- [Индекс LLM вики](brain/INDEX.md) и [хендофф](brain/HANDOFF.md) — для людей и агентов.
- [TODO](TODO.md) — текущая работа и известные пробелы.
- [Hyper Specification v2.0](docs/hyper/hyperspec.md), [дип рисерч модулей](docs/hyper/modules-deep-research.md), [указатель docs](docs/hyper/README.md).
- [Исходники сайта](site/) — статический Astro-сайт на Cloudflare.
- Оригинальный README апстрима сохранён в [docs/README.upstream.md](docs/README.upstream.md).

## Заметки разработки
`npm install` в `admin/` на Windows падает: `@openzim/libzim` не имеет Windows-сборок. Используй WSL2/Docker или `npm install --ignore-scripts` для typecheck и тестов без ZIM. Проверено: `tsc --noEmit` — чисто, `node --import ts-node-maintained/register/esm --test tests/unit/location_selection.spec.ts` — 6/6.

## Лицензия
Apache License 2.0 — см. [LICENSE](LICENSE).
