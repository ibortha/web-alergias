"""Revisa el sitio: links internos, anclas, metadatos, datos estructurados, imágenes y peso.
Con --externos también prueba los links a otros sitios."""
import pathlib, re, json, sys, subprocess, collections
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
W = pathlib.Path(__file__).resolve().parent.parent / 'web'
mal, tit, desc, ext = [], collections.Counter(), collections.Counter(), set()
pags = [p for p in W.glob('*.html') if p.name not in ('Home.html', 'Practicas.html', '404.html', '500.html')]
for p in sorted(W.glob('*.html')):
    s = p.read_text(encoding='utf-8')
    ids = re.findall(r'\bid="([^"]+)"', s)
    for k, c in collections.Counter(ids).items():
        if c > 1: mal.append(f'{p.name}: id repetido {k}')
    for r in re.findall(r'(?:href|src)="([^"]+)"', s) + [x.split()[0] for y in re.findall(r'srcset="([^"]+)"', s) for x in y.split(', ')]:
        if r.startswith('http'): ext.add(r); continue
        if r.startswith(('tel:', 'mailto:', 'data:')): continue
        a, _, h = r.partition('#'); a = a.lstrip('/')
        f = p if not a else W / a
        if r == '/': f = W / 'index.html'
        if not f.exists(): mal.append(f'{p.name}: no existe {r}')
        elif h and f'id="{h}"' not in f.read_text(encoding='utf-8'): mal.append(f'{p.name}: falta ancla {r}')
    if p not in pags: continue
    t, d = re.search('<title>(.*?)</title>', s).group(1), re.search('name="description" content="(.*?)"', s).group(1)
    tit[t] += 1; desc[d] += 1
    if len(d) > 160: mal.append(f'{p.name}: descripción de {len(d)}')
    if s.count('class="cta"') != (p.name != 'index.html'): mal.append(f'{p.name}: llamado a sacar turno: falta, o sobra en la portada')
    if len(re.findall('<h1', s)) != 1: mal.append(f'{p.name}: h1 != 1')
    for j in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', s): json.loads(j)
    for i in re.findall('<img[^>]+>', s):
        if 'alt=' not in i or 'width=' not in i: mal.append(f'{p.name}: imagen sin alt o medidas {i[:60]}')
# Trato de usted y nombres completos con Dr. (pedido del 21/12/2026)
VOSEO = re.compile(r"\b(vos|sos|te|ti|tu|tus|\w+[áé]s|vivís|sentís|escribís|venís|decís|conseguís|pedí|escribí|vení|seguí|elegí|"
                   r"(?:llam|and|mir|prob|cont|avis|pregunt|consult|complet|anot|toc|busc|mand|dej|habl|junt|tra|le|hac)[áé])\b", re.I)
SI = {'además', 'después', 'más', 'demás', 'jamás', 'interés', 'estrés', 'inglés', 'través', 'esté', 'raigrás', 'bebés', 'francés', 'detrás', 'atrás'}
for p in sorted(W.glob('*.html')) + [W / 'sitio.js', W / 'llms-full.txt']:
    s = p.read_text(encoding='utf-8')
    if p.suffix == '.html': s = re.sub(r'<svg.*?</svg>|(?:href|src|srcset|class|id|lang)="[^"]*"', ' ', s, flags=re.S)
    if p.suffix == '.js': s = ' '.join(re.findall(r"'([^']*)'", s))
    for m in VOSEO.finditer(s):
        if m[0].lower() not in SI: mal.append(f'{p.name}: tuteo «{s[max(0, m.start()-20):m.end()+15]}»'.replace('\n', ' '))
    for m in re.finditer(r'(?:Pedro H\. Borthaburu|Bacigaluppi|Suli)\b', s):
        if not re.search(r'Dr\. (?:Eduardo |Héctor )?$', s[:m.start()]): mal.append(f'{p.name}: nombre sin Dr. o incompleto: {m[0]}')
mal += [f'repetido: {k}' for c in (tit, desc) for k, n in c.items() if n > 1]
loc = [e.text.split('/')[-1] or 'index.html' for e in ET.parse(W / 'sitemap.xml').iter() if e.tag.endswith('loc')]
if set(loc) != {p.name for p in pags}: mal.append('sitemap distinto de las páginas')
json.loads((W / 'manifest.json').read_text(encoding='utf-8'))
print(len(pags), 'páginas,', len(ext), 'links externos,', round(sum(f.stat().st_size for f in W.rglob('*') if f.is_file()) / 1024), 'KB en total')
if '--externos' in sys.argv:
    def ver(u):
        c = subprocess.run(['curl', '-sL', '-o', 'NUL', '-m', '20', '-A', 'Mozilla/5.0 Chrome/130', '-w', '%{http_code}', u], capture_output=True, text=True).stdout
        return c, u
    us = [u for u in ext if 'alergiaborthaburu' not in u and 'wa.me' not in u and 'fonts.g' not in u]
    with ThreadPoolExecutor(6) as ex:
        for c, u in ex.map(ver, us):
            if c != '200': print('externo', c, u)
print('\n'.join(mal) or 'Todo bien')
