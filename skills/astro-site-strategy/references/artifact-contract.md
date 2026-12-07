# Kontrakt site-plan — wersja 1

## Spis treści

1. Wspólne reguły
2. brief.json
3. claims.json
4. sitemap.json
5. content-plan.json
6. design.json i qa.md
7. Relacje i publikacja

## 1. Wspólne reguły

Przechowuj plan w katalogu `site-plan/` projektu, nie katalogu instalacji skilla. Minimalny wspólny zestaw to `brief.json`, `sitemap.json`, `claims.json`, `design.json`, `content-plan.json`, `qa.md`. Każdy JSON ma `schemaVersion: 1`; dodatkowe pola są dozwolone. Nie usuwaj pól innych specjalistów. Strategia tworzy cztery pierwsze merytoryczne pliki JSON z wyłączeniem design i inicjuje QA; pozostałe skille je uzupełniają.

Używaj stabilnych unikalnych ID w kebab-case. Relacje zapisuj ID, a nie tytułem. Daty mają format `YYYY-MM-DD`; nieznana data to `null`, nie data dzisiejsza. URL musi być naprawdę ustalony. `null` oznacza brak, pusty string nie jest użytecznym linkiem. W publicznym renderze brakujące pola są pomijane, nie pokazywane jako instrukcja dla programisty.

Zmiana `status` nie jest zatwierdzeniem publikacji/deploymentu w zewnętrznym systemie. Oznacza gotowość treści w planie; respektuj zakres konkretnego zadania.

## 2. brief.json

| Pole | Typ i znaczenie |
|---|---|
| `name` | string lub null; rzeczywista nazwa produktu |
| `locale` | locale, np. `pl-PL`; język treści i formatu liczb |
| `audience` | tablica `{id, role, organization, jobs, pains, objections}`; trzy ostatnie pola to string[] |
| `problem` | string lub null; główny problem, nie lista funkcji |
| `primaryCta` | `{label, href}`; wartości string lub null, link działa dopiero po skonkretyzowaniu |
| `features` | tablica `{id,name,description,status,sourceIds}` |
| `knownFacts` | tablica `{id,text,sourceIds}`; fakty potwierdzone w kontekście projektu |
| `unknowns` | tablica `{id,question,impact,resolution}`; `resolution` np. `ask`, `omit`, `draft`, `research` |
| `stage` | `idea`, `prototype`, `beta`, `live` lub `unknown`; użyj unknown, gdy dojrzałość produktu nie została podana |
| `scope` | `landing`, `product-site` lub `expansion` |
| `positioning` | opcjonalnie `{oneLiner,category,differentiators}`; pierwszy string/null, ostatni string[] |

`features.status`: `available` = dostępne, `beta` = dostępne z ograniczeniem, `planned` = planowane, `unknown` = nieustalone. To stan produktu, nie ocena jakości źródła. Funkcja available wymaga źródła; planned nie może być opisana jako już działająca. Zapisz dokładny zakres funkcji, np. import CSV nie jest pełną dwukierunkową integracją.

## 3. claims.json

```json
{
  "schemaVersion": 1,
  "sources": [],
  "claims": []
}
```

Źródło: `{id, url, locator, verifiedAt}`. Co najmniej jedno z `url`/`locator` musi być niepuste. `url` zawiera faktycznie otwarty publiczny adres. `locator` identyfikuje plik, sekcję dokumentacji, wypowiedź użytkownika albo materiał prywatny, np. `docs/product.md#memberships` lub `user:brief:2026-11-11`. Opcjonalnie dodaj `kind`, `title`, `scope`, `notes`.

`verifiedAt` to dzień sprawdzenia źródła, nie domniemana data publikacji strony. Dla niesprawdzonego źródła zapisz null i nie uznawaj powiązanego twierdzenia za verified. Zwykła wzmianka w Google nie wystarcza do potwierdzenia szczegółów funkcji.

Twierdzenie: `{id,text,status,sourceIds}`. Opcjonalnie `scope`, `notes`, `reviewDueAt`, `expiresAt`, `measurement` oraz `publicSourceLabel`.

| Status | Znaczenie | Domyślne użycie publiczne |
|---|---|---|
| `verified` | Dokładną treść sprawdzono względem wskazanego źródła | Dozwolone w granicach zakresu i aktualności źródła |
| `assumption` | Hipoteza projektowa bez potwierdzenia | Nie jako fakt lub obietnica |
| `unknown` | Brak rozstrzygających danych | Pomiń lub jawnie nazwij brak danych, jeżeli potrzebny odbiorcy |
| `contradicted` | Sprzeczność ze źródłami albo między źródłami | Zablokuj twierdzenie; zapisz problem do QA |

