"""Arma todo el sitio en web/. Uso: python -X utf8 herramientas/armar.py
Los textos están en contenido.py. Páginas, sitemap, robots, llms y .htaccess salen juntos."""
import json, pathlib, re, html as H, io, zipfile
from PIL import Image
from contenido import *
from notas import NOTAS, CATEGORIAS

RAIZ = pathlib.Path(__file__).resolve().parent.parent
WEB, HER = RAIZ / 'web', RAIZ / 'herramientas'

# ======== Lo que se cambia seguido ========
BASE = 'https://www.alergiaborthaburu.com.ar/'
FECHA, FECHA_LARGA = '2026-12-21', '21 de diciembre de 2026'
GA4 = ''                 # 'G-XXXXXXX' activa la medición y el aviso de cookies
SEARCH_CONSOLE = ''      # código de verificación de Google
BING = ''                # código de verificación de Bing
PERMITIR_ENTRENAMIENTO_IA = True
# ==========================================

EMAIL = 'administracion@alergiaborthaburu.com.ar'
MAPS = 'https://maps.app.goo.gl/Tep4sPv8nu4Ssda49'
NOMBRE = 'Consultorio de Alergias Borthaburu'
ICONO_WA = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
NAV = [('alergias.html', 'Alergias'), ('estudios.html', 'Estudios'), ('notas.html', 'Notas'), ('medicos.html', 'Médicos'),
       ('turnos.html', 'Turnos'), ('preguntas.html', 'Preguntas'), ('como-llegar.html', 'Cómo llegar')]
MAPA = (HER / 'mapa.svg').read_text(encoding='utf-8')
RUTAS = json.loads((HER / 'mapa-rutas.json').read_text(encoding='utf-8'))
CREDITOS = {c['archivo']: c for c in json.loads((HER / 'creditos.json').read_text(encoding='utf-8'))}
PAGINAS = []   # (archivo, título corto, descripción, texto plano)
NL = '\n'


def w(n, s):
    p = WEB / n
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding='utf-8', newline='\n')

def url(a): return BASE + ('' if a == 'index.html' else a)
def ld(d): return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>\n'

def plano(s):
    s = re.sub(r'(?s)<(svg|script|form|figure|noscript|button)\b.*?</\1>', '', s)
    s = re.sub(r'<a class="btn.*?</a>|<span class="(consultar|estado)".*?</span>', '', s)
    for n in '123': s = re.sub(rf'<h{n}[^>]*>', '\n' + '#' * int(n) + ' ', s)
    s = s.replace('</ul>', '\n').replace('</dt>', ': ')
    s = re.sub(r'<li[^>]*>', '\n- ', s); s = re.sub(r'</(td|th|b)>', ' ', s)
    s = re.sub(r'</(p|h1|h2|h3|tr|div|summary)>', '\n', s)
    s = re.sub(r'[ \t\xa0]+', ' ', H.unescape(re.sub(r'<[^>]+>', '', s)))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'- \n+(#+ )?', '- ', s)).strip()

def foto(n, alt, sizes, perezosa=True):
    return (f'<img src="img/{n}.webp" srcset="img/{n}-chica.webp 480w, img/{n}.webp 1000w" sizes="{sizes}" width="1000" height="750" alt="{alt}"'
            + (' loading="lazy" decoding="async">' if perezosa else ' fetchpriority="high">'))

def credito(n):
    c = CREDITOS[n]
    return f'Foto: {H.escape(c["autor"])}, <a href="{H.escape(c["pag"])}">{c["lic"].replace("Public domain", "dominio público")}</a>'

ICONO_TEL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
ICONO_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
ICONO_LISTA = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/></svg>'

def cta(arch, link=True):
    q, a = CTA[arch]
    return f'<p class="cta">{q + " " if q else ""}' + (f'<a href="{WA}">{a}</a>' if link else a) + '</p>'


def pagina(archivo, titulo, descripcion, cuerpo, corto, extra='', migas=(), seccion=None):
    act = seccion or archivo
    nav = NL.join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if h == act else '', t) for h, t in NAV)
    if archivo != 'index.html':
        pasos = [('Inicio', BASE)] + [(t, BASE + h) for h, t in migas] + [(corto, url(archivo))]
        extra += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, "item": u} for i, (t, u) in enumerate(pasos)]})
    elif SEARCH_CONSOLE or BING:
        extra += (f'<meta name="google-site-verification" content="{SEARCH_CONSOLE}">\n' if SEARCH_CONSOLE else '') + (f'<meta name="msvalidate.01" content="{BING}">\n' if BING else '')
    flot = f'''<details class="menu-turnos">
<summary>{ICONO_CAL}<span>Turnos</span></summary>
<nav aria-label="Turnos">
<a class="mt-wa" href="{WA}">{ICONO_WA}Pedir turno por WhatsApp</a>
<a href="tel:+541147151383">{ICONO_TEL}Llamar al 11 4715 1383</a>
<a href="como-llegar.html">{ICONO_PIN}Cómo llegar</a>
<a href="antes-de-venir.html">{ICONO_LISTA}Antes de venir</a>
</nav>
</details>
'''
    ga = f' data-ga="{GA4}"' if GA4 else ''
    boton_cookies = ' · <button type="button" data-cookies>Cookies</button>' if GA4 else ''
    w(archivo, f'''<!DOCTYPE html>
<html lang="es-AR"{ga}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<link rel="canonical" href="{url(archivo)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NOMBRE}">
<meta property="og:locale" content="es_AR">
<meta property="og:url" content="{url(archivo)}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:image" content="{BASE}img/compartir.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logo del {NOMBRE}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e6e9ed">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="manifest" href="manifest.json">
<link rel="preload" href="fuentes/gelasio.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fuentes/source-sans-3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="estilos.css">
{extra}</head>
<body>
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="enc">
<div class="ancho">
<a class="logo" href="index.html"><img src="img/logo.webp" width="340" height="124" alt="{NOMBRE}, inicio"></a>
<nav aria-label="Principal">
<ul class="nav">
{nav}
</ul>
</nav>
<a class="wa" href="{WA}">{ICONO_WA}<span>WhatsApp</span></a>
</div>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie">
<div class="ancho pie-datos">
<span><a href="como-llegar.html"><b>Junín 1390, PB</b></a> · Recoleta, CABA</span>
<span>WhatsApp <a href="{WA}">11 3602 1480</a> · Tel. <a href="tel:+541147151383">11 4715 1383</a></span>
<span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
<span class="urg">Urgencias: guardia o SAME 107</span>
</div>
<div class="ancho pie-legal">
<span>Contenido informativo, no reemplaza la consulta médica.</span>
<span><a href="privacidad.html">Privacidad</a> · <a href="terminos.html">Términos de uso</a> · <a href="creditos.html">Créditos de las fotos</a>{boton_cookies}</span>
</div>
</footer>
{flot}<script src="sitio.js" defer></script>
</body>
</html>
''')
    PAGINAS.append((archivo, corto, descripcion, plano(cuerpo)))


