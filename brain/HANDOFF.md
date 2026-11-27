# HANDOFF — nomad-hyper

## State
- Repo: https://github.com/homgorn/nomad-hyper (public), Apache-2.0
- Site: https://nomad-hyper.r00m.ru (live, measured 200 on 2026-11-27)
- OpenSpec: 6 changes archived (hyper-v2-baseline, lan-survival-roadmap, improvements-research-2026, locations-i18n-tools, multi-location-support, project-site-cloudflare pending archive)
- LLM Wiki: 20 topics, SQLite DB brain/data/knowledge.db
- admin typecheck: clean (tsc --noEmit exit 0); unit tests location 6/6
- Site: Astro 6 static, build exit 0, astro check 0 errors; Cloudflare Worker + custom domain

## Done (2026-11-27)
- Site scaffold + 12 blocks EN/RU, answer-first, JSON-LD, sitemap, llms.txt, robots policy, 404
- SEO naming: "NOMAD Hyper — Offline Knowledge & AI Server" in title/description, GitHub description and topics
- README.md EN + README.ru.md, upstream README preserved
- GitHub: 17 topics, homepage URL
- Cloudflare deploy: worker nomad-hyper-site, custom domain nomad-hyper.r00m.ru, DNS auto-created
- Deployment payload `site/worker.generated.mjs` (gzipped dist embedded) + `make_worker.py`

## Next 3 actions
1. Frontend multi-location selector + locale switcher (Inertia React)
2. CI for site re-deploy on push (regenerate worker + version + deployment)
3. Real Unsloth training loop + 4GB GPU test

## Blockers
- `npm install` on Windows needs --ignore-scripts (libzim native) — use WSL2/Docker for full stack
- Cloudflare API token not available locally; deploy performed via MCP + GitHub-hosted generated payload