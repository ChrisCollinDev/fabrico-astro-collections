# Fabrico Astro Collections

![Fabrico Astro Collections — strategy, design, content, Astro, QA](assets/banner.svg)

**Od krótkiego briefu do strony produktowej w Astro — siedem skilli dla Codexa i Claude Code.**

Landing page, strony funkcji, blog, baza wiedzy, tutoriale i porównania konkurencji. Główny skill dobiera potrzebne moduły, planuje strukturę, prowadzi implementację i wymaga sprawdzenia wyniku. Zestaw zawiera starter Astro, modele treści, szablony, bibliotekę wzorców i narzędzia kontroli jakości.

[English](README.en.md) · [Dokumentacja](docs/README.md) · [Przykłady](examples/README.md) · [Licencja MIT](LICENSE)

## Instalacja jedną komendą

Uruchom w katalogu projektu:

```bash
curl -fsSL https://raw.githubusercontent.com/ChrisCollinDev/fabrico-astro-collections/main/install.sh | bash -s -- --target both --project .
```

Jeśli masz ZIP, możesz też uruchomić instalator lokalnie. W katalogu rozpakowanej paczki:

```bash
bash install.sh --target both --project /sciezka/do/twojego-projektu
```

Wymagania instalacji: **Python 3.10+**. Instalator Bash działa na macOS i Linuksie; wariant pobierający repo wymaga `curl`. Na Windows można użyć bezpośrednio `python scripts/install.py`. Node nie jest potrzebny do samej instalacji skilli.

| Wariant | Opcja | Katalog docelowy |
| --- | --- | --- |
| Codex | `--target codex` | `.agents/skills/` w projekcie |
| Claude Code | `--target claude` | `.claude/skills/` w projekcie |
| Oba narzędzia | `--target both` | Oba powyższe katalogi |
| Wszystkie projekty użytkownika | `--global` zamiast `--project` | `~/.agents/skills/` i/lub `~/.claude/skills/` |

Domyślnie instalator wybiera oba narzędzia i bieżący katalog projektu. Zapisuje własny manifest; nie nadpisuje obcych skilli ani instrukcji projektu. [Pełna instrukcja instalacji, aktualizacji i usuwania](docs/installation.md).

## Pierwsze polecenie

W Codexie:

```text
$astro-marketing-site

Stwórz w Astro landing page aplikacji do zarządzania klubem sportowym.
Wczytaj funkcje i informacje o produkcie z dokumentacji tego projektu.
Dobierz strukturę, styl i moduły. Zaimplementuj stronę po polsku.
Sprawdź build, linki, widok mobilny i najważniejsze interakcje.
```

W Claude Code użyj **`/astro-marketing-site`** z takim samym opisem zadania. Możesz też wskazać [SITE.template.md](SITE.template.md) lub jeden z [gotowych briefów](examples/README.md).

Agent ma zapytać o brakujące informacje, gdy zmieniają produkt, odbiorcę lub rzeczywisty cel CTA. Nie powinien wymyślać cen, klientów, wyników ani dostępnych funkcji.

## Co zawiera kolekcja

| Skill | Zadanie |
| --- | --- |
| [astro-marketing-site](skills/astro-marketing-site/SKILL.md) | Główne wejście: zakres, dobór etapów, wdrożenie i weryfikacja. |
| [astro-site-strategy](skills/astro-site-strategy/SKILL.md) | Odbiorcy, pozycjonowanie, CTA, mapa stron, priorytety i rejestr faktów. |
| [astro-visual-design](skills/astro-visual-design/SKILL.md) | Oryginalny kierunek wizualny, typografia, tokeny, kompozycje i responsywność. |
| [astro-editorial](skills/astro-editorial/SKILL.md) | Blog, pomoc, poradniki, spisy treści, FAQ, YouTube, słownik i zasoby. |
| [astro-comparisons](skills/astro-comparisons/SKILL.md) | Porównania, alternatywy, kryteria, źródła, warunki cenowe i migracja. |
| [astro-build](skills/astro-build/SKILL.md) | Kod Astro, komponenty, kolekcje treści, routing i build. |
| [astro-site-qa](skills/astro-site-qa/SKILL.md) | Audyt HTML, treści i linków oraz kontrola wyglądu i interakcji. |

