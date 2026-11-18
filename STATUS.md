# Rankindle — STATUS

**Last updated:** 2026-11-17 23:39 PT (session R-008) · **Phase:** 0. Decide → ready for 1. Build (handoff kit ready)
**Full history:** [docs/RECORD_REGISTER.md](docs/RECORD_REGISTER.md)

## Snapshot

| Area | Status | Notes |
| --- | --- | --- |
| Master plan | Done | [Plan doc](https://claude.ai/artifact/29KwBcPED95ZXYFmcjUYBC) |
| Positioning | Decided | SEO + AI search for small businesses, freelancers and small agencies |
| Name / domain | Rankindle in use; **domain purchase not confirmed** | Trademark: check with a lawyer before filing |
| Market | Decided | Global English, US spelling, one site |
| Design | **Approved** | Final homepage, article and tool pages: [canvas](https://claude.ai/artifact/Spp9VxJD29ogCbYYb76Lxo), sources in `design/mockups/` |
| Logo | **Final** | Logo 7, Rising Candles Badge + "Rankindle" wordmark, files in `brand/logo/` |
| Stack | Decided | Astro 5 + MDX on Cloudflare Pages; Workers for tools |
| Newsletter | Recommended, not confirmed | Beehiiv + Resend |
| Writing model | Open | Hybrid (option C) recommended |
| Dazzlit link | Decided | Shown openly ("From the team behind Dazzlit") |
| Developer handoff | **Ready** | `BUILD_BRIEF.md` + `PROMPTS.md` + `design-reference/` |
| Code | Not started | Start with Prompt 0 in `PROMPTS.md` |
| GitHub | **Waiting for repo URL** | Local git repo ready with its first commit |

## Done

- [x] Backlinko teardown and Semrush research (R-001)
- [x] Master plan doc, 10 sections (R-001)
- [x] Key decisions: market, Dazzlit link, budget model (R-002)
- [x] 3 homepage directions, then the final homepage, article and tool designs, approved (R-002 to R-004)
- [x] Logo concepts 1 to 7, then the final logo package of 39 files (R-005, R-006)
- [x] Record Register and STATUS set up, project folder created (R-007)
- [x] Developer AI handoff kit: build brief, prompt pack, design reference HTML/PNG (R-008)

## Next steps

1. [ ] **Anjam:** provide the GitHub repo URL, then push this folder
2. [ ] **Anjam:** confirm the domain purchase (rankindle.com) at Cloudflare Registrar
3. [ ] **Anjam:** confirm the writing model (A, B, C or D) and the newsletter (Beehiiv + Resend)
4. [ ] Choose the developer AI and run Prompt 0, then Prompts 1 to 8 (`PROMPTS.md`)
5. [ ] Scaffold the Astro 5 project: layouts, header and footer, design tokens, logo and favicons
6. [ ] Build page templates: homepage, article (MDX components: KeyTakeaways, Callout, FAQ, ToolCTA, AuthorBox), tool page, category hub
7. [ ] SEO setup: JSON-LD schema components, sitemap, RSS, canonical tags, robots.txt, llms.txt, OG tags
8. [ ] Wave-1 tools: SERP snippet preview, local schema generator, review link generator, page speed checker, robots.txt/llms.txt generator
9. [ ] Launch pages: About, Editorial Policy, Start Here, Newsletter, Contact, Privacy, Terms, Affiliate Disclosure
10. [ ] Deploy to Cloudflare Pages (preview), then production
11. [ ] First 20 articles (list in plan section 9)

## Blockers / waiting on

- GitHub repo URL (Anjam)
- Domain confirmation (Anjam)

## Key links

- Plan doc: https://claude.ai/artifact/29KwBcPED95ZXYFmcjUYBC
- Design and logo canvas: https://claude.ai/artifact/Spp9VxJD29ogCbYYb76Lxo

## How this file is maintained

At the end of every session: update the snapshot, Done, Next steps and Blockers, set "Last updated", and add a new entry to `docs/RECORD_REGISTER.md`. Both files are committed with that session's changes.
