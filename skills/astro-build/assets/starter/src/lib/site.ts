import raw from '../data/site.json';
export type CTA = { label: string; href: string };
export type Feature = { id: string; name: string; description: string; status: string; sourceIds: string[] };
export type Site = {
  name: string; url: string; locale: string; indexable: boolean; stage: string;
  eyebrow: string; headline: string; description: string; audience: string;
  primaryCta: CTA; secondaryCta: CTA | null; features: Feature[];
  faq: { question: string; answer: string; sourceIds: string[] }[];
  video: { youtubeId: string; title: string; description?: string } | null;
  ogImage: string | null;
};
export const site = raw as Site;
export function safeHref(href: string): string {
  if (/^(\/(?!\/)|#[A-Za-z][\w-]*$)/u.test(href) && !/[\\\s]/u.test(href)) return href;
  const parsed = new URL(href);
  if (!['https:', 'http:', 'mailto:', 'tel:'].includes(parsed.protocol) || parsed.username || parsed.password) throw new Error(`Unsupported link: ${href}`);
  return href;
}
safeHref(site.primaryCta.href);
if (site.secondaryCta) safeHref(site.secondaryCta.href);
if (site.indexable && new URL(site.url).hostname.endsWith('.invalid')) throw new Error('A prototype origin cannot be indexable.');
export const en = site.locale.toLowerCase().startsWith('en');
export const ui = en ? {
  home: 'Home', features: 'Features', blog: 'Journal', help: 'Help center', menu: 'Menu',
  skip: 'Skip to content', prototype: 'Design preview', discover: 'Explore the product',
  featureTitle: 'A clear place for each part of your work', featureIntro: 'Explore the verified capabilities of the product.',
  emptyFeatures: 'The product scope is being prepared.', faq: 'Questions before you start',
  ctaTitle: 'Take the next step', ctaText: 'Explore the product and see whether it fits your workflow.',
  search: 'Search articles', empty: 'No published articles yet.', noResults: 'No matching articles. Try another phrase.',
  read: 'Read article', toc: 'On this page', published: 'Published', updated: 'Updated', minute: 'min read (approx.)',
  related: 'Related reading', sources: 'Sources', guide: 'Guide', article: 'Article', tutorial: 'Video guide', glossary: 'Glossary', template: 'Resource', feature: 'Feature', version: 'Verified version',
  play: 'Play video — connect to YouTube', onYoutube: 'Watch on YouTube', back: 'Back to home',
  notFound: 'This page could not be found.', blueprint: 'Product structure', blueprintNote: 'Illustrative layout',
  footer: 'Product information, practical guides and support in one place.',
} : {
  home: 'Start', features: 'Funkcje', blog: 'Poradniki', help: 'Baza wiedzy', menu: 'Menu',
  skip: 'Przejdź do treści', prototype: 'Podgląd projektu', discover: 'Poznaj produkt',
  featureTitle: 'Każda część pracy ma swoje miejsce', featureIntro: 'Poznaj potwierdzone możliwości produktu.',
  emptyFeatures: 'Zakres produktu jest w przygotowaniu.', faq: 'Pytania przed rozpoczęciem',
  ctaTitle: 'Zrób kolejny krok', ctaText: 'Poznaj produkt i sprawdź, czy pasuje do sposobu pracy Twojego zespołu.',
  search: 'Szukaj artykułów', empty: 'Nie ma jeszcze opublikowanych artykułów.', noResults: 'Brak wyników. Spróbuj innego hasła.',
  read: 'Czytaj artykuł', toc: 'Spis treści', published: 'Opublikowano', updated: 'Zaktualizowano', minute: 'min czytania (około)',
  related: 'Czytaj dalej', sources: 'Źródła', guide: 'Instrukcja', article: 'Artykuł', tutorial: 'Poradnik wideo', glossary: 'Słownik', template: 'Zasób', feature: 'Funkcja', version: 'Zweryfikowana wersja',
  play: 'Odtwórz wideo — połączenie z YouTube', onYoutube: 'Zobacz na YouTube', back: 'Wróć na stronę główną',
  notFound: 'Nie znaleziono tej strony.', blueprint: 'Struktura produktu', blueprintNote: 'Ilustracja poglądowa',
  footer: 'Informacje o produkcie, praktyczne poradniki i pomoc w jednym miejscu.',
};
export const publicFeatures = site.features.filter(f => ['available', 'beta'].includes(f.status) && f.sourceIds.length > 0);
export const publicFaq = site.faq.filter(f => f.sourceIds.length > 0);