CLINICA = {"@type": "MedicalClinic", "@id": BASE + "#consultorio", "name": NOMBRE, "url": BASE, "image": BASE + "img/compartir.jpg",
    "logo": BASE + "img/icono-512.png", "telephone": "+54 11 4715 1383", "email": EMAIL, "hasMap": MAPS,
    "address": {"@type": "PostalAddress", "streetAddress": "Junín 1390, PB", "addressLocality": "Ciudad Autónoma de Buenos Aires",
                "addressRegion": "CABA", "postalCode": "C1113", "addressCountry": "AR"},
    "geo": {"@type": "GeoCoordinates", "latitude": -34.5919511, "longitude": -58.3962579},
    "contactPoint": {"@type": "ContactPoint", "contactType": "Turnos por WhatsApp", "telephone": "+54 9 11 3602 1480", "availableLanguage": "es"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Thursday"], "opens": "09:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Wednesday", "Friday"], "opens": "09:00", "closes": "12:00"}]}

A = ALERGIAS
for a in A: a['arch'] = f'alergia-{a["id"]}.html'
NOM = {a['id']: a for a in A}

# ---------------- Inicio ----------------
MESES_TXT = {'pastos': 'De fines de septiembre a principios de enero', 'platano': 'De fines de agosto a octubre', 'acaros': 'Todo el año', 'hongos': 'Todo el año', 'mascotas': 'Todo el año'}
ICONO_CAL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
def cuando(a): return MESES_TXT.get(a['id']) or a['cuando']

def tarjeta(a):
    datos = f' data-meses="{a["meses"]}"' if a['meses'] else ''
    barra = f'<p class="temporada-txt">{ICONO_CAL}{cuando(a)}</p>\n'
    return f'''<article class="alergia"{datos}>
{foto(a["id"], a["alt"], "272px")}
<div><h3><a href="{a["arch"]}">{a["n"]}</a></h3><p class="cuando">{a["sub"]}</p></div>
{barra}<p>{a["t"]}</p>
<span class="consultar" aria-hidden="true">Leer más</span>
</article>'''

pagina('index.html', f'{NOMBRE} · Alergia e Inmunología en Recoleta',
 'Consultorio de alergia e inmunología en Junín 1390, Recoleta. Pruebas de alergia, espirometría y alergia a medicamentos. Turnos por WhatsApp.',
f'''<div class="ancho inicio">
<div>
<span class="estado" data-estado>Lun, mar y jue de 9 a 18 · mié y vie de 9 a 12</span>
<h1>Alergia e inmunología en Recoleta.</h1>
<p class="bajada">Junín 1390, planta baja.</p>
<p class="nota cob">Atendemos OSDE y Omint. Si tiene otra cobertura, pregúntenos.</p>
<div class="botones">
<a class="btn lleno verde" href="{WA}">{ICONO_WA}Pedir turno por WhatsApp</a>
<a class="btn" href="estudios.html">Qué estudios hacemos</a>
</div>
<p class="nota urg"><b>Urgencias.</b> Si le falta el aire o se le hincha la cara, no espere turno: vaya a una guardia o llame al 107.</p>
</div>
<section aria-labelledby="t-alergias">
<div class="alergias-cab">
<h2 id="t-alergias">Qué alergias vemos</h2>
<div class="flechas"><button type="button" data-mover="-1" aria-label="Anterior">←</button><button type="button" data-mover="1" aria-label="Siguiente">→</button></div>
</div>
<div class="carrusel" tabindex="0" role="region" aria-label="Tipos de alergia">
{NL.join(tarjeta(a) for a in A if a.get('inicio', True))}
</div>
<p class="fuentes">Los meses son aproximados para Buenos Aires y cambian con el clima. Fuente: <a href="{INTRAMED[1]}">IntraMed</a>.</p>
<div class="cuando-pasa"><h2>¿Cuándo le pasa?</h2>
<ul>{"".join(f'<li><a href="{NOM[i]["arch"]}">{t}</a></li>' for t, i in CUANDO)}</ul>
<p class="chico">También puede <a href="alergias.html#por-sintoma">buscar por síntoma</a> o leer las <a href="notas.html">notas</a>.</p></div>
</section>
</div>''', 'Inicio', ld({"@context": "https://schema.org", "@graph": [CLINICA, {"@type": "WebSite", "name": NOMBRE, "url": BASE, "inLanguage": "es-AR"}]}))

# ---------------- Alergias ----------------
def enlaces(ids): return ', '.join(f'<a href="{NOM[i]["arch"]}">{NOM[i]["n"]}</a>' for i in ids)
filas = NL.join(f'<tr><th scope="row">{s}</th><td>{d}</td><td>{enlaces(ids)}</td></tr>' for s, d, ids in SINTOMAS)
grilla = NL.join(f'<li><a href="{a["arch"]}">{foto(a["id"], "", "(max-width:900px) 45vw, 280px")}<b>{a["n"]}</b><small>{a["cuando"]}</small></a></li>' for a in A)
pagina('alergias.html', f'Alergias por causa y por síntoma · {NOMBRE}',
 'Guía de alergias en Buenos Aires: pólenes, ácaros, hongos, mascotas, medicamentos, alimentos, piel, asma, picaduras y trabajo. Por síntoma y por mes.',
f'''<div class="ancho pagina">
<div class="titulo"><h1>Alergias</h1>
<div><p>Una alergia es una defensa que se equivoca: el cuerpo reacciona contra algo que a la mayoría no le hace nada, como un polen o un alimento. Lo primero es saber contra qué.</p>{cta("alergias.html")}</div></div>
<ul class="grilla">
{grilla}
</ul>
<p class="siguiente">¿Busca algo más puntual? <a href="estudios.html#alergenos">Todos los alérgenos que se estudian</a></p>
<h2 class="sub-t" id="por-sintoma">Por síntoma</h2>
<div class="tabla"><table>
<thead><tr><th scope="col">Qué siente</th><th scope="col">Cómo se llama</th><th scope="col">Causas para mirar</th></tr></thead>
<tbody>
{filas}
</tbody></table></div>
<p class="fuentes">Orienta, no diagnostica: el mismo síntoma puede tener otras causas.</p>
<h2 class="sub-t" id="por-mes">Por mes</h2>
<div class="por-mes">
{NL.join(f'<div data-meses="{a["meses"]}"><b><a href="{a["arch"]}">{a["n"]}</a></b><div class="meses" aria-hidden="true"></div><small>{MESES_TXT[a["id"]]}</small></div>' for a in A if a['meses'])}
</div>
<p class="fuentes">Aproximado para Buenos Aires: cambia con el clima de cada año. Fuente: <a href="{INTRAMED[1]}">IntraMed</a>.</p>
<h2 class="sub-t">Qué hace un alergista</h2>
<div class="prosa"><p>Busca la causa y arma un plan con usted. Ese plan puede combinar evitar lo que le hace mal, remedios para los síntomas, inmunoterapia en algunos casos y saber qué hacer si hay una reacción.</p></div>
<p class="siguiente">¿Empiezan las clases? <a href="escuela.html">Qué dejar por escrito en la escuela</a></p>
<div class="aviso"><b>Anafilaxia: la reacción más grave.</b> {ANAFILAXIA}</div>
</div>''', 'Alergias')

for i, a in enumerate(A):
    sig = A[(i + 1) % len(A)]
    fuentes = ' · '.join(f'<a href="{u}">{t}</a>' for t, u in a['f'])
    barra = (f'<p class="temporada-txt">{ICONO_CAL}<span><b>Cuándo:</b> ' + ('todo el año.' if a['meses'] == 'todo' else f'{cuando(a).lower()}, aproximadamente, en Buenos Aires.') + '</span></p>') if a['meses'] else ''
    urg = f'<div class="aviso"><b>Cuándo es urgencia.</b> {a["urg"] if isinstance(a["urg"], str) else ANAFILAXIA}</div>' if a.get('urg') else ''
    bloques = NL.join(f'<section><h2>{t}</h2>{c}</section>' for t, c in a['s'])
    pagina(a['arch'], f'{a.get("titulo") or "Alergia: " + a["n"].lower()} · {NOMBRE}', a['desc'],
f'''<article class="ancho pagina">
<p class="migas"><a href="alergias.html">Alergias</a> / {a["n"]}</p>
<div class="nota-cab">
<div>
<h1>{a.get("titulo", a["n"])}</h1>
<p class="bajada">{a["t"]}</p>
{barra}
{cta(a["arch"], False)}
<div class="botones"><a class="btn lleno verde" href="{WA}">{ICONO_WA}Pedir turno</a></div>
</div>
<figure>{foto(a["id"], a["alt"], "(max-width:900px) 100vw, 620px", False)}<figcaption>{credito(a["id"])}</figcaption></figure>
</div>
{urg}
<div class="bloques">
{bloques}
</div>
<p class="fuentes">Fuentes: {fuentes}. Actualizado el {FECHA_LARGA}. No reemplaza la consulta.</p>
<p class="siguiente">Siga con <a href="{sig["arch"]}">{sig["n"]}</a></p>
</article>''', a['n'], ld({"@context": "https://schema.org", "@type": "MedicalWebPage", "headline": a.get('titulo') or f'Alergia: {a["n"].lower()}', "description": a['desc'],
        "url": url(a['arch']), "image": BASE + f'img/{a["id"]}.webp', "inLanguage": "es-AR", "datePublished": FECHA, "dateModified": FECHA,
        "author": {"@id": BASE + "#consultorio"}, "publisher": CLINICA, "citation": [u for _, u in a['f']]}),
        migas=[('alergias.html', 'Alergias')], seccion='alergias.html')

# ---------------- Estudios ----------------
def estudio(t, d, x, f, alt):
    fig = f'<figure>{foto(f, alt, "(max-width:900px) 100vw, 300px")}<figcaption>Imagen ilustrativa. {credito(f)}</figcaption></figure>' if f else ''
    datos = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in x)
    return f'<li class="estudio">\n<h2>{t}</h2>\n<div><p>{d}</p><dl>{datos}</dl></div>\n{fig}</li>'
pagina('estudios.html', f'Estudios y tratamientos · {NOMBRE}',
 'Pruebas de alergia en la piel, análisis, espirometría, alergia a medicamentos e inmunoterapia sublingual en Recoleta. Lista de alérgenos que se estudian.',
f'''<div class="ancho pagina">
<div class="titulo"><h1>Estudios y tratamientos</h1>
<div><p>Ningún estudio se hace sin consulta: el médico decide cuál corresponde en cada caso. Vea <a href="antes-de-venir.html">cómo prepararse</a>.</p>{cta("estudios.html")}</div></div>
<ul class="estudios">
{NL.join(estudio(*e) for e in ESTUDIOS)}
</ul>
<h2 class="sub-t" id="alergenos">Qué alérgenos se estudian</h2>
<p class="chico">El médico decide cuáles corresponden en su caso.</p>
<div class="tabla alergenos"><table>
<thead><tr><th scope="col">Grupo</th><th scope="col">Cuáles</th></tr></thead>
<tbody>
{NL.join(f'<tr><th scope="row">{f"""<a href="{NOM[i]['arch']}">{g}</a>""" if i else g}</th><td>{x}</td></tr>' for g, x, i in ALERGENOS)}
</tbody></table></div>
<p class="fuentes">Fuentes: <a href="https://medlineplus.gov/spanish/ency/article/003519.htm">MedlinePlus, pruebas en la piel</a> · <a href="https://www.mayoclinic.org/es/tests-procedures/spirometry/about/pac-20385201">Mayo Clinic, espirometría</a> · <a href="{SAP[1]}">{SAP[0]}</a>.</p>
</div>''', 'Estudios y tratamientos')

# ---------------- Médicos ----------------
lista = NL.join(f'<li><img src="img/{f}.webp" width="640" height="800" alt="{n}"><div><h2>{n}</h2><p>Alergia e Inmunología</p></div></li>' for f, n in MEDICOS)
pagina('medicos.html', f'Médicos · {NOMBRE}',
 'Los médicos del Consultorio de Alergias Borthaburu, en Recoleta: Dr. Pedro H. Borthaburu, Dr. Eduardo Bacigaluppi y Dr. Héctor Suli.',
f'''<div class="ancho pagina">
<div class="titulo"><h1>Médicos</h1><div><p>Los tres atienden alergia e inmunología en Junín 1390.</p>{cta("medicos.html")}</div></div>
<ul class="medicos">
{lista}
</ul>
<p class="siguiente">¿Es médico y quiere derivar a un paciente? <a href="colegas.html">Información para colegas</a></p>
</div>''', 'Médicos', ld({"@context": "https://schema.org", "@graph": [CLINICA] + [
    {"@type": "Person", "name": n, "jobTitle": "Médico, Alergia e Inmunología", "image": BASE + f'img/{f}.webp', "worksFor": {"@id": BASE + "#consultorio"}} for f, n in MEDICOS]}))

# ---------------- Turnos ----------------
DIAS = [(1, 'Lunes', '9 a 18 h'), (2, 'Martes', '9 a 18 h'), (3, 'Miércoles', '9 a 12 h'), (4, 'Jueves', '9 a 18 h'), (5, 'Viernes', '9 a 12 h'), (6, 'Sábado', ''), (0, 'Domingo', '')]
hor = NL.join(f'<tr data-dia="{d}"><th scope="row">{n}</th>' + (f'<td>{h}</td></tr>' if h else '<td class="cerrado">Cerrado</td></tr>') for d, n, h in DIAS)
pagina('turnos.html', f'Turnos, horario y coberturas · {NOMBRE}',
 'Pida turno por WhatsApp al 11 3602 1480. Horario de atención, coberturas (OSDE y Omint) y qué traer a la consulta.',
f'''<div class="ancho pagina">
<div class="titulo"><h1>Turnos y horario</h1>
<div>{cta("turnos.html", False)}<p>Complete tres datos y se abre WhatsApp con el mensaje escrito. Si prefiere hablar, llame al <a href="tel:+541147151383">11&nbsp;4715&nbsp;1383</a>.</p></div></div>
<div class="turnos">
<div>
<form class="form" data-turno novalidate>
<div><label for="f-nombre">Nombre y apellido</label><input id="f-nombre" name="nombre" autocomplete="name" required maxlength="80" aria-describedby="e-nombre"><p class="error" id="e-nombre" hidden>Escriba su nombre.</p></div>
<div><label for="f-cober">Cobertura</label><select id="f-cober" name="cobertura"><option>OSDE</option><option>Omint</option><option>Otra</option><option>Particular</option></select></div>
<div><label for="f-tipo">Tipo de turno</label><select id="f-tipo" name="tipo"><option>Primera consulta</option><option>Control</option><option>Estudio con orden médica</option></select></div>
<button class="btn lleno verde" type="submit">{ICONO_WA}Escribir por WhatsApp</button>
<p class="chico" role="status" data-estado-form></p>
<p class="chico">Este sitio no guarda lo que escribe. No hace falta que mande datos de salud por chat: se hablan en la consulta. <a href="privacidad.html">Privacidad</a>.</p>
<noscript><p>Escríbanos directo: <a href="{WA}">11 3602 1480</a>.</p></noscript>
</form>
<div class="lado traer"><h2>Qué traer</h2>
<ul><li>Credencial y documento</li><li>Estudios anteriores, si tiene</li><li>Lista de los remedios que toma</li><li>Fotos de la piel, si la reacción ya se fue</li></ul><p class="chico"><a href="antes-de-venir.html">Cómo prepararse, con hoja para imprimir</a></p></div>
</div>
<div>
<div class="lado"><h2>Horario</h2>
<table class="horario">
{hor}
</table>
<p class="chico">En feriados, pregunte antes de venir.</p></div>
<div class="lado"><h2>Coberturas</h2>
<div class="cober"><span>OSDE</span><span>Omint</span></div>
<p class="chico">¿Tiene otra? <a href="{WA}">Escríbanos</a> antes de sacar turno.</p></div>
</div>
</div>
</div>''', 'Turnos y horario', ld({"@context": "https://schema.org", **CLINICA}))

# ---------------- Preguntas ----------------
def grupo(g, qs):
    return f'<section class="faq"><h2>{g}</h2><div>' + NL.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q, r in qs) + '</div></section>'
