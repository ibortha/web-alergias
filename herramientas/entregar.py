"""Arma lo que sale de la carpeta: el ZIP para el hosting y la hoja que completan los médicos.
Correr después de armar.py."""
import html, json, pathlib, re, zipfile

R = pathlib.Path(__file__).resolve().parent.parent
W = R / 'web'

# ---------- ZIP ----------
LEEME = '''CÓMO SUBIR LA WEB

Antes de empezar
- Tener la aprobación de los médicos sobre los textos.
- Pedirle al hosting (Towebs) un certificado HTTPS para alergiaborthaburu.com.ar, con y sin www.
  Hoy el servidor muestra uno que es del panel del hosting y venció el 22/8/2026.

Pasos
1. Entrar al administrador de archivos del hosting.
2. Descargar una copia completa de lo que hay hoy en la carpeta pública (suele llamarse public_html).
   Sirve para volver atrás si algo sale mal.
3. Subir todo lo que está DENTRO de la carpeta "public_html" de este ZIP a la carpeta pública del hosting.
4. Activar "mostrar archivos ocultos" y revisar que hayan subido .htaccess y la carpeta .well-known.
   Si ya había un .htaccess, no lo pises sin mirarlo: puede tener reglas del hosting.
5. Abrir el sitio en el celular y probar: el botón de WhatsApp, el formulario de Turnos, el mapa
   y una dirección que no exista (tiene que salir la página de error propia).
6. Con el candado HTTPS andando, activar las líneas marcadas en .htaccess.

Si aparece un error 500 apenas subís, cambiale el nombre a .htaccess por htaccess-apagado.txt
y avisale al hosting: el sitio funciona igual sin ese archivo.
'''
z = R / 'Web-para-subir.zip'
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
    f.writestr('LEEME.txt', '\ufeff' + LEEME.replace('\n', '\r\n'))
    for p in sorted(W.rglob('*')):
        if p.is_file():
            f.write(p, 'public_html/' + p.relative_to(W).as_posix())
print(z.name, z.stat().st_size // 1024, 'KB')

# ---------- Hoja para los médicos ----------
BOR = R / 'borradores'
PAGS = [p.stem for p in sorted(W.glob('alergia-*.html'))] + [p.stem for p in sorted(W.glob('nota-*.html'))] + [p.stem for p in sorted(BOR.glob('nota-*.html'))] + ['estudios', 'preguntas', 'antes-de-venir', 'escuela', 'colegas']
TITULO = {'estudios': 'Estudios y tratamientos', 'preguntas': 'Preguntas frecuentes', 'antes-de-venir': 'Antes de venir', 'escuela': 'Alergia y escuela', 'colegas': 'Para colegas'}

def limpio(s):
    s = re.search(r'<main[^>]*>(.*)</main>', s, re.S).group(1)
    s = re.sub(r'<(svg|figure|form|script|input|label|nav)\b.*?</\1>|<(img|input)\b[^>]*>', '', s, flags=re.S)
    s = re.sub(r'<(\w+) class="(?:migas|siguiente|cta|botones|meses[^"]*|sin-resultado|registro[^"]*)"[^>]*>.*?</\1>', '', s, flags=re.S)
    s = re.sub(r'<a [^>]*href="(https://[^"]*)"[^>]*>(.*?)</a>', lambda m: m[2] if 'wa.me' in m[1] else f'<a href="{m[1]}" target="_blank" rel="noopener">{m[2]}</a>', s, flags=re.S)
    s = re.sub(r'<a (?![^>]*target=)[^>]*>(.*?)</a>', r'\1', s, flags=re.S)
    s = re.sub(r'<summary>(.*?)</summary>', r'<h3>\1</h3>', s, flags=re.S)
    s = re.sub(r'</?(details|section|div|article|header)\b[^>]*>', '\n', s)
    s = re.sub(r'<(h1)[^>]*>.*?</h1>', '', s, flags=re.S)
    return re.sub(r' (id|class|data-[\w-]+|role|style|aria-[\w-]+)(="[^"]*")?', '', s)

def h1(s): return html.unescape(re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))).strip()

