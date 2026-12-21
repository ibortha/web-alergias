"""Textos del sitio. Se edita acá y se vuelve a correr armar.py."""

WA = 'https://wa.me/5491136021480?text=Hola!%20Quer%C3%ADa%20solicitar%20un%20turno.'

INTRAMED = ('IntraMed: calendario de pólenes en Buenos Aires', 'https://www.intramed.net/content/epoca-algida-para-los-alergicos-por-el-polen')
HERALD = ('Buenos Aires Herald: mapa de los plátanos porteños (UBA)', 'https://buenosairesherald.com/?p=1090454')
POLVO = ('MedlinePlus: alergias, asma y polvo', 'https://medlineplus.gov/spanish/ency/patientinstructions/000487.htm')
MAYO_ANA = ('Mayo Clinic: anafilaxia', 'https://www.mayoclinic.org/es/diseases-conditions/anaphylaxis/symptoms-causes/syc-20351468')
PIEL_TEST = ('MedlinePlus: pruebas en la piel', 'https://medlineplus.gov/spanish/ency/article/003519.htm')
PICADURAS = ('MedlinePlus: mordeduras y picaduras de insectos', 'https://medlineplus.gov/spanish/ency/article/000033.htm')
URTICARIA = ('MedlinePlus: urticaria', 'https://medlineplus.gov/spanish/ency/article/000845.htm')
ALIM = ('MedlinePlus: alergia alimentaria', 'https://medlineplus.gov/spanish/ency/article/000817.htm')
PENICILINA = ('Colegio Americano de Alergia, Asma e Inmunología: penicilina', 'https://acaai.org/wp-content/uploads/2026/02/ACAAI_PenicillinAllergy_24_Spanish.pdf')
IGG = ('AAAAI: el mito de los paneles de IgG, en inglés', 'https://www.aaaai.org/tools-for-the-public/conditions-library/allergies/igg-food-test')
DEFENSAS = ('Fundación Jeffrey Modell: señales de inmunodeficiencia primaria', 'https://res.cloudinary.com/info4pi/image/upload/v1777039811/JMF_10_Signs_SPANISH_Illustrated_77edcf2b64.pdf')
ESCUELA = ('MedlinePlus: asma y la escuela', 'https://medlineplus.gov/spanish/ency/patientinstructions/000019.htm')

MOHO = ('MedlinePlus: alergias, asma y mohos', 'https://medlineplus.gov/spanish/ency/patientinstructions/000488.htm')
EPA = ('Agencia de Protección Ambiental de Estados Unidos: el moho y la salud', 'https://espanol.epa.gov/cai/el-moho-y-la-salud')
SAP = ('Sociedad Argentina de Pediatría: reacciones a betalactámicos', 'https://sap.org.ar/docs/publicaciones/archivosarg/2019/v117n1a32.pdf')

ANAFILAXIA = 'Si aparece falta de aire, hinchazón de labios, lengua o garganta, mareo o desmayo, es una urgencia: llame al 107 o vaya a la guardia más cercana. No espere a que se pase.'

