# Kontrakt danych porównań

## Spis treści

1. Rejestr źródeł i twierdzeń
2. Dokument porównania
3. Komórki funkcjonalne
4. Ceny i scenariusze
5. FAQ, daty i publikacja

## 1. Rejestr źródeł i twierdzeń

Zachowaj wspólny kontrakt `site-plan/claims.json`:

```json
{
  "schemaVersion": 1,
  "sources": [],
  "claims": []
}
```

Źródło ma `{id,url,locator,verifiedAt}`; co najmniej url lub locator musi istnieć. Daty to `YYYY-MM-DD`; nieznane = null. Rejestruj faktycznie otwarte strony i dokładny zakres źródła. Opcjonalnie dodaj tytuł, wydawcę, sekcję, datę publikacji, typ materiału i notatkę o metodzie. Krótki cytat pomocniczy nie zastępuje źródła ani nie uzasadnia kopiowania tekstu.

Claim ma `{id,text,status,sourceIds}`; statusy: `verified`, `assumption`, `unknown`, `contradicted`. Tylko verified może uzasadniać publiczne stwierdzenie faktu. Zapisz zakres planu/regionu/walidacji. Przykład: „Plan X obsługuje eksport CSV” jest węższy od „ma integrację ze wszystkim”.

Nie wytwarzaj osobnych niezależnych kopii źródeł w cenniku, FAQ i macierzy. Odwołuj się do tych samych ID. W repozytorium bez site-plan zachowaj istniejący centralny rejestr i opisz mapping pól, zamiast budować konkurencyjne systemy danych.

## 2. Dokument porównania

Wykorzystaj `assets/comparison-data.example.json` jako shape. Przechowuj dane według istniejącej architektury projektu; dla nowego statycznego projektu przydatny jest `src/data/comparisons/`, ale nie jest to obowiązkowa ścieżka.

| Pole | Znaczenie |
|---|---|
| `schemaVersion` | 1 |
| `id`, `pageId` | stabilne ID danych oraz strony z sitemap |
| `type` | `comparison` lub `alternative` |
| `status` | `planned`, `draft`, `publish` |
| `title`, `summary` | tekst zbieżny z danymi; null w pustym szkielecie |
| `updatedAt` | ostatnia istotna zmiana treści, nie aktualny rok automatycznie |
| `publisherProductId` | produkt wydawcy albo null; ujawnij relację |
| `products` | `{id,name,officialUrl}` plus opcjonalnie logo z prawem użycia |
| `scenario` | `{id,label,audience,requirements,quantities}`; jawne liczby i jednostki |
| `methodology` | `{selectionBasis,verificationMethod,limitations,lastReviewedAt}` |
| `criteria` | `{id,label,category,definition}`; nie arbitralne ozdobne cechy |
| `rows` | `{criterionId,cells}` z rekordami dowodowymi |
| `pricing` | rekordy kosztowe z sekcji 4 |
| `fit` | `{productId,bestFor,notFor,claimIds}` — trade-offs poparte materiałem |
| `faq` | `{id,question,recordIds,claimIds,answer}` |
| `relatedPageIds` | relacje do realnych stron |

Kryteria wybierz przed sformułowaniem wniosku. Mierzalna szybkość, „łatwość”, jakość supportu lub efekty biznesowe wymagają określonego testu/danych. Sam opis marketingowy może uzasadniać tylko przypisaną sprzedawcy deklarację.

## 3. Komórki funkcjonalne

Każda komórka:

```json
{
  "id": "own-booking",
  "productId": "own-product",
  "status": "unknown",
  "value": null,
  "explanation": null,
  "sourceIds": [],
  "claimIds": [],
  "verifiedAt": null,
  "plan": null,
  "billingInterval": null,
  "annualTotal": null,
  "limits": [],
  "caveats": []
}
```

`status` opisuje mechanizm dostępności, nie wartość produktu:

| Status | Reguła użycia |
|---|---|
| `native` | Dostępne bez zewnętrznej integracji w wskazanym planie |
| `integration` | Dostępne przez nazwaną, sprawdzoną integrację; podaj zależności i koszt |
| `partial` | Częściowa realizacja jawnie zdefiniowanego kryterium; opisz granicę |
| `no` | Źródło potwierdza niedostępność w sprawdzonym zakresie |
| `unknown` | Źródła nie rozstrzygają, są niedostępne, niespójne lub nieaktualne |