pagina('preguntas.html', f'Preguntas frecuentes · {NOMBRE}',
 'Turnos, coberturas, qué llevar, si hay que dejar el antialérgico antes de la prueba y cuándo una alergia es una urgencia.',
 '<div class="ancho pagina preguntas"><div class="titulo"><h1>Preguntas frecuentes</h1><div><label for="f-buscar">Busque una palabra</label><input id="f-buscar" type="search" data-buscar placeholder="Ej.: antialérgico" autocomplete="off">' + cta("preguntas.html") + '</div></div>\n<p class="sin-resultado" role="status" data-sin hidden></p>\n' + NL.join(grupo(*g) for g in PREGUNTAS) + '\n</div>',
 'Preguntas frecuentes', ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plano(r)}} for _, qs in PREGUNTAS for q, r in qs]}))

# ---------------- Guías: antes de venir, escuela, colegas ----------------
def guia(arch, t, h1, baj, desc, cuerpo, fs, corto, imprimir=True, migas=(), seccion=None):
    boton = '<div class="botones"><button type="button" class="btn" data-imprimir>Imprimir</button></div>' if imprimir else ''
    pagina(arch, f'{t} · {NOMBRE}', desc, f'''<div class="ancho pagina guia">
<div class="titulo"><h1>{h1}</h1><div><p>{baj}</p>{cta(arch)}{boton}</div></div>
{cuerpo}
<p class="fuentes">Fuentes: {" · ".join(f'<a href="{u}">{n}</a>' for n, u in fs)}. Actualizado el {FECHA_LARGA}. No reemplaza la consulta.</p>
</div>''', corto, migas=migas, seccion=seccion)

