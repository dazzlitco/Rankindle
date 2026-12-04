// GET /api/places?q=<business name + city> — Google Places Text Search (New) for the review link tool.
import { json, rateLimit, clientIp, type Env } from '../_lib';

export const onRequestGet: PagesFunction<Env> = async ({ request, env }) => {
  if (!env.GOOGLE_PLACES_API_KEY) return json({ message: 'Business search is not configured.' }, 503);
  const q = (new URL(request.url).searchParams.get('q') || '').trim().slice(0, 120);
  if (q.length < 3) return json({ message: 'Enter a business name and city.' }, 400);
  if (!(await rateLimit(env, `places:${clientIp(request)}`, 20, 3600))) return json({ message: 'Too many searches. Try again later.' }, 429);

  const r = await fetch('https://places.googleapis.com/v1/places:searchText', {
    method: 'POST',
    headers: {
      'content-type': 'application/json',
      'X-Goog-Api-Key': env.GOOGLE_PLACES_API_KEY,
      'X-Goog-FieldMask': 'places.id,places.displayName,places.formattedAddress',
    },
    body: JSON.stringify({ textQuery: q, pageSize: 5 }),
  });
  if (!r.ok) return json({ message: 'Search failed.' }, 502);
  const d = (await r.json()) as { places?: { id: string; displayName?: { text: string }; formattedAddress?: string }[] };
  const results = (d.places || []).map((p) => ({ placeId: p.id, name: p.displayName?.text ?? '', address: p.formattedAddress ?? '' }));
  return json({ results }, 200, { 'cache-control': 'private, max-age=300' });
};
