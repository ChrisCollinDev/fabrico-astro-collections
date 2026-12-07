import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { parseIsoDate } from './lib/iso-date';
const isoDate = z.string().refine(value => parseIsoDate(value) !== null, 'Use a real ISO calendar date or timezone-qualified ISO timestamp.').transform(value => parseIsoDate(value)!);
const ids = z.array(z.string().min(1)).refine(values => new Set(values).size === values.length, 'IDs must be unique.').default([]);
const contentHref = z.string().regex(/^(?:https:\/\/|\/(?!\/))/u).refine(value => !/[\\\s]/u.test(value), 'Unsafe URL.');
const schema = z.object({
  kind: z.enum(['article', 'guide', 'tutorial', 'glossary', 'template', 'feature']),
  slug: z.string().regex(/^[a-z0-9]+(?:[-/][a-z0-9]+)*$/u).optional(),
  locale: z.string().regex(/^[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$/u),
  title: z.string().min(1), description: z.string().min(1), draft: z.boolean().default(true),
  publishedAt: isoDate.optional(), updatedAt: isoDate.optional(), reviewedAt: isoDate.optional(),
  authorId: z.string().min(1).optional(), categoryId: z.string().min(1).optional(),
  tags: ids, sourceIds: ids, claimIds: ids, relatedIds: ids, featureIds: ids,
  summary: z.string().min(1).optional(), productVersion: z.string().min(1).optional(), lastVerifiedVersion: z.string().min(1).optional(),
  video: z.object({
    youtubeId: z.string().regex(/^[A-Za-z0-9_-]{11}$/u), title: z.string().min(1),
    description: z.string().min(1), poster: z.string().regex(/^\/(?!\/)/u).optional(), transcript: z.string().min(1).optional(),
    sourceIds: ids,
  }).strict().optional(),
  download: z.object({ href: contentHref, label: z.string().min(1), format: z.string().min(1), sizeBytes: z.number().int().min(0).optional() }).strict().optional(),
  faq: z.array(z.object({ question: z.string().min(1), answer: z.string().min(1), href: contentHref.optional(), sourceIds: ids, claimIds: ids }).strict()).default([]),
}).strict().superRefine((data, ctx) => {
  if (!data.draft && data.kind === 'guide' && (!data.productVersion || !data.lastVerifiedVersion || !data.reviewedAt || (!data.sourceIds.length && !data.claimIds.length))) {
    ctx.addIssue({ code: 'custom', message: 'Published guides require productVersion, lastVerifiedVersion, reviewedAt and sourceIds or claimIds.' });
  }
  if (data.publishedAt && data.updatedAt && data.updatedAt < data.publishedAt) {
    ctx.addIssue({ code: 'custom', message: 'updatedAt cannot precede publishedAt.' });
  }
  if (!data.draft && data.kind === 'tutorial' && !data.video) {
    ctx.addIssue({ code: 'custom', message: 'Published video tutorials require a verified video.' });
  }
});
export const collections = {
  blog: defineCollection({ loader: glob({ pattern: '**/*.md', base: './src/content/blog' }), schema }),
  help: defineCollection({ loader: glob({ pattern: '**/*.md', base: './src/content/help' }), schema }),
};
