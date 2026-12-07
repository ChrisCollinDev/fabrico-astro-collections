# Przepływy pracy

[Dokumentacja](README.md) · [Przykłady briefów](../examples/README.md)

## Landing od krótkiego briefu

```text
Użyj astro-marketing-site. Stwórz landing page mojego produktu w Astro.
Źródłem funkcji jest docs/product.md. Odbiorcy: właściciele małych klubów.
Cel: umówienie demonstracji przez wskazany w dokumentacji link.
Zaprojektuj stronę, napisz kod i sprawdź ją na telefonie i desktopie.
```

Przebieg: ustalenie odbiorcy i obietnicy, plan strony, kierunek wizualny, implementacja, kontrola jakości. Brak danych o cenach lub klientach nie jest powodem do ich wymyślenia.

## Pełny serwis produktu

```text
Użyj astro-marketing-site. Na podstawie SITE.md zbuduj serwis produktu:
homepage, funkcje, zastosowania, cennik z dostarczonych danych,
blog, pomoc i porównania z wymienionymi konkurentami.
Użyj naszych materiałów i filmów. Braki zostaw jako szkice.
```

Etapy editorial i comparisons uruchamiają się tylko przy odpowiednim zakresie. Wyniki mają współdzielić dane o produkcie. Prawdziwy film może dostać tutorial i tekstowe kroki; sam URL do kanału nie uzasadnia wymyślonego identyfikatora filmu.

## Rozbudowa istniejącej witryny

```text
Użyj astro-editorial. Dodaj do obecnego Astro bazę wiedzy z kategoriami,
wyszukiwaniem, spisem treści, powiązanymi instrukcjami i FAQ.
Zachowaj obecną identyfikację, adresy oraz konwencje kodu.
```

Agent najpierw czyta istniejący projekt. Starter służy pustemu projektowi; nie powinien zastępować działającej aplikacji.

## Porównanie z konkurentem

```text
Użyj astro-comparisons. Porównaj nasz produkt z konkurentami wskazanymi
w SITE.md. Sprawdź ich oficjalne strony i warunki cenowe. Pokaż źródła,
daty weryfikacji, ograniczenia i przypadki, w których konkurent ma przewagę.
```

Niepotwierdzona funkcja pozostaje niewiadomą. Roczna opłata i miesięczny ekwiwalent muszą być rozróżnione. FAQ korzysta z tych samych faktów co tabela.

## Tylko plan

```text
Użyj astro-site-strategy. Przeczytaj SITE.md i przygotuj wyłącznie plan
serwisu w site-plan/. Nie twórz teraz projektu Astro.
```

Jawne ograniczenie zakresu jest nadrzędne wobec standardowego procesu implementacji.

## Kontrola i naprawa

```text
Użyj astro-site-qa. Sprawdź istniejący serwis: wygląd, mobile, klawiaturę,
CTA, wyszukiwanie, FAQ, wideo, metadane, linki i publikację szkiców.
Napraw znalezione problemy. Podaj wykonane sprawdzenia i ich ograniczenia.
```

Automatyczny audyt HTML i przegląd przeglądarkowy są różnymi etapami. Brak narzędzia przeglądarkowego ma trafić do raportu jako brak weryfikacji, a nie jako pozytywny wynik.

## Praca z Laravel lub innym backendem

Kolekcja buduje publiczną warstwę marketingową w Astro. Może linkować do aplikacji Laravel, korzystać z jej autoryzowanego API lub przesyłać formularz do wskazanego endpointu. Nie narzuca zmiany stacku istniejącego backendu i nie dodaje uwierzytelniania tylko dlatego, że strona promuje SaaS.
