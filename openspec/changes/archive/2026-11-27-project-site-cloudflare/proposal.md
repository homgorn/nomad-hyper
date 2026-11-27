# Change: project-site-cloudflare

## Why
NOMAD Hyper needs a public, fast, agent-readable site on Cloudflare with EN/RU content, answer-first facts, and a custom domain, plus GitHub topics and bilingual READMEs.

## What Changes
- Add `site/` — Astro static site with Tailwind v4, i18n EN/RU, SEO/JSON-LD, sitemap, llms.txt, 404, multi-block landing (hero, capabilities, facts, steps, green sections, numbers, access tiers, FAQ, CTA, footer).
- Deploy to Cloudflare Workers static assets; domain `nomad-hyper.r00m.ru` (subdomain of active zone r00m.ru).
- Add GitHub topics and homepage URL.
- Rewrite README.md (EN) and add README.ru.md; preserve upstream README in docs/README.upstream.md.
- Update LLM wiki + DB with site facts.

## Non-goals
- No SSR, no sessions, no invented prices/testimonials, no copied competitor brand.

## Summary
Public site on Cloudflare + bilingual README + GitHub metadata.