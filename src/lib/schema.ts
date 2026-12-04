// JSON-LD builders — BUILD_BRIEF.md §8
export interface Crumb { label: string; href?: string }

export const abs = (site: URL | undefined, path: string) => new URL(path, site).href;

export function breadcrumbSchema(site: URL | undefined, items: Crumb[]) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((c, i) => ({
      '@type': 'ListItem',
      position: i + 1,
      name: c.label,
      ...(c.href ? { item: abs(site, c.href) } : {}),
    })),
  };
}

export function faqSchema(faqs: { q: string; a: string }[]) {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: faqs.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
  };
}

export function personSchema(site: URL | undefined, a: { name: string; role: string; shortBio: string; sameAs: string[] }) {
  return {
    '@type': 'Person',
    '@id': abs(site, '/author/anjam-javed/#person'),
    name: a.name,
    jobTitle: a.role,
    description: a.shortBio,
    url: abs(site, '/author/anjam-javed/'),
    sameAs: a.sameAs,
    worksFor: { '@type': 'Organization', name: 'Dazzlit', url: 'https://dazzlit.com/' },
  };
}
