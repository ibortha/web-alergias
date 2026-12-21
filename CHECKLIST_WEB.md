# Checklist de la web · 21 de diciembre de 2026

El sitio está en `web/`. Todavía no se subió al hosting.
Los textos se cambian en `herramientas/contenido.py`. Después se corre `python -X utf8 herramientas/armar.py` y `python -X utf8 herramientas/unir.py`.

## Hecho

| Tema | Qué quedó |
|---|---|
| Buscadores e IA | `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt` |
| Seguridad | `.well-known/security.txt` y encabezados de seguridad en `.htaccess` |
| Íconos | favicon, ícono de iPhone, 192 y 512 px, `manifest.json` |
| SEO | título y descripción por página, canonical, Open Graph, datos estructurados (consultorio, médicos, migas, preguntas, notas médicas) |
| Velocidad | fotos WebP en dos tamaños con carga diferida, tipografías propias, compresión y caché |
| Errores | páginas 404 y 500; las direcciones viejas (`Home.html`, `Practicas.html`) redirigen |
| Páginas | Inicio, Alergias, 7 notas, Estudios, Médicos, Turnos, Preguntas, Cómo llegar |
| Contacto | formulario de 3 campos que abre WhatsApp, botón flotante en celular, mapa propio |
| Legales | Privacidad (Ley 25.326), Términos, Créditos de fotos |
| Accesibilidad | textos alternativos, etiquetas en el formulario, salto al contenido, uso con teclado |
| Medición | lista para Google Analytics con aviso de cookies; apagada hasta cargar el código |

## Falta, y lo tienen que hacer ustedes

1. **Renovar el certificado HTTPS. Va primero:** hoy está vencido y el sitio nuevo usa direcciones https.
2. Que los médicos lean y aprueben todos los textos médicos.
3. Pasar las matrículas (M.N.) de los tres médicos.
4. Confirmar si atienden alergia a alimentos y a mascotas, y los datos de inmunoterapia.
5. Que un abogado revise Privacidad y Términos, y si la publicidad necesita autorización previa (Ley 17.132, art. 10).
6. Subir el contenido de `web/`, incluidos `.htaccess` y `.well-known` (pueden aparecer ocultos).
7. Con el https andando, activar en `.htaccess` las líneas marcadas. HSTS, una semana después.
8. Crear Google Search Console y Bing Webmaster, y enviar `sitemap.xml`.
9. Crear Google Analytics 4 y poner el código en `GA4`, en `herramientas/armar.py`.
10. Completar la ficha de Google Maps con los mismos datos.
11. Pedir al hosting copias de seguridad automáticas. Opcional: Cloudflare y un aviso de caída.
12. Medir con PageSpeed cuando esté online.
13. Renovar `security.txt` antes del 20/12/2027.

## No va en este sitio

| Pedido | Motivo |
|---|---|
| Testimonios, casos de éxito, precios | La Ley 17.132, art. 10, limita la publicidad médica y no permite anunciar precios ni ventajas económicas |
| Carrito, pagos, botón de arrepentimiento | No se vende nada online |
| `ads.txt` | No hay publicidad de terceros |
| Pixel de Meta, grabaciones de Clarity | Pueden revelar a otras empresas qué problema de salud consulta cada persona |
| Chatbot con IA | Necesita servidor y puede dar consejos médicos equivocados; WhatsApp cubre los turnos |
| Captcha | El formulario no envía nada a un servidor |
| Newsletter | No hay quien la escriba ni una base para guardar los correos |
