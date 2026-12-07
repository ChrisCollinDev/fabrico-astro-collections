# Instalacja, aktualizacja i usuwanie

[Dokumentacja](README.md) · [Pierwsze zadanie](getting-started.md)

## Wymagania

- Python 3.10+ dla instalatora.
- Bash na macOS lub Linuksie dla `install.sh`.
- `curl` do instalacji z GitHuba.
- Node 22.23.4+ i npm dopiero wtedy, gdy budujesz dołączony starter Astro. W istniejącym projekcie obowiązują jego zadeklarowane wymagania.

Instalator nie wymaga `sudo`, nie instaluje zależności npm i nie zmienia konfiguracji powłoki.

## Z lokalnego ZIP lub checkoutu

W katalogu kolekcji:

```bash
bash install.sh --target both --project /sciezka/do/projektu
```

Możesz też wywołać instalator pełną ścieżką z katalogu docelowego:

```bash
bash /sciezka/do/fabrico-astro-collections/install.sh --project .
```

Bez `--target` używane jest `both`; bez `--project` lub `--global` używany jest bieżący katalog. Lokalny `install.sh` bez `--repo` i `--ref` korzysta z lokalnych plików i działa bez pobierania repozytorium.

## Z GitHuba: jedna komenda

Po opublikowaniu kolekcji pod podanym adresem:

```bash
curl -fsSL https://raw.githubusercontent.com/ChrisCollinDev/fabrico-astro-collections/main/install.sh | bash -s -- --target both --project .
```

Skrypt pobiera wskazane repo do katalogu tymczasowego, sprawdza strukturę pakietu i uruchamia instalator. Polecenie wykonuje kod z podanego źródła. Jeżeli chcesz go najpierw przejrzeć, pobierz ZIP lub sklonuj repo i uruchom lokalny wariant.

### Konkretne wydanie

Po utworzeniu tagu `v1.0.0`:

```bash
curl -fsSL https://raw.githubusercontent.com/ChrisCollinDev/fabrico-astro-collections/v1.0.0/install.sh | bash -s -- --ref v1.0.0 --target both --project .
```

Możesz wskazać tag, branch lub SHA commitu. Pinując wersję, ustaw ją zarówno w adresie `install.sh`, jak i w `--ref`.

### Fork lub inna nazwa repo

```bash
curl -fsSL https://raw.githubusercontent.com/TWOJ-LOGIN/TWOJE-REPO/main/install.sh | bash -s -- --repo TWOJ-LOGIN/TWOJE-REPO --ref main --project .
```

`--repo` i `--ref` to opcje wrappera Bash. Podanie którejkolwiek wymusza pobranie repo, także gdy uruchamiasz `install.sh` lokalnie. Nie są opcjami instalatora Python.

## Zakres i narzędzie

| Zakres | Codex | Claude Code |
| --- | --- | --- |
| `--project /projekt` | `/projekt/.agents/skills/astro-*` | `/projekt/.claude/skills/astro-*` |
| `--global` | `~/.agents/skills/astro-*` | `~/.claude/skills/astro-*` |

Przykłady:

```bash
bash install.sh --target codex --project /sciezka/do/projektu
bash install.sh --target claude --global
bash install.sh --target both --project /sciezka/do/projektu --dry-run
```

`--global` i `--project` są rozłączne. Instalator przenosi wszystkie siedem skilli wraz z ich zasobami. Kopiowanie samych `SKILL.md` pozbawia kolekcję szablonów i skryptów.

## Status, aktualizacja i odinstalowanie

W poniższych poleceniach lokalna kopia kolekcji jest źródłem wersji:

```bash
bash install.sh --project /sciezka/do/projektu --status
bash install.sh --project /sciezka/do/projektu --update --dry-run
bash install.sh --project /sciezka/do/projektu --update
bash install.sh --project /sciezka/do/projektu --uninstall
```

Przed aktualizacją pobierz nowe wydanie lub użyj wrappera z `--ref`. Zwykłe uruchomienie instalacji ponownie dla tych samych plików jest idempotentne. `--update` wymaga istniejącej zarządzanej instalacji. Odinstalowanie bez manifestu nie przejmuje ani nie kasuje ręcznie skopiowanych skilli.

Manifesty własności znajdują się obok katalogów skilli: `.agents/.fabrico-astro-collections.json` i `.claude/.fabrico-astro-collections.json`. Zawierają informacje potrzebne do sprawdzania zainstalowanych plików. Nie edytuj ich ręcznie.

`--status` kończy się kodem `0` dla prawidłowego odczytu stanu, także gdy kolekcja nie jest zainstalowana lub źródło zawiera inną wersję. Kolizje i naruszenie stanu zarządzanych plików zwracają kod `2`; nie należy utożsamiać zwykłego komunikatu „update available” z błędem.

### Lokalne zmiany i kolizje

Dodanie, usunięcie lub zmiana pliku wewnątrz zarządzanego skilla blokuje aktualizację i odinstalowanie. Zachowaj swoje zmiany poza instalacją lub przenieś je do własnego forka, a następnie przywróć pliki zarządzanej wersji. Instalator nie oferuje `--force`.

Istniejący skill o tej samej nazwie bez zgodnego manifestu jest kolizją. Nie zostaje automatycznie przejęty. Dotyczy to również wcześniejszego ręcznego kopiowania i użycia prostego `install_pack.py` dołączonego do głównego skilla. Ten skrypt służy eksportowi; do zarządzanego cyklu życia kolekcji używaj instalatora w korzeniu repo.

Instalator nie zmienia `AGENTS.md`, `CLAUDE.md`, `.mcp.json`, uprawnień agenta ani plików aplikacji. Przy wyborze `both` sprawdza oba cele przed rozpoczęciem zapisu.

## Windows i bezpośredni Python

Z katalogu rozpakowanej kolekcji:

```powershell
python scripts/install.py --target both --project C:\projekty\moja-aplikacja
```

Python domyślnie szuka źródła względem własnego pliku. Opcja `--source` pozwala wskazać katalog zawierający `collection.json` i `skills/`. W PowerShell używaj tego wariantu zamiast składni `curl | bash`.

Lokalizacje skilli opisują dokumentacje [Codexa](https://developers.openai.com/codex/skills) i [Claude Code](https://code.claude.com/docs/en/skills). Reguły organizacji lub konkretnej wersji narzędzia mogą dodatkowo ograniczać ich użycie.
