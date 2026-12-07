---
name: astro-comparisons
description: Create or improve Astro comparison hubs, product-versus-product pages, alternative lists and migration decision pages using source-backed feature and pricing data. Use for competitor comparisons, alternatives, comparison tables, cost scenarios and related FAQ. Applies patterns observed in Photo AI and PostPlanify while requiring explicit evidence, billing conditions, unknown states, fair trade-offs and accessible mobile presentation.
---

# Astro — porównania oparte na danych

Pomóż czytelnikowi wybrać narzędzie do konkretnego zadania. Nie twórz pozoru obiektywnego rankingu przez policzenie dowolnie wybranych zalet własnego produktu.

## Zasoby i wejście

- Odczytaj `site-plan/brief.json`, `sitemap.json`, `claims.json` i `content-plan.json`, jeśli istnieją. W nowym projekcie zastosuj kontrakt `astro-site-strategy`.
- Przeczytaj [kontrakt danych](references/data-contract.md) przed tworzeniem tabel lub FAQ.
- Dobierz stronę z [recept i reguł interfejsu](references/page-recipes.md).
- Sprawdź [obserwacje źródłowe](references/source-patterns.md), jeżeli uzasadniasz wzorce z referencji.
- `assets/comparison-data.example.json` przedstawia strukturę danych z nieznanymi wartościami; jest draftem, nie treścią do publikacji.
- Użyj `assets/comparison-brief.md` jako listy pytań roboczych, nie obowiązkowego formularza dla użytkownika.

## 1. Ustal rzeczywistą decyzję

1. Zdefiniuj odbiorcę, zadanie i skalę użycia: np. jedna lokalizacja klubu, pięciu pracowników, określona liczba członków. Nie dobieraj scenariusza wyłącznie pod wygraną własnego produktu.
2. Rozróżnij: `comparison` = wybór A/B, `alternative` = poszukiwanie zamiennika i zmiana, hub = znalezienie odpowiedniego opracowania.
3. Wybierz kryteria wynikające z zadania: funkcjonalność, przebieg pracy, limity, wdrożenie/migracja, integracje, wsparcie i całkowity koszt. Kryteria subiektywne wymagają opisanej metody oceny.
4. Podaj wydawcę i jego relację do produktu. Porównanie publikowane przez sprzedawcę pozostaje materiałem sprzedawcy, nawet gdy rzetelnie cytuje źródła.
5. Utwórz tylko strony o odrębnej wartości. Nie generuj wszystkich kombinacji marek ani permutacji A/B i B/A.

## 2. Zbierz dane i zachowaj niepewność

Dla konkurentów otwórz aktualne oficjalne strony cenowe, dokumentację i opisy funkcji. Dla własnego produktu sprawdź repozytorium, dokumentację lub potwierdzenie właściciela. Wzorzec innej strony nie jest dowodem żadnego faktu o porównywanych narzędziach.

Zapisz źródła w jednym rejestrze `site-plan/claims.json`. Każda komórka ma `sourceIds`, `claimIds`, `verifiedAt`, `plan`, `billingInterval`, `annualTotal` i `limits`; pola nieistotne mogą mieć null/pustą tablicę. Rozróżnij statusy:

| Status | Pokazuj odbiorcy |
|---|---|
| `native` | Dostępne natywnie, z podaniem zakresu |
| `integration` | Przez wskazaną integrację, z warunkami/kosztem |
| `partial` | Częściowo; wymień brakujący zakres |
| `no` | Niedostępne w sprawdzonym zakresie i planie |
| `unknown` | Brak potwierdzenia; nigdy czerwony krzyżyk |

Brak wzmianki w dokumentacji nie dowodzi `no`. Zawężaj twierdzenie do sprawdzonego planu i daty. Gdy nie możesz przeglądać źródeł, zbuduj layout z unknown albo draft i wypisz braki — nie dopisuj faktów z pamięci. Nie twierdź, że testowałeś produkt, jeśli jedynie czytałeś opis.

## 3. Porównaj koszt na tych samych warunkach

- Zapisz walutę, netto/brutto/nieustalone, okres rozliczenia, okres zobowiązania, jednostkę opłaty, limity i wymagane dodatki.
- Przy stawce miesięcznej wymagającej rocznej płatności podaj również pełną kwotę roczną i warunek. Nie porównuj jej bez oznaczenia ze zwykłą subskrypcją miesięczną konkurenta.
- Uwzględnij ten sam scenariusz: liczba użytkowników/lokalizacji/klientów i wymagane funkcje. Tańszy plan bez niezbędnej funkcji nie jest równoważną ofertą.
- Zachowaj obliczenia, jednostki i zaokrąglenia. Nie przeliczaj walut bez kursu i jego daty; można pokazać waluty oryginalne.
- Nie zamieniaj `null` ceny lub limitu na 0 ani „bez limitu”. Oddziel trial, free plan, jednorazowy kredyt i bezpłatny plan ograniczony funkcjonalnie.
- Korzystaj z tej samej konfiguracji własnej oferty co strona pricing. Nie kopiuj ceny do treści FAQ jako osobnego źródła prawdy.

## 4. Napisz wniosek i zbuduj stronę

1. Na początku daj krótki wybór według sytuacji, a nie bezwarunkowe zwycięstwo. Wymień istotny przypadek, w którym konkurent jest lepszym wyborem, jeżeli dane go uzasadniają.
2. Zastosuj wybraną receptę. Pokaż ograniczenia i metodologię blisko tabeli, źródła przy danych oraz datę ostatniej rzeczywistej weryfikacji.
3. Generuj widoki tabel, summary i FAQ z tych samych rekordów. Narracyjny tekst sprawdź przeciw `claimIds`; blok FAQ nie może przeczyć macierzy.
4. Użyj tekstowych etykiet statusu i semantycznej tabeli. Na mobile zachowaj powiązanie wartości z kryterium i produktem; nie wypychaj całego viewportu poziomym overflow.
5. Linkuj do odpowiedniego hubu, innych rzeczywiście istotnych analiz, funkcji, wdrożenia i dokumentacji. CTA wynika z decyzji i stanu produktu.
6. Nie obiecuj wyników SEO ani nie dodawaj arbitralnych winner scores, gwiazdek lub fikcyjnych recenzji. Oceny użytkowników wymagają źródła, daty, skali i liczby recenzji; same w sobie nie rozstrzygają dopasowania.

## 5. Zweryfikuj i przekaż

- Sprawdź każdą publiczną komórkę nie-unknown względem źródła i claimu verified.
- Przelicz przynajmniej jeden realny scenariusz kosztowy, jeśli strona pokazuje porównanie cen.
- Porównaj wszystkie liczby i odpowiedzi FAQ z konfiguracją danych.
- Sprawdź tab order, klawiaturę, statusy bez koloru, mobile, przewijanie tabeli, linki źródłowe i fallback bez JavaScript.
- Zachowaj `updatedAt` tylko po rzeczywistej zmianie merytorycznej. Rok w H1 nie zmienia daty weryfikacji.
- Zapisz strony i powiązania w `sitemap.json`, treści w `content-plan.json`, a nierozstrzygnięte dane w `qa.md`. Nie promuj draftów do publicznego builda dla pozornej kompletności.

Implementację wykonaj z `astro-build`, wspólny design z `astro-visual-design`, ostateczne sprawdzenie z `astro-site-qa`. Rozwiązuj nazwy skilli według frontmatter; nie zakładaj stałych nazw ich katalogów. Dostarcz stronę lub zmiany, jeżeli użytkownik ich żąda, zamiast kończyć na samym raporcie badawczym.
