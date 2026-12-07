# Typy stron, zakres i priorytety

## Reguła wyboru

Z katalogu wybierz moduły potrzebne konkretnemu odbiorcy i etapowi. To menu możliwości, nie obowiązkowa checklista. P0 oznacza potrzebne do obecnego zadania, nie wszystkie możliwe elementy poniżej. P1 wymaga realnej oferty i materiałów. P2 wymaga potwierdzonej potrzeby, działającego zasobu lub sieci partnerów.

## Zakres

| Scope | Pierwszy rezultat | Rozszerzenie |
|---|---|---|
| `landing` | Jedna strona, jasny odbiorca, obietnica, demonstracja, kilka kluczowych funkcji, proces, istotne FAQ i działający CTA | Zachowaj komponenty i model danych do rozbudowy; nie dodawaj pustego bloga/pomocy |
| `product-site` | Home + główne funkcje + cennik albo rzeczywisty kontakt + start pomocy + kilka rzeczywistych materiałów | Huby i szczegóły tylko przy gotowej treści; zakres zależny od briefu |
| `expansion` | Audyt istniejących stron + brakujące intencje + poprawa relacji | Zachowaj URL, analitykę i działające ścieżki; planuj przekierowania przy koniecznej zmianie |

## Taksonomia i warunki

| Typ strony / modułu | Intencja | Recepta | Domyślny priorytet i bramka |
|---|---|---|---|
| `home` | Zrozumieć ofertę i wykonać następny krok | Hero → demonstracja → problemy/funkcje → proces → dowody → obiekcje → CTA | P0; dane o realnym produkcie |
| `feature-index` / `feature` | Sprawdzić możliwość | Problem → rezultat → ekran → kroki → zakres/ograniczenia → docs → FAQ → CTA | Kluczowe funkcje P0, pozostałe P1; potwierdzone działanie |
| `use-case-index` / `use-case` | Ocenić dopasowanie do roli lub branży | Konkretna rola → jej workflow → funkcje → dowód → wdrożenie | P1; unikalne zadania, nie podmiana nazwy branży |
| `integration-index` / `integration` | Połączyć istniejące narzędzia | Systemy → kierunek → dane → wymagania → konfiguracja → troubleshooting | P1; potwierdź natywna/API/partner/ręczny eksport |
| `pricing` | Ocenić koszt i zakres | Pakiety → jednostka kosztu → okres/podatki → limity → scenariusz → FAQ | P0 dla publicznej oferty z cenami; inaczej nie zmyślaj |
| `demo` / `contact` / `signup` | Zobaczyć lub rozpocząć | Jasne oczekiwanie → minimalne pola/realny link → potwierdzenie działania | P0, jeżeli główny CTA; działający endpoint lub właściwy link |
| `comparison-index` / `comparison` | Wybrać między znanymi opcjami | Kryteria → TLDR → macierz → koszty → trade-offs → źródła → FAQ | P1; aktualne dowody, `astro-comparisons` |
| `alternative-index` / `alternative` | Znaleźć inny sposób rozwiązania | Powody zmiany → opcje → dopasowanie → koszty → migracja | P1; znacząca treść i uczciwe przedstawienie alternatyw |
| `migration` | Ograniczyć ryzyko zmiany | Co przeniesiesz → czego nie → format → kroki → kontrola → wsparcie | P1; potwierdzone formaty i procedura |
| `blog-index` / `article` | Zrozumieć problem lub metodę | Kategoryzacja → użyteczne odpowiedzi → TOC gdy długie → źródła → powiązania | P1; rzeczywiste materiały, `astro-editorial` |
| `help-index` / `help-category` / `help-article` | Wykonać zadanie w aplikacji | Search → zadania → kroki UI → wynik → błędy → następna instrukcja | P0/P1 dla live produktu; nigdy zmyślony UI |
| `faq` / lokalny FAQ | Rozwiać obiekcję | Pytanie → bezpośrednia odpowiedź → warunki → głębsza instrukcja | Lokalny P0; hub P1; wspólne dane z ofertą |
| `tutorial-index` / `tutorial` | Nauczyć się procesu | Cel → materiały/kroki → prawdziwy film → tekstowa alternatywa → docs | P1; realne video ID, nie wymyślaj nagrań |
| `case-study-index` / `case-study` | Ocenić wiarygodny rezultat | Kontekst → punkt startu → wdrożenie → rezultat/metoda → cytat → źródła | P1; prawdziwy klient, liczby i prawo publikacji |
| `tool-index` / `tool` | Rozwiązać małe zadanie od razu | Narzędzie → walidacja → wynik → objaśnienie → kontekstowy CTA | P2; narzędzie naprawdę działa, jawny wzór/ograniczenia |
| `template-index` / `template` | Wykorzystać gotowy materiał | Wybór → podgląd → kopiuj/pobierz → personalizacja → wskazówki | P2; realny plik/tekst i działające filtrowanie |
| `glossary-index` / `glossary-term` | Zrozumieć pojęcie | Definicja → przykład → pokrewne pojęcia → materiał pogłębiony | P2; temat potrzebuje specjalistycznego słownika |
| `changelog-index` / `changelog` | Sprawdzić rozwój produktu | Data → zmiana zachowania → znaczenie → docs | P1; faktyczne wydania, nie fikcyjna historia |
| `security` / `trust` | Sprawdzić ryzyko i odpowiedzialność | Fakty o danych → kontrole → zakres → dokumenty → kontakt | P0/P1 zależnie od zakupu; certyfikaty tylko z dowodem |
| `partner-index` / `partner` | Znaleźć wdrożeniowca lub partnera | Zakres → region → kompetencje → kontakt | P2; prawdziwa sieć, brak fikcyjnych wpisów |
| `api-docs` / `developer` | Zintegrować produkt programistycznie | Możliwości → autoryzacja → poprawny przykład → referencja | P1/P2; dostępne API, aktualny kod |
| `download` / `resource` | Uzyskać praktyczny materiał | Zawartość → odbiorca → format → rzeczywiste pobranie | P2; wartościowy istniejący plik, bez pustego formularza |
| `webinar` / `event` | Uczyć się lub uczestniczyć | Temat → prowadzący → data/strefa → zapis/nagranie → materiały | P2; realne wydarzenie/film |
| `calendar` | Zaplanować działania w domenie | Daty → filtry → wydarzenie → czynność/eksport | P2; rzeczywiste dane i aktualizacja |
| `about` / `author` | Poznać ludzi i kompetencje | Tożsamość → doświadczenie → źródła → materiały | P1; prawdziwi ludzie i historia |
| `affiliate` | Nawiązać współpracę dystrybucyjną | Dla kogo → warunki → rozliczenie → zapis | P2; istniejący program, nie domyślna obietnica |
| `legal` | Poznać zasady konkretnej usługi | Ustalona wersja dokumentu + właściciel + data | Według potrzeby; nie traktuj generowanego tekstu jako zweryfikowanej porady prawnej |
| `status` | Sprawdzić działanie usługi | Rzeczywisty monitoring/incydenty → historia → subskrypcja | P2; realne źródło stanu, nie dekoracyjne uptime |

