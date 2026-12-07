import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { readFileSync } from 'node:fs';
const site = JSON.parse(readFileSync(new URL('./src/data/site.json', import.meta.url), 'utf8'));
const origin = new URL(site.url);
if (!['https:', 'http:'].includes(origin.protocol) || origin.username || origin.password) throw new Error('Set a valid canonical origin.');
export default defineConfig({
  site: origin.origin,
  output: 'static',
  trailingSlash: 'always',
  integrations: [sitemap({ filter: (page) => site.indexable && !new URL(page).pathname.startsWith('/404') })],
});
