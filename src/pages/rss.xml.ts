import rss from '@astrojs/rss';
import type { APIContext } from 'astro';
import { getPosts, postUrl } from '../lib/posts';
import { SITE } from '../data/site';

export async function GET(context: APIContext) {
  const posts = (await getPosts()).filter((p) => !p.data.draft);
  return rss({
    title: 'Rankindle',
    description: SITE.description,
    site: context.site!,
    items: posts.map((p) => ({ title: p.data.title, description: p.data.description, link: postUrl(p), pubDate: p.data.updated ?? p.data.published })),
  });
}
