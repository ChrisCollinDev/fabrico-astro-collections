# Architektura kolekcji i danych projektu

[Dokumentacja](README.md) · [Rozszerzanie](extending.md)

## Repozytorium a projekt strony

| Lokalizacja | Rola |
| --- | --- |
| `collection.json` | Nazwa, wersja, źródłowe repo i lista siedmiu skilli |
| `skills/` | Jedna źródłowa kopia każdego skilla wraz z zasobami |
| `install.sh` | Lokalny wrapper lub pobranie wskazanego wydania z GitHuba |
| `scripts/install.py` | Instalacja, status, aktualizacja i usuwanie z kontrolą własności |
| `docs/`, `examples/`, `SITE.template.md` | Dokumentacja dla użytkownika kolekcji |
| `scripts/`, `tests/`, `.github/workflows/` | Walidacja, testy i przygotowanie wydania |

Instalacja kopiuje skille do odpowiednich katalogów agenta. Kod strony i dane produktu powstają później w projekcie docelowym. Instalator nie potrzebuje konta w zewnętrznej usłudze i nie buduje strony samodzielnie.

## Wspólny plan: `site-plan/`

| Plik | Zawartość |
| --- | --- |
| `brief.json` | Produkt, odbiorcy, problem, funkcje, CTA, zakres i niewiadome |
| `sitemap.json` | Strony, intencje, priorytety i relacje |
| `claims.json` | Twierdzenia, źródła i stan ich weryfikacji |
| `content-plan.json` | Tematy, szkice sekcji i powiązania z produktem |
| `design.json` | Kierunek wizualny, tokeny i decyzje kompozycyjne |
| `qa.md` | Faktycznie wykonane sprawdzenia, problemy i ograniczenia |

Definicją tych plików jest [kontrakt v1](../skills/astro-site-strategy/references/artifact-contract.md). Nie należy tworzyć niezależnego, sprzecznego modelu produktu dla FAQ, cennika i porównań.

`SITE.md` jest briefem pisanym przez człowieka. Agent przekłada go na powyższy kontrakt; sam brief Markdown nie jest zamiennikiem `brief.json`.

## Trzy niezależne stany

| Dotyczy | Stany | Znaczenie |
| --- | --- | --- |
| Funkcja produktu | `available`, `beta`, `planned`, `unknown` | Co rzeczywiście jest dostępne użytkownikowi |
| Twierdzenie | `verified`, `assumption`, `unknown`, `contradicted` | Co wiadomo i na jakiej podstawie |
| Strona lub treść | `planned`, `draft`, `publish` | Czy materiał jest gotowy do publicznego renderowania |

Planowana funkcja nie staje się dostępna dlatego, że opublikowano jej podstronę. Zmiana statusu treści nie oznacza zgody na deployment. Prywatne źródło może wspierać wewnętrzny fakt, ale jego ścieżka nie powinna wyciekać do strony.

## Architektura Astro

Starter stawia na statyczny HTML, TypeScript, tokeny CSS i minimalny JavaScript dla rzeczywistych interakcji. Oddziela dane od kompozycji; blog i pomoc mają osobne kolekcje. Spis treści korzysta z nagłówków zwróconych przez renderowanie artykułu.

Filtrowanie publikacji jest wspólne dla tras, list, wyszukiwania i powiązanych materiałów. Samo ukrycie pozycji w menu nie wystarcza, jeśli szkic nadal ma publiczny URL.

Starter zawiera przypięte wersje i lockfile. Przy istniejącym projekcie zachowaj jego konwencje; przy aktualizacji zależności sprawdź oficjalną dokumentację i ponownie wykonaj build.