ALERGIAS = [
 dict(id='pastos', n='Pastos', sub='Gramíneas de plazas y parques', cuando='Por temporada', meses='9:1,10:2,11:3,12:3,1:1',
  alt='Espiga de raigrás en flor, con los sacos de polen colgando',
  t='El pasto larga polen de fines de septiembre a principios de enero. Pican la nariz y los ojos, y los días de viento es peor.',
  desc='Alergia al polen de pastos en Buenos Aires: en qué meses aparece, cómo se nota, qué ayuda en casa y cómo se estudia.',
  s=[('Cuándo aparece', '<p>En Buenos Aires las gramíneas polinizan desde fines de septiembre hasta principios de enero. Las fechas se corren según cómo vino el invierno y cuánto llovió.</p><p>El viento y el tiempo seco levantan polen. La lluvia limpia el aire y suele dar un respiro.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos en serie y picazón de nariz</li><li>Agüita o nariz tapada</li><li>Ojos rojos, que pican y lagrimean</li><li>En algunas personas, tos, chillido en el pecho o falta de aire</li></ul>'),
     ('Qué ayuda', '<ul><li>Ventilar un rato corto y cerrar los días de viento</li><li>Viajar con las ventanillas cerradas</li><li>Que otra persona corte el pasto</li><li>Bañarse y cambiarse de ropa al volver de la plaza</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a> que incluye pólenes de raigrás (Lolium), Poa y festucas. Si hay síntomas en el pecho, el médico puede sumar una espirometría.</p>')],
  f=[INTRAMED]),
 dict(id='platano', n='Plátano', sub='El árbol de las veredas porteñas', cuando='Por temporada', meses='8:1,9:3,10:2',
  alt='Calle de Colegiales, en Buenos Aires, cubierta por plátanos a los dos lados',
  t='Poliniza al empezar la primavera. Muchos lo confunden con un resfrío que no se va.',
  desc='Alergia al plátano de sombra en Buenos Aires: cuándo poliniza, cómo distinguirla de un resfrío y qué estudio la confirma.',
  s=[('Cuándo aparece', '<p>El plátano empieza a polinizar a fines de agosto. Lo más fuerte es septiembre, y según el año sigue en octubre. Es uno de los árboles más comunes en las veredas de la Ciudad, así que es difícil esquivarlo.</p>'),
     ('¿Alergia o resfrío?', '<ul><li>El resfrío suele irse en una o dos semanas. La alergia sigue mientras hay polen.</li><li>La alergia pica: nariz, ojos, paladar. El resfrío, casi nunca.</li><li>La fiebre no es de la alergia.</li><li>Si le pasa todos los años en la misma época, vale la pena estudiarlo.</li></ul>'),
     ('Qué ayuda', '<ul><li>Anteojos de sol en la calle</li><li>Lavarse la cara y las manos al llegar</li><li>No secar la ropa afuera los días de viento</li><li>Consultar antes de la temporada, no en el peor momento</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a>. Que le moleste la pelusa no alcanza para saber que es alergia al plátano: puede irritar a cualquiera.</p><p>También se estudian el tilo y otros árboles, de floración temprana y tardía. Vea <a href="estudios.html#alergenos">la lista completa</a>.</p>')],
  f=[INTRAMED, HERALD]),
 dict(id='acaros', n='Ácaros', sub='Polvo de la casa', cuando='Todo el año', meses='todo',
  alt='Ácaro del polvo visto con mucho aumento sobre una tela',
  t='Viven en colchones, almohadas y alfombras. No se ven, y los síntomas suelen ser peores al despertar.',
  desc='Alergia a los ácaros del polvo: síntomas, qué cambiar en el dormitorio y cómo se confirma con una prueba en la piel.',
  s=[('Dónde están', '<p>En el colchón, la almohada, las frazadas, las alfombras y los peluches. Les gustan el calor y la humedad. No es falta de limpieza: hay en todas las casas.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos y nariz tapada al despertarse</li><li>Picazón de ojos o de nariz al tender la cama o barrer</li><li>Tos de noche</li><li>En algunas personas, asma</li></ul>'),
     ('Qué ayuda', '<ul><li>Fundas antiácaros en colchón y almohada</li><li>Lavar la ropa de cama una vez por semana con agua caliente, de 54 a 60 °C</li><li>Sacar alfombras y peluches del dormitorio</li><li>Trapo húmedo en vez de plumero</li><li>Ventilar y bajar la humedad</li></ul><p>Haga varias juntas, empezando por la cama.</p>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a>. Conviene confirmarlo antes de gastar en fundas y aparatos.</p>')],
  f=[POLVO]),
 dict(id='hongos', n='Hongos', sub='Humedad y moho', cuando='Todo el año', meses='todo', titulo='Hongos y humedad',
  alt='Mandarina cubierta de moho blanco y verde, entre otras sanas',
  t='El moho larga esporas que no se ven y flotan en el aire. Crece donde hay humedad: el baño, el lavadero, una pared con filtración.',
  desc='Alergia a los hongos de humedad: cómo se nota, dónde crece el moho en casa, qué ayuda y cómo se estudia.',
  s=[('Dónde están', '<p>Adentro, en baños, lavaderos, sótanos y paredes húmedas. También en alfombras, libros, peluches o empapelados que tomaron humedad.</p><p>Afuera, en la tierra, las hojas caídas y las plantas mojadas.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos y agüita en la nariz</li><li>Ojos rojos</li><li>A veces, sarpullido</li><li>En personas con <a href="alergia-asma.html">asma</a>, puede disparar un ataque</li></ul><p>El moho también irrita la nariz, los ojos y la garganta de quien no es alérgico. Por eso conviene estudiarlo.</p>'),
     ('Qué ayuda', '<ul><li>Arreglar la pérdida o la filtración: sin humedad, el moho no crece</li><li>Secar lo que se mojó dentro de las 24 a 48 horas</li><li>Lavar el moho de azulejos y superficies duras con agua y detergente, y secar bien</li><li>Usar el extractor o ventilar después de bañarse</li><li>No dejar ropa ni toallas mojadas amontonadas</li><li>Que otra persona junte las hojas secas</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a>. Se estudian Alternaria, Cladosporium, Aspergillus, Penicillium, Fusarium, Mucor y Rhizopus.</p>')],
  f=[MOHO, EPA]),
 dict(id='mascotas', n='Gatos y perros', sub='Mascotas y otros animales', cuando='Todo el año', meses='todo',
  alt='Gato naranja y blanco asomado a una ventana',
  t='El problema no es el pelo: son proteínas de la piel y la saliva. Por eso raparlo no lo resuelve.',
  desc='Alergia a gatos y perros: qué la provoca, por qué no hay razas hipoalergénicas y qué hacer si convive con uno.',
  s=[('Qué la provoca', '<p>Proteínas que están en la caspa, la saliva y la orina del animal. Se pegan al pelo, a los sillones y a la ropa. Los gatos suelen dar más alergia que los perros.</p><p>No hay razas de verdad hipoalergénicas, aunque algunas pierdan menos pelo.</p>'),
     ('Cómo se nota', '<ul><li>Estornudos, ojos rojos o picazón cerca del animal</li><li>Ronchas donde el animal lamió o rasguñó</li><li>Tos o chillido en el pecho en una casa con gatos</li></ul>'),
     ('Si vive con uno', '<ul><li>Que no entre al dormitorio</li><li>Lavarse las manos después de tocarlo</li><li>Menos alfombras y telas en la casa</li><li>Aspirar y ventilar seguido</li></ul><p>Antes de pensar en regalarlo, confirme que la alergia sea a él. Puede ser a los ácaros.</p>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">prueba en la piel</a> con extractos de gato y de perro. También se estudia la alergia a caballo, conejo, cobayo y plumas.</p>')],
  f=[('Mayo Clinic: alergia a las mascotas', 'https://www.mayoclinic.org/es/diseases-conditions/pet-allergy/symptoms-causes/syc-20352192'),
     ('Academia Americana de Pediatría: mascotas', 'https://www.healthychildren.org/Spanish/health-issues/conditions/allergies-asthma/Paginas/When-Pets-Are-the-Problem.aspx')]),
 dict(id='medicamentos', n='Medicamentos', sub='Y medios de contraste', cuando='En cualquier momento', meses='', urg=True,
  alt='Blíster de cápsulas de antibiótico, dos ya usadas',
  t='Antibióticos, antiinflamatorios, anestésicos, contrastes. No toda reacción es alergia, y vale la pena saberlo.',
  desc='Reacciones a medicamentos y contrastes: cómo saber si es alergia, qué anotar y cómo se estudia en el consultorio.',
  s=[('¿Fue alergia?', '<p>No siempre. Un dolor de panza por un antibiótico suele ser un efecto adverso, no una alergia. Y hay ronchas que aparecen durante una infección y no por el remedio.</p><p>Cargar toda la vida con un «soy alérgico» sin estudiar puede dejar a la persona sin el mejor tratamiento. Con la penicilina es muy común: en Estados Unidos, más de 9 de cada 10 personas que dicen ser alérgicas no lo son.</p>'),
     ('Cómo se nota', '<ul><li>Ronchas o sarpullido, enseguida o varias horas después</li><li>Picazón</li><li>Hinchazón de cara o labios</li><li>En los casos graves, falta de aire o desmayo</li></ul>'),
     ('Qué anotar', '<ul><li>Nombre del remedio y dosis</li><li>Para qué lo tomaba</li><li>Cuánto tardó en aparecer la reacción</li><li>Qué otros remedios tomaba</li><li>Fotos de la piel, si sacó</li></ul><p>Si le tienen que hacer un estudio con contraste y ya tuvo una reacción, avise antes.</p>'),
     ('Cómo se estudia', '<p>Lo más importante es la historia: qué pasó y en qué orden. Según el caso, el médico pide <a href="estudios.html">análisis de sangre</a> o un Test de Provocación Progresiva y Controlada (TPPC), que se hace bajo control médico. No pruebe en su casa a ver si le vuelve a pasar.</p>')],
  f=[('MedlinePlus: alergias a medicamentos', 'https://medlineplus.gov/spanish/ency/article/000819.htm'), ('NIH: alergias a medicamentos', 'https://salud.nih.gov/articulo/alergias-a-medicamentos'), PENICILINA]),
 dict(id='alimentos', n='Alimentos', sub='Chicos y grandes', cuando='En cualquier momento', meses='', urg=True,
  alt='Tabla con almendras, castañas de cajú, nueces, maníes y pistachos',
  t='Ronchas, hinchazón o malestar después de comer. Primero hay que saber si es alergia o intolerancia.',
  desc='Alergia a alimentos: diferencia con la intolerancia, señales de urgencia, qué anotar antes de la consulta y cómo se estudia.',
  s=[('¿Alergia o intolerancia?', '<p>En la alergia participa el sistema inmunitario, y a veces alcanza con una cantidad mínima. La intolerancia, como la de la lactosa, es un problema para digerir: molesta, pero se maneja distinto.</p>'),
     ('Cómo se nota', '<ul><li>Ronchas o picazón al rato de comer</li><li>Hinchazón de labios o párpados</li><li>Picazón en la boca con algunas frutas</li><li>Vómitos o dolor de panza</li></ul><p>En chicos, las reacciones graves suelen ser por maní, frutos secos, pescado, mariscos o leche.</p>'),
     ('Qué anotar', '<ul><li>Qué comió, con la marca si era envasado</li><li>Cuánto tardó en aparecer</li><li>Cuánto duró</li><li>Si había hecho ejercicio, o tomado alcohol o algún remedio</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta, <a href="estudios.html">pruebas en la piel</a> y análisis cuando hacen falta. Un resultado positivo solo no alcanza para sacar un alimento: se lee junto con lo que le pasó. No le saque alimentos a un chico por su cuenta.</p><p>Se estudian leche, huevo, trigo, maíz, soja, maní, pescado, mariscos y otros. <a href="estudios.html#alergenos">Ver la lista</a>.</p><p>Los paneles de IgG que prometen decirle qué alimentos le caen mal no sirven para esto: tener IgG a lo que uno come es normal.</p>')],
  f=[MAYO_ANA, ALIM, IGG]),
 dict(id='laboral', n='Laboral', sub='Lo que aparece en el trabajo', cuando='En cualquier momento', meses='',
  alt='Manos amasando harina sobre una tabla de madera',
  t='Empeora en el trabajo y mejora el fin de semana o en vacaciones. Harina, látex, productos químicos.',
  desc='Alergia laboral: señales para sospecharla, sustancias más comunes y qué llevar a la consulta.',
  s=[('La pista principal', '<p>Mejora los fines de semana o en vacaciones y vuelve al retomar. A veces engaña: los síntomas pueden aparecer horas después de salir del trabajo.</p>'),
     ('Qué la provoca', '<ul><li>Harina, en panaderías y cocinas</li><li>Látex de los guantes</li><li>Polvo de madera y de granos</li><li>Productos químicos</li><li>Animales, en veterinarias y laboratorios</li></ul>'),
     ('Cómo se nota', '<ul><li>Estornudos, ojos rojos, nariz tapada</li><li>Tos, chillido en el pecho o falta de aire</li><li>Manos con ronchas, rojas o agrietadas</li></ul><p>Si hay síntomas en el pecho, no lo deje pasar: seguir expuesto puede dejar un daño permanente.</p>'),
     ('Qué llevar', '<ul><li>Qué hace y con qué productos trabaja</li><li>Las fichas de seguridad, si las consigue</li><li>Un registro de una o dos semanas: día, síntomas y si trabajó</li></ul>')],
  f=[('Mayo Clinic: asma ocupacional', 'https://www.mayoclinic.org/es/diseases-conditions/occupational-asthma/symptoms-causes/syc-20375772'),
     ('CDC / NIOSH: asma relacionada con el trabajo', 'https://www.cdc.gov/niosh/asthma/es/about/acerca-del-asma-relacionada-con-el-trabajo.html')]),
 dict(id='piel', n='Piel', sub='Ronchas, eccema, picazón', cuando='En cualquier momento', meses='', urg=True, titulo='Urticaria y dermatitis',
  alt='Una mano rasca un antebrazo enrojecido',
  t='Urticaria, dermatitis atópica y dermatitis de contacto pican las tres, pero no son lo mismo ni se estudian igual.',
  desc='Urticaria, dermatitis atópica y dermatitis de contacto: cómo distinguirlas, cuándo consultar y qué llevar a la consulta.',
  s=[('Urticaria', '<p>Ronchas que pican, cambian de forma y se van en minutos u horas para salir en otro lado. Es raro que una misma roncha dure más de dos días.</p><p>Pueden dispararla un remedio, un alimento, una infección, el frío o la presión sobre la piel. Muchas veces no se encuentra la causa. Si sigue más de seis semanas se llama crónica.</p>'),
     ('Dermatitis atópica', '<p>Piel seca que pica mucho, sobre todo en pliegues de codos y rodillas. En bebés suele empezar por la cara. Va y viene durante años.</p><p>Es frecuente en personas con asma o rinitis, pero no la causa una alergia. El frío, la lana, los perfumes y el estrés la pueden empeorar.</p>'),
     ('Dermatitis de contacto', '<p>Aparece donde algo tocó la piel: un aro, un reloj, una tintura, un guante, una crema. Si es alérgica, puede tardar uno o dos días en salir, y por eso cuesta darse cuenta.</p><p>También puede ser irritación, sin alergia, por jabones o detergentes.</p>'),
     ('Qué llevar', '<ul><li>Fotos de la piel en el peor momento</li><li>Cuánto duró cada roncha</li><li>Los productos sospechosos, o una foto de la etiqueta</li><li>Los remedios que tomó esos días</li></ul>')],
  f=[URTICARIA, ('dermatitis atópica', 'https://medlineplus.gov/spanish/ency/article/000853.htm'), ('dermatitis de contacto', 'https://medlineplus.gov/spanish/ency/article/000869.htm')]),
 dict(id='asma', n='Asma', sub='Tos, silbido, falta de aire', cuando='Todo el año', meses='', titulo='Asma y alergia',
  urg='Mucha dificultad para respirar, no poder hablar de corrido, labios azulados o mucho sueño durante un ataque: llame al 107 o vaya a la guardia más cercana.',
  alt='Inhalador celeste sobre fondo claro',
  t='Los bronquios se inflaman y se cierran. En muchas personas lo dispara una alergia, y saber cuál ayuda a prevenir.',
  desc='Asma y alergia: síntomas, qué dispara los ataques, señales de urgencia y para qué sirve la espirometría.',
  s=[('Cómo se nota', '<ul><li>Tos, muchas veces de noche</li><li>Silbido al respirar</li><li>Pecho apretado</li><li>Falta de aire al correr o subir escaleras</li></ul><p>A veces la tos es el único síntoma. Entre un ataque y otro puede sentirse bien.</p>'),
     ('Qué la dispara', '<ul><li><a href="alergia-acaros.html">Ácaros</a>, <a href="alergia-pastos.html">pólenes</a>, <a href="alergia-mascotas.html">mascotas</a> y <a href="alergia-hongos.html">hongos</a></li><li>Resfríos y otros virus</li><li>Humo de cigarrillo</li><li>Aire frío y ejercicio</li><li>Sustancias del <a href="alergia-laboral.html">trabajo</a></li><li>En algunas personas, la aspirina y otros antiinflamatorios</li></ul>'),
     ('Cómo se estudia', '<p>Con la consulta y una <a href="estudios.html">espirometría</a>, que mide cómo sale el aire. Si se sospecha alergia, se suma la prueba en la piel.</p>'),
     ('Lo que no conviene', '<ul><li>Dejar el tratamiento de todos los días porque se siente bien</li><li>Vivir a fuerza de inhalador de rescate sin consultar</li><li>Suspender el inhalador antes de un estudio sin preguntar</li></ul>')],
  f=[('MedlinePlus: asma', 'https://medlineplus.gov/spanish/ency/article/000141.htm')]),
 dict(id='picaduras', n='Picaduras', sub='Abejas, avispas, mosquitos', cuando='Sobre todo en verano', meses='', urg=True, titulo='Picaduras de insectos',
  alt='Avispa vista de cerca sobre un borde amarillo',
  t='Que se hinche donde picó es lo esperable. Otra cosa es que aparezca algo lejos de la picadura.',
  desc='Picaduras de abejas, avispas y mosquitos: qué reacción es normal, cuándo es alergia, qué hacer en el momento y cuándo ir a la guardia.',
  s=[('¿Normal o alergia?', '<p>Dolor, picazón e hinchazón en el lugar son una reacción común, aunque moleste varios días.</p><p>Ronchas por todo el cuerpo, vómitos, mareo, hinchazón de cara o falta de aire ya son una reacción general. Es una urgencia.</p>'),
     ('Qué hacer', '<ul><li>Si quedó el aguijón, sáquelo raspando con una tarjeta, sin apretarlo con una pinza</li><li>Lavar con agua y jabón</li><li>Hielo envuelto en un trapo, de a 10 minutos</li><li>Sacarse los anillos si la picadura es en la mano</li></ul><p>Si un médico ya le indicó adrenalina por una reacción anterior, úsela enseguida y después llame al 107.</p>'),
     ('Cómo evitarlas', '<ul><li>No andar descalzo en el pasto</li><li>Tapar las gaseosas y los vasos afuera</li><li>No usar perfume si va al campo</li><li>Alejarse despacio, sin manotear</li></ul>'),
     ('Cuándo consultar', '<p>Si tuvo una reacción general por una abeja o una avispa, aunque se haya pasado, tiene que ver a un alergista. Anote qué insecto fue, cuánto tardó y qué sintió.</p><p>Se estudia la alergia a abeja, avispa, hormiga y mosquito.</p>')],
  f=[PICADURAS]),
]

