# Design: project-site-cloudflare

## Approach
Astro 6 static (Node 22.23.2 cannot run Astro 7 which requires >=22.23.4), Tailwind v4 via Vite plugin, i18n EN/RU with prefixDefaultLocale: false. All blocks are HTML/CSS — no external dashboard screenshots or copied brand assets; design tokens adapted from a generic green gradient pattern, not from any competitor's identity.

Domain: subdomain only (nomad-hyper.r00m.ru), never apex. CNAME → workers custom domain; DNS changed through Cloudflare API/MCP, not at registrar.

Content: Answer-first first paragraph under H1; facts measured from repository files with artifact citations; tables/lists for LLM extraction; JSON-LD graph from real entities; llms.txt + .md twins; robots explicitly distinguishes training vs search bots.

## Verification
build exit 0; astro check; GET / 200 with marker; sitemap; JSON-LD parses; hreflang reciprocal; deploy + DNS resolution.