// GET /go/<partner>/ — affiliate redirects from src/data/affiliates.json (BUILD_BRIEF.md §10)
import affiliates from '../../src/data/affiliates.json';

export const onRequestGet: PagesFunction = async ({ params, request }) => {
  const key = String(params.partner || '').toLowerCase();
  const target = (affiliates as Record<string, { url: string }>)[key]?.url;
  if (!target || target.includes('PLACEHOLDER')) return Response.redirect(new URL('/tools/reviews/', request.url).href, 302);
  return new Response(null, { status: 302, headers: { location: target, 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
};
