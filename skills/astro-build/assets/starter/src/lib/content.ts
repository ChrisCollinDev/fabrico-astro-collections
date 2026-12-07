export function isPublicContent(data: { draft: boolean; publishedAt?: Date }): boolean {
  return data.draft === false && (!data.publishedAt || data.publishedAt.getTime() <= Date.now());
}
export function readingMinutes(body = ''): number {
  const words = body.replace(/```[\s\S]*?```/gu, '').replace(/<[^>]*>/gu, '').trim().split(/\s+/u).filter(Boolean).length;
  return Math.max(1, Math.ceil(words / 220));
}
export function dateLabel(date: Date, locale: string): string {
  return new Intl.DateTimeFormat(locale, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(date);
}
export function jsonLd(data: unknown): string {
  return JSON.stringify(data).replace(/</gu, '\\u003c').replace(/\u2028/gu, '\\u2028').replace(/\u2029/gu, '\\u2029');
}