pasos = NL.join(f'<li><div><h2>{t}</h2><p>{x}</p></div></li>' for t, x in ANTES)
filas_r = NL.join(f'<tr><th scope="row">{x}</th><td></td><td></td><td></td></tr>' for x in REGISTRO)
guia('antes-de-venir.html', 'Antes de venir: cómo prepararse', 'Antes de venir', 'Lo que conviene hacer antes de la consulta y de la prueba en la piel.',
 'Cómo prepararse para la consulta de alergia y la prueba en la piel: antialérgicos, qué no suspender, qué llevar y una hoja para anotar síntomas.',
f'''<ol class="pasos">
{pasos}
</ol>
<h2 class="sub-t">Hoja para anotar</h2>
<p class="chico">Complétela cada vez que le pase y tráigala. Tres episodios bien anotados dicen más que un «me pasa siempre».</p>
<div class="tabla registro"><table>
<thead><tr><td></td><th scope="col">1</th><th scope="col">2</th><th scope="col">3</th></tr></thead>
<tbody>
{filas_r}
</tbody></table></div>''', [PIEL_TEST], 'Antes de venir', migas=[('turnos.html', 'Turnos')], seccion='turnos.html')

guia('escuela.html', 'Alergia y asma en la escuela', 'Alergia y escuela', 'Qué dejar por escrito al empezar las clases si su hijo tiene asma o una alergia que puede ser grave.',
 'Qué informar a la escuela si su hijo tiene asma o una alergia: plan por escrito, desencadenantes, remedios, contactos y cómo reconocer una urgencia.',
f'''<div class="bloques">
<section><h2>Pídale al médico</h2><ul><li>Un plan escrito y firmado, con qué hacer si aparecen síntomas</li><li>Nombre, dosis y horario de cada remedio</li><li>La lista de lo que tiene que evitar</li></ul></section>
<section><h2>Deje en la escuela</h2><ul><li>Una copia del plan para el docente, el de educación física y dirección</li><li>El remedio indicado, a mano y sin vencer</li><li>Dos teléfonos que atiendan siempre</li></ul></section>
<section><h2>Hable con el docente</h2><ul><li>Cómo empieza una reacción en su hijo</li><li>Cumpleaños, excursiones y campamentos</li><li>Que no comparta comida, si la alergia es a un alimento</li><li>Que haga gimnasia: con el asma controlada se puede</li></ul></section>
<section><h2>Si pasa algo</h2><ul><li>Seguir el plan escrito</li><li>Si tiene adrenalina indicada, aplicarla enseguida</li><li>Llamar al 107 y después a la familia</li><li>No dejarlo solo</li></ul></section>
</div>
<div class="aviso"><b>Señales de urgencia.</b> Falta de aire, hinchazón de labios, lengua o garganta, mareo o desmayo.</div>''', [ESCUELA, ALIM], 'Alergia y escuela', migas=[('alergias.html', 'Alergias')], seccion='alergias.html')

