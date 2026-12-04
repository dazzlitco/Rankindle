import type { APIContext } from 'astro';
import { getPosts, postUrl } from '../lib/posts';
import { CATEGORIES, TOOLS, SITE } from '../data/site';
import { HUBS } from '../data/hubs';

export async function GET({ site }: APIContext) {
  const abs = (p: string) => new URL(p, site).href;
  const posts = (await getPosts()).filter((p) => !p.data.draft);
  const lines = [
    '# Rankindle',
    '',
    `> ${SITE.description} Written by Anjam Javed, founder of the Dazzlit marketing agency.`,
    '',
    '## Topics',
    '',
    ...CATEGORIES.map((c) => `- [${c.name}](${abs(c.href)}): ${HUBS[c.id].description}`),
    '',
    '## Free tools',
    '',
    ...TOOLS.filter((t) => t.status === 'live').map((t) => `- [${t.name}](${abs(`/tools/${t.slug}/`)}): ${t.short}`),
  ];
  if (posts.length) lines.push('', '## Guides', '', ...posts.map((p) => `- [${p.data.title}](${abs(postUrl(p))}): ${p.data.description}`));
  lines.push('', '## About', '', `- [About Rankindle](${abs('/about/')})`, `- [Editorial policy](${abs('/editorial-policy/')})`, '');
  return new Response(lines.join('\n'), { headers: { 'content-type': 'text/plain; charset=utf-8' } });
}
