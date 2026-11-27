# AGENTS.md — site/
- Stack: Astro 6 static + pure CSS design tokens. Tailwind v4 Vite plugin is incompatible with Astro 6 rolldown here — do not re-add.
- Deploy: `npm run build && npx wrangler deploy` (Workers static assets, domain nomad-hyper.r00m.ru).
- Verification gates: `npm run build`, `npm run check`, HTTP GET 200 + marker, sitemap, JSON-LD parse.
- Content: answer-first (fact in first 150–300 chars), measured facts only with artifact citation, tables and lists, EN/RU parity, reciprocal hreflang, canonical self.
- Never invent prices, addresses, certificates or offers. Do not copy a competitor's brand or copy — design tokens only.
- Delete files or Cloudflare projects only with explicit human confirmation.
