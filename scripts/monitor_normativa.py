#!/usr/bin/env python3
"""Monitor heurístico de fuentes públicas; no determina vigencia jurídica."""
import argparse
import hashlib
import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'refs/baseline.json'
CAT = ROOT / 'refs/fuentes.json'
HOSTS = {'www.bcn.cl','www.sii.cl','misiir.sii.cl','www.diariooficial.interior.gob.cl','www.ifrs.org','bcn.cl','sii.cl','diariooficial.interior.gob.cl','ifrs.org'}


def check_url(url):
    p = urlsplit(url)
    if p.scheme != 'https' or p.hostname not in HOSTS or p.username or p.password:
        raise ValueError('URL fuera de fuentes públicas permitidas')


class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], []
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style','noscript','template'):
            self.skip.append(tag)
        if not self.skip and tag == 'a':
            href = dict(attrs).get('href')
            if href and not href.startswith(('javascript:', '#')):
                self.parts.append(href)
    def handle_endtag(self, tag):
        if self.skip and tag == self.skip[-1]:
            self.skip.pop()
    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data)


def fingerprint(html):
    parser = Text()
    parser.feed(html)
    text = re.sub(r'\s+', ' ', ' '.join(parser.parts)).strip()
    if len(text) < 350 or re.search(r'(?i)access denied|verify you are human|just a moment|request blocked', text[:1500]):
        raise ValueError('Contenido insuficiente o página de bloqueo')
    return hashlib.sha256(text.encode()).hexdigest()


def entries(now):
    for s in json.loads(CAT.read_text(encoding='utf-8')):
        years = (now.year, now.year-1) if '{year}' in s['url'] else (None,)
        for y in years:
            yield (s['id'] + (f'-{y}' if y else ''), s['url'].format(year=y))


def fetch(item):
    key, url = item
    try:
        check_url(url)
        opener = urllib.request.build_opener(Redirect())
        req = urllib.request.Request(url, headers={'User-Agent':'ParcheTributario/1.0 public-source-monitor'})
        with opener.open(req, timeout=20) as r:
            check_url(r.geturl())
            if r.headers.get_content_type() not in ('text/html','application/xhtml+xml'):
                raise ValueError('Contenido no HTML')
            raw = r.read(8_000_001)
            if len(raw)>8_000_000:
                raise ValueError('Contenido excede límite')
            digest = fingerprint(raw.decode(r.headers.get_content_charset() or 'utf-8', errors='replace'))
        return key, {'url':url,'sha256':digest,'checked_at':datetime.now(timezone.utc).isoformat()}
    except Exception as e:
        # No copiar cuerpos remotos ni mensajes de servidor a los issues.
        return key, {'url':url,'error':type(e).__name__ + (f' HTTP {e.code}' if isinstance(e, urllib.error.HTTPError) else '')}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=Path('/tmp/parche-normativa'))
    p.add_argument('--accept-snapshot', type=Path)
    args=p.parse_args()
    baseline=json.loads(BASE.read_text(encoding='utf-8'))
    now=datetime.now(ZoneInfo('America/Santiago'))
    expected=dict(entries(now))
    if args.accept_snapshot:
        snapshot=json.loads(args.accept_snapshot.read_text(encoding='utf-8'))
        accepted=0
        for key, val in snapshot.items():
            if key not in expected or val.get('url')!=expected[key] or 'error' in val:
                continue
            if not re.fullmatch('[0-9a-f]{64}',val.get('sha256','')):
                raise SystemExit(f'Huella inválida: {key}')
            ts=datetime.fromisoformat(val['checked_at'])
            age=(datetime.now(timezone.utc)-ts).total_seconds()
            if not 0 <= age <= 7*86400:
                raise SystemExit(f'Captura fuera de ventana de 7 días: {key}')
            baseline[key]=val
            accepted+=1
        if not accepted:
            raise SystemExit('No hay capturas válidas para aceptar.')
        temp=BASE.with_suffix('.tmp'); temp.write_text(json.dumps(baseline,indent=2,sort_keys=True)+'\n',encoding='utf-8'); temp.replace(BASE)
        print(f'{accepted} huellas técnicas aceptadas; no implica aprobación normativa.')
        return
    with ThreadPoolExecutor(max_workers=3) as pool:
        snapshot=dict(pool.map(fetch,expected.items()))
    lines=['# Vigilancia normativa', '', f'Consulta: {now.isoformat()}', '', 'Comparación de páginas públicas, no validación legal.', '']
    pending=0
    for key, val in sorted(snapshot.items()):
        old=baseline.get(key,{})
        if 'error' in val: status='ERROR DE CONSULTA: '+val['error']
        elif old.get('url')!=val['url'] or not old.get('sha256'): status='SIN LÍNEA BASE'
        elif old['sha256']!=val['sha256']: status='CAMBIO DETECTADO'
        else: status='SIN CAMBIO DETECTADO'
        pending+=status!='SIN CAMBIO DETECTADO'
        lines.append(f'- **{status}** — [{key}]({val["url"]})')
    lines+=['',f'Fuentes con incidencia o cambio: {pending} de {len(snapshot)}.', '', 'Revisar documentos oficiales, registrar impacto y aceptar huellas solo después de revisión.']
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    (args.output/'snapshot.json').write_text(json.dumps(snapshot,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    (args.output/'pending.txt').write_text(str(pending)+'\n',encoding='utf-8')
    print('\n'.join(lines))

if __name__=='__main__':
    main()
