"""Textos del sitio. Se edita acá y se vuelve a correr armar.py."""

WA = 'https://wa.me/5491136021480?text=Hola!%20Quer%C3%ADa%20solicitar%20un%20turno.'

INTRAMED = ('IntraMed: calendario de pólenes en Buenos Aires', 'https://www.intramed.net/content/epoca-algida-para-los-alergicos-por-el-polen')
HERALD = ('Buenos Aires Herald: mapa de los plátanos porteños (UBA)', 'https://buenosairesherald.com/?p=1090454')
POLVO = ('MedlinePlus: alergias, asma y polvo', 'https://medlineplus.gov/spanish/ency/patientinstructions/000487.htm')
MAYO_ANA = ('Mayo Clinic: anafilaxia', 'https://www.mayoclinic.org/es/diseases-conditions/anaphylaxis/symptoms-causes/syc-20351468')

ANAFILAXIA = 'Si aparece falta de aire, hinchazón de labios, lengua o garganta, mareo o desmayo, es una urgencia: llamá al 107 o andá a la guardia más cercana. No esperes a que se pase.'

ALERGIAS = [
 dict(id='pastos', n='Pastos', sub='Gramíneas de plazas y parques', cuando='Por temporada', meses='9:1,10:2,11:3,12:3,1:1',
  alt='Espiga de raigrás en flor, con los sacos de polen colgando',
  t='El pasto larga polen de fines de septiembre a principios de enero. Pican la nariz y los ojos, y los días de viento es peor.',
  desc='Alergia al polen de pastos en Buenos Aires: en qué meses aparece, cómo se nota, qué ayuda en casa y cómo se estudia.',
  s=[('Cuándo aparece', '<p>En Buenos Aires las gramíneas polinizan desde fines de septiembre hasta principios de enero. Las fechas se corren según cómo vino el invierno y cuánto llovió.</p><p>El viento y el tiempo seco levantan polen. La lluvia limpia el aire y suele dar un respiro.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos en serie y picazón de nariz</li><li>Agüita o nariz tapada</li><li>Ojos rojos, que pican y lagrimean</li><li>En algunas personas, tos, chillido en el pecho o falta de aire</li></ul>'),
     ('Qué ayuda', '<ul><li>Ventilar un rato corto y cerrar los días de viento</li><li>Viajar con las ventanillas cerradas</li><li>No cortar el pasto vos</li><li>Bañarte y cambiarte de ropa al volver de la plaza</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a> que incluye pólenes de pastos. Si hay síntomas en el pecho, el médico puede sumar una espirometría.</p>')],
  f=[INTRAMED]),
 dict(id='platano', n='Plátano', sub='El árbol de las veredas porteñas', cuando='Por temporada', meses='8:1,9:3,10:2',
  alt='Calle de Colegiales, en Buenos Aires, cubierta por plátanos a los dos lados',
  t='Poliniza al empezar la primavera. Muchos lo confunden con un resfrío que no se va.',
  desc='Alergia al plátano de sombra en Buenos Aires: cuándo poliniza, cómo distinguirla de un resfrío y qué estudio la confirma.',
  s=[('Cuándo aparece', '<p>El plátano empieza a polinizar a fines de agosto. Lo más fuerte es septiembre, y según el año sigue en octubre. Es uno de los árboles más comunes en las veredas de la Ciudad, así que es difícil esquivarlo.</p>'),
     ('¿Alergia o resfrío?', '<ul><li>El resfrío suele irse en una o dos semanas. La alergia sigue mientras hay polen.</li><li>La alergia pica: nariz, ojos, paladar. El resfrío, casi nunca.</li><li>La fiebre no es de la alergia.</li><li>Si te pasa todos los años en la misma época, vale la pena estudiarlo.</li></ul>'),
     ('Qué ayuda', '<ul><li>Anteojos de sol en la calle</li><li>Lavarte la cara y las manos al llegar</li><li>No secar la ropa afuera los días de viento</li><li>Consultar antes de la temporada, no en el peor momento</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a>. Que te moleste la pelusa no alcanza para saber que es alergia al plátano: puede irritar a cualquiera.</p>')],
  f=[INTRAMED, HERALD]),
 dict(id='acaros', n='Ácaros', sub='Polvo de la casa', cuando='Todo el año', meses='todo',
  alt='Ácaro del polvo visto con mucho aumento sobre una tela',
  t='Viven en colchones, almohadas y alfombras. No se ven, y los síntomas suelen ser peores al despertar.',
  desc='Alergia a los ácaros del polvo: síntomas, qué cambiar en el dormitorio y cómo se confirma con una prueba en la piel.',
  s=[('Dónde están', '<p>En el colchón, la almohada, las frazadas, las alfombras y los peluches. Les gustan el calor y la humedad. No es falta de limpieza: hay en todas las casas.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos y nariz tapada al despertarte</li><li>Picazón de ojos o de nariz al tender la cama o barrer</li><li>Tos de noche</li><li>En algunas personas, asma</li></ul>'),
     ('Qué ayuda', '<ul><li>Fundas antiácaros en colchón y almohada</li><li>Lavar la ropa de cama una vez por semana con agua caliente, de 54 a 60 °C</li><li>Sacar alfombras y peluches del dormitorio</li><li>Trapo húmedo en vez de plumero</li><li>Ventilar y bajar la humedad</li></ul><p>Hacé varias juntas, empezando por la cama.</p>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a>. Conviene confirmarlo antes de gastar en fundas y aparatos.</p>')],
  f=[POLVO]),
 dict(id='mascotas', n='Gatos y perros', sub='Mascotas', cuando='Todo el año', meses='todo',
  alt='Gato naranja y blanco asomado a una ventana',
  t='El problema no es el pelo: son proteínas de la piel y la saliva. Por eso raparlo no lo resuelve.',
  desc='Alergia a gatos y perros: qué la provoca, por qué no hay razas hipoalergénicas y qué hacer si convivís con uno.',
  s=[('Qué la provoca', '<p>Proteínas que están en la caspa, la saliva y la orina del animal. Se pegan al pelo, a los sillones y a la ropa. Los gatos suelen dar más alergia que los perros.</p><p>No hay razas de verdad hipoalergénicas, aunque algunas pierdan menos pelo.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos, ojos rojos o picazón cerca del animal</li><li>Ronchas donde te lamió o te rasguñó</li><li>Tos o chillido en el pecho en una casa con gatos</li></ul>'),
     ('Si vivís con uno', '<ul><li>Que no entre al dormitorio</li><li>Lavarte las manos después de tocarlo</li><li>Menos alfombras y telas en la casa</li><li>Aspirar y ventilar seguido</li></ul><p>Antes de pensar en regalarlo, confirmá que la alergia sea a él. Puede ser a los ácaros.</p>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a> con extractos de gato y de perro.</p>')],
  f=[('Mayo Clinic: alergia a las mascotas', 'https://www.mayoclinic.org/es/diseases-conditions/pet-allergy/symptoms-causes/syc-20352192'),
     ('Academia Americana de Pediatría: mascotas', 'https://www.healthychildren.org/Spanish/health-issues/conditions/allergies-asthma/Paginas/When-Pets-Are-the-Problem.aspx')]),
 dict(id='medicamentos', n='Medicamentos', sub='Y medios de contraste', cuando='En cualquier momento', meses='', urg=True,
  alt='Blíster de cápsulas de antibiótico, dos ya usadas',
  t='Antibióticos, antiinflamatorios, anestésicos, contrastes. No toda reacción es alergia, y vale la pena saberlo.',
  desc='Reacciones a medicamentos y contrastes: cómo saber si es alergia, qué anotar y cómo se estudia en el consultorio.',
  s=[('¿Fue alergia?', '<p>No siempre. Un dolor de panza por un antibiótico suele ser un efecto adverso, no una alergia. Y hay ronchas que aparecen durante una infección y no por el remedio.</p><p>Cargar toda la vida con un «soy alérgico» sin estudiar te puede dejar sin el mejor tratamiento.</p>'),
     ('Cómo se nota', '<ul><li>Ronchas o sarpullido, enseguida o varias horas después</li><li>Picazón</li><li>Hinchazón de cara o labios</li><li>En los casos graves, falta de aire o desmayo</li></ul>'),
     ('Qué anotar', '<ul><li>Nombre del remedio y dosis</li><li>Para qué lo tomabas</li><li>Cuánto tardó en aparecer la reacción</li><li>Qué otros remedios tomabas</li><li>Fotos de la piel, si sacaste</li></ul><p>Si te tienen que hacer un estudio con contraste y ya tuviste una reacción, avisá antes.</p>'),
     ('Cómo se estudia', '<p>Lo más importante es la historia: qué pasó y en qué orden. Según el caso, el médico pide análisis (IgE total, IgE específicas, TDBH) u otras pruebas. No pruebes en tu casa a ver si te vuelve a pasar.</p>')],
  f=[('MedlinePlus: alergias a medicamentos', 'https://medlineplus.gov/spanish/ency/article/000819.htm'), ('NIH: alergias a medicamentos', 'https://salud.nih.gov/articulo/alergias-a-medicamentos')]),
 dict(id='alimentos', n='Alimentos', sub='Chicos y grandes', cuando='En cualquier momento', meses='', urg=True,
  alt='Tabla con almendras, castañas de cajú, nueces, maníes y pistachos',
  t='Ronchas, hinchazón o malestar después de comer. Primero hay que saber si es alergia o intolerancia.',
  desc='Alergia a alimentos: diferencia con la intolerancia, señales de urgencia, qué anotar antes de la consulta y cómo se estudia.',
  s=[('¿Alergia o intolerancia?', '<p>En la alergia participa el sistema inmunitario, y a veces alcanza con una cantidad mínima. La intolerancia, como la de la lactosa, es un problema para digerir: molesta, pero se maneja distinto.</p>'),
     ('Cómo se nota', '<ul><li>Ronchas o picazón al rato de comer</li><li>Hinchazón de labios o párpados</li><li>Picazón en la boca con algunas frutas</li><li>Vómitos o dolor de panza</li></ul><p>En chicos, las reacciones graves suelen ser por maní, frutos secos, pescado, mariscos o leche.</p>'),
     ('Qué anotar', '<ul><li>Qué comiste, con la marca si era envasado</li><li>Cuánto tardó en aparecer</li><li>Cuánto duró</li><li>Si habías hecho ejercicio, o tomado alcohol o algún remedio</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta, <a href="estudios.html">pruebas en la piel</a> y análisis cuando hacen falta. Un resultado positivo solo no alcanza para sacar un alimento: se lee junto con lo que te pasó. No le saques alimentos a un chico por tu cuenta.</p>')],
  f=[MAYO_ANA, ('MedlinePlus: alergia a los alimentos', 'https://medlineplus.gov/spanish/foodallergy.html')]),
 dict(id='laboral', n='Laboral', sub='Lo que aparece en el trabajo', cuando='En cualquier momento', meses='',
  alt='Manos amasando harina sobre una tabla de madera',
  t='Empeora en el trabajo y mejora el fin de semana o en vacaciones. Harina, látex, productos químicos.',
  desc='Alergia laboral: señales para sospecharla, sustancias más comunes y qué llevar a la consulta.',
  s=[('La pista principal', '<p>Mejora los fines de semana o en vacaciones y vuelve al retomar. A veces engaña: los síntomas pueden aparecer horas después de salir del trabajo.</p>'),
     ('Qué la provoca', '<ul><li>Harina, en panaderías y cocinas</li><li>Látex de los guantes</li><li>Polvo de madera y de granos</li><li>Productos químicos</li><li>Animales, en veterinarias y laboratorios</li></ul>'),
     ('Cómo se nota', '<ul><li>Estornudos, ojos rojos, nariz tapada</li><li>Tos, chillido en el pecho o falta de aire</li><li>Manos con ronchas, rojas o agrietadas</li></ul><p>Si hay síntomas en el pecho, no lo dejes pasar: seguir expuesto puede dejar un daño permanente.</p>'),
     ('Qué llevar', '<ul><li>Qué hacés y con qué productos trabajás</li><li>Las fichas de seguridad, si las conseguís</li><li>Un registro de una o dos semanas: día, síntomas y si trabajaste</li></ul>')],
  f=[('Mayo Clinic: asma ocupacional', 'https://www.mayoclinic.org/es/diseases-conditions/occupational-asthma/symptoms-causes/syc-20375772'),
     ('CDC / NIOSH: asma relacionada con el trabajo', 'https://www.cdc.gov/niosh/asthma/es/about/acerca-del-asma-relacionada-con-el-trabajo.html')]),
]

