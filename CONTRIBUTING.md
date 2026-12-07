# Rozwijanie kolekcji

1. Zmień źródło w `skills/` albo odpowiedni kod repozytorium. Nie edytuj instalacji wygenerowanej w `.agents/skills` lub `.claude/skills` jako źródła wydania.
2. Dopisz dokumentację i przykład, jeśli zmienia się zachowanie użytkowe. Przy nowym skillu dodaj wpis w `collection.json` i odnośniki w katalogu skilli.
3. Uruchom walidację, testy instalatora i składnię Bash:

   ```bash
   python3 scripts/validate_repo.py
   python3 -m unittest discover -s tests -v
   bash -n install.sh
   ```

4. Przy zmianie startera, modelu treści lub szablonów uruchom `python3 scripts/smoke_starter.py`. Potrzebne są zgodny Node, npm i dostęp do rejestru npm.
5. Opisz rzeczywiście sprawdzone zachowanie i ograniczenia. Build nie zastępuje kontroli przeglądarkowej.
6. Zwiększ `version` w `collection.json` zgodnie z SemVer i uzupełnij [CHANGELOG.md](CHANGELOG.md).

Nie dodawaj prywatnych danych produktu, sekretów, `node_modules` ani generowanych stron. Rozszerzenie instalatora wymaga testów izolacji i zachowania istniejących plików użytkownika. Szczegóły architektury i publikacji są w [dokumentacji](docs/README.md).
