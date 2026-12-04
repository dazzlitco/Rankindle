import type { APIContext } from 'astro';
// Allow all crawlers, including AI search crawlers (BUILD_BRIEF.md §8). Preview builds are noindexed.
export function GET({ site }: APIContext) {
  const preview = import.meta.env.PUBLIC_SHOW_DRAFTS === 'true';
  const body = preview
    ? 'User-agent: *\nDisallow: /\n'
    : `User-agent: *\nDisallow: /api/\nDisallow: /go/\n\nSitemap: ${new URL('sitemap-index.xml', site).href}\n`;
  return new Response(body, { headers: { 'content-type': 'text/plain; charset=utf-8' } });
}