SINTOMAS = [
 ('Estornudos, nariz tapada, agüita', 'Rinitis alérgica', ['pastos', 'platano', 'acaros', 'hongos', 'mascotas']),
 ('Ojos rojos que pican y lagrimean', 'Conjuntivitis alérgica', ['pastos', 'platano', 'mascotas']),
 ('Tos, chillido en el pecho, falta de aire', 'Asma', ['asma', 'acaros', 'hongos', 'pastos', 'mascotas', 'laboral']),
 ('Ronchas que van y vienen', 'Urticaria. Si se hincha la piel, angioedema', ['piel', 'medicamentos', 'alimentos']),
 ('Piel seca, roja y que pica, sobre todo en chicos', 'Dermatitis atópica', ['piel']),
 ('Piel irritada donde algo la tocó', 'Dermatitis de contacto', ['piel', 'laboral']),
 ('Hinchazón o ronchas después de una picadura', 'Reacción a picaduras', ['picaduras']),
]

# título, qué es, datos (nombre, texto), foto, texto alternativo
ESTUDIOS = [
 ('Consulta de alergia e inmunología', 'Todo empieza acá. Usted cuenta qué le pasa, cuándo y desde cuándo, y el médico decide si hace falta algún estudio.',
  [('Qué traer', 'Los estudios que tenga y la lista de remedios que toma. <a href="antes-de-venir.html">Lista completa</a>.')], None, ''),
 ('Pruebas de alergia en la piel', 'Se ponen gotas de distintos alérgenos en el antebrazo y se hace una punción muy superficial. Si es alérgico, aparece una roncha chica en ese punto. También se llama testificación.',
  [('Resultado', 'A los 15 o 20 minutos.'),
   ('Antes', 'Los antialérgicos pueden tapar el resultado. El médico le dice cuáles dejar y cuántos días. No suspenda nada por su cuenta.')], 'prueba-piel', 'Prueba de alergia en el antebrazo con un aplicador plástico'),
 ('Análisis de sangre', 'Completan lo que muestran la consulta y la prueba en la piel. El médico pide los que hacen falta.',
  [('IgE total', 'Mide la cantidad total de IgE, el anticuerpo de la alergia.'), ('IgE específica', 'Busca la IgE contra un alérgeno en particular.'),
   ('TDBH', 'Test de Degranulación de Basófilos. Mira en el laboratorio cómo reaccionan unas células de la sangre que participan en la alergia.')], None, ''),
 ('Alergia a medicamentos y contrastes', 'Si tuvo una reacción con un remedio, una anestesia o un contraste, se busca la causa y qué alternativas hay.',
  [('TPPC', 'Test de Provocación Progresiva y Controlada. Se da el medicamento de a poco, bajo control médico, para ver si lo tolera. Lo indica el médico después de la consulta. Nunca lo intente en su casa.'), ('Antes', '<a href="alergia-medicamentos.html">Qué anotar para la consulta</a>.')], None, ''),
 ('Espirometría computada', 'Mide cuánto aire mueve y a qué velocidad. Sopla fuerte en una boquilla, usa un broncodilatador y repite. Sirve para estudiar el <a href="alergia-asma.html">asma</a> y otras causas de falta de aire.',
  [('Espera', 'Unos 15 minutos entre un soplido y otro.'), ('Antes', 'No suspenda los inhaladores por su cuenta: pregunte.')], 'espirometria', 'Una persona sopla en la boquilla de un espirómetro'),
 ('Alergia laboral', 'Para síntomas que aparecen o empeoran en el trabajo. Se buscan las sustancias que los provocan.',
  [('Qué traer', 'El nombre de los productos con los que trabaja. <a href="alergia-laboral.html">Más sobre alergia laboral</a>.')], None, ''),
 ('Inmunoterapia sublingual', 'Tratamiento desensibilizante que se pone debajo de la lengua, para los alérgenos del aire más habituales.',
  [('Antes', 'Requiere diagnóstico médico. En la consulta se evalúa si es una opción para usted.')], None, ''),
]

