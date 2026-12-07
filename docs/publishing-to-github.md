# Publikacja na GitHub

[Dokumentacja](README.md) · [Instalacja](installation.md)

## Co jest przygotowane

Domyślne repo w dokumentacji i bootstrapie to **`ChrisCollinDev/fabrico-astro-collections`**, gałąź **`main`**. ZIP zawiera pliki repozytorium, bez historii `.git` i bez zainstalowanych zależności.

Publikacja tego ZIP-a jako pojedynczego pliku w repo nie wystarczy do działania instalacji. **Rozpakuj paczkę i umieść jej zawartość w korzeniu repozytorium.** `install.sh`, `collection.json`, `README.md` i `skills/` powinny znajdować się bez dodatkowego poziomu katalogu.

## Utworzenie repozytorium

1. Utwórz na GitHub puste publiczne repo `fabrico-astro-collections` na koncie `ChrisCollinDev`.
2. Nie dodawaj przez kreator drugiego README ani licencji — oba pliki są w paczce.
3. Rozpakuj ZIP i wejdź do katalogu kolekcji.
4. Opublikuj pliki przez GitHub CLI lub standardowy Git.

Przykład z już skonfigurowanym i zalogowanym GitHub CLI, który tworzy nowe repo:

```bash
git init -b main
git add .
git commit -m "Initial Astro skills collection"
gh repo create ChrisCollinDev/fabrico-astro-collections --public --source=. --remote=origin --push
```

Jeżeli utworzyłeś repo wcześniej w przeglądarce, zamiast ostatniej komendy użyj:

```bash
git remote add origin https://github.com/ChrisCollinDev/fabrico-astro-collections.git
git push -u origin main
```

Wybierz jedną z tych ścieżek; `gh repo create` nie służy do ponownego tworzenia istniejącego repo. Polecenia zakładają świeży lokalny katalog bez wcześniejszego repo Git.

## Sprawdź instalację publiczną

Po publikacji sprawdź, czy adres raw `install.sh` jest dostępny, a następnie uruchom instalację w nowym, pustym katalogu testowym:

```bash
mkdir astro-collection-install-check
cd astro-collection-install-check
curl -fsSL https://raw.githubusercontent.com/ChrisCollinDev/fabrico-astro-collections/main/install.sh | bash -s -- --target both --project .
```

Kontrola lokalnego instalatora przed publikacją nie dowodzi, że wybrana organizacja, repo i branch są już publicznie dostępne.

## Wydanie v1.0.0

Po pozytywnym CI:

```bash
git tag v1.0.0
git push origin v1.0.0
```

Dołączony workflow wydania reaguje na tagi `v*`: uruchamia sprawdzenia, weryfikuje zgodność tagu z `collection.json`, tworzy ZIP z sumą SHA-256 i przygotowuje **szkic GitHub Release**. Przejrzyj go i opublikuj w interfejsie GitHuba, kiedy jest gotowy. Przed utworzeniem tagu sprawdź uprawnienia GitHub Actions na koncie. Opis testów znajduje się w [testing.md](testing.md).

## Inna nazwa lub fork

Zmień `repository` w `collection.json`, domyślne źródło w `install.sh` oraz adresy w README i dokumentacji. Alternatywnie podawaj `--repo TWOJ-LOGIN/TWOJE-REPO` podczas instalacji. Samo przeniesienie kodu do nowego repo nie zmienia adresów zapisanych w instrukcjach.

## Pliki ukryte

Przy wysyłce przez przeglądarkę upewnij się, że trafił także katalog `.github/` i pliki konfiguracyjne zaczynające się od kropki. Użycie `git add .` z katalogu paczki jest mniej podatne na ich pominięcie.