guia('colegas.html', 'Para médicos que derivan', 'Para colegas', 'Cuándo puede servir una interconsulta y qué conviene que traiga el paciente.',
 'Información para pediatras, clínicos, neumonólogos, otorrinolaringólogos y dermatólogos que derivan pacientes a alergia e inmunología en Recoleta.',
f'''<div class="tabla"><table>
<thead><tr><th scope="col">Cuándo derivar</th><th scope="col">Aclaración</th></tr></thead>
<tbody>
{NL.join(f'<tr><th scope="row">{t}</th><td>{x}</td></tr>' for t, x in COLEGA)}
</tbody></table></div>
<p class="siguiente">Antes de derivar: <a href="estudios.html#alergenos">estudios y alérgenos disponibles</a></p>
<div class="bloques">
<section><h2>Qué sirve que traiga</h2><ul><li>Motivo de la derivación y diagnóstico presuntivo</li><li>Medicación actual, con dosis</li><li>Estudios previos: laboratorio, espirometría, imágenes</li><li>Si hubo una reacción: qué, cuándo, en cuánto tiempo y cómo se trató</li></ul></section>
<section><h2>Contacto</h2><p>Teléfono <a href="tel:+541147151383">11 4715 1383</a> o <a href="mailto:{EMAIL}">{EMAIL}</a>. El paciente pide el turno <a href="turnos.html">por WhatsApp</a>.</p><p>No mande datos del paciente por chat: que venga con la derivación.</p></section>
</div>''', [PIEL_TEST, ALIM, PICADURAS, URTICARIA, PENICILINA, DEFENSAS], 'Para colegas', imprimir=False, migas=[('medicos.html', 'Médicos')], seccion='medicos.html')