# (clave, pregunta, tipo o opciones)
DATOS = [
 ('Matrículas y nombres', [
  ('Los nombres figuran así: Dr. Pedro H. Borthaburu, Dr. Eduardo Bacigaluppi y Dr. Héctor Suli. ¿Hay que completar o corregir alguno?', 'texto'),
  ('M.N. del Dr. Pedro H. Borthaburu', 'texto'), ('M.N. del Dr. Eduardo Bacigaluppi', 'texto'), ('M.N. del Dr. Héctor Suli', 'texto'),
  ('¿Se escribe Héctor (con tilde) o Hector?', ['Héctor', 'Hector']), ('¿Los tres autorizan que se use su foto en la web?', ['Sí', 'No'])]),
 ('Qué atienden', [
  ('¿Desde qué edad atienden?', 'texto'), ('¿Hacen la prueba del parche?', ['Sí', 'No']),
  ('¿Hacen videoconsulta?', ['Sí', 'No']), ('Inmunoterapia sublingual: ¿para qué alérgenos?', 'texto'),
  ('La lista de alérgenos está en el texto «Estudios y tratamientos». ¿Hay que sumar o sacar alguno?', 'texto')]),
 ('Enfermedades que atienden', [(f'¿Atienden {x}?', ['Sí', 'No']) for x in (
  'rinitis y conjuntivitis alérgica', 'asma, tos o broncoespasmo de origen alérgico', 'urticaria y angioedema', 'dermatitis atópica y de contacto', 'alergia a alimentos',
  'alergia a medicamentos', 'alergia a picaduras de insectos', 'anafilaxia (estudio y prevención)', 'inmunodeficiencias')] + [('¿Falta alguna?', 'texto')]),
 ('Turnos', [
  ('El horario es lunes, martes y jueves de 9 a 18, miércoles y viernes de 9 a 12. ¿Está bien?', ['Sí', 'No']),
  ('Coberturas: OSDE y Omint. ¿Hay que sumar o sacar alguna?', 'texto'), ('¿Qué hacen los feriados?', 'texto')]),
]

n = 0
def campo(q, t):
    global n; n += 1; k = f'd{n}'
    if t == 'texto': return f'<div class="q"><label for="{k}">{q}</label><input type="text" id="{k}" data-q="{html.escape(q)}"></div>'
    ops = ''.join(f'<label><input type="radio" name="{k}" value="{o}" data-q="{html.escape(q)}"> {o}</label>' for o in t)
    return f'<fieldset class="q"><legend>{q}</legend><div class="ops">{ops}</div></fieldset>'

datos = ''.join(f'<h2>{t}</h2>' + ''.join(campo(*q) for q in qs) for t, qs in DATOS)
textos = ''
for i, a in enumerate(PAGS):
    p = W / f'{a}.html'; borrador = not p.exists(); p = BOR / f'{a}.html' if borrador else p
    s = p.read_text(encoding='utf-8'); t = TITULO.get(a) or h1(s) + (' (borrador, no está en la web)' if borrador else '')
    textos += f'''<details class="tx" data-t="{html.escape(t)}"><summary><span>{t}</span><em></em></summary>
<div class="cuerpo">{limpio(s)}</div>
<fieldset class="q rev"><legend>{t}: ¿está bien?</legend><div class="ops"><label><input type="radio" name="t{i}" value="Aprobado"> Aprobado</label><label><input type="radio" name="t{i}" value="Corregir"> Hay que corregir</label></div>
<label for="n{i}">Qué cambiar</label><textarea id="n{i}" rows="3"></textarea></fieldset></details>
'''