Nie trzeba wywoływać wszystkich skilli ręcznie. Główny skill czyta odpowiednich specjalistów zależnie od zadania. Pojedynczy landing nie uruchamia automatycznie produkcji kilkudziesięciu podstron.

## Trzy zakresy pracy

- **Landing:** jedna dopracowana strona z rzeczywistymi korzyściami, pokazaniem produktu i właściwym CTA.
- **Serwis produktu:** homepage, funkcje, zastosowania, cennik, blog, pomoc i uzasadnione porównania.
- **Rozbudowa:** dodanie wybranych modułów do istniejącej strony z zachowaniem jej adresów, komponentów i identyfikacji.

Jawne polecenie „tylko plan” lub „tylko audyt” ogranicza pracę do tego wyniku. Budowa publicznej strony nie oznacza budowy backendu aplikacji ani automatycznej publikacji.

## Wzorce i gotowy kod

Biblioteka opisuje wzorce z PostPlanify, Photo AI i wFirma: demonstracje produktu, funkcje, układy artykułów, pomoc, tutoriale, porównania, integracje, szablony, narzędzia, changelog i inne moduły. [Analiza i źródła](docs/reference-analysis.md).

Starter ma już layouty, nawigację, FAQ, wyszukiwanie zasobów, komponent YouTube, blog, pomoc, kolekcje treści i podstawy technicznego SEO. **Pozostałe moduły są wzorcami do implementacji dla danego produktu, nie gotowym katalogiem komponentów.** Zmiana nazwy w starterze nie kończy projektowania strony.

Przyjęte zasady:

- wspólne dane o funkcjach, cenach i źródłach;
- szkice i treści z przyszłą datą poza publicznymi trasami;
- osobne kompozycje dla marketingu, artykułu, pomocy i porównania;
- działające CTA, formularze i pozostałe interakcje;
- jawne ograniczenia danych i wykonanych testów;
- brak obietnic pozycji SEO, wzrostu konwersji lub certyfikacji dostępności na podstawie samego buildu.

## Utrzymanie instalacji

Polecenia poniżej uruchamiaj z lokalnej kopii kolekcji, wskazując projekt docelowy:

```bash
bash install.sh --project /sciezka/do/projektu --status
bash install.sh --project /sciezka/do/projektu --dry-run
bash install.sh --project /sciezka/do/projektu --update
bash install.sh --project /sciezka/do/projektu --uninstall
```

Aktualizacja i usuwanie dotyczą wyłącznie instalacji zarządzanej przez ten instalator. Lokalne zmiany w zainstalowanych skillach zatrzymują operację; instalator nie ma przełącznika wymuszającego ich utratę.

## Dla osób rozwijających kolekcję

Źródłem skilli jest katalog `skills/`. Pliki `AGENTS.md` i `CLAUDE.md` opisują pracę nad **tym repozytorium**; instalator nie przenosi ich do Twoich projektów. Kolekcja nie wymaga konkretnego MCP, płatnego pluginu ani zmiany globalnych uprawnień agenta.

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
python3 scripts/smoke_starter.py
python3 scripts/package_release.py --output dist
```

Smoke test startera wymaga Node **22.23.4+** zgodnie z jego `package.json`, npm i dostępu do rejestru pakietów. [Zakres sprawdzeń i ograniczenia](docs/testing.md).

## Dalsza dokumentacja

- [Szybki start](docs/getting-started.md)
- [Instalacja i cykl życia](docs/installation.md)
- [Przepływy pracy i przykłady poleceń](docs/workflows.md)
- [Katalog skilli](docs/skills.md)
- [Architektura i wspólny kontrakt danych](docs/architecture.md)
- [Rozszerzanie kolekcji](docs/extending.md)
- [Publikacja na GitHub](docs/publishing-to-github.md)
- [Rozwiązywanie problemów](docs/troubleshooting.md)

## Inspiracje i licencja

Sposób dystrybucji i dokumentowania kolekcji nawiązuje do [aiFabricoCom/fabrico-collections](https://github.com/aiFabricoCom/fabrico-collections). Struktura stron jest oparta na analizie publicznych wzorców, bez kopiowania tekstów i identyfikacji badanych serwisów.

[MIT](LICENSE). Zależności startera mają własne licencje.
