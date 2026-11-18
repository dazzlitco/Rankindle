# Rankindle — Prompt Pack for the developer AI

Paste these prompts **one at a time, in order**, and check the result before moving on. Each prompt is self-contained. If the AI loses context, or you start a new chat, paste **Prompt 0** again before continuing.

## Which AI setup works best

| Setup | Examples | How to use this pack |
| --- | --- | --- |
| **Best:** coding agent with repo and terminal access | Claude Code, Cursor, Windsurf, OpenAI Codex, GitHub Copilot agent | Put the files in the repo (or unzip the kit into it). The AI reads them itself. Paste the prompts. |
| OK: chat-only model | ChatGPT, Gemini or Claude in a browser | Upload the files listed below at the start of every new chat, and paste Prompt 0 each time. You copy the code it gives you into your project yourself. Slower and more error-prone. |

## Files to upload or put in the repo

| File / folder | Why | Required |
| --- | --- | --- |
| `BUILD_BRIEF.md` | The full spec: stack, design tokens, pages, SEO, tools, deployment | **Yes** |
| `PROMPTS.md` | This file, so the AI knows the phases | Recommended |
| `design-reference/Final.png`, `Article.png`, `Tool.png` | Approved desktop designs (images) | **Yes** |
| `design-reference/*-mobile.png` | Same pages at phone width | **Yes** |
| `design-reference/Final.html`, `Article.html`, `Tool.html` | Exact spacing, colors and copy as plain HTML/CSS | **Yes** |
| `brand/logo/` (whole folder) | Final logo, favicons, OG image, usage rules | **Yes** |
| `STATUS.md` | Current project status, which the AI keeps updated | **Yes** |
| `docs/RECORD_REGISTER.md` | Session history, which the AI adds to every session | **Yes** |

In a chat-only tool that limits uploads, the minimum is: `BUILD_BRIEF.md`, the 3 desktop PNGs, `Final.html`, `brand/logo/svg/rankindle-logo.svg`, `STATUS.md` and `RECORD_REGISTER.md`.

---

## Prompt 0: Kickoff and context (paste first, and again in any new chat)

```
You are the lead developer for Rankindle (rankindle.com), an SEO + AI-search education blog for small businesses, inspired by backlinko.com. I'm the owner, Anjam Javed.

Read these files completely before doing anything:
1. BUILD_BRIEF.md — the single source of truth. If sources disagree: BUILD_BRIEF.md > design-reference/*.png > design-reference/*.html.
2. design-reference/ — approved designs for the homepage (Final), article page (Article) and tool page (Tool), desktop and mobile. Match them closely. The header logo in the mockups is an old placeholder — use the final logo from brand/logo/ instead.
3. brand/logo/README.md — logo usage rules and favicon head tags.
4. STATUS.md and docs/RECORD_REGISTER.md — project status and history.

Rules:
- Stack: Astro 5 + MDX + TypeScript, static output on Cloudflare Pages, Pages Functions for APIs. No UI kits.
- Never invent statistics, testimonials, results, prices or quotes. Use visible [PLACEHOLDER] text and list each one in STATUS.md.
- Accessibility and performance targets in the brief are requirements, not nice-to-haves.
- Work in small, reviewable steps. Show me the file tree and any decisions before large changes.
- At the end of EVERY session: update STATUS.md, add the next numbered entry to docs/RECORD_REGISTER.md (the next is R-008), then commit and push.

Reply with: (1) a short summary of what you understood, (2) a numbered build plan matching the prompt phases, (3) any questions or conflicts you found in the brief. Do not write code yet.
```

## Prompt 1: Project scaffold and design system

