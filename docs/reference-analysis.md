# Analiza wzorców referencyjnych

[Dokumentacja](README.md) · [Pełna biblioteka wzorców i źródeł](../skills/astro-marketing-site/references/pattern-library.md)

Analiza publicznych materiałów pochodzi z **11 listopada 2026 r.** Dotyczy architektury informacji, układów i modułów. Nie obejmuje analityki konwersji, kont płatnych ani pełnego audytu mobilnego, dostępności i wydajności tych serwisów.

## PostPlanify

[Strona główna](https://postplanify.com/) pokazuje obietnicę, demonstrację produktu i CTA w czytelnej hierarchii. Ekosystem łączy funkcje, zastosowania, integracje, porównania, blog, pomoc i zasoby.

W [sprawdzonym artykule](https://postplanify.com/blog/how-to-respond-to-google-reviews) występują breadcrumbs, metadane autora i dat, szybka odpowiedź, spis treści, przykłady, tabele, FAQ i powiązane treści. [Strona funkcji](https://postplanify.com/features/content-calendar) dostarcza wzorca połączenia problemu z pokazaniem sposobu działania produktu.

**Adaptacja:** osobne układy artykułów i marketingu, TOC z rzeczywistych nagłówków oraz przejścia artykuł → funkcja → demo i funkcja → pomoc → tutorial. Duży katalog zasobów jest opcją dla dojrzałego produktu, nie obowiązkiem pierwszego landingu.

## Photo AI

[Hub porównań](https://photoai.com/compare) i [strona Photo AI vs Midjourney](https://photoai.com/compare/photoai-vs-midjourney) pokazują strukturę odpowiadającą na decyzję zakupową: krótki werdykt, kryteria i tabela szczegółów. Serwis ma również alternatywy, zastosowania i galerie rezultatów.

W obserwowanej wersji porównania tabela i FAQ podawały sprzeczne informacje o wybranych funkcjach generowania seriami i edycji. To przykład ryzyka rozjeżdżających się danych, nie źródło do kopiowania twierdzeń o konkurencie. Warunki cenowe należy sprawdzać również na aktualnych [stronach cen](https://photoai.com/pricing).

**Adaptacja:** źródła na poziomie twierdzeń, daty weryfikacji, brak danych jako osobny stan, wspólny model dla tabeli i FAQ oraz rzetelne pokazanie, dla kogo konkurent może być lepszy. Bez arbitralnych punktów przyznających własnemu produktowi zwycięstwo.

## wFirma

[wFirma](https://wfirma.pl/) rozdziela odbiorców oraz grupy oprogramowania, automatyzacji, integracji i wsparcia. [Blog](https://wfirma.pl/blog/) i [baza pomocy](https://pomoc.wfirma.pl/) pełnią odmienne role.

[Przewodnik o KSeF](https://pomoc.wfirma.pl/-ksef-czyli-krajowy-system-e-faktur) oraz [tutorial wystawiania i wysyłki faktur](https://pomoc.wfirma.pl/-wystawienie-i-wysylka-faktur-do-ksef) pokazują połączenie kroków, ilustracji, filmów i dalszych instrukcji. Wnioski o zawartości nie stanowią oceny poprawności podatkowej tych materiałów.

**Adaptacja:** pomoc według zadań, wymagania wstępne, kroki, oczekiwany wynik, troubleshooting, tutorial tekstowy przy filmie i powiązania z funkcjami produktu. Treść edukacyjna i instrukcje mają własny układ.

## Dodatkowe moduły

Biblioteka wzorców uwzględnia także integracje, onboarding, migrację, szablony, słownik, narzędzia, changelog, partnerów, wydarzenia, bezpieczeństwo i dokumentację API. Każdy z nich ma warunek użycia — prawdziwą treść, dane lub działającą funkcję.

Generowany TOC, minimalny JavaScript, kontrola szkiców i klikany odtwarzacz YouTube są wymaganiami naszej implementacji. Nie oznacza to, że wszystkie badane strony realizują je w ten sam sposób.

## Zasady użycia inspiracji

- Przenoś rozwiązania problemów, nie cudzą identyfikację, teksty, fotografie czy opinie.
- Nie utożsamiaj dużej liczby podstron z jakością.
- Odświeżaj fakty i ceny przy każdym rzeczywistym porównaniu.
- Nie wyciągaj wniosków o skuteczności z samego występowania wzorca.

Sposób pakowania repo i dokumentacji nawiązuje do [fabrico-collections](https://github.com/aiFabricoCom/fabrico-collections). Instalator tej kolekcji jest odrębny i obsługuje własność plików dla obu agentów.
