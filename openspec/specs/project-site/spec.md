# project-site Specification

## Purpose
TBD - created by archiving change project-site-cloudflare. Update Purpose after archive.

## Requirements

### Requirement: Bilingual answer-first content
The site SHALL serve EN and RU pages with a factual answer in the first 150–300 characters under the H1.

#### Scenario: Landing page
- WHEN a reader opens / or /ru/
- THEN the first paragraph states what the project is, its license and core capability set

### Requirement: Machine-readable facts
The site SHALL publish JSON-LD, llms.txt with markdown twins, a sitemap and explicit robots policy.

#### Scenario: Agent retrieval
- WHEN an agent fetches llms.txt
- THEN it finds EN/RU markdown summaries with measured facts and source links

### Requirement: Custom domain
The site SHALL be reachable at https://nomad-hyper.r00m.ru with reciprocal hreflang and self-referencing canonicals.

#### Scenario: SEO tags
- WHEN a client requests the homepage
- THEN canonical is self and hreflang entries exist for en, ru and x-default
