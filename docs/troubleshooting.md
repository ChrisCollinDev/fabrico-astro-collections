# Rozwiązywanie problemów

[Dokumentacja](README.md) · [Instalacja](installation.md)

| Objaw | Co sprawdzić |
| --- | --- |
| `curl` zwraca 404 | Repo musi być opublikowane, publiczne i zawierać `install.sh` w wybranym branchu/tagu. Dla ZIP użyj lokalnego instalatora. |
| Brak Pythona albo stara wersja | Sprawdź `python3 --version` lub `python --version`. Wymagane 3.10+. |
| Skill nie jest widoczny | Uruchom agenta w projekcie, do którego instalowałeś. Sprawdź target, lokalizację katalogów i obecność `SKILL.md`. |
| Widzisz inną wersję skilla | Sprawdź, czy istnieje również instalacja globalna lub druga lokalna kopia. Rozstrzyganie zakresów należy do agenta. |
| Instalator zgłasza kolizję | Pod tą nazwą są pliki spoza zarządzanej instalacji. Zachowaj je i rozstrzygnij, z której wersji korzystać; instalator nie przejmuje ich automatycznie. |
| Instalator wykrywa blokadę | Inny proces może nadal działać. Sprawdź wskazaną blokadę i jej `owner.json`; usuwaj pozostałość wyłącznie po potwierdzeniu, że proces zakończył pracę. |
| Update/uninstall odmawia z powodu zmian | Sprawdź zmienione, dodane i usunięte pliki w skillu. Zachowaj swój wariant w forku i przywróć zarządzaną wersję przed operacją. |
| `--update` nie znajduje instalacji | Najpierw zwykła instalacja. Ręcznie skopiowane skille nie mają manifestu własności. |
| Błąd praw dostępu | Wybierz katalog należący do użytkownika. Instalacja nie wymaga `sudo`. |
| Bootstrap nie pobiera plików | Sprawdź sieć, proxy oraz dostęp do `raw.githubusercontent.com` i hosta archiwów GitHuba. Lokalny ZIP pozwala ominąć pobieranie repo. |
| Build startera odrzuca Node | Wersja w jego `package.json` wymaga Node 22.23.4+. Instalator skilli nie wymaga Node. |
| Starter odmawia nadpisania katalogu | `scaffold.py` tworzy nowy projekt. W istniejącym projekcie agent ma wdrażać zmiany selektywnie. |
| Blog lub pomoc są puste | Sprawdź `draft`, datę publikacji i warunki publikacji. Przykładowe treści są celowo szkicami. |
| Strona ma `noindex` | Starter domyślnie jest podglądem. Indeksowanie włącz dopiero po ustaleniu prawdziwej domeny i gotowej treści. |
| Formularz nie wysyła | Potrzebny jest prawdziwy endpoint i poprawna konfiguracja. Skill nie powinien udawać sukcesu wysyłki. |
| Nie wykonano kontroli mobile | Build nie zastępuje przeglądarki. Udostępnij działający podgląd i narzędzie przeglądarkowe lub wykonaj tę kontrolę ręcznie. |

## Polecenia diagnostyczne

Z lokalnej kopii kolekcji:

```bash
bash install.sh --help
bash install.sh --project /sciezka/do/projektu --status
bash install.sh --project /sciezka/do/projektu --dry-run
python3 scripts/validate_repo.py
```

Status i dry-run nie służą do zatwierdzania lokalnych zmian jako nowego stanu bazowego. Nie usuwaj manifestu tylko po to, aby obejść zgłoszoną kolizję.

Jeśli awaria uniemożliwiła także rollback, komunikat wskaże zachowany katalog roboczy z kopią zapasową. Zachowaj go i rozstrzygnij stan plików przed ponowną operacją; nie usuwaj takiego katalogu jako rutynowych plików tymczasowych.

Przy zgłoszeniu problemu podaj system, wersję Pythona, użyte polecenie, wersję kolekcji i komunikat błędu. Dla problemów strony dodaj wersję Node/Astro i kroki odtworzenia. Usuń sekrety i prywatne dane z logów.
