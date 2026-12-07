#!/usr/bin/env python3
"""Read-only static audit of generated HTML. Python 3, no third-party dependencies."""
from __future__ import annotations
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit


class Document(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.lang = ''
        self.ids: list[str] = []
        self.h1 = 0
        self.title_parts: list[str] = []
        self.in_title = False
        self.meta: dict[str, list[str]] = {}
        self.canonicals: list[str] = []
        self.refs: list[tuple[str, str]] = []
        self.images: list[dict] = []
        self.structured: list[str] = []
        self.in_json = False
        self.json_parts: list[str] = []
        self.headings: list[int] = []
        self.forms: list[dict] = []
        self.visible: list[str] = []
        self.hidden_depth = 0
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang') or ''
        if a.get('id'): self.ids.append(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag in ('h1','h2','h3','h4','h5','h6'): self.headings.append(int(tag[1]))
        if tag == 'title': self.in_title = True
        if tag == 'meta':
            key = (a.get('name') or a.get('property') or '').lower()
            if key: self.meta.setdefault(key, []).append(a.get('content') or '')
        if tag == 'link' and 'canonical' in (a.get('rel') or '').lower().split():
            self.canonicals.append(a.get('href') or '')
        if tag in ('a','link') and 'href' in a and not (tag == 'link' and 'canonical' in (a.get('rel') or '').split()):
            self.refs.append(('href', a.get('href') or ''))
        if tag in ('img','script','source','video','audio') and a.get('src'):
            self.refs.append(('src', a['src']))
        if tag == 'img': self.images.append(a)
        if tag == 'form': self.forms.append(a)
        if tag in ('script','style'): self.hidden_depth += 1
        if tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self.in_json = True
            self.json_parts = []

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag == 'script' and self.in_json:
            self.structured.append(''.join(self.json_parts))
            self.in_json = False
        if tag in ('script','style'): self.hidden_depth = max(0, self.hidden_depth-1)

    def handle_data(self, data):
        if self.in_title: self.title_parts.append(data)
        if self.in_json: self.json_parts.append(data)
        if not self.hidden_depth: self.visible.append(data)

    @property
    def title(self): return ''.join(self.title_parts).strip()

    @property
    def noindex(self): return 'noindex' in ','.join(self.meta.get('robots', [])).lower()


def route_for(path: Path, root: Path) -> str:
    rel = path.relative_to(root).as_posix()
    if rel == 'index.html': return '/'
    if rel.endswith('/index.html'): return '/' + rel[:-10]
    return '/' + rel


def safe_target(url_path: str, root: Path, base_path: str) -> Path | None:
    path = unquote(url_path)
    if base_path:
        if path == base_path: path = '/'
        elif path.startswith(base_path + '/'): path = path[len(base_path):]
        else: return None
    candidate = (root / path.lstrip('/')).resolve()
    if not candidate.is_relative_to(root): return None
    if candidate.is_dir(): candidate = candidate / 'index.html'
    if candidate.is_file(): return candidate
    if not candidate.suffix:
        for other in (candidate / 'index.html', candidate.with_suffix('.html')):
            if other.is_file(): return other
    return None


def audit(root: Path, site: str, plan: Path | None, preview: bool, allowed_routes: list[str] | None = None):
    root = root.resolve()
    parsed_site = urlsplit(site)
    if parsed_site.scheme not in ('http','https') or not parsed_site.netloc or parsed_site.query or parsed_site.fragment:
        raise ValueError('--site must be an absolute HTTP(S) URL without query or fragment')
    origin = parsed_site.scheme + '://' + parsed_site.netloc
    base = parsed_site.path.rstrip('/')
    allowed_routes = allowed_routes or []
    for rule in allowed_routes:
        if not rule.startswith('/') or rule.startswith('//') or rule in ('/', '/*') or '?' in rule or '#' in rule or ('*' in rule and (not rule.endswith('/*') or rule.count('*') != 1)):
            raise ValueError('--allow-route requires an explicit path or a non-root path ending /*')
    def is_allowed(path: str) -> bool:
        return any(path == rule or (rule.endswith('/*') and (path == rule[:-2] or path.startswith(rule[:-1]))) for rule in allowed_routes)
    issues: list[dict] = []
    docs: dict[Path, Document] = {}
    def add(level, page, code, detail):
        issues.append({'level':level,'page':page,'code':code,'detail':detail})
    paths = sorted(root.rglob('*.html')) if root.is_dir() else []
    for p in paths:
        if p.is_symlink() or not p.resolve().is_relative_to(root):
            add('error',str(p),'outside-root','Refusing HTML symlink outside audit boundary')
            continue
        try: docs[p.resolve()] = Document(p)
        except (OSError, UnicodeError) as exc: add('error',str(p),'read-error',str(exc))
    if not docs: add('error','/','no-html','No rendered HTML found; check output directory and render mode')
    canonical_routes: dict[str,str] = {}
    seen_titles: dict[str,str] = {}
    for p,d in docs.items():
        route = route_for(p,root)
        page_url = origin + base + route
        indexable = not d.noindex and route != '/404.html'
        if not d.lang: add('error',route,'lang','Missing html lang')
        if not d.title: add('error',route,'title','Missing nonempty title')
        if d.h1 != 1: add('error',route,'h1',f'Expected one H1, found {d.h1}')
        if indexable:
            descriptions = d.meta.get('description',[])
            if len(descriptions) != 1 or not descriptions[0].strip():
                add('error',route,'description','Expected one nonempty meta description')
            if d.title and d.title in seen_titles: add('warning',route,'duplicate-title',seen_titles[d.title])
            seen_titles[d.title] = route
            if len(d.canonicals) != 1: add('error',route,'canonical','Expected one canonical for an indexable page')
        if d.noindex and not preview and route != '/404.html':
            add('warning',route,'noindex','Confirm this nonindexable route is intentional')
        for canonical in d.canonicals:
            cp = urlsplit(canonical)
            if cp.scheme not in ('https','http') or not cp.netloc:
                add('error',route,'canonical-absolute','Canonical must be an absolute HTTP(S) URL')
            elif (cp.scheme,cp.netloc) != (parsed_site.scheme,parsed_site.netloc):
                add('error',route,'canonical-origin',canonical)
            if cp.query or cp.fragment: add('warning',route,'canonical-parameters',canonical)
            if (cp.scheme,cp.netloc) == (parsed_site.scheme,parsed_site.netloc) and safe_target(cp.path,root,base) is None:
                if is_allowed(cp.path): add('warning',route,'canonical-backend-not-tested',canonical)
                else: add('error',route,'canonical-target-missing',canonical)
            if indexable:
                if canonical in canonical_routes: add('warning',route,'duplicate-canonical',canonical_routes[canonical])
                canonical_routes[canonical] = route
            if not preview and ((cp.hostname or '').endswith(('.example','.invalid','.test','.example.com','.example.org','.example.net')) or cp.hostname in ('example.com','example.org','example.net')):
                add('error',route,'placeholder-origin','Example/test canonical on a production candidate')
        for ident,n in Counter(d.ids).items():
            if n>1: add('error',route,'duplicate-id',ident)
        for i, img in enumerate(d.images):
            if 'alt' not in img: add('error',route,'img-alt',img.get('src',f'image {i+1}'))
            if not img.get('width') or not img.get('height'):
                add('warning',route,'img-dimensions','Verify reserved aspect ratio: '+img.get('src','image'))
        for raw in d.structured:
            try:
                obj = json.loads(raw)
                if not isinstance(obj,(dict,list)): add('error',route,'jsonld-type','JSON-LD must be an object or array')
            except json.JSONDecodeError as exc: add('error',route,'jsonld-syntax',str(exc))
        for before,after in zip(d.headings,d.headings[1:]):
            if after > before+1: add('warning',route,'heading-jump',f'H{before} to H{after}')
        if any(token in ' '.join(d.visible).lower() for token in ('lorem ipsum','[todo','replace_me','wymaga_uzupelnienia','wymaga-uzupelnienia','do_uzupelnienia')):
            add('error',route,'placeholder-copy','Unfinished visible copy')
        for form in d.forms:
            if not form.get('action'): add('warning',route,'form-action','Verify JS handler and truthful submission states')
        for kind,ref in d.refs:
            if not ref or ref == '#':
                add('error',route,'empty-link',ref or '(empty)')
                continue
            rp = urlsplit(ref)
            if rp.scheme == 'javascript':
                add('error',route,'javascript-link',ref)
                continue
            if rp.scheme in ('mailto','tel','data','blob'): continue
            absolute = urlsplit(urljoin(page_url,ref))
            if absolute.scheme not in ('http','https'): continue
            if absolute.netloc != parsed_site.netloc: continue
            target = safe_target(absolute.path,root,base)
            if target is None:
                if kind == 'href' and is_allowed(absolute.path):
                    add('warning',route,'backend-route-not-tested','Declared external to static build: '+ref)
                else:
                    add('error',route,'missing-local-target',ref)
                continue
            if kind == 'href' and absolute.fragment and target.suffix == '.html':
                target_doc = docs.get(target.resolve())
                if target_doc and unquote(absolute.fragment) not in target_doc.ids:
                    add('error',route,'missing-anchor',ref)
    if plan:
        obj = json.loads(plan.read_text(encoding='utf-8'))
        for entry in obj.get('pages',[]):
            path = entry.get('path','')
            if not path.startswith('/') or any(c in path for c in ('[',']','*',':')):
                add('warning',path,'plan-pattern','Concrete route needed for publication check')
                continue
            target = safe_target(base+path,root,base)
            status = entry.get('status')
            if status in ('draft','planned') and target:
                add('error',path,'draft-leak',f'{status} route exists in generated output')
            if status == 'publish' and not target:
                add('error',path,'missing-published-route','Plan marks this route publish but output is absent')
    return {
        'scope':'static HTML only; no browser, external network or factual verification',
        'preview':preview,
        'pagesScanned':len(docs),
        'errors':sum(i['level']=='error' for i in issues),
        'warnings':sum(i['level']=='warning' for i in issues),
        'issues':issues,
        'manualChecks':['visual/mobile','keyboard/contrast','form/API behavior','search/video controls','claim evidence','drafts in sitemap/RSS/search','field performance']
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--site',required=True)
    parser.add_argument('--plan',type=Path)
    parser.add_argument('--preview',action='store_true')
    parser.add_argument('--json',action='store_true')
    parser.add_argument('--allow-route',action='append',default=[],help='Verified backend path outside static output; repeatable, supports /app/*; reported as not tested')
    args = parser.parse_args()
    try: result = audit(args.directory,args.site,args.plan,args.preview,args.allow_route)
    except (OSError,ValueError) as exc:
        print('Audit input error: '+str(exc),file=sys.stderr)
        return 2
    if args.json: print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print(f"Scanned {result['pagesScanned']} HTML pages: {result['errors']} errors, {result['warnings']} warnings")
        for i in result['issues']: print(f"{i['level'].upper()} {i['page']} [{i['code']}] {i['detail']}")
        print('Not checked: '+', '.join(result['manualChecks']))
    return 1 if result['errors'] else 0


if __name__ == '__main__': raise SystemExit(main())
