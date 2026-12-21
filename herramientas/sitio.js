// Consultorio de Alergias Borthaburu: lo poco que se mueve en el sitio.
(function () {
  // Horario habitual. 0 = domingo. No contempla feriados.
  var HORARIO = { 1: [9, 18], 2: [9, 18], 3: [9, 12], 4: [9, 18], 5: [9, 12] };
  var DIAS = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
  var INICIALES = ['E', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'];
  var lista = function (sel, en) { return Array.prototype.slice.call((en || document).querySelectorAll(sel)); };

  function ahoraBA() {
    var p = {};
    new Intl.DateTimeFormat('en-US', {
      timeZone: 'America/Argentina/Buenos_Aires', weekday: 'short', month: 'numeric', hour: 'numeric', minute: 'numeric', hour12: false
    }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    return { dia: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday), mes: Number(p.month), hora: Number(p.hour) % 24 + Number(p.minute) / 60 };
  }
  var t = ahoraBA();

  function textoCerrado() {
    var h = HORARIO[t.dia];
    if (h && t.hora < h[0]) return 'Cerrado ahora. Horario habitual: hoy desde las ' + h[0] + ' h';
    for (var i = 1; i <= 7; i++) {
      var d = (t.dia + i) % 7;
      if (HORARIO[d]) return 'Cerrado ahora. Próximo horario: ' + (i === 1 ? 'mañana' : DIAS[d]) + ' a las ' + HORARIO[d][0] + ' h';
    }
  }
  lista('[data-estado]').forEach(function (el) {
    var h = HORARIO[t.dia];
    if (h && t.hora >= h[0] && t.hora < h[1]) {
      el.textContent = 'En horario de atención, hasta las ' + h[1] + ' h';
      el.classList.add('abierto');
    } else el.textContent = textoCerrado();
  });

  var fila = document.querySelector('.horario [data-dia="' + t.dia + '"]');
  if (fila) fila.classList.add('hoy');

  // Barra de meses, en las tarjetas y en las notas
  function nivelesDe(c) {
    var v = c.getAttribute('data-meses') || '', n = {};
    if (v === 'todo') { for (var m = 1; m <= 12; m++) n[m] = 2; return n; }
    v.split(',').forEach(function (par) { var x = par.split(':'); if (x[0]) n[Number(x[0])] = Number(x[1]); });
    return n;
  }
  lista('[data-meses]').forEach(function (c) {
    var barra = c.querySelector('.meses'), n = nivelesDe(c);
    if (!barra) return;
    for (var mes = 1; mes <= 12; mes++) {
      var s = document.createElement('span');
      s.textContent = INICIALES[mes - 1];
      s.className = (n[mes] ? 'n' + n[mes] : '') + (mes === t.mes ? ' hoy' : '');
      barra.appendChild(s);
    }
  });

  lista('[data-imprimir]').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });

  // Buscador de preguntas: sin tildes ni mayúsculas
  var buscar = document.querySelector('[data-buscar]');
  if (buscar) {
    var llano = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    var grupos = lista('.faq'), aviso = document.querySelector('[data-sin]');
    buscar.addEventListener('input', function () {
      var palabras = llano(buscar.value).split(/\s+/).filter(Boolean), total = 0;
      grupos.forEach(function (g) {
        var hay = 0;
        lista('details', g).forEach(function (d) {
          var texto = llano(d.textContent), si = palabras.every(function (p) { return texto.indexOf(p) >= 0; });
          d.hidden = !si; if (si) hay++;
          if (!palabras.length) d.open = false;
        });
        g.hidden = !hay; total += hay;
      });
      aviso.hidden = !palabras.length;
      aviso.textContent = !palabras.length ? '' : total ? (total === 1 ? '1 pregunta' : total + ' preguntas') : 'No está esa palabra. Pruebe con otra o escríbanos por WhatsApp.';
    });
  }

  // Menú flotante de turnos: se cierra con Escape o tocando afuera, y se corre cuando aparece el pie
  var menu = document.querySelector('.menu-turnos');
  if (menu) {
    document.addEventListener('click', function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });
    var pie = document.querySelector('.pie');
    if (pie && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { menu.classList.toggle('oculto', es[0].isIntersecting && !menu.open); }).observe(pie);
    }
  }

  // Carrusel: lo que está en temporada va primero
  var carrusel = document.querySelector('.carrusel');
  if (carrusel) {
    var tarjetas = lista('.alergia', carrusel);
    var orden = function (c) {
      var m = c.getAttribute('data-meses');
      return !m ? 3 : m === 'todo' ? 1 : (nivelesDe(c)[t.mes] || 0) >= 2 ? 0 : 2;
    };
    tarjetas.forEach(function (c) {
      if (orden(c) !== 0) return;
      c.classList.add('temporada');
      var marca = document.createElement('span');
      marca.className = 'ahora'; marca.textContent = 'En temporada';
      c.appendChild(marca);
    });
    tarjetas.sort(function (a, b) { return orden(a) - orden(b); }).forEach(function (c) { carrusel.appendChild(c); });
    var mover = function (dir) {
      carrusel.scrollBy({ left: dir * (tarjetas[0].getBoundingClientRect().width + 14), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    };
    lista('[data-mover]').forEach(function (b) { b.addEventListener('click', function () { mover(Number(b.getAttribute('data-mover'))); }); });
    carrusel.addEventListener('keydown', function (e) {
      if (e.target !== carrusel) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); mover(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); mover(-1); }
    });
  }

  // Formulario de turnos: arma el mensaje y abre WhatsApp. No guarda nada ni lo manda a otro lado.
  var form = document.querySelector('[data-turno]');
  if (form) {
    var nombre = form.elements.nombre, error = document.getElementById('e-nombre');
    var marcar = function (mal) {
      error.hidden = !mal;
      if (mal) nombre.setAttribute('aria-invalid', 'true'); else nombre.removeAttribute('aria-invalid');
    };
    nombre.addEventListener('input', function () { if (nombre.value.trim()) marcar(false); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!nombre.value.trim()) { marcar(true); nombre.focus(); return; }
      var texto = 'Hola! Quería solicitar un turno.\nNombre: ' + nombre.value.trim() +
        '\nCobertura: ' + form.elements.cobertura.value + '\nTurno: ' + form.elements.tipo.value;
      var url = 'https://wa.me/5491136021480?text=' + encodeURIComponent(texto);
      var estado = form.querySelector('[data-estado-form]'), a = document.createElement('a');
      estado.textContent = 'Listo. Falta que toque enviar en WhatsApp. ';
      a.href = url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Si no se abrió, toque acá.';
      estado.appendChild(a);
      medir('turno_formulario');
      window.open(url, '_blank', 'noopener');
    });
  }

  // Medición: solo existe si hay un código de Google Analytics cargado y la persona acepta.
  var GA = document.documentElement.getAttribute('data-ga');
  function medir(evento) { if (window.gtag) window.gtag('event', evento); }
  function leer() { try { return localStorage.getItem('medicion'); } catch (e) { return null; } }
  function guardar(v) { try { localStorage.setItem('medicion', v); } catch (e) { /* sin almacenamiento */ } }
  function encender() {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date()); window.gtag('config', GA);
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA;
    document.head.appendChild(s);
  }
  function preguntar() {
    if (document.querySelector('.galletas')) return;
    var d = document.createElement('div');
    d.className = 'galletas'; d.setAttribute('role', 'region'); d.setAttribute('aria-label', 'Cookies');
    d.innerHTML = '<p>¿Nos deja contar su visita con Google Analytics? Usa cookies. <a href="privacidad.html">Privacidad</a></p>' +
      '<div class="botones"><button type="button" class="btn" data-v="no">No</button><button type="button" class="btn" data-v="si">Sí</button></div>';
    d.addEventListener('click', function (e) {
      var v = e.target.getAttribute('data-v'), antes = leer();
      if (!v) return;
      guardar(v); d.remove();
      if (v === 'si' && antes !== 'si') encender();
      if (v === 'no' && antes === 'si') location.reload();
    });
    document.body.appendChild(d);
  }
  if (GA) {
    if (leer() === 'si') encender(); else if (leer() !== 'no') preguntar();
    lista('[data-cookies]').forEach(function (b) { b.addEventListener('click', preguntar); });
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a');
      if (!a) return;
      if (a.href.indexOf('https://wa.me/') === 0) medir('clic_whatsapp');
      if (a.href.indexOf('tel:') === 0) medir('clic_telefono');
      if (a.href.indexOf('https://maps.app.goo.gl/') === 0) medir('clic_mapa');
    });
  }
})();