# Alérgenos que se estudian, de las planillas de testificación: (grupo, cuáles, nota)
ALERGENOS = [
 ('Ácaros', 'Ácaros y polvo de casa', 'acaros'),
 ('Animales', 'Perro, gato, caballo, conejo, cobayo y plumas', 'mascotas'),
 ('Árboles', 'Plátano, tilo y otros, de floración temprana y tardía', 'platano'),
 ('Pastos', 'Raigrás (Lolium), Poa y festucas', 'pastos'),
 ('Malezas y otras plantas', 'Ambrosía, amarantáceas, Chenopodium y girasol', ''),
 ('Hongos', 'Alternaria, Cladosporium, Aspergillus, Penicillium, Fusarium, Mucor y Rhizopus', 'hongos'),
 ('Alimentos', 'Leche, huevo (clara y yema), trigo, maíz, soja, maní, chocolate, cítricos, tomate, frutilla, kiwi, banana, pescado, langostinos y mariscos', 'alimentos'),
 ('Insectos', 'Abeja, avispa, hormiga, mosquito y cucaracha', 'picaduras'),
 ('Látex', 'Guantes, globos y otros productos de goma', 'laboral'),
 ('Medicamentos', 'Remedios y medios de contraste', 'medicamentos'),
 ('Trabajo', 'Sustancias del lugar de trabajo', 'laboral'),
]

