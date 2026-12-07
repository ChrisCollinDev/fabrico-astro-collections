# Zgłaszanie problemów

Obsługiwana jest bieżąca wersja kolekcji. Zgłaszając problem, podaj wersję z `collection.json`, system, polecenie i minimalny przykład w pustym katalogu testowym. Usuń tokeny, dane osobowe i prywatne treści produktu.

Jeśli repozytorium ma włączone prywatne zgłoszenia GitHub Security Advisories, użyj opcji **Security → Report a vulnerability**. Jeśli nie, skontaktuj się z właścicielem repozytorium przez jego publicznie wskazany kanał; nie publikuj sekretów ani gotowego exploita w zwykłym issue.

Instalator rozpoznaje posiadane pliki przez manifest i hashe, blokuje kolizje oraz lokalne modyfikacje. Nie jest izolowanym środowiskiem wykonywania niezaufanego kodu. Polecenie pobierające instalator z GitHub uruchamia kod wskazanego repozytorium. Dla odtwarzalności można wskazać tag lub pełny commit; w takim przypadku zarówno adres `install.sh`, jak i `--ref` powinny wskazywać tę samą rewizję.

Skille są instrukcjami dla agenta. Nie zwiększają jego uprawnień i nie zastępują ograniczeń projektu, dostępu do kont ani kontroli publikacji.
