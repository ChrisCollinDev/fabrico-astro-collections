---
name: astro-site-strategy
description: Plan the audience, positioning, conversion path, evidence, scope and information architecture of an Astro marketing website. Use for a short product brief, landing page, SaaS product site, feature pages, knowledge base, blog, comparisons or expansion of an existing website. Produces a reusable site-plan contract and prioritizes appropriate modules inspired by PostPlanify, Photo AI and wFirma without copying their claims or creating empty content farms.
---

# Astro — strategia serwisu

Zamień krótki opis produktu w konkretny plan stron, treści i działań. Pisanie kodu przekaż do `astro-build`, a pełną realizację do `astro-marketing-site`. Przy zadaniu obejmującym realizację nie kończ na samym planie.

## Zasoby

- Przeczytaj [kontrakt artefaktów](references/artifact-contract.md) przed zapisaniem `site-plan/`.
- Dobierz moduły z [recept i priorytetów](references/page-recipes.md).
- Przy decyzji inspirowanej serwisami referencyjnymi użyj [inwentarza źródeł](references/source-patterns.md). Obserwacja wzorca nie dowodzi jego skuteczności.
- Rozpocznij nowe pliki od `assets/site-plan/`. To puste, niepublikowalne szkielety; uzupełnij je faktami projektu i nie nadpisuj istniejącego planu.

## 1. Odczytaj kontekst, potem ustal zakres

1. Przeczytaj repozytoryjne instrukcje, istniejące `site-plan/`, ofertę, dokumentację produktu, routing, brand assets i fakty z rozmowy. W istniejącym serwisie zachowaj tożsamość, slugi i działające ścieżki.
2. Użyj Astro dla warstwy marketingowej. Nie zastępuj nim automatycznie backendu aplikacji. Jeśli produkt działa w Laravel, rozdziel marketing i aplikację według istniejącej architektury.
3. Zapisz `scope`: `landing`, `product-site` lub `expansion`. Samo słowo landing oznacza jedną spójną stronę z gotowością do rozbudowy, nie obowiązek stworzenia kilkudziesięciu pustych podstron.
4. Nie pytaj o dane już podane. Dopytaj o brak, który zmienia odbiorcę, rzeczywistą ofertę lub główne działanie. Gdy można bezpiecznie posunąć pracę dalej, zapisz hipotezę i wykonaj pozostałą część.
5. Ustaw język interfejsu i treści według `brief.locale`; przy polskiej prośbie bez innego ustalenia użyj `pl-PL`. Nie mieszaj polskich nagłówków z przypadkowym angielskim CTA.

## 2. Zdefiniuj odbiorcę i obietnicę

Zapisz w `brief.json`:

- konkretną rolę kupującego i użytkownika, typ/skalę firmy, bieżący sposób pracy oraz moment pojawienia się potrzeby;
- jeden główny problem, stawkę jego rozwiązania i istotne obiekcje;
- zdanie pozycjonujące: kto → jakie zadanie → jaki rezultat → co to umożliwia;
- `primaryCta` z rzeczywistym, działającym celem oraz opcjonalne drugie działanie dla mniej zdecydowanych;
- fakty, niewiadome i etap produktu. Oddziel funkcję dostępną, beta, planowaną i nieznaną.

Nie wymyślaj specjalizacji, ceny, triala, integracji, wyników klienta ani gwarancji oszczędności. Liczby obiecujące zmianę biznesową wymagają dowodu i definicji pomiaru. Brak danych cenowych nie uzasadnia fikcyjnych planów. Można użyć rzeczywistego kontaktu lub neutralnego CTA do istniejącej sekcji procesu. Nie ustawiaj martwego `#`, fałszywego formularza ani wymyślonego adresu e-mail.

## 3. Zbuduj mapę problem → funkcja → dowód → treść

Dla każdej ważnej funkcji utwórz relację:

`problem odbiorcy → zadanie → featureId → efekt → claimIds → dowód → strona funkcji → instrukcja → powiązany artykuł → CTA`.

Dobierz demo do zadania. Dla rezerwacji pokaż przepływ rezerwowania, a dla raportów raport; generyczny dashboard nie jest dowodem każdej funkcji. Makieta może wyjaśniać koncepcję, ale oznacz ją jako demonstracyjną, jeżeli nie przedstawia istniejącego produktu.

