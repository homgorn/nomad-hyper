# TODO — NOMAD Hyper

## Site / GitHub packaging (2026-11-27)
- [ ] Создать OpenSpec change `project-site-cloudflare` (proposal/design/tasks/spec)
- [ ] Astro 7 статический сайт в `site/` (EN/RU, i18n routing, SEO/JSON-LD, sitemap, llms.txt)
- [ ] README.md (EN) + README.ru.md (RU) — полные, answer-first, с фактами и источниками
- [ ] Добавить GitHub topics репозиторию (gh repo edit --add-topic)
- [ ] Задеплоить на Cloudflare Workers static assets
- [ ] Добавить домен (поддомен зоны r00m.ru) + DNS + публичный GET 200
- [ ] Обновить LLM wiki + БД + INDEX

## P0 (Критично)
- [x] Интегрировать источники Survival LLM (WikiMed, MedlinePlus, WikEM, Ready.gov, CDC, military manuals, wikiHow, iFixit, Appropedia, Stack Exchange) в medical/RAG модули
- [x] Добавить Hikma Health как curated app (field clinics)
- [x] Добавить Unsloth Desktop как backend обучения + OpenAI-compat endpoint
- [x] Добавить "survival mode" (автопереключение на минимальную модель + отключение несущественного при низком заряде)

## P1 (Высокий приоритет)
- [x] Поддержать MeshCore рядом с Meshtastic (документация + конфиг)
- [x] Добавить NoteDiscovery с MCP для AI-редактирования заметок
- [x] Добавить Needle 2 для edge-устройств (14MB, 28MB RAM)
- [ ] Добавить AFFiNE для визуального планирования (compose ожидает верификации образа)
- [x] Добавить i18n — инфраструктура + 10 локалей (common.json parity-проверена). ОСТАЛОСЬ: locale switcher UI, LLM pipeline с back-translation, CI key-parity
- [x] Добавить multi-location support — backend (/api/locations GET/PUT, catalog, KV storage, unit tests)

## P2 (Средний приоритет)
- [ ] Добавить DeepSeek V4 Flash distilled в Qwen3.5-9B
- [ ] Добавить NVIDIA Nemotron 3.5 для edge
- [ ] Добавить Qwen3.8-Flash-Next как опцию
- [ ] Добавить offline-first EHR (Hikma) в Supply Depot
- [ ] Добавить plant identification (Pl@ntNet, Seek/iNaturalist)
- [ ] Добавить drug interaction DB (MenSung)

## P3 (Низкий приоритет)
- [ ] Добавить offline maps routing (OSRM/GraphHopper)
- [ ] Добавить offline translation (LibreTranslate/Argos)
- [ ] Добавить offline coding (Monaco/CodeMirror)
- [ ] Добавить offline analytics (Metabase/Superset)
- [ ] Добавить offline CI/CD (Gitea/Woodpecker)

## Документация
- [ ] Обновить README с новыми фичами
- [ ] Добавить docs/ для каждой новой фичи
- [ ] Обновить LLM wiki при каждом изменении