# ---------------- Cómo llegar ----------------
def mins(k): return round(RUTAS[k] / 80)
pagina('como-llegar.html', f'Cómo llegar · {NOMBRE}',
 'Junín 1390, planta baja, entre Juncal y Peña, Recoleta. Mapa con el camino a pie desde el subte H, estaciones Las Heras y Santa Fe.',
f'''<div class="ancho pagina">
<div class="titulo"><h1>Cómo llegar</h1><div><p>Junín al 1300, casi esquina Peña, a unos 400 metros del Cementerio de la Recoleta.</p>{cta("como-llegar.html")}</div></div>
<div class="llegar">
<figure>
<div class="marco">{MAPA}</div>
<figcaption class="solo-cel">Datos del mapa: © colaboradores de OpenStreetMap</figcaption>
</figure>
<div class="datos">
<div><h2>Junín 1390, planta baja</h2><p class="sub">Entre Juncal y Peña · Recoleta, CABA · C1113</p></div>
<ul class="subte">
<li><i>H</i><div><b>Las Heras</b><small>Av. Las Heras y Pueyrredón</small></div><span class="min">{mins("Las Heras")} min a pie</span></li>
<li><i>H</i><div><b>Santa Fe – Carlos Jáuregui</b><small>Combina con la D en Pueyrredón</small></div><span class="min">{mins("Santa Fe – Carlos Jáuregui")} min a pie</span></li>
</ul>
<div class="botones" style="margin-top:0"><a class="btn lleno" href="{MAPS}">Abrir en Google Maps</a></div>
<figure class="calle">{foto("junin-recoleta", "La calle Junín en Recoleta, con un colectivo y edificios de frente francés", "(max-width:900px) 100vw, 370px")}<figcaption>La calle Junín, en Recoleta. {credito("junin-recoleta")}</figcaption></figure>
</div>
</div>
</div>''', 'Cómo llegar')

# ---------------- Notas ----------------
PUB = [n for n in NOTAS if n.get('publicar', True)]
for n in NOTAS: n['arch'] = f'nota-{n["id"]}.html'; CTA[n['arch']] = n['cta']
CTA['notas.html'] = ('¿No encuentra lo que busca?', 'Saque un turno y consúltelo')

def cuerpo_nota(n, sig):
    fuentes = ' · '.join(f'<a href="{u}">{t}</a>' for t, u in n['f'])
    urg = f'<div class="aviso"><b>Es una urgencia.</b> {ANAFILAXIA}</div>' if n.get('urg') else ''
    secc = NL.join(f'<h2>{t}</h2>{c}' for t, c in n['s'])
    seguir = f'<p class="siguiente">Siga con <a href="{sig["arch"]}">{sig["t"]}</a></p>' if sig else ''
    return f'''<article class="ancho pagina">
<p class="migas"><a href="notas.html">Notas</a> / {n["cat"]}</p>
<div class="titulo"><h1>{n["t"]}</h1><div><p>{n["b"]}</p>{cta(n["arch"])}</div></div>
{urg}
<div class="prosa nota-cuerpo">
{secc}
</div>
<p class="fuentes">Fuentes: {fuentes}. Actualizado el {FECHA_LARGA}. No reemplaza la consulta.</p>
{seguir}
</article>'''

for i, n in enumerate(PUB):
    pagina(n['arch'], f'{n["t"]} · {NOMBRE}', n['desc'], cuerpo_nota(n, PUB[(i + 1) % len(PUB)]), n['t'],
        ld({"@context": "https://schema.org", "@type": "MedicalWebPage", "headline": n['t'], "description": n['desc'], "url": url(n['arch']),
            "inLanguage": "es-AR", "datePublished": FECHA, "dateModified": FECHA, "author": {"@id": BASE + "#consultorio"}, "publisher": CLINICA,
            "citation": [u for _, u in n['f']]}), migas=[('notas.html', 'Notas')], seccion='notas.html')
# Borradores: no van a la web, solo a la hoja de los médicos
(RAIZ / 'borradores').mkdir(exist_ok=True)
for n in NOTAS:
    if not n.get('publicar', True):
        (RAIZ / 'borradores' / n['arch']).write_text(f'<main>{cuerpo_nota(n, None)}</main>', encoding='utf-8', newline='\n')

def item_nota(n): return f'<li><a href="{n["arch"]}"><b>{n["t"]}</b><span>{n["b"]}</span></a></li>'
pagina('notas.html', f'Notas sobre alergia, asma e inmunología · {NOMBRE}',
 'Notas con fuentes sobre rinitis, conjuntivitis, anafilaxia, alergia a la leche y a la penicilina, espirometría, inmunoterapia y defensas.',
f'''<div class="ancho pagina">
<div class="titulo"><h1>Notas</h1><div><p>Explicaciones cortas sobre alergia, asma e inmunología, cada una con sus fuentes.</p>{cta("notas.html")}</div></div>
{NL.join(f'<section class="notas-cat"><h2 class="sub-t">{c}</h2><ul class="notas-lista">{"".join(item_nota(n) for n in PUB if n["cat"] == c)}</ul></section>' for c in CATEGORIAS if any(n["cat"] == c for n in PUB))}
<section class="notas-cat"><h2 class="sub-t">Por alergia</h2><ul class="notas-lista">{"".join(f'<li><a href="{a["arch"]}"><b>{a.get("titulo", a["n"])}</b><span>{a["t"]}</span></a></li>' for a in A)}</ul></section>
</div>''', 'Notas')

