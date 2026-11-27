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

## Verification (measured)
- `npm run build`, `npm run check`, public HTTP GET, sitemap and JSON-LD checks — see TODO checkboxes.

## Open items
- Deploy + DNS record + public GET (pending).
