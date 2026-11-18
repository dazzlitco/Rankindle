# Rankindle

SEO and AI search playbooks for small businesses. Get found on Google, Maps and AI. From the team behind Dazzlit.

- **Status:** see [STATUS.md](STATUS.md)
- **History:** see [docs/RECORD_REGISTER.md](docs/RECORD_REGISTER.md)
- **Building the site with an AI:** start with [PROMPTS.md](PROMPTS.md); the spec is [BUILD_BRIEF.md](BUILD_BRIEF.md)

## Folders

| Path | Contents |
| --- | --- |
| `brand/logo/` | Final logo package: SVG, PNG, favicons, social images, usage guide |
| `design/mockups/` | Approved page designs (`Final`, `Article`, `Tool`), the homepage directions A/B/C, and logo concepts, as `.dc.html` sources |
| `tools/logo-build/` | Scripts that rebuild the logo package (needs Bricolage Grotesque, fontTools, uharfbuzz and Playwright) |
| `design-reference/` | Approved pages as plain HTML + desktop/mobile screenshots for the developer AI |
| `docs/` | Record Register and other project documents |

The Astro site (`src/`, `public/`, `workers/`) will be added when development starts.
