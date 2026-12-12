# Rankindle — STATUS

**Last updated:** 2026-12-12 13:30 PT (session R-049) · **Phase:** 1. Build, first build done → 2. Content and launch setup
**Full history:** [docs/RECORD_REGISTER.md](docs/RECORD_REGISTER.md)

## Snapshot

| Area | Status | Notes |
| --- | --- | --- |
| Master plan | Done | [Plan doc](https://claude.ai/artifact/29KwBcPED95ZXYFmcjUYBC) |
| Design | Approved, **built** | Homepage now follows **backlinko.com's section order and layout** (R-012); article and tool pages match `design-reference/` |
| Logo | Final, **in the site** | Header, footer, favicons, manifest, OG image |
| Website code | **Build 1 done** | Astro 5 + MDX, 28 production pages (48 with drafts) |
| Live preview | **Published** | [Rankindle Website Preview](https://claude.ai/artifact/L3bY4ynMNN5LzjW9W9C5XE) (drafts visible, forms/APIs offline) |
| GitHub | **Connected** | https://github.com/dazzlitco/Rankindle, `main` branch |
| Cloudflare Pages | **Deployed** | https://rankindle.pages.dev/ (auto-deploys on every push to `main`); rankindle.com not connected yet |
| Articles | **#1–#20 drafted (Plumbers, ChatGPT, Contractors, Dental, Law Firm, HVAC, AI Search Optimization, Local SEO Guide, GBP Optimization, Google Reviews, How Long SEO Takes, SEO Checklist, SEO vs PPC, Local Citations, Rank in Google Maps, GEO vs AEO vs SEO, AI Overviews SEO, SEO Pricing, Best SEO Tools, Semrush vs SE Ranking), awaiting Anjam's review**, **all drafts**, no outlines left. Process: [docs/WRITING_PROCESS.md](docs/WRITING_PROCESS.md) · Prompt: [docs/ARTICLE_PROMPT.md](docs/ARTICLE_PROMPT.md) | Production shows no articles until one is set `draft: false` |
| Content plan | **Ready** | Keyword research (US/UK/CA/AU), [keyword map](docs/keyword-research/KEYWORD_MAP.md), [20 briefs](docs/briefs/), [editorial calendar](docs/EDITORIAL_CALENDAR.md) (Dec 14 → Feb 1), [brand voice](docs/BRAND_VOICE.md) |
| Free tools | 5 built | 3 work offline; Review Link search and Page Speed need API keys |
| Newsletter | Code ready (Beehiiv) | Needs `BEEHIIV_API_KEY` + `BEEHIIV_PUBLICATION_ID` |
| Search & analytics | **Set up Dec 12, 2026 (R-049)**: Google Search Console (sitemap submitted), Bing Webmaster Tools, GA4 `G-T53NM6M940` on all pages (loads after cookie consent); Ahrefs Webmaster Tools next |
| Search indexing | **Open (Dec 12, 2026, R-047)**: rankindle.com pages are `index, follow`, robots.txt lists the sitemap; rankindle.pages.dev is noindex. Articles join the sitemap as each is published | Every page: `noindex, nofollow` meta + `X-Robots-Tag` header; no sitemap in robots.txt. Launch = set `PUBLIC_SITE_LIVE=true` and redeploy |
| Quality | Passing | Lighthouse mobile 100/100/100/100 (production), 0 serious axe issues, 0 broken links |
| Name / domain | Rankindle; **domain purchase not confirmed** | |
| Writing model | **Agreed (R-014)** | Claude researches (Semrush questions, top 10, competitor keywords) and writes; image placeholders with file name, alt and keywords; Anjam reviews, adds images and approves before `draft: false` |

## Done

- [x] Backlinko teardown and Semrush research (R-001)
- [x] Master plan doc, 10 sections (R-001)
- [x] Key decisions: market, Dazzlit link, budget model (R-002)
- [x] Designs approved: homepage, article and tool pages (R-002 to R-004)
- [x] Final logo package (R-005, R-006)
- [x] Record Register and STATUS set up (R-007)
- [x] Developer AI handoff kit (R-008)
- [x] Article #9 "Google Business Profile Optimization: 27-Point Checklist" drafted with the full ARTICLE_PROMPT process (about 3,525 words, 7 image placeholders), built on Google's 2026 GBP playbook; outdated Q&A/messaging advice removed from #1, #3, #4, #6, #8; feature-currency rule added to ARTICLE_PROMPT (R-027)
- [x] Article #10 "How to Get More Google Reviews (Without Breaking the Rules)" drafted with the full ARTICLE_PROMPT process (4,877 body words + 7 FAQs, 8 image placeholders); angle: Google policy + FTC rule + UK DMCC Act + Google profile restrictions (R-028)
- [x] Article #11 "How Long Does SEO Take? Realistic Timelines for Small Businesses" drafted with the full ARTICLE_PROMPT process (4,292 body words + 6 FAQs, 6 image placeholders); angle: "different clocks" per SEO task, Ahrefs 2025 data, local/new-site/AI timing (R-029)
- [x] Article #12 "SEO Checklist for Small Businesses: 60 Steps in Priority Order" drafted with the full ARTICLE_PROMPT process (5,810 body words + 6 FAQs, 8 image placeholders); angle: priority/time tags, 20-minute audit, weekend plan, local + AI chapters (R-031)
- [x] Article #13 "SEO vs PPC: Which Should a Small Business Do First?" drafted with the full ARTICLE_PROMPT process (3,986 body words + 6 FAQs, 6 image placeholders); angle: real CPC/CPL numbers, cost-per-lead formula, four Google placements incl. LSAs (R-032)
- [x] Article #14 "Local Citations: The Sites That Actually Matter (US, UK, Canada, Australia)" drafted with the full ARTICLE_PROMPT process (3,305 body words + 6 FAQs, 6 image placeholders); angle: country-by-country core sites and aggregators, Google auto-updates profiles from third-party data, fix-before-build (R-033)
- [x] Article #15 "How to Rank in Google Maps (and Get Into the 3-Pack)" drafted with the full ARTICLE_PROMPT process (3,306 body words + 6 FAQs, 5 image placeholders); angle: 2026 top-15 factors by "can you change it?", name-spam dilemma, not-showing diagnostic, grid tracking (R-034)
- [x] Article #16 "GEO vs AEO vs SEO: What Actually Changes (and What Doesn't)" drafted with the full ARTICLE_PROMPT process (2,849 body words + 6 FAQs, 5 image placeholders); angle: Google says no special optimization, what the GEO paper found, GEO = geo-targeting trap, local AI factors (R-035)
- [x] Article #17 "AI Overviews SEO: How to Get Cited in Google's AI Overviews" drafted with the full ARTICLE_PROMPT process (3,652 body words + 6 FAQs, 5 image placeholders (corrected in R-037; previously misreported as 6)); angle: Search Console Generative AI report + clicks (Dec 2026), opt-out control, Ahrefs 58% data, before/after rewrite (R-036)
- [x] Article #18 "SEO Pricing: How Much Does SEO Cost for a Small Business?" drafted with the full ARTICLE_PROMPT process (3,585 body words + 6 FAQs, 6 image placeholders); angle: Ahrefs 439-provider + Backlinko + Sitechecker 2026 survey prices, what you get per budget, proposal scorecard + red flags, DIY cost, break-even ROI (R-037)
- [x] Article #19 "Best SEO Tools for Small Businesses" drafted with the full ARTICLE_PROMPT process (4,398 body words + 6 FAQs, 6 image placeholders; SE Ranking prices updated to the 2026 Core/Growth plans in R-039); angle: free stack first, "pay only when you can name the decision", local platform before a suite, stacks by budget, AI visibility by hand first (R-038)
- [x] Article #20 "Semrush vs SE Ranking for Local SEO" drafted with the full ARTICLE_PROMPT process (3,866 body words + 6 FAQs, 6 image placeholders); angle: local-first (Semrush Local per location vs SE Ranking local included for 3 locations), cost scenarios for 1, 3 and 10 locations, affiliate disclosure (R-039)
- [x] Article #8 "Local SEO for Small Businesses" (pillar) drafted with the full ARTICLE_PROMPT process (about 4,550 words, 7 image placeholders), research in `docs/research/08-local-seo-guide.md` (R-026)
- [x] Article #7 "AI Search Optimization for Small Businesses" (pillar) drafted with the full ARTICLE_PROMPT process (about 4,350 words, 6 image placeholders), research in `docs/research/07-ai-search-optimization.md` (R-025)
- [x] Article #6 "HVAC SEO" drafted with the full ARTICLE_PROMPT process (about 6,000 words, 7 image placeholders), research in `docs/research/06-hvac-seo.md` (R-024)
- [x] Research backfill for #1–#4: competitor lengths measured, extra competitor pages checked; #1 now about 5,000, #2 about 3,600, #3 about 4,350, #4 about 4,050 words (R-019 to R-022)
- [x] Article #5 "Law Firm SEO" drafted (about 4,250 words, 5 image placeholders, advertising-rules chapter), research in `docs/research/05-law-firm-seo.md`; writing process documented (R-018)
- [x] Article #4 "Dental SEO" drafted (about 3,500 words, 5 image placeholders, healthcare review rules), research in `docs/research/04-dental-seo.md` (R-017)
- [x] Article #3 "Contractor SEO" drafted (about 3,800 words, 5 image placeholders), research in `docs/research/03-contractor-seo.md` (R-016)
- [x] Article #2 "How to Get Your Business Recommended by ChatGPT" drafted (about 3,000 words, 5 image placeholders), research in `docs/research/02-get-recommended-by-chatgpt.md` (R-015)
- [x] Article #1 "SEO for Plumbers" drafted (about 4,200 words, 8 image placeholders) with research notes in `docs/research/01-seo-for-plumbers.md` (R-014)
- [x] Content plan: Semrush keyword research (54 keywords × 4 countries), keyword map, 20 briefs, editorial calendar, brand voice (R-013)
- [x] Homepage rebuilt in Backlinko's section order: hero + signup + testimonial, featured guide, 4-guide row, Editor's Picks, Free SEO Tools band, Latest How-To Guides, Resource Hubs; header search icon (R-012)
- [x] Deployed to Cloudflare Pages: https://rankindle.pages.dev/ (R-011)
- [x] Pre-launch noindex switch on the whole site (R-010)
- [x] **Website build 1 (R-009):** design system, header/mega menu/footer, homepage, article template with all MDX components, 9 topic hubs, industries page, tools index, 5 wave-1 tools, About, Start Here, Editorial Policy, Newsletter, Contact, Templates, Privacy, Terms, Affiliate Disclosure, author page, search, 404, SEO setup (schema, sitemap, RSS, robots.txt, llms.txt), API functions, consent banner, QA, preview, GitHub

## Next steps

1. [ ] **Anjam:** review the [live preview](https://claude.ai/artifact/L3bY4ynMNN5LzjW9W9C5XE) and send changes
2. [x] Repo connected to Cloudflare Pages, live at https://rankindle.pages.dev/ (R-011)
2b. [ ] **Anjam:** confirm/buy rankindle.com and add it under Custom domains (+ www → apex redirect)
3. [ ] **Anjam:** create accounts/keys: Beehiiv, Google Places API, PageSpeed Insights API, Cloudflare Turnstile; add them as env vars
4. [ ] **Anjam:** send real assets: photo, bio and credentials, 3 real results (screenshots + numbers), social profile URLs, affiliate links
5. [x] Keyword research, keyword map, 20 briefs, editorial calendar, brand voice guide (R-013)
6. [x] Writing model confirmed; article #1 drafted (R-014)
6b. [ ] **Anjam:** review `/seo-for-plumbers/` in the preview, add the 8 images, resolve the [PLACEHOLDER]/[VERIFY] notes, then approve publishing (planned Mon Dec 14)
6c. [ ] **Anjam:** review `/get-recommended-by-chatgpt/` (planned Wed Dec 16): 5 images, 2 [PLACEHOLDER] results, CTA, 3 [VERIFY] notes (Insites/SOCi stats, ChatGPT data partners)
6d. [ ] **Anjam:** review `/seo-for-contractors/` (planned Fri Dec 18): 5 images, 2 [PLACEHOLDER] results, template link, CTA, 1 [VERIFY] (directory table)
6e. [ ] **Anjam:** review `/seo-for-dentists/` (planned Mon Dec 21): 5 images, 2 [PLACEHOLDER] results, template link, CTA, 3 [VERIFY] (practitioner profiles, UK/Canada testimonial rules, directory table)
6f. [ ] **Anjam:** review `/seo-for-lawyers/` (planned Wed Dec 23): 5 images, 2 [PLACEHOLDER] results, template link, CTA, 4 [VERIFY] notes; ideally an attorney checks Chapter 6
6g. [ ] Backfill competitor word counts + 2nd competitor page, one article at a time: [x] #2 ChatGPT (R-019) · [x] #3 Contractors (R-020) · [x] #4 Dental (R-021): **backfill complete** · [x] #1 Plumbers (R-022). **All 5 drafts now meet the writing process.**
6h. [ ] **Anjam:** review `/seo-for-hvac-companies/` (planned Mon Dec 28): 7 images, 2 [PLACEHOLDER] results, calendar link, CTA, 4 [VERIFY] notes
6i. [ ] **Anjam:** review `/ai-seo-for-small-businesses/` (planned Wed Dec 30): 6 images, mini-study placeholder, checklist link, CTA, 4 [VERIFY] notes
6j. [ ] **Anjam:** review `/local-seo-guide/` (planned Mon Jan 4): 7 images, client-story placeholder, checklist link, CTA, 3 [VERIFY] notes
6k. [ ] **Anjam:** review `/google-business-profile-optimization/` (planned Wed Jan 6): 7 images, before/after placeholder, Google Sheet link, CTA, 3 [VERIFY] notes
6l. [ ] **Anjam:** review `/how-to-get-more-google-reviews/` (planned Fri Jan 8): 8 images, review-kit doc link, CTA, 9 [VERIFY] notes (policy wording, FTC penalty, CMA, BrightLocal, tools, review tool link, Semrush Local); Semrush data table + affiliate callout added (R-030)
6m. [ ] **Anjam:** review `/how-long-does-seo-take/` (planned Mon Jan 11): 6 images, 2 [PLACEHOLDER] client stories, tracker sheet link, CTA, 8 [VERIFY] notes
6n. [ ] **Anjam:** review `/small-business-seo-checklist/` (planned Wed Jan 13): 8 images, 2 [PLACEHOLDER] audit examples, Google Sheet link, CTA, 3 [VERIFY] notes
6o. [ ] **Anjam:** review `/seo-vs-ppc/` (planned Fri Jan 15): 6 images, client CPL comparison placeholder, calculator sheet link, CTA, 5 [VERIFY] notes
6p. [ ] **Anjam:** review `/local-citations/` (planned Mon Jan 18): 6 images, cleanup case placeholder, tracker sheet link, CTA, 7 [VERIFY] notes
6q. [ ] **Anjam:** review `/rank-in-google-maps-3-pack/` (planned Wed Jan 20): 5 images, rank-grid before/after placeholder, audit sheet link, CTA, 6 [VERIFY] notes
6r. [ ] **Anjam:** review `/geo-vs-aeo-vs-seo/` (planned Fri Jan 22): 5 images, three-places example placeholder, checklist sheet link, CTA, 5 [VERIFY] notes
6s. [ ] **Anjam:** review `/get-cited-in-google-ai-overviews/` (planned Mon Jan 25): 5 images, cited-page example placeholder, price placeholder in rewrite example, checklist link, CTA, 8 [VERIFY] notes
6t. [ ] **Anjam:** review `/seo-pricing/` (planned Wed Jan 27): 6 images, Dazzlit packages placeholder (publish prices or not?), client example placeholder, proposal scorecard sheet link, CTA, 6 [VERIFY] notes (editorial price ranges need Dazzlit data or a source)
6u. [ ] **Anjam:** review `/best-seo-tools-for-small-business/` (planned Fri Jan 29): 6 images, your own tool stack + screenshots placeholder, tool stack sheet link, CTA, 6 [VERIFY] notes (all vendor prices and trials)
6v. [ ] **Anjam:** review `/semrush-vs-se-ranking/` (planned Mon Feb 1): 6 images, same-keyword test in both tools (needs an SE Ranking trial), your verdict, SE Ranking affiliate link (if any), cost calculator sheet link, CTA, 9 [VERIFY] notes (prices, limits, G2 ratings, database figures)
6w. [ ] **Anjam:** reviewing all 20 drafts one by one (images, screenshots, placeholders, [VERIFY] items), then tells Claude which article to publish. Publishing keeps the Mon/Wed/Fri dates (Dec 14 to Feb 1).
6x. [x] **Anjam approved** (Dec 4, 2026) the REVISED Month 2 plan (KD 25 or lower; #21–#40, Wed Feb 3 to Fri Mar 19, 2027) in [docs/EDITORIAL_CALENDAR.md](docs/EDITORIAL_CALENDAR.md), or swap from the reserve list. Entries in `tools/editorial/articles.py` (`ARTICLES_M2`). Claude drafts them one by one with ARTICLE_PROMPT.md when Anjam says "draft next article #NN".
6y. [x] **Anjam approved** (Dec 4, 2026) all three new page types from the competitor research:
    - **Free tools** (build order): 1 Keyword Density Checker (keyword density checker 2,400/KD 5), 2 Title & Meta Description Checker (title tag checker 1,000/0; meta description checker 1,000/37), 3 SEO ROI Calculator (880/10); then page-fetch checkers via Cloudflare Functions (H1 880/18, canonical 720/22, sitemap 2,400/33, robots.txt 1,000/47). Retarget existing tools: robots txt generator (880/0), local business schema generator (720/1) + FAQ schema, serp simulator (1,000/39), google review link generator (590/29).
    - **[Industry] keywords pages**, one per playbook: plumbing, construction, dental (+ dental seo keywords), law firm, hvac (month 1 playbooks); roofing, chiropractic, electrician, restaurant, real estate, landscaping (month 2). Cadence (Anjam, Dec 4, 2026): Sundays, starting the Sunday after each playbook goes live.
    - **Timing (Anjam, Dec 4, 2026):** start tools, industry keyword pages and glossary work only after all month-1 articles are finalized and scheduled for publishing.
    - **SEO glossary**: hub = month 2 #22 (seo glossary 2,400/13 + seo acronyms 2,400/15); later, full term pages only for terms with KD 25 or lower.
6z. [ ] Rule (Anjam, Dec 4, 2026): launch-phase article keywords KD 25 or lower; tool keywords may be higher if on-niche. ARTICLE_PROMPT Step 1 to be updated to match.
7. [ ] Create the 3 templates (Google Sheets) and link them
8. [ ] Legal review of Privacy, Terms and Affiliate Disclosure
9. [ ] Wave-2 tools: SEO Checker, Keyword Ideas, Local Rank Grid (DataForSEO)

## Launch day checklist

1. [x] Live switch: code now defaults to live (R-047), so no Cloudflare variable is needed
2. [ ] Check a page's source shows `index, follow`, and robots.txt lists the sitemap
3. [x] Submit `sitemap-index.xml` in Google Search Console and Bing Webmaster Tools (Anjam, Dec 12, 2026)
4. [x] GA4 `G-T53NM6M940` added (R-049)
5. [ ] Ahrefs Webmaster Tools (Anjam)

## Blockers / waiting on

- ~~Domain confirmation~~ rankindle.com is live (Anjam, Dec 12, 2026)
- Site is LIVE by default in code since R-047 (no Cloudflare variable needed); `PUBLIC_SITE_LIVE=false` puts a build back to pre-launch noindex
- rankindle.pages.dev (and preview builds) always send `X-Robots-Tag: noindex` via `_headers` (R-046), so only rankindle.com gets indexed
- API keys and newsletter account (Anjam)
- Real photo, bio and results for the author and proof sections (Anjam)

## Open placeholders on the site

| Where | Placeholder |
| --- | --- |
| Home, About, author page, article author box | `[Photo of Anjam Javed]` |
| About, author page | Full bio (`src/content/authors/anjam-javed.json`) |
| Articles | Hero illustrations, screenshots, "Real example" callouts |
| Article #7 | Checklist link, tool name in the Tool tip |
| Contact | Confirm hello@rankindle.com mailbox |
| Templates | 3 Google Sheets links |
| Newsletter page | Sample issue |
| `src/data/affiliates.json` | All 5 affiliate URLs |
| Privacy, Terms, Affiliate Disclosure | `[LEGAL REVIEW NEEDED]` text and dates |
| `src/data/site.ts` | X, YouTube, Facebook profile URLs |

## Notes on how the build follows the plan

- Header "Free SEO Check" button and the homepage URL bar open the **Page Speed Checker** until the full SEO Checker (wave 2) is built.
- Links to unpublished articles automatically point to their topic hub, so production never shows broken links.
- Hub copy lives in `src/data/hubs.ts` (simpler than a content collection; same result).

## Key links

- Live site (pre-launch, noindex): https://rankindle.pages.dev/
- Click-through preview with drafts: https://claude.ai/artifact/L3bY4ynMNN5LzjW9W9C5XE
- GitHub: https://github.com/dazzlitco/Rankindle
- Plan doc: https://claude.ai/artifact/29KwBcPED95ZXYFmcjUYBC
- Design and logo canvas: https://claude.ai/artifact/Spp9VxJD29ogCbYYb76Lxo

## How this file is maintained

At the end of every session: update the snapshot, Done, Next steps, Blockers and placeholders, set "Last updated", add a new entry to `docs/RECORD_REGISTER.md`, then commit and push to GitHub.
