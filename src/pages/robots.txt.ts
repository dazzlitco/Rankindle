import type { APIContext } from 'astro';
import { SITE_LIVE } from '../data/site';

// Live: allow all crawlers, including AI search crawlers (BUILD_BRIEF.md §8).
// Pre-launch: crawling stays allowed so search engines can see the noindex tags, but no sitemap is advertised.
export function GET({ site }: APIContext) {
  const body = SITE_LIVE
    ? `User-agent: *\nDisallow: /api/\nDisallow: /go/\n\nSitemap: ${new URL('sitemap-index.xml', site).href}\n`
    : 'User-agent: *\nDisallow: /api/\nDisallow: /go/\n\n# Pre-launch: every page is noindex. Sitemap will be listed at launch.\n';
  return new Response(body, { headers: { 'content-type': 'text/plain; charset=utf-8' } });
}
