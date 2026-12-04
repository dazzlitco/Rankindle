# Rankindle — Build Brief (for the developer AI)

> This document is the **single source of truth** for building rankindle.com.
> If two sources disagree, use this order: **this brief > design screenshots (`design-reference/*.png`) > reference HTML (`design-reference/*.html`)**.
> Owner: Anjam Javed · Brief version 1.0 · 2026-11-17

---

## 1. What we're building

Rankindle is an SEO and AI-search education blog for **small businesses, and the freelancers and small agencies who serve them**. It is inspired by backlinko.com: long chaptered guides, free SEO tools, hubs and a newsletter. Its own angle: **"Get found on Google, Maps and AI."**

- **Author / E-E-A-T:** every article is by **Anjam Javed**, founder of the Dazzlit marketing agency (dazzlit.com). The site openly says "From the team behind Dazzlit".
- **Audience:** global English (US, UK, CA, AU, NZ, IE). Use **US spelling** on one site with no hreflang.
- **Money:** SEO tool affiliate links, leads sent to Dazzlit, own templates/products (later) and display ads (later; never on tool pages or the homepage).

## 2. Non-negotiables

1. **Static-first Astro site** on Cloudflare Pages. Ship no client-side JavaScript on articles except tiny islands (FAQ accordion, TOC highlight, newsletter form).
2. **Pixel-faithful to the approved designs** (`design-reference/`), using the **final logo** from `brand/logo/`. The mockups show an old placeholder logo in the header; replace it.
3. **No invented content.** Don't make up statistics, testimonials, client results, reviews, prices or quotes. Use visible placeholders like `[Real result #1]`, `[Photo of Anjam Javed]` or `[YOUR PRICE]`, and list them in STATUS.md.
4. **Accessible:** real `<button>`, `<a>` and `<label>` elements; 4.5:1 text contrast; visible focus states; ≥44px touch targets; works at 390px width.
5. **Fast:** Lighthouse mobile ≥95 on Performance, Accessibility, Best Practices and SEO. LCP <1.5s, CLS <0.05.
6. **Records:** update `STATUS.md` and add an entry to `docs/RECORD_REGISTER.md` at the end of **every** session (section 14). Commit and push each session.
7. **Secrets** only in environment variables, never in the repo.

## 3. Tech stack and repo layout

| Need | Choice |
| --- | --- |
| Framework | **Astro 5** + MDX, content collections with Zod schemas, TypeScript (strict) |
| Styling | Plain CSS with custom properties (design tokens below) in `src/styles/`. Tailwind is allowed only if the tokens map 1:1. No UI kits. |
| Hosting | Cloudflare Pages (static output) |
| APIs | Cloudflare Pages Functions (`/functions/api/*`) or Workers; D1/KV only when needed; Turnstile for bot protection |
| Search | Pagefind (static index at build) |
| Images | `astro:assets` (AVIF/WebP, width/height always set) |
| Fonts | Self-hosted with `@fontsource-variable/bricolage-grotesque` and `@fontsource-variable/inter`; preload the heading font; `font-display: swap` |
| Sitemap / RSS | `@astrojs/sitemap`, `@astrojs/rss` |
| Package manager | pnpm (npm is fine) |

Keep the existing folders `brand/`, `design/`, `docs/`, `tools/`, `STATUS.md` and `README.md`. Add:

```
src/
  components/      Header, Footer, Logo, Button, NewsletterForm, Breadcrumbs, AuthorChip,
                   AuthorBox, Card*, KeyTakeaways, Callout, ChapterHeader, FAQ, ToolCTA,
                   LeadMagnet, AffiliateDisclosure, Schema/*, SEO.astro
  content/
    posts/         *.mdx  (articles and industry playbooks)
    hubs/          *.mdx  (9 category hubs)
    authors/       anjam-javed.json
    tools/         *.json (tool metadata)
    templates/     *.mdx
  layouts/         BaseLayout, ArticleLayout, HubLayout, ToolLayout, PageLayout
  pages/           index, [slug], [category]/index, industries, tools/*, templates/*,
                   author/[slug], about, editorial-policy, newsletter, start-here, contact,
                   privacy, terms, affiliate-disclosure, 404, rss.xml, llms.txt
  styles/          tokens.css, base.css, prose.css
  data/            nav.ts, categories.ts, affiliates.json
functions/api/     subscribe.ts, pagespeed.ts, places.ts
public/            favicons, site.webmanifest, robots.txt, og default image
```

