import { getCollection, type CollectionEntry } from 'astro:content';

export type Post = CollectionEntry<'posts'>;

/** Drafts show in dev and in preview builds (PUBLIC_SHOW_DRAFTS=true); never in production. */
export const SHOW_DRAFTS = import.meta.env.DEV || import.meta.env.PUBLIC_SHOW_DRAFTS === 'true';

export async function getPosts(): Promise<Post[]> {
  const all = await getCollection('posts', ({ data }) => SHOW_DRAFTS || !data.draft);
  return all.sort((a, b) => +(b.data.updated ?? b.data.published) - +(a.data.updated ?? a.data.published));
}

export const postUrl = (p: Post) => `/${p.id}/`;

export function readingTime(body = ''): number {
  const words = body.replace(/<[^>]+>|import .*|export .*|[#*_>`{}]/g, ' ').split(/\s+/).filter(Boolean).length;
  return Math.max(1, Math.round(words / 230));
}

export const fmtDate = (d: Date) =>
  d.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric', timeZone: 'UTC' });

/**
 * Link to an article if it's published (or drafts are visible); otherwise fall back to its topic hub,
 * so production never links to an unpublished draft.
 */
export async function guideHref(href: string): Promise<string> {
  const slug = href.replace(/^\/|\/$/g, '');
  const visible = await getPosts();
  if (visible.some((p) => p.id === slug)) return `/${slug}/`;
  const all = await getCollection('posts');
  const post = all.find((p) => p.id === slug);
  if (!post) return href; // not an article (tool, hub, etc.)
  const { categoryById } = await import('../data/site');
  return categoryById(post.data.category).href;
}