# Accesos de la portada: cuándo le pasa -> nota
CUANDO = [('En primavera', 'pastos'), ('Al despertarme', 'acaros'), ('Cerca de un gato', 'mascotas'), ('De noche, con tos', 'asma'),
          ('Después de comer', 'alimentos'), ('Con un remedio', 'medicamentos'), ('En el trabajo', 'laboral'), ('Me salen ronchas', 'piel')]

# Llamado a sacar turno en la bajada de cada página, menos la portada: (pregunta o entrada, acción).
# En las notas y en Turnos la acción no es link, porque el botón está justo abajo.
CTA = {
 'alergias.html': ('¿No sabe cuál es la suya?', 'Saque un turno y despeje sus dudas'),
 'alergia-pastos.html': ('¿Será el pasto?', 'Saque un turno y confírmelo.'),
 'alergia-platano.html': ('¿Alergia o resfrío?', 'Saque un turno y despeje la duda.'),
 'alergia-acaros.html': ('¿Serán los ácaros?', 'Saque un turno y confírmelo.'),
 'alergia-hongos.html': ('¿Será la humedad?', 'Saque un turno y confírmelo.'),
 'alergia-mascotas.html': ('¿Será su mascota?', 'Saque un turno y confírmelo.'),
 'alergia-medicamentos.html': ('¿Le hizo mal un remedio?', 'Saque un turno y consúltelo.'),
 'alergia-alimentos.html': ('¿Le cae mal una comida?', 'Saque un turno y despeje la duda.'),
 'alergia-laboral.html': ('¿Será algo del trabajo?', 'Saque un turno y consúltelo.'),
 'alergia-piel.html': ('¿No sabe cuál es la suya?', 'Saque un turno y despeje la duda.'),
 'alergia-asma.html': ('¿Tiene una tos que no se va?', 'Saque un turno y consúltelo.'),
 'alergia-picaduras.html': ('¿Ya tuvo una reacción?', 'Saque un turno y consúltelo.'),
 'estudios.html': ('¿No sabe si necesita uno?', 'Saque un turno y despeje la duda'),
 'medicos.html': ('', 'Saque un turno y despeje sus dudas en la consulta'),
 'turnos.html': ('', 'Saque su turno y despeje sus dudas en la consulta.'),
 'preguntas.html': ('¿No encuentra su respuesta?', 'Saque un turno y despeje sus dudas'),
 'antes-de-venir.html': ('¿Todavía no tiene turno?', 'Sáquelo por WhatsApp'),
 'escuela.html': ('¿Necesita el plan por escrito?', 'Saque un turno y consúltelo'),
 'colegas.html': ('¿Su paciente necesita turno?', 'Puede sacarlo por WhatsApp'),
 'como-llegar.html': ('¿Todavía no tiene turno?', 'Sáquelo antes de venir'),
 'privacidad.html': ('¿Buscaba un turno?', 'Sáquelo por WhatsApp'),
 'terminos.html': ('¿Buscaba un turno?', 'Sáquelo por WhatsApp'),
 'creditos.html': ('¿Buscaba un turno?', 'Sáquelo por WhatsApp'),
}

