# Testowanie i zakres weryfikacji

[Dokumentacja](README.md) · [Rozszerzanie](extending.md)

## Polecenia lokalne

Z korzenia kolekcji:

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
python3 scripts/smoke_starter.py
python3 scripts/package_release.py --output dist
```

Walidacja repo, testy instalatora i pakowanie korzystają z Pythona. Smoke test startera dodatkowo wymaga Node zgodnego z `engines` (`>=22.23.4`), npm i sieci do pobrania zależności.

## Wyniki przygotowania wydania 1.0.0

Sprawdzenia wykonano 11 listopada 2026 w środowisku Linux. Nie są to wyniki uruchomienia GitHub Actions.

| Sprawdzenie | Wynik |
| --- | --- |
| Walidacja 7 skilli i plików dystrybucyjnych | PASS; lokalne linki, JSON, składnia Python i zgodność lockfile |
| Testy instalatora i pakowania | 25/25 PASS |
| Składnia `install.sh` | PASS |
| Pełna kolekcja w projekcie ze spacjami w ścieżce | Instalacja obu agentów, ponowna instalacja, status, aktualizacja i odinstalowanie: PASS |
| Konflikty i lokalne edycje | Zatrzymanie przed zmianą któregokolwiek targetu: PASS |
| Awaria w trakcie aktualizacji | Przywrócenie obu targetów: PASS |
| Bootstrap z kontrolowanym downloaderem | Poprawne archiwum działa; błędne ścieżki, linki i struktury odrzucone |
| Scaffolding i 6 szablonów treści | PASS |
| `astro check` | 21 plików; 0 błędów, 0 ostrzeżeń, 0 wskazówek |
| Build startera i sitemap | PASS; 6 stron HTML w kontrolnym projekcie |
| Audyt wygenerowanego HTML | 6 stron; 0 błędów, 0 ostrzeżeń |
| Granice publikacji | Szkice, treści z przyszłą datą i prywatne lokalizatory źródeł nie trafiły do publicznego wyniku |
| Powtarzalność ZIP | Dwa pakowania dają tę samą sumę SHA-256 |

Testowe dane produktu są tworzone w katalogu tymczasowym i usuwane po sprawdzeniu. Nie są materiałami do publikacji.

Niewykonane: natywny macOS i Windows, przeglądarkowy audyt startera, rzeczywisty publiczny adres bootstrapu i workflow uruchomione na GitHub. CI zawiera zadania na Linux i macOS; ich wyniki pojawią się po publikacji repozytorium. Zdalny bootstrap sprawdzono z kontrolowanymi archiwami, nie z przyszłym adresem tego repo.

## Co jest sprawdzane

| Warstwa | Co może wykazać | Czego nie potwierdza |
| --- | --- | --- |
| Walidacja repo | Struktura kolekcji, frontmatter, lokalne odnośniki i spójność deklaracji | Jakości projektu strony |
| Testy instalatora | Instalacja, własność plików, kolizje, aktualizacja i usuwanie w izolowanych katalogach | Działania na każdym systemie użytkownika |
| Smoke test Astro | Scaffolding, instalacja zależności, kontrola typów, build i audyt wygenerowanego HTML | Wyglądu i interakcji w prawdziwej przeglądarce |
| Przegląd przeglądarkowy konkretnego projektu | Układ, mobile, klawiatura i ważne ścieżki użytkownika | Konwersji, rankingu SEO lub ruchu produkcyjnego |

Testy instalacji powinny używać katalogów tymczasowych, a nie prawdziwej instalacji globalnej. Przed wydaniem sprawdź także archiwum po rozpakowaniu — to ta postać trafi do użytkownika.

## CI i wydania

Workflow CI jest dołączony do `.github/workflows/ci.yml`. Workflow wydań obsługuje tagi `v*`, weryfikuje zgodność wersji i przygotowuje szkic wydania z ZIP-em oraz sumą SHA-256. Uruchomienie ich na GitHub wymaga opublikowanego repo oraz włączonych GitHub Actions; lokalne sprawdzenie nie jest dowodem wykonania zdalnego CI.

## Jakość generowanej strony

Każdy projekt powinien mieć własny `site-plan/qa.md`. Raport musi odróżniać sprawdzenia wykonane, nieudane i niewykonane. Niedostępny podgląd nie oznacza, że mobile działa. Skrypt audytu HTML nie potwierdza prawdziwości obietnic produktu ani pełnej zgodności z WCAG.

Dołączony starter jest punktem wyjścia. Jego kontrola techniczna nie zwalnia z dopracowania treści i wizualnego przeglądu strony konkretnego produktu.
