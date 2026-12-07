import registry from '../../site-plan/claims.json';
import { parseIsoDate } from './iso-date';
type Source = { id: string; url?: string | null; locator?: string | null; verifiedAt?: string | null; title?: string; publicLabel?: string; public?: boolean };
type Claim = { id: string; status: string; sourceIds: string[] };
export type PublicSource = { id: string; label: string; url: string };
const sources = registry.sources as Source[];
const claims = registry.claims as Claim[];

/** Canonical registry stays in site-plan. Private locators never enter page HTML. */
export function resolvePublicSources(sourceIds: string[], claimIds: string[] = []): PublicSource[] {
  const requested = [...sourceIds];
  for (const id of claimIds) {
    const claim = claims.find(item => item.id === id);
    if (!claim || claim.status !== 'verified') throw new Error(`Content references missing or unverified claim: ${id}`);
    requested.push(...claim.sourceIds);
  }
  return [...new Set(requested)].flatMap(id => {
    const source = sources.find(item => item.id === id);
    if (!source) throw new Error(`Content references missing source: ${id}`);
    if (!source.verifiedAt || !parseIsoDate(source.verifiedAt)) throw new Error(`Content source lacks a valid verification date: ${id}`);
    if (source.public === false || !source.url) return [];
    const url = new URL(source.url);
    if (!['https:', 'http:'].includes(url.protocol) || url.username || url.password) throw new Error(`Unsafe public source URL: ${id}`);
    return [{ id, label: source.publicLabel || source.title || url.hostname, url: url.href }];
  });
}