css = ''.join(re.findall(r'@font-face\{[^}]*\}', (W / 'estilos.css').read_text(encoding='utf-8')))
import base64
css = re.sub(r'url\(([^)]+)\)', lambda m: 'url(data:font/woff2;base64,' + base64.b64encode((W / m[1]).read_bytes()).decode() + ')', css)
css += '''
*{box-sizing:border-box}body{margin:0;background:#e6e9ed;color:#16191f;font:400 18px/1.5 "Source Sans 3",system-ui,sans-serif}
main{max-width:820px;margin:0 auto;padding:40px 24px 140px}h1,h2,summary span{font-family:Gelasio,Georgia,serif;font-weight:400;line-height:1.15}
h1{font-size:44px;margin:0 0 12px}h2{font-size:28px;margin:44px 0 6px}a{color:#1e4fb8}p{margin:0 0 10px}.ley{color:#525866;max-width:60ch}
.q{border:0;border-bottom:1px solid #c4cad3;margin:0;padding:16px 0}.q legend,.q>label{font-weight:600;padding:0;display:block;margin-bottom:8px}
input[type=text],textarea{width:100%;min-height:48px;padding:10px 12px;border:1px solid #6b7280;border-radius:4px;background:#fff;color:inherit;font:inherit}
.ops{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:6px}.ops label{display:flex;align-items:center;gap:8px;min-height:44px;padding:6px 16px;border:1px solid #6b7280;background:#f4f5f7;cursor:pointer}
.ops input{width:18px;height:18px;margin:0;accent-color:#1e4fb8}.ops label:has(:checked){border-color:#1e4fb8;background:#d5e0f7}
.tx{border-bottom:1px solid #c4cad3}.tx summary{cursor:pointer;padding:16px 0;display:flex;justify-content:space-between;gap:16px;align-items:baseline;list-style:none}
.tx summary::-webkit-details-marker{display:none}.tx summary span{font-size:24px}.tx em{font-style:normal;font-weight:600;font-size:16px;color:#1e4fb8;white-space:nowrap}.tx em.mal{color:#b42318}
.cuerpo{background:#f4f5f7;padding:20px 24px;margin-bottom:8px}.cuerpo h2{font-size:22px;margin:20px 0 4px}.cuerpo h3{font-size:18px;margin:16px 0 2px}.cuerpo dl{margin:8px 0}.cuerpo dt{font-weight:600}.cuerpo dd{margin:0 0 6px}
.cuerpo table{border-collapse:collapse;width:100%}.cuerpo td,.cuerpo th{text-align:left;vertical-align:top;padding:8px;border:1px solid #c4cad3}
.barra{position:fixed;left:0;right:0;bottom:0;background:#16191f;color:#e6e9ed;padding:12px 24px;display:flex;flex-wrap:wrap;gap:12px 20px;justify-content:center;align-items:center}
button{font:600 17px/1.2 "Source Sans 3",sans-serif;min-height:46px;padding:10px 20px;border-radius:999px;border:0;background:#1e4fb8;color:#fff;cursor:pointer}:focus-visible{outline:3px solid #1e4fb8;outline-offset:3px}.barra :focus-visible{outline-color:#fff}
#manual{max-width:820px;margin:20px auto 0}#manual[hidden]{display:none}
@media print{.barra,#manual{display:none}body{background:#fff;font-size:11pt}main{padding:0}.cuerpo{background:none;padding:0}.q{break-inside:avoid}}
'''
js = r'''
var K='borthaburu-revision-2',$=function(s,b){return Array.from((b||document).querySelectorAll(s))};
function id(e){return e.type==='radio'?e.name:e.id}
function leer(){try{return JSON.parse(localStorage.getItem(K))||{}}catch(e){return {}}}
var est=leer();
$('input,textarea').forEach(function(e){var v=est[id(e)];if(v!=null){if(e.type==='radio')e.checked=e.value===v;else e.value=v}});
function pintar(){var r=0,tot=0;$('.tx').forEach(function(d){var c=d.querySelector(':checked'),m=d.querySelector('em');tot++;if(c)r++;m.textContent=c?c.value:'Sin revisar';m.className=c&&c.value==='Corregir'?'mal':''});
 document.getElementById('cuenta').textContent=r+' de '+tot+' textos revisados'}
document.addEventListener('input',function(e){if(e.target.id==='salida')return;est[id(e.target)]=e.target.value;try{localStorage.setItem(K,JSON.stringify(est))}catch(x){}pintar()});
function texto(){var o=['REVISIÓN DE LA WEB','','DATOS'],v={};
 $('[data-q]').forEach(function(e){var q=e.dataset.q;if(!(q in v))v[q]='';if(e.type==='radio'){if(e.checked)v[q]=e.value}else v[q]=e.value.trim()});
 Object.keys(v).forEach(function(q){o.push('- '+q+' '+(v[q]||'(sin responder)'))});o.push('','TEXTOS');
 $('.tx').forEach(function(d){var c=d.querySelector(':checked'),n=d.querySelector('textarea').value.trim();o.push('- '+d.dataset.t+': '+(c?c.value:'sin revisar')+(n?'. '+n:''))});return o.join('\n')}
document.getElementById('copiar').addEventListener('click',function(){var t=texto(),b=this,s=document.getElementById('salida');
 function mano(){document.getElementById('manual').hidden=false;s.value=t;s.focus();s.select()}
 if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(t).then(function(){b.textContent='Copiado';setTimeout(function(){b.textContent='Copiar respuestas'},2500)},mano);else mano()});
window.addEventListener('beforeprint',function(){$('.tx').forEach(function(d){d.open=true})});
pintar();
'''
doc = f'''<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Revisión de la web · para los médicos</title><style>{css}</style></head><body><main>
<h1>Revisión de la web</h1>
<p class="ley">Para el Dr. Pedro H. Borthaburu, el Dr. Eduardo Bacigaluppi y el Dr. Héctor Suli. Primero hay unos datos que faltan y después los textos médicos, uno por página. Las respuestas quedan guardadas en este navegador. Al terminar, toque «Copiar respuestas» y mándelas por WhatsApp o mail. También se puede imprimir y completar a mano.</p>
{datos}
<h2>Textos médicos</h2>
<p class="ley">Toque cada título para leerlo. Incluye las fuentes que se usaron.</p>
{textos}<div id="manual" hidden><label for="salida"><b>Copie este texto</b></label><textarea id="salida" rows="12" readonly></textarea></div>
</main><div class="barra"><span id="cuenta" role="status"></span><button id="copiar" type="button">Copiar respuestas</button></div><script>{js}</script></body></html>'''
o = R / 'Para-los-medicos.html'
o.write_text(doc, encoding='utf-8', newline='\n')
print(o.name, o.stat().st_size // 1024, 'KB,', len(PAGS), 'textos')
