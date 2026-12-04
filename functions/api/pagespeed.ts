// GET /api/pagespeed?url=&strategy=mobile|desktop — PageSpeed Insights proxy with 24h KV cache.
import { json, rateLimit, clientIp, type Env } from '../_lib';

export const onRequestGet: PagesFunction<Env> = async ({ request, env }) => {
  const params = new URL(request.url).searchParams;
  const strategy = params.get('strategy') === 'desktop' ? 'desktop' : 'mobile';
  let target: URL;
  try { target = new URL(params.get('url') || ''); if (!/^https?:$/.test(target.protocol)) throw 0; }
  catch { return json({ message: 'Enter a full URL, like https://yourbusiness.com' }, 400); }

  const key = `psi:${strategy}:${target.href}`;
  if (env.CACHE) {
    const hit = await env.CACHE.get(key);
    if (hit) return json(JSON.parse(hit));
  }
  if (!(await rateLimit(env, `psi:${clientIp(request)}`, 10, 3600))) return json({ message: 'Too many tests. Try again later.' }, 429);

  const api = new URL('https://www.googleapis.com/pagespeedonline/v5/runPagespeed');
  api.searchParams.set('url', target.href);
  api.searchParams.set('strategy', strategy);
  api.searchParams.set('category', 'performance');
  if (env.PAGESPEED_API_KEY) api.searchParams.set('key', env.PAGESPEED_API_KEY);
  const r = await fetch(api.href);
  if (!r.ok) return json({ message: 'The test failed. Check the URL and try again.' }, 502);
  const d = (await r.json()) as any;

  const fm = d.loadingExperience?.metrics || {};
  const audits = d.lighthouseResult?.audits || {};
  const out = {
    url: d.id || target.href,
    strategy,
    score: d.lighthouseResult?.categories?.performance?.score != null ? Math.round(d.lighthouseResult.categories.performance.score * 100) : null,
    field: {
      lcp: fm.LARGEST_CONTENTFUL_PAINT_MS?.percentile ?? null,
      inp: fm.INTERACTION_TO_NEXT_PAINT?.percentile ?? null,
      cls: fm.CUMULATIVE_LAYOUT_SHIFT_SCORE?.percentile ?? null, // CLS × 100
    },
    lab: {
      lcp: audits['largest-contentful-paint']?.numericValue ?? null,
      tbt: audits['total-blocking-time']?.numericValue ?? null,
      cls: audits['cumulative-layout-shift']?.numericValue ?? null,
    },
  };
  if (env.CACHE) await env.CACHE.put(key, JSON.stringify(out), { expirationTtl: 86400 });
  return json(out);
};
