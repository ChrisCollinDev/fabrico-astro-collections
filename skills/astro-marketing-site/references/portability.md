# Codex and Claude Code portability

The portable format is seven self-contained skill directories with `SKILL.md`, `references/`, optional `assets/` and `scripts/`. The frontmatter uses only `name` and `description`; Codex UI metadata lives separately in `agents/openai.yaml`. No vendor-specific agent SDK, external MCP service, paid plugin, private data or global permission grant is required by the instructions.

## Install the entire local pack

Run the included script from an existing local copy of this skill, with all seven source skills present beside it (directory names can differ; exact frontmatter names are used):

```bash
python3 /absolute/path/to/astro-marketing-site/scripts/install_pack.py --source /absolute/path/to/skills-parent --project /absolute/path/to/your-project --target both --dry-run
python3 /absolute/path/to/astro-marketing-site/scripts/install_pack.py --source /absolute/path/to/skills-parent --project /absolute/path/to/your-project --target both
```

Use `--target codex` or `--target claude` for one tool. Omit `--source` when the script already lives in the installed source tree. The script refuses to overwrite existing destination skills, modifies no project instructions or global configuration, and requires Python 3.10+ (3.12 tested).

| Agent | Project location created | Invocation |
| --- | --- | --- |
| Codex | `.agents/skills/<name>/SKILL.md` | `$astro-marketing-site` followed by the task |
| Claude Code | `.claude/skills/<name>/SKILL.md` | `/astro-marketing-site` followed by the task, or a natural-language skill request |

Account-installed ChatGPT skills are a separate installation surface from project-local files on the user's computer. Do not say that an account installation also installed the pack on their Mac or in Claude Code. To transfer across machines, obtain the complete source folders through the skill directory's supported export/download flow, then use the local script or copy all seven folders to the appropriate project directory. Do not copy only SKILL.md; references, scripts and assets are required.

Official documentation checked 2026-11-11:

- https://developers.openai.com/codex/skills (redirects to https://learn.chatgpt.com/docs/build-skills) — repository/user skill discovery.
- https://code.claude.com/docs/en/skills — project and personal locations and invocation.

Recheck these official docs when installation behavior differs. Existing organizational restrictions and project instructions remain authoritative.

## Example requests

### Short request, agent resolves missing material facts

```text
Użyj astro-marketing-site. Stwórz landing page aplikacji do zarządzania klubem sportowym w Astro, po polsku. Wczytaj funkcje z dokumentacji tego repozytorium. Dobierz strukturę, styl i moduły. Zaimplementuj stronę oraz sprawdź mobile i linki.
```

### Complete product site

```text
Użyj astro-marketing-site. Zbuduj serwis produktowy mojej aplikacji: homepage, funkcje, zastosowania, cennik z podanych danych, blog, bazę pomocy i porównania. Użyj prawdziwych danych z repozytorium i moich plików. Brakujące materiały zostaw jako draft. Pokaż demo produktu, spisy treści, powiązane artykuły, FAQ i moje filmy YouTube. Zakończ działającym buildem i sprawdzeniem interakcji.
```

### Expansion or repair

```text
Użyj astro-editorial. Dodaj do istniejącego serwisu Astro bazę wiedzy z wyszukiwaniem, kategoriami, spisem treści, instrukcjami i tutorialami. Zachowaj identyfikację oraz istniejące URL.
```

```text
Użyj astro-comparisons. Przygotuj porównanie mojego produktu z wskazanym konkurentem na podstawie jego oficjalnych stron i naszych danych. Pokaż źródła, datę, limity i warunki cenowe. Nie zamieniaj niewiadomych w czerwone krzyżyki.
```

```text
Użyj astro-site-qa. Sprawdź obecną stronę: wygląd mobile/desktop, linki, CTA, wyszukiwanie, FAQ, metadane, publikację szkiców i zgodność twierdzeń. Napraw konkretne problemy i podaj rzeczywiście wykonane sprawdzenia.
```
