#!/usr/bin/env python3
"""Scaffold, install, check and build Astro in a disposable directory; verify publication gates.

Requires Node satisfying the starter's engines, npm and network access to npm.
Does not start a browser or publish anything. Temporary product data is a test fixture.
"""
from __future__ import annotations
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from repo_lib import ROOT


def run(command: list[str], cwd: Path, timeout: int = 600) -> None:
    print("+ " + " ".join(command), flush=True)
    environment = {**os.environ, "ASTRO_TELEMETRY_DISABLED": "1", "CI": "1"}
    subprocess.run(command, cwd=cwd, env=environment, check=True, timeout=timeout)


def main() -> int:
    npm = shutil.which("npm")
    if not npm:
        print("npm is required for the Astro starter smoke test", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="fabrico-astro-smoke-") as temporary:
        workspace = Path(temporary).resolve()
        brief = {
            "schemaVersion": 1, "name": "ClubFlow test fixture", "locale": "pl-PL",
            "stage": "prototype", "scope": "product-site",
            "audience": [{"id": "owner", "role": "Właściciel klubu", "organization": "Klub sportowy",
                          "jobs": ["Organizacja zajęć"], "pains": [], "objections": []}],
            "problem": "Strona techniczna używana do sprawdzenia kompilacji kolekcji.",
            "primaryCta": {"label": "Poznaj zakres", "href": "#funkcje"},
            "features": [{"id": "schedule", "name": "Grafik zajęć", "description": "Dane do sprawdzenia renderowania sekcji.",
                          "status": "available", "sourceIds": ["fixture-private"]}],
            "faq": [{"question": "Do czego służy ta strona?", "answer": "Do sprawdzenia działania startera w CI.",
                     "sourceIds": ["fixture-private"]}],
        }
        registry = {"schemaVersion": 1, "sources": [{"id": "fixture-private", "label": "CI fixture",
                     "locator": "PRIVATE_SMOKE_LOCATOR_DO_NOT_RENDER", "verifiedAt": "2026-11-11"}], "claims": []}
        (workspace / "brief.json").write_text(json.dumps(brief, ensure_ascii=False), encoding="utf-8")
        (workspace / "claims.json").write_text(json.dumps(registry), encoding="utf-8")
        project = workspace / "site"
        run([sys.executable, str(ROOT / "skills/astro-build/scripts/scaffold.py"), "--target", str(project),
             "--brief", str(workspace / "brief.json"), "--site", "https://ci.example.com"], ROOT)
        site_config_path = project / "src/data/site.json"
        site_config = json.loads(site_config_path.read_text(encoding="utf-8"))
        if site_config["indexable"] is not False:
            raise ValueError("New projects must default to non-indexable previews")
        # Exercise the sitemap publication boundary in this disposable fixture.
        site_config["indexable"] = True
        site_config_path.write_text(json.dumps(site_config, ensure_ascii=False), encoding="utf-8")
        blog = project / "src/content/blog"
        help_content = project / "src/content/help"
        (blog / "published-check.md").write_text('''---
kind: article
locale: pl-PL
title: "Sprawdzenie artykułu"
description: "Materiał kontrolny dla procesu budowania."
draft: false
publishedAt: "2026-01-01"
sourceIds: [fixture-private]
---

## Przygotowanie

To materiał techniczny używany wyłącznie w procesie testowym.

### Weryfikacja kroku

Sprawdź widoczność nagłówka i prowadzącą do niego kotwicę.

## Wynik

Wróć do [strony głównej](/).
''', encoding="utf-8")
        (help_content / "published-guide.md").write_text('''---
kind: guide
locale: pl-PL
title: "Kontrola instrukcji"
description: "Instrukcja techniczna do sprawdzenia layoutu."
draft: false
publishedAt: "2026-01-01"
productVersion: "fixture-1"
lastVerifiedVersion: "fixture-1"
reviewedAt: "2026-11-11"
sourceIds: [fixture-private]
---

## Przygotowanie

Otwórz [indeks pomocy](/help/).

## Wynik

Ta instrukcja jest elementem automatycznego sprawdzenia kompilacji.
''', encoding="utf-8")
        (blog / "future-check.md").write_text('''---
kind: article
locale: pl-PL
title: "FUTURE_SMOKE_ENTRY_DO_NOT_PUBLISH"
description: "Materiał zaplanowany na odległą przyszłość."
draft: false
publishedAt: "2999-01-01"
---

## Przyszły materiał

Nie powinien znaleźć się w publicznym wyniku.
''', encoding="utf-8")
        for template in sorted((ROOT / "skills/astro-editorial/assets").glob("*.template.md")):
            shutil.copyfile(template, blog / ("draft-" + template.name))
        run([npm, "ci", "--no-audit", "--no-fund"], project)
        run([npm, "run", "check"], project)
        run([npm, "run", "build"], project)
        dist = project / "dist"
        if not (dist / "sitemap-index.xml").is_file():
            raise ValueError("Sitemap was not generated for the indexable test fixture")
        for relative in ["blog/published-check/index.html", "help/published-guide/index.html"]:
            if not (dist / relative).is_file():
                raise ValueError(f"Published content route missing: {relative}")
        for file in dist.rglob("*"):
            if file.is_file() and file.suffix in {".html", ".xml", ".json"}:
                rendered = file.read_text(encoding="utf-8")
                for forbidden in ["FUTURE_SMOKE_ENTRY_DO_NOT_PUBLISH", "PRIVATE_SMOKE_LOCATOR_DO_NOT_RENDER", "WYMAGA_UZUPELNIENIA"]:
                    if forbidden in rendered:
                        raise ValueError(f"Publication/private-data leak in {file.relative_to(dist)}: {forbidden}")
        for relative in ["blog/future-check", "blog/example-draft", "help/example-draft"]:
            if (dist / relative).exists():
                raise ValueError(f"Unpublished route exists: {relative}")
        article_html = (dist / "blog/published-check/index.html").read_text(encoding="utf-8")
        if 'href="#przygotowanie"' not in article_html or 'id="przygotowanie"' not in article_html:
            raise ValueError("Article TOC does not link to its generated heading")
        run([sys.executable, str(ROOT / "skills/astro-site-qa/scripts/audit_site.py"), str(dist),
             "--site", "https://ci.example.com", "--preview"], ROOT)
        print("PASS: scaffold, 6 draft content templates, Astro check/build, published routes, TOC and publication boundaries. Browser not tested.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
        print(f"Starter smoke test failed: {error}", file=sys.stderr)
        raise SystemExit(1)