SINTOMAS = [
 ('Estornudos, nariz tapada, agüita', 'Rinitis alérgica', ['pastos', 'platano', 'acaros', 'mascotas']),
 ('Ojos rojos que pican y lagrimean', 'Conjuntivitis alérgica', ['pastos', 'platano', 'mascotas']),
 ('Tos, chillido en el pecho, falta de aire', 'Asma', ['acaros', 'pastos', 'mascotas', 'laboral']),
 ('Ronchas que van y vienen', 'Urticaria. Si se hincha la piel, angioedema', ['medicamentos', 'alimentos']),
 ('Piel seca, roja y que pica, sobre todo en chicos', 'Dermatitis atópica', ['acaros', 'alimentos']),
 ('Piel irritada donde algo te tocó', 'Dermatitis de contacto', ['laboral']),
]

# título, qué es, más detalle, foto, texto alternativo
ESTUDIOS = [
 ('Consulta de alergia e inmunología', 'Todo empieza acá. Contás qué te pasa, cuándo y desde cuándo, y el médico decide si hace falta algún estudio.',
  '<p>Traé los estudios que tengas y la lista de remedios que tomás.</p>', None, ''),
 ('Pruebas de alergia en la piel', 'Se ponen gotas de distintos alérgenos en el antebrazo y se hace una punción muy superficial. Si sos alérgico, aparece una roncha chica en ese punto.',
  '<p>También se llama prick test o TPPC. Los antialérgicos pueden tapar el resultado. El médico te dice cuáles dejar y cuántos días antes. No suspendas nada por tu cuenta.</p>', 'prueba-piel', 'Prueba de alergia en el antebrazo con un aplicador plástico'),
 ('Alergia a medicamentos y contrastes', 'Si tuviste una reacción con un remedio, una anestesia o un contraste, se busca la causa y qué alternativas hay.',
  '<p>Según el caso se piden análisis de sangre: IgE total, IgE específicas, TDBH. <a href="alergia-medicamentos.html">Qué anotar antes de venir</a>.</p>', None, ''),
 ('Espirometría computada', 'Mide cuánto aire movés y a qué velocidad. Soplás fuerte en una boquilla, usás un broncodilatador, esperás unos 15 minutos y repetís.',
  '<p>Se usa para estudiar el asma y otras causas de falta de aire. No suspendas los inhaladores por tu cuenta: preguntá antes del estudio.</p>', 'espirometria', 'Una persona sopla en la boquilla de un espirómetro'),
 ('Alergia laboral', 'Para síntomas que aparecen o empeoran en el trabajo. Se buscan las sustancias que los provocan.',
  '<p>Si podés, traé el nombre de los productos con los que trabajás. <a href="alergia-laboral.html">Más sobre alergia laboral</a>.</p>', None, ''),
 ('Inmunoterapia sublingual', 'Tratamiento que se pone debajo de la lengua, para algunos alérgenos del aire. Requiere diagnóstico médico previo.',
  '<p>El médico evalúa en la consulta si es una opción para vos.</p>', None, ''),
]

