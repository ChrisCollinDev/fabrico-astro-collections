# Recepty stron porównawczych

## Hub porównań

Kolejność: tytuł i zakres → sposób wyboru opracowania → karty sensownych par/tematów → skrót metodologii → przewodnik po modelach rozliczenia → najważniejsze pytania → kontekstowy CTA.

Karta ma nazwy produktów, odbiorcę/problem, krótkie rozróżnienie i datę faktycznej weryfikacji. Dla większej kolekcji dodaj filtr zadania/segmentu oraz wyszukiwanie. Nie wyświetlaj niedziałających kontrolek przy kilku kartach. Brak dopasowań ma czytelny stan i reset.

Ogólna macierz wielu produktów jest opcjonalna. Na początek pokaż mały zestaw dopasowany do scenariusza; nie ściskaj kilkudziesięciu kolumn w ekranie telefonu. Pozwól wybrać 2–3 produkty, jeśli wybór jest rzeczywiście zaimplementowany.

## Para produktów

1. Breadcrumbs do huba i jasny H1.
2. Kto publikuje, zakres, data sprawdzenia i warunki użycia.
3. Krótkie dopasowanie: wybierz A przy tych potrzebach, B przy innych.
4. Szybka tabela kluczowych różnic z odsyłaczami do rozwinięcia.
5. Pokazanie konkretnego workflow, jeżeli dostępne są własne testy lub ilustracje z prawem użycia.
6. Macierz pogrupowana po zadaniach, z definicjami kryteriów, warunkami i dowodami.
7. Koszt dla wspólnego scenariusza, zakres planu i dodatkowe opłaty.
8. Ograniczenia, wymagania wdrożenia i migracji.
9. Sytuacje, w których każda opcja pasuje lepiej.
10. FAQ z tych samych danych, metodologia i źródła, materiały powiązane, właściwe CTA.

Nie każdy punkt wymaga osobnej dużej sekcji. Krótka rzetelna strona jest lepsza od sztucznie przedłużonej. Gdy wydawca porównuje dwóch konkurentów i proponuje własny produkt jako trzeci, nazwij to jawnie i nie wypieraj odpowiedzi na pierwotną intencję.

## Alternatywa pojedynczego narzędzia

Powód szukania zmiany → kto powinien pozostać przy obecnym narzędziu → kto skorzysta na zmianie → różnice workflow/kosztu → zakres migracji → własne dowody → FAQ → następny krok.

Nie twórz listy z wyłącznymi wadami konkurenta. Nie obiecuj migracji jednym kliknięciem, gdy istnieje tylko CSV. Koszt zmiany obejmuje przygotowanie danych, konfigurację i naukę, jeśli są istotne.

## Lista alternatyw

Intencja i kryteria → opcje uporządkowane według zastosowania → dla kogo każda opcja → ceny z warunkami → tabela kryteriów → źródła → ścieżki do szczegółów.

Preferuj kategorie „dla jednej lokalizacji”, „dla wielu oddziałów”, „dla pracy offline” zamiast fikcyjnego podium. Numeracja porządkowa nie może udawać wyniku pomiaru. Jeśli użytkownik żąda rankingu, najpierw ustal kryteria, dane i jawne wagi; bez tego dostarcz listę dopasowań, nie ocenę liczbową.

## Tabela na desktop i mobile

- Użyj `table`, `caption`, nagłówków `th` z właściwym `scope` i logicznej kolejności komórek. Ikona ma tekstowe znaczenie; kolor nie jest jedyną informacją.
- Przy lokalnym poziomym scrollu nie pozwól, by szerokość tabeli rozszerzała stronę. Ogranicz wrapper i zadbaj o dostępność klawiaturową oraz widoczną wskazówkę przewijania.
- W wariancie kart zachowaj przy każdym fakcie produkt, kryterium, plan i ograniczenie. Nie utrzymuj oddzielnych rozbieżnych danych mobile/desktop.
- Jeśli stosujesz sticky kolumnę/nagłówek, sprawdź nakładanie, kontrast i czy pozostaje miejsce na odczyt wartości przy małej szerokości.
- Źródła i przypisy muszą być osiągalne kliknięciem i klawiaturą; nie chowaj kluczowych warunków wyłącznie w hover tooltipie.
- Sortowanie i filtry wymagają stanu, aktywnej etykiety, resetu i testu klawiatury. Bez JS nadal pokaż użyteczną tabelę oraz linki.
- FAQ może używać natywnego details/summary, z pełną odpowiedzią w HTML. Nie wymuszaj frameworkowej hydratacji tylko dla akordeonu.

## Daty, relacje i utrzymanie

Aktualizacja rekordu danych powinna odświeżyć odpowiednie strony. Nie podmieniaj wszystkich dat na dzisiejszą. Dla źródeł ulotnych (ceny, limity) zapisz plan następnego przeglądu; harmonogram nie jest dowodem, że przegląd się odbył.

Linkuj hub → szczegół → właściwa funkcja/guide/migration. Ogranicz related do kilku rzeczywiście pasujących opracowań. Nie twórz obu URL dla tej samej pary; ustal jeden canonical. Nie dodawaj struktur rating/review, jeżeli strona nie ma odpowiednich rzeczywistych danych.