## Moduły przekrojowe

- Header: mały zestaw czytelnych kategorii, prawdziwe CTA i logowanie, gdy istnieje aplikacja.
- Trust: rzeczywiste dowody połączone z twierdzeniem; opinia nie jest elementem dekoracyjnym.
- Media: screenshot właściwego workflow, podpis/alt, prawdziwy film lub link. Nie kopiuj assetów źródłowych marek.
- Article: osobny układ redakcyjny, TOC generowany z treści, czytelne tabele, powiązania, autor i daty wyłącznie gdy ustalone.
- Search: wyniki z treści już istniejącej, rozróżnienie blog/help, pusty stan, klawiatura i trafne etykiety.
- Footer: pogrupowane realne zasoby; nie katalog kilkuset przyszłych stron.
- Newsletter/feedback: tylko z działającym odbiornikiem i komunikatem faktycznego wyniku. Nie symuluj zapisu.

## Przykład: software dla klubu sportowego

Jeżeli użytkownik potwierdzi grafik, karnety i obecności, zaplanuj P0: homepage, sposób wdrożenia, trzy możliwości z demonstracją, FAQ i rzeczywisty kontakt/demo. Do product-site dodaj trzy strony funkcji, cennik po potwierdzeniu danych, pierwsze kroki pomocy i artykuł rozwiązujący problem organizacji zajęć.

Do P1 dodaj stronę integracji płatności tylko, jeżeli istnieje; porównanie z Excelem lub innym narzędziem po zebraniu kryteriów. Do P2 dodaj kalkulator obłożenia z jawnym wzorem albo wzór grafiku. Te nazwy nie stanowią dowodu, że konkretny produkt je oferuje.

Nie generuj pakietu 100 artykułów, partnerów, case studies i porównań, żeby wyglądać na dużą firmę. Pusta skala jest kosztem utrzymania. Pełna taksonomia ma ułatwić rozwój, a nie zwiększać objętość pierwszego wdrożenia.
