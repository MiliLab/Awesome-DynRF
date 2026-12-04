"""Validate the bibliography and render its Markdown and standalone HTML views."""
import argparse
import html
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ('Surveys', 'Rigid motion', 'Articulated motion', 'Non-rigid motion',
          'Hybrid motion', 'Background and related work')
RESOURCES = (('pdf', 'PDF'), ('project', 'Project'), ('code', 'Code'))
START = '<!-- papers:start -->'
END = '<!-- papers:end -->'

def validate_url(url):
    if not isinstance(url, str) or not url.startswith('https://'):
        raise ValueError(f'Expected HTTPS URL: {url!r}')
    parts = urlsplit(url)
    if not parts.hostname or parts.username or parts.password or re.search(r'[\s<>"|\\()]', url):
        raise ValueError(f'Invalid URL: {url!r}')

def key(title):
    return ''.join(c for c in unicodedata.normalize('NFKD', title).casefold() if c.isalnum())

def validate(papers):
    ids, titles = set(), set()
    for p in papers:
        allowed = {'id','title','year','venue','category','sources','method','topic','input','reference','authors','pdf','project','code'}
        if set(p) - allowed:
            raise ValueError(f'Unknown fields in {p.get("id")}')
        if not re.fullmatch(r'[a-zA-Z0-9_-]+', p['id']) or p['id'] in ids or key(p['title']) in titles:
            raise ValueError(f'Duplicate title or invalid ID: {p["id"]}')
        if p['category'] not in GROUPS or type(p['year']) is not int or not 1900 <= p['year'] <= 2100:
            raise ValueError(f'Check year/category: {p["id"]}')
        for field in ['id','title','venue','category', *(f for f in ['method','topic','input','reference','authors'] if f in p)]:
            if not isinstance(p[field],str) or not p[field].strip() or '\n' in p[field]:
                raise ValueError(f'Invalid {field}: {p["id"]}')
        if not isinstance(p['sources'],list) or len(set(p['sources'])) < 2:
            raise ValueError(f'Two sources required: {p["id"]}')
        for url in p['sources']+[p[k] for k,_ in RESOURCES if k in p]:
            validate_url(url)
        ids.add(p['id']); titles.add(key(p['title']))

def md(s):
    return re.sub(r'([\\|\[\]*_`])',r'\\\1',html.escape(s,quote=False))

def render_readme(papers):
    text = (ROOT/'README.md').read_text()
    before, section = text.split(START)
    _, after = section.split(END)
    lines = []
    for group in GROUPS:
        lines += ['### '+group, '', '| Year | Venue | Paper | Resources |', '|---|---|---|---|']
        for p in papers:
            if p['category'] != group:
                continue
            resources = ' · '.join(f'[{label}]({p[k]})' for k,label in RESOURCES if k in p)
            lines.append(f'| {p["year"]} | {md(p["venue"])} | [{md(p["title"])}]({p["sources"][0]}) | {resources or "—"} |')
        lines.append('')
    return before + START + '\n\n' + '\n'.join(lines) + '\n' + END + after

def render_site(papers):
    template = (ROOT/'site/template.html').read_text()
    # Escape raw-text end tags before embedding JSON in a script element.
    data = json.dumps(papers,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return template.replace('CATALOG_JSON',data)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--validate',action='store_true')
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    papers = json.loads((ROOT/'data/papers.json').read_text())
    validate(papers)
    if args.validate:
        return
    papers.sort(key=lambda p:(-p['year'],p['title'].casefold()))
    for name, content in [('README.md',render_readme(papers)),('index.html',render_site(papers))]:
        path = ROOT/name
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise SystemExit(f'Out of date: {name}')
        else:
            path.write_text(content)
if __name__ == '__main__':
    main()
