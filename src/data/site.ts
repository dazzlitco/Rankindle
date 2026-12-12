// Site-wide constants and navigation data — BUILD_BRIEF.md §5

export const SITE = {
  name: 'Rankindle',
  tagline: 'Get found on Google, Maps and AI.',
  description:
    'Tested SEO and AI search playbooks for small businesses, freelancers and small agencies. Get found on Google, Google Maps and AI answers.',
  url: (import.meta.env.PUBLIC_SITE_URL as string | undefined) ?? 'https://rankindle.com',
  author: 'Anjam Javed',
  locale: 'en_US',
  social: {
    linkedin: 'https://www.linkedin.com/in/anjamjaved/',
    // [PLACEHOLDER] add X, YouTube, Facebook once the handles exist
  },
};

/**
 * Launch switch. The site launched on rankindle.com on Dec 12, 2026 (R-047), so it is LIVE by default:
 * pages are indexable and robots.txt lists the sitemap. Set PUBLIC_SITE_LIVE=false to put a build back into
 * pre-launch mode (noindex meta + X-Robots-Tag header, no sitemap). rankindle.pages.dev is always noindex (_headers).
 */
export const SITE_LIVE = import.meta.env.PUBLIC_SITE_LIVE !== 'false';

export const DAZZLIT_URL = 'https://dazzlit.com/';
export const dazzlit = (campaign: string) =>
  `${DAZZLIT_URL}?utm_source=rankindle&utm_medium=referral&utm_campaign=${encodeURIComponent(campaign)}`;

export type CategoryId =
  | 'local-seo' | 'ai-search' | 'industries' | 'seo' | 'content'
  | 'technical-seo' | 'link-building' | 'tools-reviews' | 'seo-business';

export interface Category {
  id: CategoryId;
  name: string;
  href: string;
  tint: string;
  blurb: string;
}

export const CATEGORIES: Category[] = [
  { id: 'local-seo', name: 'Local SEO', href: '/local-seo/', tint: '#FDE2D0', blurb: 'Google Business Profile, reviews, citations and the map pack.' },
  { id: 'ai-search', name: 'AI Search', href: '/ai-search/', tint: '#DBEAFE', blurb: 'Get recommended by ChatGPT, Gemini, Perplexity and AI Overviews.' },
  { id: 'industries', name: 'SEO by Industry', href: '/industries/', tint: '#FEF3C7', blurb: 'Step-by-step playbooks for plumbers, dentists, lawyers and more.' },
  { id: 'seo', name: 'SEO Basics', href: '/seo/', tint: '#E0E7FF', blurb: 'The fundamentals every small business site needs.' },
  { id: 'content', name: 'Keywords & Content', href: '/content/', tint: '#DCFCE7', blurb: 'Keyword research, briefs and content that ranks.' },
  { id: 'technical-seo', name: 'Technical SEO', href: '/technical-seo/', tint: '#F1F5F9', blurb: 'Speed, schema, sitemaps, WordPress and Shopify SEO.' },
  { id: 'link-building', name: 'Link Building', href: '/link-building/', tint: '#FCE7F3', blurb: 'Earn links and mentions that move rankings.' },
  { id: 'tools-reviews', name: 'SEO Tools', href: '/tools/reviews/', tint: '#E0F2FE', blurb: 'Honest reviews and comparisons of the tools we use.' },
  { id: 'seo-business', name: 'SEO Business', href: '/seo-business/', tint: '#FFEDD5', blurb: 'Pricing, hiring an agency, and SEO vs PPC.' },
];

export const categoryById = (id: string) => CATEGORIES.find((c) => c.id === id)!;

export const NAV = [
  { label: 'Learn', href: '/start-here/', mega: true },
  { label: 'Industries', href: '/industries/' },
  { label: 'Free Tools', href: '/tools/' },
  { label: 'Templates', href: '/templates/' },
  { label: 'Newsletter', href: '/newsletter/' },
  { label: 'About', href: '/about/' },
];