MEDICOS = [('dr-borthaburu', 'Dr. Pedro H. Borthaburu'), ('dr-bacigaluppi', 'Dr. Eduardo Bacigaluppi'), ('dr-suli', 'Dr. Héctor Suli')]

PREGUNTAS = [
 ('Turnos', [
  ('¿Cómo pido un turno?', f'Por WhatsApp al <a href="{WA}">11 3602 1480</a> o por teléfono al <a href="tel:+541147151383">11 4715 1383</a>. También puede usar el formulario de <a href="turnos.html">Turnos</a>, que le arma el mensaje.'),
  ('¿Qué coberturas atienden?', 'OSDE y Omint. Si tiene otra, escríbanos antes de sacar turno.'),
  ('¿En qué horario atienden?', 'Lunes, martes y jueves de 9 a 18. Miércoles y viernes de 9 a 12. Sábados y domingos está cerrado.'),
  ('¿Qué llevo a la primera consulta?', 'Credencial, documento, estudios anteriores y la lista de los remedios que toma. Si tuvo ronchas y ya se fueron, una foto ayuda mucho. En <a href="antes-de-venir.html">Antes de venir</a> está la lista para imprimir.'),
  ('¿Dónde queda?', 'En Junín 1390, planta baja, entre Juncal y Peña, Recoleta. En <a href="como-llegar.html">Cómo llegar</a> está el mapa con el camino desde el subte.')]),
 ('Estudios', [
  ('¿Tengo que dejar el antialérgico antes de la prueba en la piel?', 'Casi siempre sí, porque tapa el resultado. Cuántos días antes depende del remedio: pregúntenos por el que toma. No deje otra medicación por su cuenta.'),
  ('¿Qué alergias estudian?', 'Ácaros, animales, pólenes, hongos, alimentos, insectos, látex, medicamentos y sustancias del trabajo. En <a href="estudios.html#alergenos">Estudios</a> está la lista completa.'),
  ('¿Duele la prueba en la piel?', 'Es una punción muy superficial. Molesta un poco y, si da positivo, ese punto pica un rato.'),
  ('¿Para qué sirve la espirometría?', 'Mide cómo entra y sale el aire de los pulmones. Ayuda a estudiar el asma y otras causas de falta de aire.'),
  ('¿Desde qué edad se puede hacer la prueba en la piel?', 'No hay una edad mínima fija. En los más chiquitos se interpreta con más cuidado. Si el turno es para un chico, díganos la edad antes de reservar.'),
  ('¿Puedo ir con síntomas?', 'A la consulta, sí. Si está muy brotado, el médico puede dejar la prueba en la piel para otro día. Si le falta el aire, no espere turno: vaya a la guardia.'),
  ('¿Me puedo hacer las pruebas sin consulta?', 'No. Primero está la consulta con el médico, que decide si hacen falta y cuáles.')]),
 ('Alergias', [
  ('¿Cómo sé si es alergia o resfrío?', 'La alergia pica, no da fiebre y puede durar semanas. El resfrío suele irse en una o dos semanas. Si le pasa todos los años en la misma época, conviene estudiarlo.'),
  ('¿Se puede empezar con alergia de grande?', 'Sí. Puede aparecer a cualquier edad, incluso con algo que siempre toleró.'),
  ('¿Es lo mismo alergia que intolerancia a un alimento?', 'No. En la alergia reaccionan las defensas y puede ser grave con una cantidad mínima. La intolerancia es un problema para digerir. En <a href="alergia-alimentos.html">Alimentos</a> está explicado.'),
  ('¿Sirven los análisis de IgG para saber qué alimentos me caen mal?', 'No. Tener IgG contra lo que uno come es normal, no significa que le haga mal. La Academia Americana de Alergia, Asma e Inmunología no recomienda usarlos. Antes de sacar alimentos, consulte.'),
  ('Me dijeron de chico que soy alérgico a la penicilina. ¿Lo soy?', 'Puede que no. Muchas personas cargan con ese diagnóstico sin haberlo estudiado. No lo pruebe por su cuenta: traiga lo que recuerde de esa reacción y el médico ve cómo seguir.'),
  ('Uso un spray para destaparme la nariz todos los días. ¿Está bien?', 'Los descongestivos en gotas o spray, usados más de tres días seguidos, pueden terminar tapando más. No es lo mismo que un spray recetado para la alergia: pregunte cuál tiene.'),
  ('¿Qué ve un inmunólogo?', 'Las defensas. Conviene preguntarle a su médico si las infecciones se repiten mucho o cuestan curarse: por ejemplo, dos neumonías en un año, o cuatro otitis en un año.'),
  ('¿Cuándo es una urgencia?', 'Falta de aire, hinchazón de labios, lengua o garganta, mareo o desmayo. No espere turno: llame al 107 o vaya a la guardia más cercana.')]),
]

