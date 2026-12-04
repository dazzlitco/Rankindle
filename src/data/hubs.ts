import type { CategoryId } from './site';

// Hub page copy — BUILD_BRIEF.md §5.3 / §6.4
export const HUBS: Record<CategoryId, { title: string; description: string; intro: string; learn: string[] }> = {
  'local-seo': {
    title: 'Local SEO',
    description: 'Free local SEO guides for small businesses: Google Business Profile, reviews, citations and ranking in the Google Maps 3-pack.',
    intro: 'Everything a local business needs to show up when nearby customers search, from your Google Business Profile to reviews and citations.',
    learn: ['How Google ranks local businesses', 'How to optimize your Google Business Profile', 'How to earn more (and better) reviews', 'Which citations and local links actually matter'],
  },
  'ai-search': {
    title: 'AI Search',
    description: 'How small businesses get found and recommended in ChatGPT, Gemini, Perplexity and Google AI Overviews.',
    intro: 'Customers now ask AI assistants before they click. Learn how AI picks the businesses it recommends, and how to become one of them.',
    learn: ['Where AI assistants get their answers', 'GEO vs AEO vs SEO, explained simply', 'How to get cited in Google AI Overviews', 'How to track your AI visibility'],
  },
  industries: {
    title: 'SEO by Industry',
    description: 'Step-by-step SEO playbooks written for specific kinds of small business: plumbers, dentists, lawyers, contractors and more.',
    intro: 'Generic SEO advice skips what makes your industry different. These playbooks don’t.',
    learn: ['The keywords your customers actually use', 'Industry-specific Business Profile settings', 'Directories and links that matter in your field', 'What to do first with limited time'],
  },
  seo: {
    title: 'SEO Basics',
    description: 'The SEO fundamentals every small business website needs, explained in plain English.',
    intro: 'Start here if SEO is new to you. Clear explanations, checklists and realistic timelines.',
    learn: ['How search engines work', 'On-page SEO: titles, descriptions and headings', 'How long SEO really takes', 'A checklist you can work through in a weekend'],
  },
  content: {
    title: 'Keywords & Content',
    description: 'Keyword research and content guides for small business websites and blogs.',
    intro: 'Find the searches that bring customers, and write pages that deserve to rank.',
    learn: ['Keyword research without expensive tools', 'Search intent and content briefs', 'Refreshing old content', 'Using AI to write without losing quality'],
  },
  'technical-seo': {
    title: 'Technical SEO',
    description: 'Technical SEO for non-developers: site speed, Core Web Vitals, schema markup, sitemaps, WordPress and Shopify SEO.',
    intro: 'The behind-the-scenes fixes that help search engines read, trust and rank your site.',
    learn: ['Core Web Vitals in plain English', 'Schema markup for local businesses', 'Sitemaps, robots.txt and llms.txt', 'Platform guides for WordPress and Shopify'],
  },
  'link-building': {
    title: 'Link Building',
    description: 'Link building and digital PR tactics that work for small businesses.',
    intro: 'Links and mentions are still how search engines (and AI) judge trust. Here’s how to earn them.',
    learn: ['Local links you can get this month', 'Digital PR with original data', 'Turning brand mentions into links', 'What to avoid'],
  },
  'tools-reviews': {
    title: 'SEO Tools',
    description: 'Honest reviews and comparisons of SEO tools for small businesses and agencies.',
    intro: 'We only review tools we use. Every review shows real screenshots and who the tool is (and isn’t) for.',
    learn: ['The best SEO tools for small budgets', 'Semrush, Ahrefs and SE Ranking compared', 'Local SEO and review tools', 'AI visibility trackers'],
  },
  'seo-business': {
    title: 'SEO Business',
    description: 'SEO pricing, hiring an agency, DIY vs agency, and SEO vs PPC for small businesses.',
    intro: 'The money side of SEO: what it costs, who to hire and where to spend first.',
    learn: ['What small businesses pay for SEO', 'How to hire (and vet) an SEO agency', 'SEO vs PPC: which one first', 'Reporting that actually means something'],
  },
};
