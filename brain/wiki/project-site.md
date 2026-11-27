---
id: project-site
title: Project Website (Cloudflare)
summary: The public NOMAD Hyper website: Astro static site in site/, EN/RU answer-first pages, Cloudflare Workers deployment at nomad-hyper.r00m.ru.
tags: [site, cloudflare, astro, seo]
entities: [Cloudflare Workers, Astro]
claims: []
sources: [site/]
updated: 2026-11-27
---

# Project Website

## What exists
- `site/` — Astro 6 static site, Tailwind v4, i18n EN/RU.
- Domain: **nomad-hyper.r00m.ru** (subdomain of Cloudflare zone r00m.ru; apex untouched).
- 12+ blocks: answer-first hero, product mockup, trust strip, capability grid, measured facts, SDD steps, green deployment section, one-fix setup, knowledge graph block, numbers, roadmap, access tiers, FAQ, CTA, multi-column footer.
- SEO: canonical self, reciprocal hreflang + x-default, unique title/description, JSON-LD Organization/WebSite/WebPage graph, OG/Twitter, sitemap integration, robots policy that distinguishes training bots from search bots, llms.txt + EN/RU markdown twins.
- GitHub: 17 topics and homepage URL set to the site.

## Design decisions
- Green gradient + white surfaces, structured tokens, accessibility WCAG 2.2 AA, focus-visible.
- No competitor brand, screenshots, or copied text; the trakkr.ai screenshot was used only as a **layout pattern reference** (section rhythm, not identity). No reference files are stored in the repository.
- Prices/testimonials not invented — access tiers say Free/Contact.

## Verification (measured 2026-11-27)
- `npm run build` exit 0 (3 pages: /, /ru/, /404.html), `astro check` 0 errors.
- Cloudflare Worker `nomad-hyper-site`: version `68e6eca9-...`, deployment `a84f4b92-...`, custom domain `nomad-hyper.r00m.ru` (cert `968c1682-...`, proxied DNS `AAAA 100::`).
- GET / → 200, title "NOMAD Hyper — Offline Knowledge & AI Server | Self-hosted, air-gapped"; GET /ru/ → 200; /llms.txt → 200; /sitemap-index.xml → 200.
- JSON-LD parses: 3 nodes; canonical self + reciprocal hreflang EN/RU + x-default.
- GitHub: 17 topics + homepage URL set.

## Deployment note
Astro 6 (Node 22.23.2 cannot run Astro 7). Tailwind plugin removed — pure CSS tokens. A generated Worker module (`site/worker.generated.mjs`) embeds gzipped dist files and serves them from code; avoids the direct-upload asset API. `make_worker.py` regenerates it after any site change.

## Open items
- Re-run `make_worker.py` + version/deploy after future site edits (CI pipeline pending).