## 4. Design system

### 4.1 Color tokens

| Token | Hex | Use |
| --- | --- | --- |
| `--ink` | `#0F172A` | Primary text, dark sections, header logo badge, footer |
| `--ink-2` | `#1E293B` | Body text in articles |
| `--slate-600` | `#475569` | Secondary text (passes 4.5:1 on white) |
| `--slate-700` | `#334155` | Lead paragraphs |
| `--slate-300` | `#CBD5E1` | Borders on inputs, muted text on dark backgrounds |
| `--line` | `#E2E8F0` | Card borders and dividers |
| `--surface` | `#F8FAFC` | Alternate section background |
| `--white` | `#FFFFFF` | Page background |
| `--spark` | `#FF6A1A` | Brand flame orange: logo flames, accents, dark-section buttons (with ink text) |
| `--action` | `#C2410C` | Buttons and links with **white** text on light backgrounds (passes contrast) |
| `--action-hover` | `#9A3412` | Hover for links and buttons |
| `--peach` | `#FFF1E8` | Soft orange panels (newsletter band, icon chips) |
| `--success` | `#15803D` on `#F0FDF4` | "Pro tip" callout |
| `--info` | `#1E3A8A` / `#1D4ED8` | "Further reading" callout |
| Guide card tints | `#FDE2D0`, `#DBEAFE`, `#DCFCE7`, `#FEF3C7`, `#E0E7FF`, `#F1F5F9` | Placeholder cover colors per category |

**Rule:** `#FF6A1A` is never used behind white text. White text on orange always uses `--action` `#C2410C`.

### 4.2 Typography

- **Headings:** Bricolage Grotesque, weight 800 (600 for small labels), letter-spacing -0.5px to -1.5px.
- **Body/UI:** Inter 400/500/600.
- **Scale (desktop → mobile):** H1 hero 64→40px / line-height 1.02; H1 article 52→36px; H2 section 36→28px; article H2 30px; H3 24px; body 18px/1.75 (articles), 16–17px (UI); small labels 13–14px uppercase with 1.5px tracking.
- Use `clamp()` for fluid heading sizes.

### 4.3 Layout, shape and effects

- Container max-width **1200px**, side padding 24px. Article column max **760px**, sidebar **260px**, gap 56px. The sidebar stacks above the article below about 900px and is never sticky on mobile.
- Section vertical padding 72–88px desktop, 48px mobile.
- Radius: buttons and inputs 8px; cards 14px; feature panels 16–20px; pills 999px.
- Inputs and buttons are 52px tall (48px in compact forms).
- Shadows: none, or one very soft shadow. Use borders (`--line`) for card separation. No gradients, emoji or decorative "AI" effects.

### 4.4 Logo (final, use these files)

- Header: `brand/logo/svg/rankindle-logo.svg` (navy badge with 3 white candles and orange flames, plus the "Rankindle" wordmark), height 32–36px.
- Dark backgrounds (footer, dark sections): `rankindle-logo-reversed.svg`.
- Favicons and the manifest: copy everything in `brand/logo/favicon/` to `public/`. Head tags are in `brand/logo/README.md`.
- Default OG image: `brand/logo/social/og-image-1200x630.png`.
- Never recolor, stretch or re-type the logo. Clear space = the height of the smallest candle.

### 4.5 Components (build as Astro components)

