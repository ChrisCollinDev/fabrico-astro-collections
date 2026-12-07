#!/usr/bin/env python3
"""Create a new Astro site from validated JSON. Never overwrite or install."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import urlsplit

MAX_BYTES = 512_000
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def text(value: object, field: str, maximum: int = 1500) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise ValueError(f"{field}: expected a nonempty string up to {maximum} characters")
    if any(ord(c) < 32 and c not in "\n\t" for c in value):
        raise ValueError(f"{field}: control characters are not allowed")
    return value.strip()


def ids(value: object, field: str) -> list[str]:
    if not isinstance(value, list) or len(value) > 100:
        raise ValueError(f"{field}: expected at most 100 source IDs")
    return [text(item, field, 200) for item in value]


def href(value: object, field: str) -> str:
    value = text(value, field, 2000)
    if any(c.isspace() for c in value) or "\\" in value:
        raise ValueError(f"{field}: whitespace and backslashes are not allowed in URLs")
    if re.fullmatch(r"#[A-Za-z][\w-]*", value):
        return value
    if value.startswith("/") and not value.startswith("//"):
        return value
    parsed = urlsplit(value)
    if parsed.scheme not in {"https", "http", "mailto", "tel"} or parsed.username or parsed.password:
        raise ValueError(f"{field}: unsupported or credential-bearing URL")
    if parsed.scheme in {"https", "http"} and not parsed.hostname:
        raise ValueError(f"{field}: missing hostname")
    if parsed.scheme in {"mailto", "tel"} and not parsed.path:
        raise ValueError(f"{field}: missing recipient or telephone")
    return value


def cta(value: object, field: str) -> dict[str, str]:
    if not isinstance(value, dict):
        raise ValueError(f"{field}: expected label/href object")
    return {"label": text(value.get("label"), f"{field}.label", 100), "href": href(value.get("href"), f"{field}.href")}


def audience_label(value: object) -> str:
    """Project v1 audience records into a display label; retain records in the brief."""
    if isinstance(value, str):  # Legacy minimal briefs remain supported.
        return text(value, "audience", 1000)
    if not isinstance(value, list) or len(value) > 30:
        raise ValueError("audience: expected an array of audience records (or a legacy string)")
    labels = []
    for i, item in enumerate(value):
        if not isinstance(item, dict):
            raise ValueError(f"audience[{i}]: expected an object")
        for key in ["jobs", "pains", "objections"]:
            if key in item:
                ids(item[key], f"audience[{i}].{key}")
        role = text(item["role"], f"audience[{i}].role", 300) if item.get("role") else ""
        organization = text(item["organization"], f"audience[{i}].organization", 300) if item.get("organization") else ""
        label = role or organization
        if label and label not in labels:
            labels.append(label)
    return " · ".join(labels[:3])


def origin(value: str) -> str:
    value = href(value, "site")
    parsed = urlsplit(value)
    if parsed.scheme not in {"https", "http"} or not parsed.hostname or parsed.path not in {"", "/"} or parsed.query or parsed.fragment:
        raise ValueError("site: use a complete canonical origin, without a path, query or fragment")
    if parsed.scheme == "http" and parsed.hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise ValueError("site: use HTTPS except for localhost development")
    _ = parsed.port  # Raises for malformed port numbers.
    return f"{parsed.scheme}://{parsed.netloc}"


def target_path(value: str) -> Path:
    supplied = Path(value).expanduser()
    if ".." in supplied.parts:
        raise ValueError("target: parent traversal is not allowed")
    absolute = Path(os.path.abspath(supplied))
    if absolute == Path(absolute.anchor):
        raise ValueError("target: filesystem root is not allowed")
    for part in [absolute, *absolute.parents]:
        if part.is_symlink():
            raise ValueError("target: symlink paths are not allowed")
    if os.path.lexists(absolute):
        raise ValueError("target already exists; use a new directory or integrate selected files manually")
    return absolute


def normalize(brief: dict, site_url: str) -> dict:
    if brief.get("schemaVersion", 1) != 1:
        raise ValueError("schemaVersion: unsupported site-plan version")
    name = text(brief.get("name"), "name", 120)
    locale = brief.get("locale", "pl-PL")
    if not isinstance(locale, str) or not re.fullmatch(r"(?:pl|en)(?:-[A-Z]{2})?", locale):
        raise ValueError("locale: the starter supports Polish/English UI; translate the UI for other locales")
    english = locale.startswith("en")
    audience = audience_label(brief.get("audience", []))
    problem = text(brief.get("problem"), "problem", 2000)
    features_in = brief.get("features", [])
    if not isinstance(features_in, list) or len(features_in) > 64:
        raise ValueError("features: expected at most 64 records")
    features = []
    used = {"main", "funkcje", "faq-heading", "cta-heading"}
    for i, item in enumerate(features_in):
        if not isinstance(item, dict):
            raise ValueError(f"features[{i}]: expected an object")
        fid = text(item.get("id"), f"features[{i}].id", 80)
        if not SLUG.fullmatch(fid) or fid in used:
            raise ValueError(f"features[{i}].id: expected a unique non-reserved lowercase slug")
        used.add(fid)
        status = item.get("status", "unknown")
        if status not in {"available", "beta", "planned", "unknown"}:
            raise ValueError(f"features[{i}].status: unsupported status")
        features.append({"id": fid, "name": text(item.get("name"), f"features[{i}].name", 160),
                         "description": text(item.get("description"), f"features[{i}].description"),
                         "status": status, "sourceIds": ids(item.get("sourceIds", []), f"features[{i}].sourceIds")})
    faq_in = brief.get("faq", [])
    if not isinstance(faq_in, list) or len(faq_in) > 30:
        raise ValueError("faq: expected at most 30 records")
    faq = []
    for i, item in enumerate(faq_in):
        if not isinstance(item, dict):
            raise ValueError(f"faq[{i}]: expected an object")
        faq.append({"question": text(item.get("question"), f"faq[{i}].question", 300),
                    "answer": text(item.get("answer"), f"faq[{i}].answer", 3000),
                    "sourceIds": ids(item.get("sourceIds", []), f"faq[{i}].sourceIds")})
    video = brief.get("video")
    if video is not None:
        if not isinstance(video, dict) or not isinstance(video.get("youtubeId"), str) or not re.fullmatch(r"[A-Za-z0-9_-]{11}", video["youtubeId"]):
            raise ValueError("video: provide a verified 11-character youtubeId or omit video")
        video = {"youtubeId": video["youtubeId"], "title": text(video.get("title"), "video.title", 300), **({"description": text(video["description"], "video.description", 1500)} if video.get("description") else {})}
    fallback = {"label": "Explore features" if english else "Poznaj zakres", "href": "#funkcje"}
    primary_input = brief.get("primaryCta")
    if primary_input is None or (isinstance(primary_input, dict) and (not primary_input.get("label") or not primary_input.get("href"))):
        primary_input = fallback
    primary = cta(primary_input, "primaryCta")
    secondary_input = brief.get("secondaryCta")
    if isinstance(secondary_input, dict) and secondary_input.get("status") in {"planned", "draft", "planned-local-anchor", "plan-only"}:
        secondary_input = None
    if isinstance(secondary_input, dict) and (not secondary_input.get("label") or not secondary_input.get("href")):
        secondary_input = None
    secondary = cta(secondary_input, "secondaryCta") if secondary_input is not None else None
    stage = brief.get("stage") or "unknown"
    if stage not in {"idea", "prototype", "beta", "live", "unknown"}:
        raise ValueError("stage: expected idea, prototype, beta, live or unknown")
    rendered_ids = {"main", "funkcje", "cta-heading"} | {f["id"] for f in features if f["status"] in {"available", "beta"} and f["sourceIds"]}
    if any(item["sourceIds"] for item in faq):
        rendered_ids.add("faq-heading")
    for action in [primary, secondary]:
        if action:
            parsed_action = urlsplit(action["href"])
            if not parsed_action.netloc and parsed_action.path in {"", "/"} and parsed_action.fragment and parsed_action.fragment not in rendered_ids:
                raise ValueError("CTA anchor has no rendered section in this starter")
    return {
        "name": name, "url": site_url, "locale": locale, "indexable": False,
        "stage": stage,
        "eyebrow": text(brief.get("eyebrow") or audience or name, "eyebrow", 1000),
        "headline": text(brief.get("headline", name), "headline", 300),
        "description": text(brief.get("description", problem), "description", 2000),
        "audience": audience, "primaryCta": primary, "secondaryCta": secondary,
        "features": features, "faq": faq, "video": video, "ogImage": None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True)
    parser.add_argument("--brief", required=True)
    parser.add_argument("--site", default="https://example.invalid")
    args = parser.parse_args()
    destination = target_path(args.target)
    source = Path(__file__).resolve().parent.parent / "assets" / "starter"
    brief_path = Path(args.brief).expanduser()
    if brief_path.stat().st_size > MAX_BYTES:
        raise ValueError("brief: exceeds 512 KB")
    brief = json.loads(brief_path.read_text(encoding="utf-8"))
    if not isinstance(brief, dict):
        raise ValueError("brief: expected a JSON object")
    data = normalize(brief, origin(args.site))
    if not source.is_dir() or any(p.is_symlink() for p in source.rglob("*")):
        raise ValueError("starter source is missing or contains symlinks")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.mkdir(exist_ok=False)
    try:
        shutil.copytree(source, destination, dirs_exist_ok=True, ignore=shutil.ignore_patterns("node_modules", "dist", ".astro", "__pycache__"))
        (destination / "src/data/site.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        plan = destination / "site-plan"
        plan.mkdir(exist_ok=True)
        registry_path = brief_path.parent / "claims.json"
        if registry_path.is_file():
            if registry_path.stat().st_size > MAX_BYTES:
                raise ValueError("claims.json: exceeds 512 KB")
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            if not isinstance(registry, dict) or registry.get("schemaVersion") != 1 or not isinstance(registry.get("sources"), list) or not isinstance(registry.get("claims"), list):
                raise ValueError("claims.json: expected the v1 source/claim registry")
            (plan / "claims.json").write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (plan / "brief.json").write_text(json.dumps(brief, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        cta_note = "- The brief's primary CTA is unresolved; the prototype uses honest navigation to #funkcje, not a purchase/signup promise.\n" if brief.get("primaryCta") != data["primaryCta"] else ""
        (plan / "qa.md").write_text("# Verification\n\nStatus: pending.\n\n- Install exact dependencies and run check/build.\n- Adapt product copy, original design and real assets.\n- Verify mobile/desktop, links, search, FAQ, article TOC and draft exclusion.\n- Keep indexable=false until product facts, domain and release content are ready.\n" + cta_note, encoding="utf-8")
    except Exception:
        shutil.rmtree(destination)
        raise
    print(f"Created {destination}; no packages installed and nothing published.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"Scaffold refused: {exc}", file=sys.stderr)
        sys.exit(2)
