# Szybki start

[Dokumentacja](README.md) · [Instalacja szczegółowa](installation.md)

## 1. Wybierz projekt docelowy

Kolekcja to narzędzia dla agenta. Strona ma powstać w Twoim projekcie aplikacji lub osobnym repo witryny marketingowej.

Po rozpakowaniu ZIP uruchom z katalogu kolekcji:

```bash
bash install.sh --target both --project /sciezka/do/projektu
```

Zamień ścieżkę na istniejący katalog projektu. W ścieżkach ze spacjami użyj cudzysłowów. Instalacja skilli wymaga Python 3.10+, ale nie uruchamia npm i nie buduje jeszcze strony.

## 2. Dostarcz fakty o produkcie

Wystarczy istniejąca dokumentacja plus krótkie polecenie. Przy bardziej złożonej stronie skopiuj [SITE.template.md](../SITE.template.md) jako `SITE.md` do projektu i uzupełnij:

- kto kupuje produkt i jaki problem rozwiązuje;
- co rzeczywiście działa, a co jest planem;
- dokąd prowadzi główne CTA;
- jakie materiały można opublikować;
- czy chodzi o landing, cały serwis czy rozbudowę.

Nie musisz wypełniać wszystkich rubryk. Nazwij niewiadome; agent może pominąć moduł lub zostawić treść jako szkic.

## 3. Uruchom główny skill

W Codexie:

```text
$astro-marketing-site
Przeczytaj SITE.md i dokumentację produktu. Zbuduj opisaną stronę w Astro.
Zachowaj wskazany zakres, zaimplementuj interakcje i sprawdź wynik.
```

W Claude Code:

```text
/astro-marketing-site Przeczytaj SITE.md i dokumentację produktu. Zbuduj opisaną stronę w Astro i sprawdź wynik.
```

Jeśli agent nie widzi skilla, sprawdź właściwy katalog projektu i instrukcję [rozwiązywania problemów](troubleshooting.md).

## 4. Oceń konkretny wynik

Oczekiwany rezultat implementacji to kod strony, plan w `site-plan/`, działające polecenia uruchomienia oraz raport `site-plan/qa.md`. Plan sam w sobie nie kończy zadania implementacyjnego.

Sprawdź szczególnie: czy obietnica pasuje do odbiorcy, czy pokazany produkt odpowiada rzeczywistości, czy CTA prowadzi do właściwego miejsca i czy telefon nie psuje układu. Sam udany build nie potwierdza tych rzeczy.

Publikacja, podłączenie produkcyjnego formularza i włączenie indeksowania wymagają rzeczywistych danych oraz zakresu zgodnego z Twoim poleceniem. Agent nie powinien traktować wygenerowania strony jako automatycznego zezwolenia na wysyłkę czy deployment.