Header (logo, nav, orange "Free SEO Check" button; mobile: a menu button opening an accessible disclosure menu) · Footer (4 columns) · Button (primary / secondary / on-dark) · NewsletterForm (email + button, posts to `/api/subscribe`, success and error states, honeypot) · URLCheckBar (URL input to `/tools/seo-checker/?url=`) · GoalCard · GuideCard · ToolCard · IndustryPill · ProofPlaceholder · Breadcrumbs (with BreadcrumbList schema) · AuthorChip · AuthorBox · KeyTakeaways · ChapterHeader (number, label, title, optional illustration) · Callout (`variant`: protip | note | example | further | tooltip) · LeadMagnet (dark panel with download button) · FAQ (`<details>` plus FAQPage schema) · AffiliateDisclosure · ToolCTA (sidebar dark card) · EndCTAs (newsletter + Dazzlit pair) · TOC (from headings, highlights the current section, no JavaScript needed for the base version).

## 5. Information architecture

### 5.1 Main nav

Learn (mega menu: the 9 categories, each with its top 3 guides) · Industries · Free Tools · Templates · Newsletter · About · **[Free SEO Check]** button.

### 5.2 Footer

Brand line "Get found on Google, Maps and AI." · Learn (Local SEO, AI Search, Industries) · Resources (Free Tools, Templates, Newsletter) · Company (About, Editorial Policy, Affiliate Disclosure, Contact, Privacy, Terms, **Work with Dazzlit** → https://dazzlit.com).

### 5.3 Categories (hubs)

| # | Name | Hub URL | Pillar keyword |
| --- | --- | --- | --- |
| 1 | Local SEO | `/local-seo/` | local seo |
| 2 | AI Search | `/ai-search/` | ai seo |
| 3 | SEO by Industry | `/industries/` | seo for small business |
| 4 | SEO Basics | `/seo/` | seo checklist |
| 5 | Keywords & Content | `/content/` | blog seo |
| 6 | Technical SEO | `/technical-seo/` | technical seo |
| 7 | Link Building | `/link-building/` | link building |
| 8 | SEO Tools (reviews) | `/tools/reviews/` | best seo tools |
| 9 | SEO Business | `/seo-business/` | seo pricing |

### 5.4 URL patterns

Article `/slug/` (flat) · industry playbook `/seo-for-<industry>/` · hub `/<category>/` · tool `/tools/<slug>/` · tools index `/tools/` · template `/templates/<slug>/` · author `/author/anjam-javed/` · glossary (later) `/glossary/<term>/`. Every URL has a trailing slash and is lowercase.

### 5.5 Pages at launch

Home · Start Here · About (Anjam) · Editorial Policy & How We Test · Newsletter · 9 hubs · Industries index · Tools index + 5 tools · Templates index (3 placeholders) · Contact · Privacy · Terms · Affiliate Disclosure · 404 · Author page · the 20 launch article **stubs** (section 13).

## 6. Page templates

### 6.1 Homepage (updated R-012: follows backlinko.com's section order)

> **Current homepage (Anjam's decision, 2026-12-03):** the section order and layout follow backlinko.com, using Rankindle's own brand, copy and content: (1) hero with a "Welcome to Rankindle" eyebrow, H1, email signup and a testimonial card; (2) a large featured guide (image left, text right, byline); (3) a row of 4 guide tiles; (4) Editor's Picks (1 large + 4 tiles); (5) a wave divider into a tinted Free SEO Tools band (6 tool cards + "View all tools"); (6) Latest How-To Guides (3×2); (7) Resource Hubs (4 blocks: What you'll learn, Featured resources, Start now); footer. The header has a search icon. This replaces the earlier `design-reference/Final.png` layout below, which is kept for history only.

#### Previous homepage spec (superseded) — `design-reference/Final.png`

In order:
1. Header.
2. Hero, two columns: eyebrow "SEO FOR SMALL BUSINESSES"; H1 "Get found on Google, Maps and AI."; lead paragraph; newsletter form ("Get the newsletter"); the line "Free. No spam. From the team behind **Dazzlit**." Right column: author card with photo placeholder, "Hi, I'm Anjam." and a 2-line bio.
3. AI answer section, two columns. Dark card titled "What customers see when they ask AI" with the prompt "Who is the best emergency plumber near me?" and 3 ranked rows (#1 "[Your business]" with an orange number chip). Right: eyebrow "Rank in search. Get cited by AI.", H2 "Search changed. Your playbook should too.", paragraph, link "Read the AI SEO guide →".
4. Dark band: "How visible is your business?" with the URL check form ("Check my site", orange `--spark` button with ink text).
5. "What do you need help with?": 4 goal cards (Get more Google reviews · Show up in Google Maps · Get recommended by AI · Fix my website), each with a link line. Below: "Run an agency or freelance? See the pro toolkit →".
6. "Definitive guides": 6 guide cards (3×2) with a "All guides →" link.
7. "Free SEO tools" on the surface background: 6 tool cards and "View all tools →".
8. "SEO playbooks by industry": pill links.
9. Proof row: 3 dashed placeholders `[Real result #n]`.
10. Newsletter band (peach): "One tactic. One tool. One result."
11. Footer.

Cards and lists on the homepage come from content collections, not hard-coded markup.

### 6.2 Article (`design-reference/Article.png`)

1. Header area on the surface background: breadcrumb; H1; promise line; author chip (photo, "By Anjam Javed", "Updated <date>", reading time); hero illustration placeholder on the right.
2. Body grid. Sidebar: Contents (numbered chapters) and the ToolCTA dark card. Main column: affiliate disclosure (only if the post has affiliate links), Key takeaways box (2px ink border), intro, chapters (ChapterHeader peach band with a big number), H2/H3, callouts, screenshots (`<figure>` with caption), LeadMagnet, FAQ, AuthorBox, EndCTAs (newsletter + "Want us to do it for you?" → Dazzlit).
3. Reading time is computed. "Updated" comes from frontmatter `updated`, falling back to `published`.

### 6.3 Tool page (`design-reference/Tool.png`)

1. Dark hero: breadcrumb, H1, subtitle, the tool's input form in a white card, and the note "Free · No signup for basic results".
2. Results panel: header with a score badge, a grid of result cells, an email gate ("Email my report").
3. Two CTA cards: "Fix it yourself" (guide) and "Have experts fix it" (Dazzlit).
4. Guide section (about 1,500 words, from MDX): "How it works", "What your score means", related tool pills, an optional affiliate line.
5. SoftwareApplication and FAQPage schema.

### 6.4 Category hub

Hero (H1, "What you'll learn" bullets, article count) → "Start here" (3 guides) → "Go deeper" → "Advanced" (grouped by the post field `stage`) → related tools → newsletter band. CollectionPage + ItemList schema.

### 6.5 Industry playbook

Uses the article layout with a top "Playbook" badge, plus a box at the end: "If you're in the UK, Canada or Australia".

### 6.6 Other pages

About (story, photo, credentials, links to Dazzlit, Person schema) · Editorial Policy & How We Test · Start Here (one path per persona: local owner, freelancer/agency, ecommerce, site builder) · Newsletter landing (offer, sample-issue placeholder, form) · Tools index (targets "free SEO tools") · Templates index · Legal pages (placeholder text clearly marked **[LEGAL REVIEW NEEDED]**) · 404 with search and popular links.

## 7. Content model

`posts` (MDX) frontmatter (Zod):

```ts
title: string            // H1
seoTitle?: string        // <title>, ≤ 60 chars
description: string      // meta description, ≤ 155 chars
promise: string          // one-line promise under the H1
slug: string
category: 'local-seo'|'ai-search'|'industries'|'seo'|'content'|'technical-seo'|'link-building'|'tools-reviews'|'seo-business'
type: 'pillar'|'how-to'|'playbook'|'review'|'comparison'|'data'|'explainer'
stage: 'start'|'deeper'|'advanced'
author: 'anjam-javed'
published: date
updated?: date
heroImage?: image; heroAlt?: string
takeaways: string[]      // 3–5
faqs?: {q: string, a: string}[]
affiliate: boolean       // shows the disclosure
leadMagnet?: {title: string, text: string, href: string}
relatedTool?: string     // tool slug for the sidebar CTA
draft: boolean           // drafts are not built in production
```

MDX components available in posts: `<KeyTakeaways>`, `<ChapterHeader n title>`, `<Callout variant>`, `<LeadMagnet>`, `<Figure>`, `<ToolCTA>`, `<ComparisonTable>`.

`hubs`: title, description, intro, learn[] (bullets), pillarSlug. `authors`: name, role, bio, photo, sameAs[] (LinkedIn, X, dazzlit.com). `tools`: slug, name, short, status ('live' | 'soon'), icon.

## 8. SEO requirements

- `SEO.astro` handles: title (`{seoTitle} | Rankindle`), meta description, canonical (absolute, trailing slash), robots (noindex for drafts and 404), Open Graph + Twitter cards (default OG image), `theme-color` #0F172A.
- **JSON-LD:** WebSite + Organization (with logo and sameAs) sitewide; Article/BlogPosting + Person + BreadcrumbList on posts; FAQPage when there are FAQs; HowTo where it fits; CollectionPage on hubs; SoftwareApplication on tools; Person on the About and author pages. Validate with Google's Rich Results Test.
- `sitemap-index.xml`, `rss.xml`, and a `robots.txt` that allows all and points to the sitemap (don't block AI crawlers).
- `/llms.txt` lists the hubs, top guides and tools with one-line descriptions.
- One H1 per page; logical heading order; descriptive alt text; internal links follow the hub ↔ cluster rules (cluster → hub plus 2–3 related posts; hub → all its posts; tool ↔ 3 guides).
- Clean HTML: no client-side rendered content, no JavaScript-only links.

## 9. Free tools, wave 1 (launch)

| Tool | URL | How it works |
| --- | --- | --- |
| SERP Snippet Preview | `/tools/serp-snippet-preview/` | Client-side: title/description inputs, a live Google-style preview, pixel-width warnings |
| Local Business Schema Generator | `/tools/schema-generator/` | Client-side form → LocalBusiness JSON-LD with copy button |
| Google Review Link Generator | `/tools/review-link-generator/` | Business search via `/api/places` (a Function calling the Google Places API, key in env), outputs a `https://search.google.com/local/writereview?placeid=` link and a QR code |
| Page Speed Checker | `/tools/page-speed-checker/` | `/api/pagespeed` calls the PageSpeed Insights API (key in env), caches in KV for 24h, shows Core Web Vitals in plain English |
| robots.txt & llms.txt Generator | `/tools/robots-llms-generator/` | Client-side generator with presets |

Mark these as "Coming soon" cards (no page, or a waitlist form): SEO Checker, AI Visibility Checker, Local Rank Grid, Keyword Ideas. Every API route uses Turnstile, rate limits by IP and returns friendly errors.

## 10. Integrations

- **Newsletter:** `/api/subscribe` (POST email + Turnstile token) → provider adapter. The default provider is **Beehiiv** (`BEEHIIV_API_KEY`, `BEEHIIV_PUBLICATION_ID`). Keep it provider-agnostic so it can switch to Kit. Double opt-in is handled by the provider.
- **Transactional email (later):** Resend, for tool reports.
- **Affiliate links:** `/go/<partner>/` redirects (302) from `src/data/affiliates.json`, with `rel="sponsored nofollow"` on outbound links.
- **Analytics:** support `PUBLIC_GA4_ID` or `PUBLIC_PLAUSIBLE_DOMAIN` (load only when set). A cookie consent banner is required before GA4 or ads load (UK/EU readers).
- **Dazzlit CTAs** link to `https://dazzlit.com/` with UTM parameters (`utm_source=rankindle&utm_medium=referral&utm_campaign=<page-type>`).

## 11. Quality gates

- Lighthouse mobile ≥95 in all four categories on the home, article and tool pages.
- axe DevTools: 0 serious or critical issues.
- Works and looks right at 390, 768, 1280 and 1440px widths.
- No console errors; no layout shift from fonts or images.
- HTML validates; every page has a unique title and description.

## 12. Deployment

- GitHub repo: **[TO BE PROVIDED BY ANJAM]**. Branch `main` = production; pull requests and other branches get preview deploys.
- Cloudflare Pages: build `pnpm build`, output `dist`, Node 20+.
- Env vars: `PUBLIC_SITE_URL=https://rankindle.com`, `BEEHIIV_API_KEY`, `BEEHIIV_PUBLICATION_ID`, `GOOGLE_PLACES_API_KEY`, `PAGESPEED_API_KEY`, `TURNSTILE_SITE_KEY`, `TURNSTILE_SECRET_KEY`, `PUBLIC_GA4_ID` (optional).
- Add a `.env.example` file listing all of these, with no values.

## 13. Launch article stubs (create MDX files with frontmatter + headings only; `draft: true`)

| # | Category | Title | Type |
| --- | --- | --- | --- |
| 1 | local-seo | Local SEO: The Complete Guide for Small Businesses | pillar |
| 2 | local-seo | Google Business Profile Optimization: 27-Point Checklist | how-to |
| 3 | local-seo | How to Get More Google Reviews (Without Breaking the Rules) | how-to |
| 4 | local-seo | How to Rank in the Google Maps 3-Pack | how-to |
| 5 | local-seo | Local Citations: The Sites That Actually Matter | data |
| 6 | ai-search | AI SEO for Small Businesses: Get Found in ChatGPT and AI Overviews | pillar |
| 7 | ai-search | How to Get Your Business Recommended by ChatGPT | how-to |
| 8 | ai-search | GEO vs AEO vs SEO: What Actually Changes | explainer |
| 9 | ai-search | How to Get Cited in Google AI Overviews | how-to |
| 10 | industries | SEO for Plumbers | playbook |
| 11 | industries | SEO for Dentists | playbook |
| 12 | industries | SEO for Lawyers | playbook |
| 13 | industries | SEO for Contractors | playbook |
| 14 | industries | SEO for HVAC Companies | playbook |
| 15 | seo | The Small Business SEO Checklist | pillar |
| 16 | seo | How Long Does SEO Take? | data |
| 17 | tools-reviews | Best SEO Tools for Small Businesses | review |
| 18 | tools-reviews | Semrush vs SE Ranking for Local SEO | comparison |
| 19 | seo-business | SEO Pricing: What Small Businesses Pay | data |
| 20 | seo-business | SEO vs PPC: Which One First? | explainer |

Article #7 should also be fully laid out with the demo content from `design-reference/Article.html`, as the visual test page (it can stay `draft: true` in production).

## 14. Record keeping (every session)

At the end of every working session:

1. Update `STATUS.md`: "Last updated", the snapshot table, Done, Next steps, Blockers, and the list of open placeholders.
2. Add a new entry at the top of `docs/RECORD_REGISTER.md`, continuing the numbering (the last entry is **R-007**; the next is **R-008**). Use the template at the bottom of that file, with times in Pacific time.
3. Commit with a clear message and push to GitHub.

## 15. Definition of done (launch build)

- [ ] All pages in 5.5 build and match the designs at desktop and mobile widths
- [ ] Final logo, favicons and manifest are in place
- [ ] 5 wave-1 tools work (APIs gracefully disabled when keys are missing)
- [ ] Newsletter form works end to end with Beehiiv (or shows a clear "not configured" state)
- [ ] SEO checklist in section 8 done; Rich Results Test passes for an article, the FAQ and a tool
- [ ] Quality gates in section 11 pass
- [ ] Deployed to Cloudflare Pages preview; STATUS.md and the Register are updated; pushed to GitHub

## 16. Placeholders that need Anjam

Photo of Anjam · bio and credentials · real results and screenshots · social profile URLs · affiliate IDs · Beehiiv keys · Google API keys · domain DNS · legal page text.