`verified` nie znaczy „niezależnie naukowo dowiedzione”. Potwierdzenie użytkownika może uzasadnić opis jego produktu, lecz nie obiektywne wyższości, certyfikaty, procenty skuteczności lub fakty o konkurencie bez dodatkowego materiału. Dla opinii zachowaj zgodę i źródło, dla liczb populację/okres/metodę, dla cen plan/okres/podatki/limity. Prywatnych źródeł i danych nie publikuj w witrynie bez podstawy; publiczny renderer może pokazać ogólną etykietę, zachowując prywatny locator w planie.

## 4. sitemap.json

```json
{
  "schemaVersion": 1,
  "pages": []
}
```

Rekord strony: `{id,path,type,status,priority,intent,primaryCtaId,featureIds,claimIds,relatedPageIds}`. Wymagaj niepustych `id`, `path`, `type`, `intent` przed realizacją. `priority` = `P0|P1|P2`. `status` = `planned|draft|publish`.

- `planned`: zasób w backlogu, bez obietnicy implementacji.
- `draft`: treść lub układ w trakcie pracy; domyślnie poza publicznym buildem, menu i XML sitemap.
- `publish`: dane i treść gotowe do publicznego renderowania; przechodzi testy treści i linków.

`primaryCtaId` może być `primary` wskazującym `brief.primaryCta` albo ID istniejącego CTA z opcjonalnej tablicy `ctas`. `null` jest prawidłowe dla strony bez komercyjnego CTA, np. informacji prawnej. `relatedPageIds` może wskazywać planned/draft w planie, ale publiczne linki generuj wyłącznie do istniejących publikowanych celów.

Typy stron dobierz z `page-recipes.md`. `path` ma ustalony prefiks językowy i politykę trailing slash. W ekspansji dodaj `previousPath` i `redirectTo` tylko dla rzeczywistej migracji. Nie przepisuj działających slugów dla kosmetyki.

## 5. content-plan.json

```json
{
  "schemaVersion": 1,
  "items": []
}
```

Rekord: `{id,pageId,type,status,intent,outline,featureIds,claimIds,relatedPageIds}`. `outline` to tablica zaplanowanych sekcji; renderer TOC nie korzysta z niej bezpośrednio, tylko z rzeczywistych opublikowanych nagłówków. Status ma ten sam słownik co strona.

Opcjonalnie: `audienceIds`, `searchIntent`, `primaryQuestion`, `contentOwner`, `authorId`, `sourceIds`, `mediaIds`, `draftPath`, `nextReviewAt`, `missingInputs`, `canonicalTopicId`. Nie przypisuj autora, filmu, daty lub wolumenu wyszukań bez danych. `searchIntent` może wynikać z rozsądnej hipotezy tematycznej; liczbowy popyt wymaga pomiaru.

Artykuł i instrukcja o tym samym temacie mogą istnieć, jeżeli pełnią różne zadania. Gdy są duplikatami, połącz je zamiast tworzyć kanibalizujące strony.

## 6. design.json i qa.md

`design.json` ma `schemaVersion: 1` oraz decyzje dotyczące kierunku wizualnego, tokenów i szablonów. Szczegółowy shape należy do `astro-visual-design`. Strategia nie tworzy pozornie ukończonego designu; przekazuje odbiorcę, pozycjonowanie, dozwolone dowody i ograniczenia.

`qa.md` zapisuje sprawdzone fakty o stanie pracy: problem, wpływ, właściciel/następna czynność, status i wynik weryfikacji. Oddziel planowany test od uruchomionego. Podaj prawdziwe polecenia i rezultat tylko, gdy zostały wykonane. Nie wpisuj arbitralnej zielonej checklisty.

## 7. Relacje i publikacja

Przed przekazaniem do kodowania sprawdź:

1. Wszystkie ID są unikalne; relacje wskazują istniejące rekordy.
2. Każdy cel `sourceIds` istnieje we wspólnym rejestrze `claims.sources`. Unikaj niezależnych kopii w cenniku, FAQ i wierszach porównań.
3. Nazwa, język, ceny i stan funkcji nie przeczą sobie między plikami.
4. Każda strona publish ma wystarczającą realną treść i działające linki; nie ma ukrytych oczekujących placeholderów.
5. Każdy publiczny claim pochodzi z aktualnego verified rekordu albo jest wyraźnie opisanym przypuszczeniem edukacyjnym, nie obietnicą produktu.
6. Gdy dane są niekompletne, dopisz powód draft/omit. Nie odblokowuj publikacji przez zmianę statusu bez nowego dowodu.
7. W preview całego draftu użyj noindex; nie eksportuj fikcyjnych danych do produkcyjnego źródła prawdy.