```
Phase 1 — scaffold and design system.

1. Create the Astro 5 project in this repo (keep the existing brand/, design/, docs/, tools/, STATUS.md, README.md). Use the folder layout from BUILD_BRIEF.md §3. TypeScript strict, MDX, sitemap, RSS. Self-host fonts with @fontsource-variable (Bricolage Grotesque, Inter).
2. Create src/styles/tokens.css with every token in §4.1–4.3 as CSS custom properties, plus base.css (reset, typography, focus styles, container) and prose.css (article body).
3. Copy brand/logo/favicon/* to public/ and add the head tags from brand/logo/README.md. Build Logo.astro using the SVGs (regular + reversed).
4. Build BaseLayout with SEO.astro (§8), Header (desktop nav + accessible mobile menu, "Free SEO Check" button) and Footer (§5.2).
5. Add .env.example (§12) and a short README "Development" section.

Then run the build, fix any errors, and show me: the file tree, a screenshot or description of the header and footer at 1440px and 390px, and the commands to run it locally.
```

## Prompt 2: Homepage

```
Phase 2 — homepage.

Build src/pages/index.astro to match design-reference/Final.png and Final.html exactly, section by section as listed in BUILD_BRIEF.md §6.1. Build the reusable components it needs (§4.5): NewsletterForm, URLCheckBar, GoalCard, GuideCard, ToolCard, IndustryPill, ProofPlaceholder.

- Guide, tool and industry lists must come from content collections/data files, not hard-coded markup (create temporary entries if needed).
- The newsletter form posts to /api/subscribe (built in Phase 7). For now, show a success state on submit in dev.
- Check it at 1440, 1024, 768 and 390px. Compare against Final.png and Final-mobile.png and list any differences you could not match, with the reason.
```

## Prompt 3: Content collections and article template

```
Phase 3 — content model and article page.

1. Define the content collections and Zod schemas from BUILD_BRIEF.md §7 (posts, hubs, authors, tools, templates). Create src/content/authors/anjam-javed.json with placeholder bio/photo fields.
2. Build ArticleLayout and src/pages/[slug].astro to match design-reference/Article.png: header band, author chip, sidebar TOC + ToolCTA, KeyTakeaways, ChapterHeader, Callout (5 variants), Figure, LeadMagnet, FAQ, AuthorBox, EndCTAs, AffiliateDisclosure (only when affiliate: true). Reading time is computed.
3. Add JSON-LD for BlogPosting, Person, BreadcrumbList and FAQPage.
4. Create the 20 launch article stubs from §13 (frontmatter + H2 outline only, draft: true). Fully build article #7 ("How to Get Your Business Recommended by ChatGPT") using the demo content in design-reference/Article.html as the visual test page.
5. Drafts render in dev and are excluded from production builds and sitemaps.

Show me article #7 at desktop and mobile widths, and the Rich Results Test-ready JSON-LD output.
```

## Prompt 4: Hubs, industries and static pages

```
Phase 4 — hubs and supporting pages.

1. Category hubs for the 9 categories in BUILD_BRIEF.md §5.3 (§6.4 layout, grouped by post "stage"), plus CollectionPage/ItemList schema. The SEO Tools reviews hub lives at /tools/reviews/.
2. Industries index (/industries/) and the playbook variant of the article layout (§6.5).
3. Static pages from §5.5/§6.6: Start Here, About, Editorial Policy & How We Test, Newsletter, Contact, Privacy, Terms, Affiliate Disclosure, author page, 404. Legal pages get clearly marked [LEGAL REVIEW NEEDED] placeholder text.
4. Learn mega menu in the header, populated from the hubs and their top 3 guides.

List every placeholder you added in STATUS.md.
```

## Prompt 5: SEO plumbing

```
Phase 5 — technical SEO. Complete everything in BUILD_BRIEF.md §8:
- SEO.astro: titles, descriptions, canonical, robots (noindex drafts/404), OG/Twitter, theme-color.
- Sitewide WebSite + Organization JSON-LD; per-page schema as specified.
- sitemap-index.xml (no drafts), rss.xml, robots.txt (allow all, sitemap line, do not block AI crawlers), /llms.txt generated from hubs, top guides and tools.
- Internal-linking helpers: related posts by category, hub ↔ cluster links, tool ↔ guide links.
- Pagefind site search on a /search/ page and in the 404.
Then run a crawl of the built site and report: duplicate or missing titles/descriptions, broken internal links, pages missing schema. Fix them all.
```