# ---------------- Legales ----------------
def legal(arch, t, desc, cuerpo):
    pagina(arch, f'{t} · {NOMBRE}', desc, f'<div class="ancho pagina prosa legal"><h1>{t}</h1><p class="fuentes">Vigente desde el {FECHA_LARGA}.</p>{cta(arch)}{cuerpo}</div>', t)

cook = ('<p>Usamos Google Analytics para contar visitas, solo si lo acepta en el aviso. Puede cambiar de idea con el botón «Cookies» del pie. Google puede procesar esos datos fuera del país.</p>' if GA4 else
        '<p>El sitio no usa cookies propias, ni publicidad, ni herramientas que midan sus visitas. Por eso no le mostramos un aviso para aceptarlas.</p>')
legal('privacidad.html', 'Política de privacidad', 'Qué datos usa el Consultorio de Alergias Borthaburu, para qué y cómo pedir que se corrijan o se borren (Ley 25.326).', f'''
<h2>Quién es responsable</h2><p>{NOMBRE}, Junín 1390, planta baja, Ciudad Autónoma de Buenos Aires. Correo: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Qué pasa cuando usa este sitio</h2><p>El sitio no tiene usuarios ni base de datos. El formulario de turnos arma un mensaje en su teléfono o computadora y abre WhatsApp: nos llega solo si usted lo envía. El servidor donde está alojado puede registrar datos técnicos, como la dirección IP, por seguridad.</p>
<h2>Cookies</h2>{cook}
<h2>Cuando nos escribe o llama</h2><p>Usamos su nombre, su teléfono, su cobertura y lo que nos cuente para darle el turno y responderle. Darnos esos datos es voluntario, pero sin nombre y contacto no podemos agendar el turno. No los vendemos.</p><p>WhatsApp, Google Maps y su proveedor de correo son servicios de otras empresas, con sus propias políticas.</p>
<h2>Datos de salud</h2><p>Son datos sensibles y nadie está obligado a darlos (Ley 25.326, art. 7). Los profesionales de la salud pueden tratarlos para la atención, respetando el secreto profesional (art. 8). Preferimos que los cuente en la consulta y no por chat.</p>
<h2>Sus derechos</h2><p>Puede pedir acceso a sus datos, y que se corrijan, se actualicen o se borren cuando corresponda. Escriba a <a href="mailto:{EMAIL}">{EMAIL}</a>. La ley fija diez días corridos para responder un pedido de acceso y cinco días hábiles para una corrección o un borrado (arts. 14 y 16). Hay datos, como los de la historia clínica, que la ley obliga a conservar.</p><p>El acceso es gratuito a intervalos no menores a seis meses, salvo que acredite un interés legítimo. La Agencia de Acceso a la Información Pública, autoridad de control de la Ley 25.326, recibe las denuncias: <a href="https://www.argentina.gob.ar/aaip">argentina.gob.ar/aaip</a>.</p>''')
legal('terminos.html', 'Términos de uso', 'Condiciones de uso del sitio del Consultorio de Alergias Borthaburu: información médica general, turnos y derechos de autor.', '''
<h2>Para qué es este sitio</h2><p>Para informar sobre el consultorio y facilitar el pedido de turnos. Lo que lee acá es información general: no es un diagnóstico, no reemplaza la consulta y no crea por sí solo una relación entre médico y paciente.</p>
<h2>Urgencias</h2><p>El sitio y el WhatsApp no son para urgencias. Ante una, llame al 107 o vaya a la guardia más cercana.</p>
<h2>Turnos</h2><p>Mandar un mensaje no reserva el turno. Queda confirmado cuando el consultorio le responde con día y hora.</p>
<h2>Compras</h2><p>Acá no se vende ni se cobra nada.</p>
<h2>Fotos y textos</h2><p>El logo, los textos y las fotos de los médicos son del consultorio. Las otras fotos y el mapa tienen licencias libres, detalladas en <a href="creditos.html">Créditos</a>.</p>
<h2>Enlaces</h2><p>Enlazamos a sitios de otros como fuente. No manejamos su contenido.</p>
<h2>Ley aplicable</h2><p>Rigen las leyes de la República Argentina.</p>''')
LIC = {'CC BY-SA 4.0': 'by-sa/4.0', 'CC BY-SA 3.0': 'by-sa/3.0', 'CC BY-SA 2.0': 'by-sa/2.0'}
def licencia(l):
    if l in LIC: return f'<a href="https://creativecommons.org/licenses/{LIC[l]}/deed.es">{l}</a>'
    return '<a href="https://creativecommons.org/publicdomain/zero/1.0/deed.es">CC0</a>' if l == 'CC0' else 'Dominio público'
obras = ''.join(f'<li><a href="{H.escape(c["pag"])}">{H.escape(c["titulo"])}</a>, de {H.escape(c["autor"])}. {licencia(c["lic"])}.</li>' for c in CREDITOS.values())
legal('creditos.html', 'Créditos de las fotos', 'Autores y licencias de las fotos y del mapa usados en el sitio.', f'''
<p>Salen de Wikimedia Commons y de la colección de dominio público de rawpixel. Las recortamos y las achicamos. Las versiones recortadas de las fotos CC BY-SA se comparten con la misma licencia que la original.</p><ul>{obras}</ul>
<h2>Mapa</h2><p>Dibujado con datos de <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>, © sus colaboradores, licencia ODbL.</p>
<h2>Tipografías</h2><p>Gelasio y Source Sans 3, con licencia SIL Open Font License.</p>
<h2>Fotos de los médicos</h2><p>Del consultorio.</p>''')

