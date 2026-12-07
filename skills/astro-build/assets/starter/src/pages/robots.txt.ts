import type { APIRoute } from 'astro';
import { site } from '../lib/site';
export const GET: APIRoute = () => new Response(
  site.indexable
    ? `User-agent: *\nAllow: /\nSitemap: ${new URL('/sitemap-index.xml', site.url).href}\n`
    : 'User-agent: *\nDisallow: /\n',
  { headers: { 'Content-Type': 'text/plain; charset=utf-8' } },
);