MEDICOS = [('dr-borthaburu', 'Dr. Pedro H. Borthaburu'), ('dr-bacigaluppi', 'Dr. Eduardo Bacigaluppi'), ('dr-suli', 'Dr. Héctor Suli')]

PREGUNTAS = [
 ('Turnos', [
  ('¿Cómo pido un turno?', f'Por WhatsApp al <a href="{WA}">11 3602 1480</a> o por teléfono al <a href="tel:+541147151383">11 4715 1383</a>. También podés usar el formulario de <a href="turnos.html">Turnos</a>, que te arma el mensaje.'),
  ('¿Qué coberturas atienden?', 'OSDE y Omint. Si tenés otra, escribinos antes de sacar turno.'),
  ('¿En qué horario atienden?', 'Lunes, martes y jueves de 9 a 18. Miércoles y viernes de 9 a 12. Sábados y domingos está cerrado.'),
  ('¿Qué llevo a la primera consulta?', 'Credencial, documento, estudios anteriores y la lista de los remedios que tomás. Si tuviste ronchas y ya se fueron, una foto ayuda mucho.'),
  ('¿Dónde queda?', 'En Junín 1390, planta baja, entre Juncal y Peña, Recoleta. En <a href="como-llegar.html">Cómo llegar</a> está el mapa con el camino desde el subte.')]),
 ('Estudios', [
  ('¿Tengo que dejar el antialérgico antes de la prueba en la piel?', 'Casi siempre sí, porque tapa el resultado. Cuántos días antes depende del remedio: preguntanos por el que tomás. No dejes otra medicación por tu cuenta.'),
  ('¿Duele la prueba en la piel?', 'Es una punción muy superficial. Molesta un poco y, si da positivo, ese punto pica un rato.'),
  ('¿Para qué sirve la espirometría?', 'Mide cómo entra y sale el aire de los pulmones. Ayuda a estudiar el asma y otras causas de falta de aire.'),
  ('¿Me puedo hacer las pruebas sin consulta?', 'No. Primero te ve el médico, que decide si hacen falta y cuáles.')]),
 ('Alergias', [
  ('¿Cómo sé si es alergia o resfrío?', 'La alergia pica, no da fiebre y puede durar semanas. El resfrío suele irse en una o dos semanas. Si te pasa todos los años en la misma época, conviene estudiarlo.'),
  ('¿Se puede empezar con alergia de grande?', 'Sí. Puede aparecer a cualquier edad, incluso con algo que siempre toleraste.'),
  ('¿Cuándo es una urgencia?', 'Falta de aire, hinchazón de labios, lengua o garganta, mareo o desmayo. No esperes turno: llamá al 107 o andá a la guardia más cercana.')]),
]
