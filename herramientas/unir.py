"""Junta todas las páginas en un solo HTML con todo adentro (CSS, JS, imágenes)."""
import re, base64, pathlib, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent
W, OUT = RAIZ / 'web', RAIZ / 'Consultorio-Borthaburu.html'
PAGS = [p.stem for p in W.glob('*.html') if p.stem[0] != '_' and p.stem not in ('Home', 'Practicas', '404', '500')]
PAGS.sort(key=lambda p: p != 'index')

def data_uri(p):
    ext = p.suffix.lower().lstrip('.'); mime = 'image/jpeg' if ext in ('jpg', 'jpeg') else 'image/' + ext
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()

def imgs(s):
    # tarjetas y grilla usan la versión chica; las notas, la grande
    s = re.sub(r'src="img/([\w-]+)\.webp" srcset="[^"]*" sizes="[^"]*(?:272|280)px"', r'src="img/\1-chica.webp"', s)
    s = re.sub(r' srcset="[^"]*" sizes="[^"]*"', '', s)
    return re.sub(r'(src|href)="img/([^"]+)"', lambda m: f'{m.group(1)}="{data_uri(W / "img" / m.group(2))}"', s)

def links(s):
    s = re.sub(r'href="[\w-]+\.html#([\w-]+)"', r'href="#\1"', s)
    for p in PAGS:
        s = s.replace(f'href="{p}.html"', f'href="#{p}"')
    return s

base = (W / 'index.html').read_text(encoding='utf-8')
head = base.split('<link rel="stylesheet" href="estilos.css">')[0]
head = head.replace('<title>Consultorio de Alergias Borthaburu · Alergia e Inmunología en Recoleta</title>', '<title>Consultorio de Alergias Borthaburu</title>')
jsonld = re.search(r'<script type="application/ld\+json">.*?</script>', base, re.S).group(0)
header = re.search(r'<a class="saltar".*?</header>', base, re.S).group(0).replace(' aria-current="page"', '')
footer = re.search(r'<footer class="pie">.*?</footer>\n<details class="menu-turnos">.*?</details>', base, re.S).group(0)
head = re.sub(r'<link rel="(?:manifest|preload|apple-touch-icon)"[^>]*>\n|<link rel="icon" href="favicon.ico"[^>]*>\n', '', head)

secciones = []
for p in PAGS:
    h = (W / f'{p}.html').read_text(encoding='utf-8')
    main = re.search(r'<main id="contenido">\n(.*?)\n</main>', h, re.S).group(1)
    titulo = re.search(r'<title>(.*?)</title>', h).group(1)
    secciones.append(f'<section class="vista" id="{p}" data-titulo="{titulo}">\n{main}\n</section>')

css = (W / 'estilos.css').read_text(encoding='utf-8') + '''
/* Una sola página: se muestra una vista por vez */
.vista{display:none}
.vista.activa{display:block}
'''
css = re.sub(r'url\((fuentes/[^)]+)\)', lambda m: 'url(data:font/woff2;base64,' + base64.b64encode((W / m.group(1)).read_bytes()).decode() + ')', css)
js = (W / 'sitio.js').read_text(encoding='utf-8')
nav_js = '''
(function () {
  var vistas = document.querySelectorAll('.vista');
  function mostrar() {
    var ancla = document.getElementById((location.hash || '#index').slice(1));
    var vista = (ancla && ancla.closest('.vista')) || document.getElementById('index'), id = vista.id;
    vistas.forEach(function (v) { v.classList.toggle('activa', v.id === id); });
    var menu = document.querySelector('.menu-turnos'); if (menu) menu.open = false;
    document.querySelectorAll('.nav a').forEach(function (a) {
      if (a.getAttribute('href') === '#' + id || (a.getAttribute('href') === '#' + (id.indexOf('alergia-') === 0 ? 'alergias' : { escuela: 'alergias', 'antes-de-venir': 'turnos', colegas: 'medicos' }[id]))) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    document.title = document.getElementById(id).getAttribute('data-titulo');
    if (ancla && ancla !== vista && vista.contains(ancla)) ancla.scrollIntoView(); else window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', mostrar);
  mostrar();
})();
'''
html = (head + f'<style>\n{css}</style>\n{jsonld}\n</head>\n<body>\n{header}\n<main id="contenido">\n'
        + '\n'.join(secciones) + f'\n</main>\n{footer}\n<script>\n{js}\n{nav_js}</script>\n</body>\n</html>\n')
html = links(imgs(html))
OUT.write_text(html, encoding='utf-8', newline='\n')
print(OUT, round(len(html) / 1024), 'KB')