`value` może zawierać wartość liczbową/tekstową, ale renderuj też jednostkę i znaczenie. `limits` zawiera `{name,value,unit,period,notes}`; null nie znaczy unlimited. Nielimitowany zakres zapisuj jawnie dopiero po weryfikacji. `plan` podaje wariant, `billingInterval` = `month|year|one-time|usage|custom|null`.

`verifiedAt` nie może być późniejsze niż faktyczne sprawdzenie źródła. Gdy rekord łączy kilka faktów z różnymi datami, rozbij go lub zachowaj konserwatywną najstarszą datę i terminy przeglądu. Nie zmieniaj daty całej tabeli po sprawdzeniu tylko jednego produktu.

Jeżeli kryterium nie dotyczy produktu, wyjaśnij nieporównywalność i usuń je ze zbiorczej oceny. Nie koduj „nie dotyczy” jako `no` ani nie przyznawaj własnemu produktowi punktu.

## 4. Ceny i scenariusze

Rekord ceny zawiera:

- `id`, `productId`, `plan`, `currency`;
- `billingInterval`, `commitmentMonths`, `taxTreatment` (`net|gross|unknown`);
- `unitAmount`, `quantityUnit`, `includedQuantity`;
- `annualTotal`, `oneTimeFees`, `requiredAddOns`, `limits`;
- `sourceIds`, `claimIds`, `verifiedAt`, `notes`.

To inny typ rekordu niż komórka funkcji; nie stosuj `native` do ceny. `annualTotal=null` znaczy brak rzetelnego kosztu rocznego. Jednostkę zapisuj jawnie: na użytkownika, lokalizację, aktywnego klienta, kanał, zużycie. Składki płatnicze lub prowizje transakcyjne nie znikają z kosztu tylko dlatego, że nie są abonamentem.

Dla prostej oferty miesięcznej:

`annual recurring cost = 12 × (base monthly fee + units × unit fee + required monthly add-ons)`

Dla rocznej zobowiązującej oferty użyj opublikowanej całkowitej ceny rocznej; ekwiwalent miesięczny to `annualTotal / 12`. Nie odtwarzaj kwoty rocznej z zaokrąglonego badge „od X/mies.”. Jednorazowe wdrożenie pokaż osobno oraz w kosztach pierwszego roku. Dla progów, opłat użyciowych i minimalnych pakietów odwzoruj właściwe reguły zamiast prostej formuły.

Podaj scenariusz, źródła, walutę, VAT/podatki i założenia przed wnioskiem cenowym. Jeżeli zmieniasz walutę, dodaj faktyczny kurs oraz datę. Oszczędność procentową wolno policzyć tylko dla równoważnego zakresu i znanych wartości; zachowaj mianownik i wzór.

## 5. FAQ, daty i publikacja

FAQ wskazuje `recordIds` tabel/cennika i `claimIds`. Autor może napisać naturalną odpowiedź, ale liczby, dostępność i ograniczenia muszą wynikać z tych rekordów. Zmiana ceny aktualizuje wszystkie widoki; nie przechowuj osobno hardcoded kwoty w odpowiedzi.

Dla pytań o przewagę podaj sytuację i kompromis. Na pytanie o brakujący fakt odpowiedz „brak potwierdzenia” tylko, gdy jest to użyteczne dla czytelnika; inaczej nie publikuj pytania. Unknown nie jest słabością konkurenta.

Przed statusem publish:

1. Wszystkie nazwy produktów i URL są realne; produkty i kryteria mają unikalne ID.
2. Każdy status inny niż unknown ma aktualne źródło, datę i powiązany claim verified.
3. Każdy wniosek odpowiada scenariuszowi, a istotne luki są widoczne.
4. Tabela, TLDR, ceny, FAQ i CTA nie przeczą sobie.
5. Data ostatniego sprawdzenia nie jest wnioskowana z roku w tytule.
6. Źródła publiczne otwierają się; prywatne locatory nie wyciekają do HTML.
7. Drafty nie trafiają do nawigacji ani XML sitemap. Preview draftu ma noindex.

Jeśli do publikacji brakuje kluczowej ceny lub funkcji rozstrzygającej wybór, zachowaj draft albo usuń nierzetelny werdykt. Nie obniżaj standardu przez oznaczenie brakujących danych jako „nie”.