# ---------------- Errores y direcciones viejas ----------------
def error(arch, t, txt, botones):
    w(arch, f'''<!DOCTYPE html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>{t} · {NOMBRE}</title>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#e6e9ed;color:#16191f;font:18px/1.5 "Segoe UI",system-ui,sans-serif}}main{{max-width:34rem;padding:24px}}h1{{font:400 42px/1.1 Georgia,serif;margin:0 0 12px}}a{{color:#1e4fb8;font-weight:600;display:inline-block;padding:10px 18px 10px 0}}</style></head>
<body><main><h1>{t}</h1><p>{txt}</p><p>{botones}</p></main></body></html>
''')
error('404.html', 'Esa página no está', 'Puede que la dirección haya cambiado. Pruebe por acá:', f'<a href="/">Inicio</a> <a href="/alergias.html">Alergias</a> <a href="/turnos.html">Turnos</a> <a href="/como-llegar.html">Cómo llegar</a> <a href="{WA}">WhatsApp</a>')
error('500.html', 'El sitio está con un problema', 'Vuelva a probar en unos minutos. Mientras tanto, los turnos siguen por WhatsApp o teléfono.', f'<a href="{WA}">WhatsApp 11 3602 1480</a> <a href="tel:+541147151383">Llamar al 11 4715 1383</a>')
for viejo, nuevo in [('Home.html', 'index.html'), ('Practicas.html', 'estudios.html')]:
    w(viejo, f'<!DOCTYPE html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{url(nuevo)}"><meta http-equiv="refresh" content="0; url={nuevo}"><title>{NOMBRE}</title></head><body><p><a href="{nuevo}">Ir a la página</a></p></body></html>\n')

# ---------------- Archivos técnicos ----------------
ent = 'Allow: /' if PERMITIR_ENTRENAMIENTO_IA else 'Disallow: /'
w('robots.txt', f'''# {NOMBRE}
User-agent: *
Allow: /

# Buscadores con IA: leen el sitio para citarlo en sus respuestas
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
Allow: /

# Entrenamiento de modelos
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
{ent}

Sitemap: {BASE}sitemap.xml
''')
w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  ''.join(f'<url><loc>{url(p[0])}</loc><lastmod>{FECHA}</lastmod></url>\n' for p in PAGINAS) + '</urlset>\n')
cab = f'''# {NOMBRE}

> Consultorio médico de alergia e inmunología en Recoleta, Buenos Aires. Pruebas de alergia, espirometría, alergia a medicamentos y alergia laboral. Turnos por WhatsApp.

- Dirección: Junín 1390, planta baja, entre Juncal y Peña, Recoleta, Ciudad Autónoma de Buenos Aires (C1113), Argentina
- Turnos por WhatsApp: +54 9 11 3602 1480
- Teléfono: +54 11 4715 1383
- Correo: {EMAIL}
- Horario: lunes, martes y jueves de 9 a 18; miércoles y viernes de 9 a 12; sábados y domingos cerrado
- Coberturas: OSDE y Omint; por otras hay que consultar
- Médicos: Dr. Pedro H. Borthaburu, Dr. Eduardo Bacigaluppi, Dr. Héctor Suli
- No atiende urgencias: ante una, SAME 107 o guardia
'''
LEGALES = ('privacidad.html', 'terminos.html', 'creditos.html')
def lista_md(ps): return NL.join(f'- [{c}]({url(a)}): {d}' for a, c, d, _ in ps)
esal = [p for p in PAGINAS if p[0].startswith(('alergia', 'nota-')) or p[0] in ('escuela.html', 'notas.html')]
w('llms.txt', cab + '\n## El consultorio\n\n' + lista_md([p for p in PAGINAS if p not in esal and p[0] not in LEGALES]) +
  '\n\n## Alergias\n\n' + lista_md(esal) + '\n\n## Optional\n\n' + lista_md([p for p in PAGINAS if p[0] in LEGALES]) + '\n')
w('llms-full.txt', cab + ''.join(f'\n---\n\nPágina: {url(a)}\n\n{t}\n' for a, c, d, t in PAGINAS if a not in LEGALES))
w('.well-known/security.txt', f'Contact: mailto:{EMAIL}\nExpires: 2027-12-20T00:00:00Z\nPreferred-Languages: es, en\nCanonical: {BASE}.well-known/security.txt\n')
w('sitio.js', (HER / 'sitio.js').read_text(encoding='utf-8'))
w('manifest.json', json.dumps({"name": NOMBRE, "short_name": "Borthaburu", "lang": "es-AR", "start_url": "./", "display": "browser", "background_color": "#e6e9ed", "theme_color": "#e6e9ed",
  "icons": [{"src": f"img/icono-{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)]}, ensure_ascii=False, indent=1) + '\n')
ga_s, ga_c = (' https://www.googletagmanager.com', ' https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com') if GA4 else ('', '')
w('.htaccess', (HER / 'htaccess.txt').read_text(encoding='utf-8').replace('@GA_S@', ga_s).replace('@GA_C@', ga_c))

# ---------------- Íconos, a partir del isotipo ----------------
z = zipfile.ZipFile(RAIZ / 'Redes-Consultorio-Borthaburu.zip')
mk = Image.open(io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith('logo-mask.png'))))).convert('RGBA')
al = mk.getchannel('A')
if al.getextrema()[0] == 255: al = mk.convert('L')
al = al.crop(al.getbbox())
al = al.crop((0, 0, int(al.width * .262), al.height)); al = al.crop(al.getbbox())
for n, nom in ((512, 'icono-512'), (192, 'icono-192'), (180, 'apple-touch-icon'), (64, 'favicon')):
    k = n * .76 / max(al.size); a = al.resize((round(al.width * k), round(al.height * k)), Image.LANCZOS)
    f = Image.new('RGB', (n, n), '#e6e9ed'); f.paste('#16191f', ((n - a.width) // 2, (n - a.height) // 2, (n - a.width) // 2 + a.width, (n - a.height) // 2 + a.height), a)
    f.save(WEB / f'img/{nom}.png', optimize=True)
Image.open(WEB / 'img/icono-192.png').save(WEB / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
print(len(PAGINAS), 'páginas; logo', mk.size)
