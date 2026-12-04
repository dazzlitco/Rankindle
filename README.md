# Rankindle

SEO and AI search playbooks for small businesses. Get found on Google, Maps and AI. From the team behind Dazzlit.

- **Status:** [STATUS.md](STATUS.md)
- **History:** [docs/RECORD_REGISTER.md](docs/RECORD_REGISTER.md)
- **Spec:** [BUILD_BRIEF.md](BUILD_BRIEF.md) · prompts for other AI tools: [PROMPTS.md](PROMPTS.md)

## Stack

Astro 5 + MDX (static) on Cloudflare Pages · Cloudflare Pages Functions for the tool APIs · Pagefind search · self-hosted Bricolage Grotesque + Inter.

## Folders

| Path | Contents |
| --- | --- |
| `src/pages/` | Routes: home, articles (`[slug]`), hubs (`[hub]`, `industries/`, `tools/reviews/`), tools, static pages, `rss.xml`, `robots.txt`, `llms.txt` |
| `src/content/posts/` | Articles as MDX. `draft: true` = hidden in production |
| `src/content/authors/` | Author profile (Anjam Javed) |
| `src/components/`, `src/layouts/` | UI components, MDX components (`mdx/`), page layouts |
| `src/data/` | Navigation, categories, tools, industries, hub copy, affiliate links |
| `src/styles/` | Design tokens, base styles, article typography |
| `functions/` | Cloudflare Pages Functions: `/api/subscribe`, `/api/places`, `/api/pagespeed`, `/go/<partner>/` |
| `public/` | Favicons, manifest, logo SVGs, default OG image |
| `brand/logo/` | Final logo package and usage guide |
| `design/mockups/`, `design-reference/` | Approved designs (canvas sources, plain HTML and screenshots) |
| `tools/` | Helper scripts: article stubs, preview export, design flattener, logo build |
| `docs/` | Record Register |

## Development

```bash
pnpm install
cp .env.example .env          # fill in what you have; everything is optional locally
pnpm dev                      # http://localhost:4321 (drafts visible in dev)
pnpm build                    # production build → dist/ (drafts hidden) + search index
pnpm build:preview            # drafts visible, noindex, portable copy in preview/
```

### Writing an article

1. Create `src/content/posts/<slug>.mdx` (copy an existing one). The slug becomes the URL: `/<slug>/`.
2. Fill in the frontmatter (title, description ≤160 chars, category, type, stage, takeaways, faqs, relatedTool).
3. Use the MDX components: `<ChapterHeader n={1} title="…" />`, `<Callout variant="protip|note|example|further|tooltip">…</Callout>`, `<Figure src="…" alt="…" caption="…" />`, `<LeadMagnet title text href />`.
4. Set `draft: false` to publish. Links elsewhere on the site switch from the topic hub to the article automatically.

## Deploying to Cloudflare Pages

1. Cloudflare dashboard → Workers & Pages → Create → Pages → **Connect to Git** → `dazzlitco/Rankindle`.
2. Build settings: framework preset **Astro**, build command `pnpm build`, output directory `dist`, environment variable `NODE_VERSION=22`.
3. Add the environment variables from `.env.example` (Production and Preview). For preview deployments, set `PUBLIC_SHOW_DRAFTS=true`. **Leave `PUBLIC_SITE_LIVE` unset (or `false`) until launch**: the whole site is then noindex.
4. Optional: create a KV namespace and bind it as `CACHE` (Settings → Functions → KV bindings) to enable tool caching and rate limits.
5. Custom domains → add `rankindle.com` and `www.rankindle.com` (redirect www → apex).
6. On launch day, set `PUBLIC_SITE_LIVE=true` and redeploy, then submit `https://rankindle.com/sitemap-index.xml` in Google Search Console and Bing Webmaster Tools.
