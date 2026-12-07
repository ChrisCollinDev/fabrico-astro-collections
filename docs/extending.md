# Rozszerzanie kolekcji

[Dokumentacja](README.md) · [Architektura](architecture.md)

## Zmiana istniejącego skilla

1. Pracuj w źródłowym `skills/<nazwa>/`, nie w zarządzanej kopii `.agents/skills/` lub `.claude/skills/` projektu.
2. Zachowaj stabilną nazwę w frontmatter. Opis ma mówić, kiedy agent powinien użyć skilla.
3. Umieszczaj szczegóły w `references/`, szablony w `assets/`, powtarzalne operacje w `scripts/`.
4. Sprawdź, czy zmiana nie narusza wspólnego kontraktu i odnośników między skillami.
5. Uruchom walidację repo i testy. Zmiana skryptu wymaga wykonania go na reprezentatywnym przypadku.

Lokalne modyfikacje instalacji są chronione przed aktualizacją. Aby rozwijać własny wariant, utrzymuj go w forku i instaluj z tego źródła.

## Dodanie modułu strony

Najpierw ustal potrzebę użytkownika oraz dane potrzebne do działania. Dla kalkulatora oznacza to prawdziwy algorytm i założenia; dla integracji — zakres synchronizacji i ograniczenia; dla case study — zgodę, źródła i rzeczywisty wynik.

Następnie dodaj wzorzec do właściwego specjalisty, model danych i komponenty projektu. Nie twórz nowego skilla dla każdej sekcji UI, jeśli istniejący ma już odpowiednią odpowiedzialność.

## Dodanie nowego skilla

Gdy zakres jest odrębny, utwórz kompletny katalog z `SKILL.md`, frontmatter `name` i `description` oraz potrzebnymi zasobami. Dodaj wpis do `collection.json`, dokumentacji i ewentualnie procesu orkiestratora.

Nazwy w tej kolekcji mają prefiks `astro-` i składają się z małych liter, cyfr oraz myślników, np. `astro-integrations`. Katalog musi mieć tę samą nazwę i ścieżkę `skills/<nazwa>`. Instalator egzekwuje te ograniczenia. Po zmianie liczby skilli zaktualizuj także oczekiwaną liczbę w teście pakowania.

Sprawdź implementację instalatora przed zmianą listy: nowy katalog musi znaleźć się w deklarowanym manifeście, a starsza instalacja musi mieć określoną ścieżkę aktualizacji. Nie usuwaj nazw i nie zmieniaj kontraktów przypadkiem w wydaniu opisanym jako kompatybilne.

## Wersjonowanie

- Poprawka: korekta instrukcji, błąd skryptu, dokumentacja bez zmiany kontraktu.
- Wersja minor: nowa kompatybilna możliwość lub moduł.
- Wersja major: niekompatybilny kontrakt albo zmiana sposobu instalacji/wywołania.

Zaktualizuj wersję w `collection.json` i opis zmian przed tagiem. Wersja kolekcji i wersje zależności startera są odrębne.

## Test scenariusza

Po istotnej zmianie poleć agentowi wykonanie realistycznego zadania z samym briefem i skillami. Oceń wynik, nie deklarację agenta. Wybierz również przykład z innej branży niż wzorcowy klub sportowy. Rejestruj tylko wykonane sprawdzenia oraz konkretne niepowodzenia.

Polecenia i ich zakres: [testing.md](testing.md).