Przykład zastosowania, nie założenie o produkcie: aplikacja klubu może mieć odbiorców właściciel/recepcja/trener i zadania grafik/karnety/obecności. Dodaj je do oferty dopiero, gdy są potwierdzone. Rozróżnij oprogramowanie dla klubu od strony samego klubu sprzedającej zajęcia.

## 4. Ustal architekturę i priorytety

1. Nadaj każdej stronie jedną główną intencję, odbiorcę, CTA i zadanie w ścieżce klienta.
2. Zapisz realny pierwszy zakres jako P0. Użyj P1 dla rozszerzeń potwierdzonej oferty; P2 dla zasobów wymagających własnych danych lub popytu.
3. Przechowuj jeden rekord funkcji, ceny i twierdzenia; korzystaj z niego w hero, tabeli, FAQ, cenniku i artykule.
4. Zapisz canonical path, `featureIds`, `claimIds` i `relatedPageIds` w `sitemap.json`. W ekspansji wskaż zachowywane URL i potrzebne przekierowania.
5. Projektuj menu dla istniejących publikowalnych stron. Użyj prostych kategorii; mega-menu dopiero, gdy realna liczba stron wymaga grupowania.
6. Zapisz plan treści w `content-plan.json`. Osobno planuj blog odpowiadający na pytania rynku, help rozwiązujący zadania w produkcie i FAQ usuwające obiekcje.
7. Powiąż artykuł z odpowiednią funkcją, instrukcję z tutorialem, aktualizację z dokumentacją, FAQ z głębszą odpowiedzią. Nie twórz automatycznie listy wszystkich linków na każdej stronie.

## 5. Zastosuj bramkę prawdy i kompletności

- `claims.status=verified` oznacza sprawdzenie dokładnego twierdzenia względem wskazanego źródła. Deklarację producenta podpisz jako deklarację, gdy jej niezależne potwierdzenie jest istotne.
- `assumption`, `unknown` i `contradicted` nie mogą stać się publiczną obietnicą. Pomiń dany blok albo zachowaj go jako jawny draft poza produkcyjną nawigacją i sitemapą.
- Własne fakty mogą wynikać z potwierdzenia użytkownika, kodu lub dokumentacji. Nie używaj inspiracyjnych stron jako źródła twierdzeń o nowej aplikacji.
- Oznacz niepewność pojedynczego modułu, zamiast blokować cały projekt. Dokumentację nieznanego UI zaplanuj jako draft; zrealizuj potwierdzony landing i działające elementy.
- Opinii, logotypów klientów, ocen, liczb użycia, certyfikatów i filmów nie fabrykuj. Nieudokumentowany blok social proof zastąp rzeczywistą demonstracją.
- Daty zapisuj `YYYY-MM-DD`. Nie aktualizuj dat publikacji lub recenzji przez samo renderowanie strony albo zmianę roku.

## 6. Przekaż plan do realizacji

Zapisz lub zaktualizuj `brief.json`, `sitemap.json`, `claims.json`, `content-plan.json`; dodaj do `qa.md` konkretne braki i ryzyka. `design.json` tworzy `astro-visual-design`; nie udawaj wykonanej decyzji wizualnej pustym plikiem.

Odwołuj się do skilli po ich nazwach frontmatter, nie nazwach folderów. Lokalizację odczytaj z katalogu skilli; katalog może nazywać się `skill-<id>`. Gdy brak specjalisty, wykonaj jego niezbędny zakres według kontraktu i zaznacz ograniczenie.

| Zakres | Następny skill |
|---|---|
| Cały serwis od briefu | `astro-marketing-site` |
| Kierunek wizualny i układy | `astro-visual-design` |
| Blog, help, TOC, media | `astro-editorial` |
| Porównania i alternatywy | `astro-comparisons` |
| Implementacja Astro | `astro-build` |
| Sprawdzenie gotowego serwisu | `astro-site-qa` |

Kończ planem decyzji: dla kogo serwis, co ma przekonać odbiorcę, jakie strony powstają teraz, co celowo czeka na dane i jaka jest następna konkretna czynność. Nie zapewniaj o konwersji lub ruchu, których nie zmierzono.