## Prompt 6: Free tools (wave 1)

```
Phase 6 — the 5 wave-1 tools in BUILD_BRIEF.md §9, using the tool page layout from design-reference/Tool.png (§6.3).

- Client-side tools (SERP Snippet Preview, Schema Generator, robots.txt & llms.txt Generator) work fully offline in the browser as small islands.
- API tools (Review Link Generator via /api/places, Page Speed Checker via /api/pagespeed) are Cloudflare Pages Functions using env keys, Turnstile, per-IP rate limiting and KV caching. If a key is missing, the tool shows a friendly "temporarily unavailable" message instead of breaking.
- /tools/ index page: the 5 live tools + "Coming soon" cards for SEO Checker, AI Visibility Checker, Local Rank Grid, Keyword Ideas.
- Each tool page: guide section, FAQ, SoftwareApplication + FAQPage schema, "Fix it yourself" + "Have experts fix it" (Dazzlit with UTM) CTAs.
Write basic tests for the generators' output.
```

## Prompt 7: Integrations

```
Phase 7 — integrations from BUILD_BRIEF.md §10:
1. /api/subscribe with a provider adapter (Beehiiv default, Kit-ready), Turnstile, honeypot, clear success/error states in NewsletterForm.
2. /go/<partner>/ affiliate redirects from src/data/affiliates.json (placeholder URLs), rel="sponsored nofollow".
3. Analytics loader (GA4 or Plausible via env) behind a lightweight cookie consent banner; nothing loads before consent.
4. Dazzlit links with UTM parameters everywhere they appear.
Document every env var in .env.example and the README.
```

## Prompt 8: QA, deploy and handover

```
Phase 8 — QA and deploy.
1. Run Lighthouse (mobile) on /, the article #7 page and one tool page; run axe; fix everything until the BUILD_BRIEF.md §11 gates pass. Report the final scores.
2. Visual check at 390, 768, 1280, 1440px against the design-reference images; fix differences.
3. Deploy to Cloudflare Pages (preview), and give me step-by-step instructions to connect the GitHub repo, set env vars and point rankindle.com to it.
4. Go through the §15 Definition of Done checklist and mark each item.
5. Update STATUS.md and RECORD_REGISTER.md, commit and push.
```

---

## Standing prompt: end of every session (paste when you finish for the day)

```
We're ending this session. Before you stop:
1. Update STATUS.md: "Last updated" (Pacific time), snapshot table, Done, Next steps, Blockers, open placeholders.
2. Add the next numbered entry at the top of docs/RECORD_REGISTER.md (and its row in the Index) using the template at the bottom of that file: request, what was done (files/links), decisions, pending/next.
3. Commit with a clear message and push to GitHub. Show me the commit hash and the STATUS.md diff.
```

## Helper prompt: fix a visual difference

```
On <page> at <width>px, <section> doesn't match design-reference/<File>.png: <describe the difference, or attach a screenshot>. Compare with design-reference/<File>.html for exact values and fix it without changing anything else. Show me before/after.
```

## Helper prompt: review before you accept

```
Review your own work from this phase against BUILD_BRIEF.md as a strict senior reviewer: list every requirement in the relevant sections, mark each as done / partly / missing, and list any invented content, accessibility issues or performance risks. Then fix the gaps.
```

## Helper prompt: add the GitHub repo (when you have it)

```
The GitHub repo is <https://github.com/USER/REPO>. Add it as the origin remote, push the main branch with full history, and record the repo URL in STATUS.md and in a new RECORD_REGISTER entry.
```
