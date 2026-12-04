import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const CATEGORY_IDS = [
  'local-seo', 'ai-search', 'industries', 'seo', 'content',
  'technical-seo', 'link-building', 'tools-reviews', 'seo-business',
] as const;

// BUILD_BRIEF.md §7
const posts = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/posts' }),
  schema: z.object({
    title: z.string(),
    seoTitle: z.string().max(65).optional(),
    description: z.string().max(160),
    promise: z.string(),
    category: z.enum(CATEGORY_IDS),
    type: z.enum(['pillar', 'how-to', 'playbook', 'review', 'comparison', 'data', 'explainer']),
    stage: z.enum(['start', 'deeper', 'advanced']).default('deeper'),
    author: z.string().default('anjam-javed'),
    published: z.coerce.date(),
    updated: z.coerce.date().optional(),
    heroAlt: z.string().optional(),
    takeaways: z.array(z.string()).default([]),
    faqs: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    affiliate: z.boolean().default(false),
    leadMagnet: z.object({ title: z.string(), text: z.string(), href: z.string() }).optional(),
    relatedTool: z.string().optional(),
    primaryKeyword: z.string().optional(),
    secondaryKeywords: z.array(z.string()).default([]),
    featured: z.boolean().default(false),
    draft: z.boolean().default(true),
  }),
});

const authors = defineCollection({
  loader: glob({ pattern: '**/*.json', base: './src/content/authors' }),
  schema: z.object({
    name: z.string(),
    role: z.string(),
    shortBio: z.string(),
    bio: z.string(),
    photo: z.string().optional(),
    sameAs: z.array(z.string().url()).default([]),
  }),
});

export const collections = { posts, authors };