export const INDUSTRIES = [
  { name: 'Plumbers', slug: 'seo-for-plumbers' },
  { name: 'Dentists', slug: 'seo-for-dentists' },
  { name: 'Lawyers', slug: 'seo-for-lawyers' },
  { name: 'Contractors', slug: 'seo-for-contractors' },
  { name: 'HVAC', slug: 'seo-for-hvac-companies' },
  { name: 'Roofers', slug: 'seo-for-roofers' },
  { name: 'Med Spas', slug: 'seo-for-med-spas' },
  { name: 'Real Estate', slug: 'seo-for-real-estate' },
  { name: 'Restaurants', slug: 'seo-for-restaurants' },
  { name: 'Electricians', slug: 'seo-for-electricians' },
];

export interface Tool {
  slug: string;
  name: string;
  short: string;
  status: 'live' | 'soon';
}

export const TOOLS: Tool[] = [
  { slug: 'serp-snippet-preview', name: 'SERP Snippet Preview', short: 'Test titles and meta descriptions before you publish.', status: 'live' },
  { slug: 'schema-generator', name: 'Local Schema Generator', short: 'LocalBusiness structured data in one click.', status: 'live' },
  { slug: 'review-link-generator', name: 'Review Link Generator', short: 'A direct link customers use to leave a Google review.', status: 'live' },
  { slug: 'page-speed-checker', name: 'Page Speed Checker', short: 'Core Web Vitals, explained for non-developers.', status: 'live' },
  { slug: 'robots-llms-generator', name: 'robots.txt & llms.txt Generator', short: 'Tell search engines and AI crawlers what to read.', status: 'live' },
  { slug: 'seo-checker', name: 'SEO Checker', short: 'A quick audit of your site with fixes in plain English.', status: 'soon' },
  { slug: 'ai-visibility-checker', name: 'AI Visibility Checker', short: 'See if ChatGPT and Gemini recommend your business.', status: 'soon' },
  { slug: 'local-rank-grid', name: 'Local Rank Grid', short: 'See where you rank in the map pack, street by street.', status: 'soon' },
  { slug: 'keyword-ideas', name: 'Keyword Ideas', short: 'Find the searches your customers actually type.', status: 'soon' },
];

export const GOALS = [
  { title: 'Get more Google reviews', text: 'Ask, collect and reply to reviews the right way.', link: 'Reviews guide', href: '/how-to-get-more-google-reviews/' },
  { title: 'Show up in Google Maps', text: 'Get into the top 3 results near your customers.', link: 'Map pack guide', href: '/rank-in-google-maps-3-pack/' },
  { title: 'Get recommended by AI', text: 'Be the business ChatGPT and Gemini mention.', link: 'AI SEO guide', href: '/ai-seo-for-small-businesses/' },
  { title: 'Fix my website', text: 'Speed, pages and content that turn visits into calls.', link: 'Free page speed check', href: '/tools/page-speed-checker/' },
];

export const FOOTER = [
  { title: 'Learn', links: [
    { label: 'Local SEO', href: '/local-seo/' },
    { label: 'AI Search', href: '/ai-search/' },
    { label: 'Industries', href: '/industries/' },
    { label: 'SEO Basics', href: '/seo/' },
    { label: 'Start Here', href: '/start-here/' },
  ] },
  { title: 'Resources', links: [
    { label: 'Free Tools', href: '/tools/' },
    { label: 'Templates', href: '/templates/' },
    { label: 'Newsletter', href: '/newsletter/' },
    { label: 'Search', href: '/search/' },
  ] },
  { title: 'Company', links: [
    { label: 'About', href: '/about/' },
    { label: 'Editorial Policy', href: '/editorial-policy/' },
    { label: 'Affiliate Disclosure', href: '/affiliate-disclosure/' },
    { label: 'Contact', href: '/contact/' },
    { label: 'Work with Dazzlit', href: 'DAZZLIT' },
  ] },
];
