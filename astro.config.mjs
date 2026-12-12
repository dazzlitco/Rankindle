// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { writeFileSync } from 'node:fs';

const SITE = process.env.PUBLIC_SITE_URL || 'https://rankindle.com';
const LIVE = process.env.PUBLIC_SITE_LIVE !== 'false'; // live by default since launch (R-047)

/** Cloudflare Pages _headers: noindex every response (HTML, PDFs, images) until launch. */
const prelaunchHeaders = {
  name: 'rankindle-prelaunch-headers',
  hooks: {
    'astro:build:done': ({ dir }) => {
      const rules = ['/go/*', '  X-Robots-Tag: noindex', ''];
      if (!LIVE) rules.unshift('/*', '  X-Robots-Tag: noindex, nofollow', '');
      // Always keep the Cloudflare Pages hostnames (production alias and preview/branch builds) out of search,
      // so only rankindle.com is indexed. Canonical tags already point to rankindle.com.
      rules.push('https://rankindle.pages.dev/*', '  X-Robots-Tag: noindex', '');
      rules.push('https://:version.rankindle.pages.dev/*', '  X-Robots-Tag: noindex', '');
      writeFileSync(new URL('_headers', dir), rules.join('\n'));
    },
  },
};

export default defineConfig({
  site: SITE,
  trailingSlash: 'always',
  build: { format: 'directory' },
  integrations: [
    mdx(),
    prelaunchHeaders,
    sitemap({
      filter: (page) => !/\/(404|search)\/?$/.test(page),
    }),
  ],
});
