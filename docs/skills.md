# Katalog skilli

[Dokumentacja](README.md) · [Architektura](architecture.md)

## Główny skill

**[astro-marketing-site](../skills/astro-marketing-site/SKILL.md)** rozpoznaje zakres, czyta dokumentację produktu i uruchamia właściwe etapy. To standardowe wejście dla nowego zadania. Korzysta z [biblioteki wzorców](../skills/astro-marketing-site/references/pattern-library.md); w razie brakującego specjalisty ma ograniczony [workflow zastępczy](../skills/astro-marketing-site/references/fallback-workflow.md).

## Specjaliści

| Skill | Kiedy użyć samodzielnie | Główny wynik |
| --- | --- | --- |
| [astro-site-strategy](../skills/astro-site-strategy/SKILL.md) | Planowanie serwisu, pozycjonowania i architektury | `brief.json`, `sitemap.json`, `claims.json`, `content-plan.json` |
| [astro-visual-design](../skills/astro-visual-design/SKILL.md) | Projekt lub poprawa jakości wizualnej | `design.json`, tokeny i reprezentatywne kompozycje |
| [astro-editorial](../skills/astro-editorial/SKILL.md) | Blog, pomoc, poradniki i zasoby | Modele, układy i treść z kontrolą publikacji |
| [astro-comparisons](../skills/astro-comparisons/SKILL.md) | Porównania i alternatywy | Kryteria, źródła, dane porównawcze i strony decyzji |
| [astro-build](../skills/astro-build/SKILL.md) | Implementacja planu lub rozbudowa Astro | Kod, interakcje, zależności i build |
| [astro-site-qa](../skills/astro-site-qa/SKILL.md) | Przegląd i naprawy istniejącego serwisu | Wyniki audytu i `qa.md` |

## Zasoby, które warto znać

- [Kontrakt site-plan v1](../skills/astro-site-strategy/references/artifact-contract.md)
- [Szablony i schema treści](../skills/astro-editorial/assets)
- [Model danych porównań](../skills/astro-comparisons/references/data-contract.md)
- [Starter Astro i jego użycie](../skills/astro-build/references/starter.md)
- [Procedura weryfikacji](../skills/astro-site-qa/references/verification.md)

`SKILL.md` opisuje sposób pracy agenta. `references/` zawiera szczegóły czytane w razie potrzeby. `assets/` to szablony i materiały wyjściowe. `scripts/` realizuje powtarzalne operacje. `agents/openai.yaml` zawiera metadane interfejsu Codexa.

Nie ma obowiązku ładowania całej kolekcji do kontekstu naraz. Specjalistę wybiera się po nazwie w frontmatter; odczyt jego instrukcji działa również wtedy, gdy narzędzie nie ma osobnego API wywoływania skilli.