# Antes de venir: (cuándo, qué)
ANTES = [
 ('Cuando saca el turno', 'Cuente si va por primera vez, a un control o con una orden para un estudio. Avise qué antialérgico toma y pregunte si hay que dejarlo y cuántos días antes. Un jarabe para el resfrío o una pastilla para dormir también pueden tener antialérgico.'),
 ('Lo que no se deja por su cuenta', 'Inhaladores, corticoides, remedios para la presión, el corazón o el ánimo. Si duda, pregunte. Si no aguanta sin el antialérgico, dígalo: hay otras formas de estudiar la alergia.'),
 ('El día anterior', 'Junte los estudios que tenga, la lista de remedios y las fotos de la piel. Si sospecha de un producto, sáquele una foto a la etiqueta.'),
 ('Ese día', 'Venga con ropa que deje libre el antebrazo. Si le toca la prueba en la piel, el resultado se lee a los 15 o 20 minutos. Si le falta el aire, no venga al consultorio: vaya a la guardia.'),
]
# Qué anotar: fila de la tabla para completar
REGISTRO = ['Qué sintió', 'Fecha y hora', 'Dónde estaba', 'Qué comió o tomó antes', 'Cuánto duró', 'Con qué se fue']
COLEGA = [
 ('Rinitis o asma que no se controla', 'Con el tratamiento habitual bien hecho.'),
 ('Sospecha de alergia a un medicamento', 'Sobre todo a penicilina, o antes de un estudio con contraste con una reacción previa.'),
 ('Reacción a un alimento', 'Antes de indicar una dieta de exclusión, en especial en chicos.'),
 ('Anafilaxia o reacción general a una picadura', 'Aunque se haya resuelto en la guardia.'),
 ('Urticaria de más de seis semanas', 'O con angioedema.'),
 ('Síntomas que mejoran fuera del trabajo', 'Respiratorios o de piel.'),
 ('Infecciones repetidas o difíciles de curar', 'Dos neumonías o cuatro otitis en un año, por ejemplo.'),
]
