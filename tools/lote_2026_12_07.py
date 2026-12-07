"""Lote 2026-12-07 (lecturas L134, L135 —cierre—, L136, L137; ficha F50 sobre L138; DIS-CTS)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; L1620 = "ley_1620_2013"; D1965 = "decreto_1965_2013"
R3842 = "resolucion_3842_2022_ocr"; G30 = "guia30_mineducacion_2008"; OC = "orientaciones_tecnologia_2022"

casos, items = [], []


def caso(cid, titulo, texto):
    casos.append({"id": cid, "titulo": titulo, "texto": texto})


def item(tipo, iid, ref, familia, dif, comp, enun, ops, clave, expl, fuente, consejo, citas):
    it = {"tipo": tipo, "id": iid}
    it["caso" if tipo == "caso" else "ficha"] = ref
    it.update({"familia": familia, "dificultad": dif, "competencia": comp, "enunciado": enun,
               "opciones": [{"l": l, "t": t, "j": j} for l, t, j in ops], "clave": clave,
               "explicacion": expl, "fuente": fuente, "consejo": consejo,
               "citas": [{"doc": d, "texto": t, "ubicacion": u} for d, t, u in citas]})
    items.append(it)


R_TI = "Resolución 3842 de 2022, num. 2.1.4.9"
R_FIS = "Resolución 3842 de 2022, num. 2.1.4.8"

# ---------------- L134 · Resolución 3842 de 2022: requisitos de título (física y tecnología e informática) ----------------
caso("C413", "Industrial no es lo mismo",
     "En un grupo de estudio para el concurso docente de Yopal, una diseñadora industrial y un ingeniero industrial revisan la lista de títulos profesionales que la Resolución 3842 de 2022 admite para el cargo de docente de tecnología e informática. En la lista leen, entre otros: «Ingenierías: de sistemas, en informática, en teleinformática o telemática, mecatrónica, mecánica, electrónica» y, más abajo, «Diseño multimedial», «Diseño industrial» y «Administración comercial y de sistemas». El ingeniero concluye: «Si aparece la palabra industrial, los dos cumplimos».")
item("caso", "Q539", "C413", "LC-LIT", 3, "Leer con precisión una lista normativa de títulos",
     "De acuerdo con una lectura literal de la lista, la conclusión correcta es que cumple el requisito de título",
     [("A", "solo el ingeniero industrial, porque las ingenierías encabezan la lista de títulos profesionales del cargo.",
       "Es incorrecta. Las ingenierías sí encabezan la lista, pero la norma las enumera una por una: sistemas, informática, teleinformática o telemática, mecatrónica, mecánica, electrónica, entre otras. La ingeniería industrial no figura en esa enumeración."),
      ("B", "los dos profesionales, porque la palabra «industrial» aparece de forma expresa dentro de la lista.",
       "Es incorrecta. Es justamente la trampa del caso: la palabra «industrial» aparece, pero acompañando a «Diseño», no a «Ingenierías». Una lista de títulos se lee programa por programa; no basta con que coincida una palabra suelta."),
      ("C", "solo la diseñadora industrial, porque su programa figura en la lista y la ingeniería industrial no.",
       "Es correcta. «Diseño industrial» aparece como un programa propio en la lista de títulos profesionales del cargo. En cambio, la enumeración de ingenierías no incluye la industrial, de modo que el ingeniero no cumple el requisito por esa vía.")],
     "C",
     "La pregunta pide una lectura literal, no una interpretación por afinidad. En el numeral 2.1.4.9 de la Resolución 3842 de 2022, la lista de títulos profesionales para el docente de tecnología e informática enumera las ingenierías una por una (de sistemas, en informática, en teleinformática o telemática, mecatrónica, mecánica, electrónica, entre otras) y, aparte, programas como «Diseño industrial». La palabra «industrial» solo acompaña a «Diseño». Por eso la diseñadora cumple y el ingeniero industrial no. En las preguntas de lectura de la CNSC, desconfíe de la coincidencia de una palabra: compare el nombre completo del programa con el que aparece en el texto.",
     R_TI, "Lista de títulos: se compara el nombre completo del programa; «Diseño industrial» sí está, la ingeniería industrial no.",
     [(R3842, "Ingenierías: de sistemas, en informática, en teleinformática o telemática, mecatrónica, mecánica, electrónica", R_TI),
      (R3842, "Diseño industrial.", R_TI)])

caso("C414", "Tres administradores",
     "Tres profesionales de Yopal quieren inscribirse en el concurso para docente de tecnología e informática: un administrador de empresas con varios años de experiencia en ventas, una administradora comercial y de sistemas, y un administrador de sistemas de información que trabaja en la Secretaría de Educación. Antes de pagar la inscripción, revisan la lista de títulos profesionales del cargo en la Resolución 3842 de 2022.")
item("caso", "Q540", "C414", "NOR-ESTATUTO", 2, "Requisitos de título para el cargo de docente de tecnología e informática",
     "Según la lista de títulos profesionales del cargo en la Resolución 3842 de 2022, NO cumple el requisito de título",
     [("A", "el administrador de empresas, porque su programa no aparece entre los títulos que la lista admite.",
       "Es correcta. La lista del numeral 2.1.4.9 incluye «Administración de sistemas de información o de informática» y «Administración comercial y de sistemas», pero no la administración de empresas. La experiencia en ventas no suple el requisito de título."),
      ("B", "la administradora comercial y de sistemas, porque la lista solo admite programas del área de informática.",
       "Es incorrecta. La lista no se limita a programas de informática: incluye de forma expresa «Administración comercial y de sistemas». Por tanto, la administradora cumple el requisito de título para el cargo de tecnología e informática."),
      ("C", "el administrador de sistemas de información, porque la lista exige además una ingeniería de sistemas.",
       "Es incorrecta. La norma no exige sumar dos títulos. «Administración de sistemas de información o de informática» aparece como un programa propio de la lista, igual que las ingenierías; cualquiera de ellos basta para cumplir el requisito.")],
     "A",
     "El numeral 2.1.4.9 de la Resolución 3842 de 2022 fija, para el docente de tecnología e informática, una lista de licenciaturas y otra de títulos profesionales universitarios. En la segunda aparecen dos programas de administración: «Administración de sistemas de información o de informática» y «Administración comercial y de sistemas». La administración de empresas no figura. Por eso el único que no cumple es el administrador de empresas, aunque tenga experiencia. Las opciones B y C inventan condiciones que la norma no trae (solo informática, doble título). En la CNSC, el requisito de título se verifica contra la lista exacta del manual de funciones, sin agregar ni quitar condiciones.",
     R_TI, "Administración: sí «de sistemas de información o de informática» y «comercial y de sistemas»; no administración de empresas.",
     [(R3842, "Administración de sistemas de información o de informática", R_TI),
      (R3842, "Administración comercial y de sistemas.", R_TI)])

caso("C415", "El ingeniero electrónico",
     "Un ingeniero electrónico de Yopal se prepara para el concurso docente con la aspirante. Quiere saber a cuál de estos dos cargos de docente de aula podría aspirar con su título: docente de ciencias naturales – física o docente de tecnología e informática. Un compañero le asegura que «cada título sirve solo para un cargo, así que debe escoger el que más se parezca a su carrera».")
item("caso", "Q541", "C415", "NOR-ESTATUTO", 3, "Un mismo título en las listas de varios cargos",
     "Según las listas de títulos profesionales de la Resolución 3842 de 2022 para esos dos cargos, el ingeniero electrónico",
     [("A", "cumple el requisito de los dos cargos, porque la ingeniería electrónica aparece en ambas listas de títulos.",
       "Es correcta. La lista del docente de ciencias naturales – física incluye la ingeniería «electrónica (sola o con otra opción)», y la del docente de tecnología e informática también menciona la electrónica entre las ingenierías. El título sirve para los dos cargos."),
      ("B", "cumple solo el requisito de tecnología e informática, porque la física exige una licenciatura o el título de físico.",
       "Es incorrecta. La lista de física no se limita a licenciaturas y al título de físico: también enumera ingenierías, entre ellas la electrónica. Sería correcta para un profesional cuyo título solo aparezca en la lista de tecnología, como el diseño multimedial."),
      ("C", "cumple solo el requisito de física, porque la lista de tecnología e informática se limita a las ingenierías de sistemas.",
       "Es incorrecta. La lista de tecnología e informática no se limita a sistemas: enumera también informática, teleinformática o telemática, mecatrónica, mecánica y electrónica, entre otras. El ingeniero electrónico cumple también para ese cargo.")],
     "A",
     "El compañero parte de una idea falsa: que cada título habilita para un solo cargo. La Resolución 3842 de 2022 presenta una lista de títulos por cargo, y un mismo programa puede aparecer en varias. En el numeral 2.1.4.8 (docente de ciencias naturales – física), entre las ingenierías figura la «electrónica (sola o con otra opción)»; en el 2.1.4.9 (docente de tecnología e informática), la lista de ingenierías incluye también la electrónica. Por eso el ingeniero cumple el requisito de título de los dos cargos y puede escoger. En la CNSC, revise cada lista por separado antes de descartar un cargo; una opción que dice «solo» suele omitir una de las listas.",
     "Resolución 3842 de 2022, nums. 2.1.4.8 y 2.1.4.9", "Un mismo título puede habilitar para varios cargos: la ingeniería electrónica está en física y en tecnología e informática.",
     [(R3842, "electrónica (sola o con otra opción), de automatización electrónica, de sonido", R_FIS),
      (R3842, "Ingenierías: de sistemas, en informática, en teleinformática o telemática, mecatrónica, mecánica, electrónica", R_TI)])

caso("C416", "La lista de licenciaturas",
     "En la sala de profesores de una institución de Yopal, tres docentes provisionales comparan sus títulos con la lista de licenciaturas que la Resolución 3842 de 2022 fija para el cargo de docente de tecnología e informática. Uno es licenciado en docencia de los computadores, otra es licenciada en matemáticas y física, y el tercero es licenciado en ciencias naturales: física, química y biología.")
item("caso", "Q542", "C416", "LC-LIT", 1, "Ubicar un dato literal en una lista normativa",
     "De las tres licenciaturas del caso, la que aparece en la lista del cargo de docente de tecnología e informática es la",
     [("A", "Licenciatura en matemáticas y física, que la resolución enumera entre los títulos del área.",
       "Es incorrecta. La Licenciatura en matemáticas y física sí aparece en la Resolución 3842, pero en la lista del docente de ciencias naturales – física (numeral 2.1.4.8), no en la del docente de tecnología e informática."),
      ("B", "Licenciatura en docencia de los computadores, que la resolución enumera entre los títulos del área.",
       "Es correcta. El numeral 10 de la lista de licenciaturas del docente de tecnología e informática dice textualmente «Licenciatura en docencia de los computadores». Es el único de los tres títulos que figura en esa lista."),
      ("C", "Licenciatura en ciencias naturales: física, química y biología, que la resolución enumera en el área.",
       "Es incorrecta. Esa licenciatura aparece en la resolución, pero en las listas de los cargos de ciencias naturales (química y física). La lista del cargo de tecnología e informática no la incluye entre sus licenciaturas.")],
     "B",
     "Es una pregunta de ubicación de un dato. La lista de licenciaturas del numeral 2.1.4.9 de la Resolución 3842 de 2022 para el docente de tecnología e informática incluye, entre otras, la Licenciatura en tecnología e informática, en informática, en electrónica, en educación industrial, en tecnología educativa, en matemáticas y computación, y en su numeral 10 la «Licenciatura en docencia de los computadores». Las otras dos licenciaturas del caso existen en la misma resolución, pero en las listas de los cargos de ciencias naturales. En la CNSC, los distractores de lectura literal suelen ser datos verdaderos tomados de otra parte del mismo documento: verifique siempre a qué numeral pertenece el dato.",
     R_TI, "Licenciatura en docencia de los computadores: sí está en la lista de tecnología e informática (núm. 10).",
     [(R3842, "10.Licenciatura en docencia de los computadores.", R_TI),
      (R3842, "Licenciatura en matemáticas y física.", R_FIS)])

# ---------------- L135 (cierre) · Decreto 1965 de 2013, art. 44 ----------------
caso("C417", "Ya está en manos de la Policía",
     "Un estudiante de 10.° denuncia que un compañero lo amenaza con publicar unas fotos íntimas suyas si no le entrega dinero. El rector, como presidente del comité escolar de convivencia, pone el hecho en conocimiento de la Policía Nacional y deja constancia. En la reunión del comité, el coordinador propone: «Como el caso ya está en manos de la Policía, el colegio no debe tomar ninguna medida; cualquier cosa que hagamos puede interferir».")
item("caso", "Q543", "C417", "NOR-CONV-RUTA", 3, "Medidas de protección del establecimiento en situaciones tipo III",
     "Según el artículo 44 del Decreto 1965 de 2013, frente a la propuesta del coordinador el comité debe",
     [("A", "adoptar de inmediato medidas para proteger a la víctima, pero no al señalado, porque a él lo investiga la Policía.",
       "Es incorrecta. Es una verdad a medias: el comité sí debe adoptar medidas de inmediato, pero el numeral 6 incluye también a quien se le atribuye la agresión y a quienes informaron. Excluir al señalado deja por fuera a una de las personas que la norma protege."),
      ("B", "esperar la decisión de la autoridad competente y luego adoptar las medidas que ella le indique al colegio.",
       "Es incorrecta. Aplica el momento equivocado. El numeral 6 dice «pese a que» la situación se haya puesto en conocimiento de las autoridades, el comité adopta las medidas «de manera inmediata». Esperar a la autoridad deja desprotegidas a las personas involucradas."),
      ("C", "adoptar de inmediato medidas para proteger a la víctima, al señalado y a quienes informaron la situación.",
       "Es correcta. El numeral 6 del artículo 44 dice que, pese a que la situación se haya puesto en conocimiento de las autoridades, el comité adoptará de manera inmediata medidas para proteger a la víctima, a quien se atribuye la agresión y a quienes hayan informado.")],
     "C",
     "Las opciones A y C coinciden en actuar de inmediato; la diferencia está en a quién se protege. El numeral 6 del artículo 44 del Decreto 1965 de 2013 dice que, pese a que una situación se haya puesto en conocimiento de las autoridades competentes, el comité escolar de convivencia adoptará, de manera inmediata, las medidas propias del establecimiento tendientes a proteger a la víctima, a quien se le atribuye la agresión y a las personas que hayan informado o hagan parte de la situación. Reportar a la Policía no cierra la responsabilidad del colegio. En la CNSC, en una situación tipo III, el reporte y la protección van juntos, y la protección alcanza a todas las personas involucradas.",
     "Decreto 1965 de 2013, art. 44, num. 6", "Tipo III: aunque ya se haya reportado, el comité protege de inmediato a víctima, señalado e informantes.",
     [(D1965, "Pese a que una situación se haya puesto en conocimiento de las autoridades competentes, el Comité Escolar de Convivencia adoptará, de manera inmediata, las medidas propias del establecimiento educativo", "Decreto 1965 de 2013, art. 44, num. 6"),
      (D1965, "a la víctima, a quien se le atribuye la agresión y a las personas que hayan informado o hagan parte de la situación presentada", "Decreto 1965 de 2013, art. 44, num. 6")])

caso("C418", "La confesión",
     "En una institución de Yopal se denuncia que un estudiante de 11.° vendió a otros estudiantes una sustancia que podría ser estupefaciente. Antes de que llegue la Policía, el coordinador quiere llevar al estudiante a su oficina con la docente de Tecnología e Informática, que es su directora de grupo, para interrogarlo y obtener una confesión escrita que «facilite el trabajo de las autoridades».")
item("caso", "Q544", "C418", "NOR-CONV-RUTA", 2, "Actuaciones reservadas a las autoridades ante presuntos delitos",
     "Según el parágrafo 2 del artículo 44 del Decreto 1965 de 2013, la propuesta del coordinador",
     [("A", "procede, porque una confesión escrita ayuda a que la autoridad reciba un reporte con todos los soportes.",
       "Es incorrecta. Confunde los soportes de las acciones del colegio con una prueba de investigación. El parágrafo 2 reserva los interrogatorios a las autoridades especializadas, precisamente para evitar vulnerar derechos fundamentales de los involucrados."),
      ("B", "no procede, porque los interrogatorios ante presuntos delitos corresponden a las autoridades especializadas.",
       "Es correcta. El parágrafo 2 dice que, en las situaciones constitutivas de presuntos delitos, las investigaciones, interrogatorios y demás actuaciones serán adelantadas por las autoridades y órganos especializados, para evitar vulnerar derechos y extralimitarse en funciones."),
      ("C", "procede solo si están presentes los padres, porque así se garantiza el debido proceso del estudiante.",
       "Es incorrecta. La presencia de los padres no convierte al colegio en autoridad investigadora. El problema no es quién acompaña el interrogatorio, sino que la norma reserva esa actuación a los órganos especializados del sistema de responsabilidad penal.")],
     "B",
     "El parágrafo 2 del artículo 44 del Decreto 1965 de 2013 dice que, para las situaciones constitutivas de presuntos delitos por parte de menores o mayores de edad, las investigaciones, interrogatorios y demás actuaciones serán adelantadas por las autoridades y órganos especializados del sistema de responsabilidad penal de menores o de adultos, a fin de evitar la vulneración de derechos fundamentales y la extralimitación de funciones. El colegio informa, protege, deja constancia y hace seguimiento, pero no interroga para obtener confesiones. En la CNSC, cuando un docente o directivo «investiga» un presunto delito por su cuenta, la respuesta correcta suele ser la que devuelve esa tarea a la autoridad competente.",
     "Decreto 1965 de 2013, art. 44, par. 2", "Presunto delito: investigaciones e interrogatorios los hacen las autoridades especializadas, no el colegio.",
     [(D1965, "las investigaciones, interrogatorios y demás actuaciones serán adelantadas por las autoridades y órganos especializados del sistema de responsabilidad penal de menores o de adultos", "Decreto 1965 de 2013, art. 44, par. 2"),
      (D1965, "a fin de evitar vulneración de derechos fundamentales de los involucrados y de incurrir en extralimitación de funciones", "Decreto 1965 de 2013, art. 44, par. 2")])

# ---------------- L136 · Ley 115 de 1994, arts. 23 a 26 ----------------
caso("C419", "Más horas para el énfasis",
     "Una institución de educación básica de Yopal quiere fortalecer su énfasis en turismo. El rector propone al consejo directivo que, desde el próximo año, las áreas obligatorias y fundamentales ocupen el 70 % del plan de estudios y que el 30 % restante se dedique a asignaturas del énfasis. Para lograrlo, reduciría las horas de Tecnología e Informática y de Educación Artística.")
item("caso", "Q545", "C419", "PED-CURR", 2, "Peso de las áreas obligatorias y fundamentales en el plan de estudios",
     "Según el artículo 23 de la Ley 115 de 1994, la propuesta del rector",
     [("A", "es viable, porque el PEI permite a cada institución distribuir libremente el tiempo de las áreas del plan.",
       "Es incorrecta. La autonomía del PEI existe, pero tiene un límite fijado por la ley. El artículo 23 dice que las áreas obligatorias y fundamentales comprenderán un mínimo del 80 % del plan de estudios; ese piso no lo puede bajar la institución."),
      ("B", "no es viable, porque las áreas obligatorias deben comprender como mínimo el 80 % del plan de estudios.",
       "Es correcta. El artículo 23 de la Ley 115 dice que los grupos de áreas obligatorias y fundamentales comprenderán un mínimo del 80 % del plan de estudios. Un 70 % queda por debajo de ese mínimo, así que la propuesta no cumple la ley."),
      ("C", "es viable si no elimina ningún área, porque la ley solo exige que todas las áreas obligatorias se ofrezcan.",
       "Es incorrecta. Es una verdad a medias: la ley sí exige ofrecer todas las áreas obligatorias, pero además fija el mínimo del 80 % del plan de estudios para ellas. Conservar las áreas con menos tiempo del permitido no cumple el artículo 23.")],
     "B",
     "El artículo 23 de la Ley 115 de 1994 establece las áreas obligatorias y fundamentales de la educación básica, que necesariamente se tendrán que ofrecer de acuerdo con el currículo y el PEI, y añade que comprenderán un mínimo del 80 % del plan de estudios. Tecnología e informática es una de ellas (numeral 9). La propuesta falla por el porcentaje, aunque no elimine ninguna área: con un 70 %, las obligatorias quedan por debajo del mínimo legal. El énfasis institucional puede existir, pero dentro del margen restante. En la CNSC, la autonomía curricular siempre se ejerce dentro de los límites que fija la ley.",
     "Ley 115 de 1994, art. 23", "Áreas obligatorias y fundamentales: mínimo el 80 % del plan de estudios; el énfasis va en el resto.",
     [(L115, "Los grupos de áreas obligatorias y fundamentales que comprenderán un mínimo del 80% del plan de estudios, son los siguientes", "Ley 115 de 1994, art. 23")])

caso("C420", "¿Materia de relleno?",
     "En la reunión de entrega de informes de 6.°, un padre de familia le dice a la docente de Tecnología e Informática que su hijo «no necesita esa materia de relleno», porque en la casa ya usa el celular y el computador, y pide que lo exoneren del área para dedicar ese tiempo a reforzar Matemáticas.")
item("caso", "Q546", "C420", "PED-CURR", 1, "Tecnología e informática como área obligatoria y fundamental",
     "Según el artículo 23 de la Ley 115 de 1994, la docente debe explicarle al padre que Tecnología e Informática es",
     [("A", "una asignatura optativa que la institución puede ofrecer cuando su PEI incluye un énfasis tecnológico.",
       "Es incorrecta. Convierte un área obligatoria en optativa. Lo que la institución define en su PEI es el énfasis o la forma de desarrollar el área, pero el artículo 23 no deja a su arbitrio si se ofrece o no la tecnología e informática."),
      ("B", "un proyecto pedagógico transversal que se desarrolla dentro de otras áreas, como Matemáticas y Ciencias.",
       "Es incorrecta. La integración con otras áreas es una buena práctica didáctica, pero no cambia la naturaleza del área. La Ley 115 la incluye como área obligatoria y fundamental propia, no como un proyecto transversal dentro de otras asignaturas."),
      ("C", "un área obligatoria y fundamental que la institución tiene que ofrecer en la educación básica.",
       "Es correcta. El numeral 9 del artículo 23 de la Ley 115 incluye la tecnología e informática entre las áreas obligatorias y fundamentales que necesariamente se tendrán que ofrecer, de acuerdo con el currículo y el Proyecto Educativo Institucional.")],
     "C",
     "El artículo 23 de la Ley 115 de 1994 establece, para el logro de los objetivos de la educación básica, áreas obligatorias y fundamentales del conocimiento y de la formación que necesariamente se tendrán que ofrecer de acuerdo con el currículo y el PEI. La lista tiene nueve grupos, y el numeral 9 es «Tecnología e informática». Por eso el área no es optativa ni de relleno, y no se reemplaza con el uso cotidiano del celular. La docente puede explicar, además, que el área va más allá del manejo de aparatos. En la CNSC, recuerde que tecnología e informática es una de las nueve áreas obligatorias de la básica.",
     "Ley 115 de 1994, art. 23, num. 9", "Tecnología e informática es el numeral 9 de las áreas obligatorias y fundamentales de la básica.",
     [(L115, "se establecen áreas obligatorias y fundamentales del conocimiento y de la formación que necesariamente se tendrán que ofrecer de acuerdo con el currículo y el Proyecto Educativo Institucional", "Ley 115 de 1994, art. 23"),
      (L115, "9. Tecnología e informática.", "Ley 115 de 1994, art. 23, num. 9")])

caso("C421", "El código copiado",
     "En 9.°, la docente de Tecnología e Informática descubre que varios estudiantes entregaron como propio un programa en Scratch descargado de internet. Quiere aprovechar la situación para trabajar la honestidad, pero un colega le dice: «Eso no es tu tarea; la formación ética y moral le corresponde al área de Educación Ética y en Valores Humanos, que para eso es obligatoria».")
item("caso", "Q547", "C421", "NOR-FORMAR", 3, "Formación ética y moral desde todo el establecimiento",
     "Según el artículo 25 de la Ley 115 de 1994, la afirmación del colega es",
     [("A", "acertada, porque la ley incluye la educación ética y en valores humanos entre las áreas obligatorias.",
       "Es incorrecta. Es una verdad a medias: la educación ética y en valores humanos sí es un área obligatoria (artículo 23, numeral 4), pero el artículo 25 no reduce la formación ética a esa área; la extiende al currículo, al ambiente y al comportamiento de los educadores."),
      ("B", "inexacta, porque la formación ética es tarea de toda la comunidad y se promueve sobre todo en la familia.",
       "Es incorrecta. La familia tiene un papel formativo, pero eso no es lo que regula el artículo 25. Esa norma dice cómo se promueve la formación ética y moral en el establecimiento educativo, y allí la docente tiene una responsabilidad directa."),
      ("C", "inexacta, porque la formación ética se promueve también por el currículo y los contenidos académicos.",
       "Es correcta. El artículo 25 dice que la formación ética y moral se promoverá en el establecimiento a través del currículo, de los contenidos académicos pertinentes, del ambiente, del comportamiento honesto de los educadores y de la aplicación recta y justa de las normas.")],
     "C",
     "Las opciones B y C dicen que el colega se equivoca, pero solo una da la razón que la ley ofrece. El artículo 25 de la Ley 115 de 1994 dice que la formación ética y moral se promoverá en el establecimiento educativo a través del currículo, de los contenidos académicos pertinentes, del ambiente, del comportamiento honesto de directivos, educadores y personal administrativo, de la aplicación recta y justa de las normas de la institución y de los demás mecanismos del PEI. Que exista un área de ética no impide que la docente de tecnología trabaje la honestidad a partir de un caso de su clase. En la CNSC, la formación ética es responsabilidad de toda la institución, incluida cada área.",
     "Ley 115 de 1994, art. 25", "La formación ética y moral se promueve desde el currículo, los contenidos, el ambiente y el ejemplo de los educadores.",
     [(L115, "La formación ética y moral se promoverá en el establecimiento educativo a través del currículo, de los contenidos académicos pertinentes, del ambiente, del comportamiento honesto de directivos, educadores, y personal administrativo", "Ley 115 de 1994, art. 25")])

caso("C422", "La clase de religión",
     "En una institución educativa oficial de Yopal, un estudiante de 7.° y su familia, que profesan una fe distinta de la que se enseña en la clase de Educación Religiosa, piden por escrito que el estudiante no reciba esa clase. El coordinador responde que no es posible porque «la educación religiosa es un área obligatoria y fundamental, y todos los estudiantes deben cursarla y aprobarla».")
item("caso", "Q548", "C422", "NOR-DERECHOS", 3, "Libertad de cultos y educación religiosa en los establecimientos del Estado",
     "Según los artículos 23 y 24 de la Ley 115 de 1994, la respuesta del coordinador",
     [("A", "es correcta, porque la educación religiosa está en la lista de áreas obligatorias que se deben ofrecer.",
       "Es incorrecta. Es una verdad a medias: la educación religiosa sí está en la lista del artículo 23, pero el mismo artículo aclara en su parágrafo que, en los establecimientos del Estado, ninguna persona podrá ser obligada a recibirla."),
      ("B", "es incorrecta, porque en los establecimientos del Estado ninguna persona puede ser obligada a recibirla.",
       "Es correcta. El parágrafo del artículo 23 y el artículo 24 dicen que la educación religiosa se ofrecerá en todos los establecimientos, pero que en los del Estado ninguna persona podrá ser obligada a recibirla. La institución debe ofrecerla, no imponerla."),
      ("C", "es incorrecta, porque en los establecimientos del Estado la educación religiosa no se debe ofrecer.",
       "Es incorrecta. Exagera la norma en sentido contrario. La ley dice que la educación religiosa se ofrecerá en todos los establecimientos educativos, incluidos los del Estado; lo que prohíbe es obligar a alguien a recibirla.")],
     "B",
     "El caso combina dos reglas que parecen opuestas. El artículo 23 de la Ley 115 incluye la educación religiosa entre las áreas obligatorias y fundamentales, y su parágrafo precisa que se ofrecerá en todos los establecimientos, observando la garantía constitucional según la cual en los establecimientos del Estado ninguna persona podrá ser obligada a recibirla. El artículo 24 lo reitera junto con la libertad de conciencia, la libertad de cultos y el derecho de los padres a escoger el tipo de educación de sus hijos. Obligatoria es la oferta, no la asistencia. En la CNSC, ante la fe de un estudiante en una institución oficial, la respuesta correcta respeta la libertad de cultos.",
     "Ley 115 de 1994, art. 23, par., y art. 24", "Educación religiosa: se ofrece en todos los establecimientos; en los del Estado nadie puede ser obligado a recibirla.",
     [(L115, "La educación religiosa se ofrecerá en todos los establecimientos educativos, observando la garantía constitucional según la cual, en los establecimientos del Estado ninguna persona podrá ser obligada a recibirla.", "Ley 115 de 1994, art. 23, par."),
      (L115, "sin perjuicio de las garantías constitucionales de libertad de conciencia, libertad de cultos y el derecho de los padres de familia de escoger el tipo de educación para sus hijos menores", "Ley 115 de 1994, art. 24")])

# ---------------- L137 · Ley 1620 de 2013, arts. 29 y 30 ----------------
caso("C423", "No es violencia",
     "La directora de grupo de 9.°, que también orienta Tecnología e Informática, se entera de que una estudiante de 15 años está embarazada. En el consejo de profesores, un colega opina: «La Ruta de Atención Integral es para violencia escolar y acoso; un embarazo es un asunto privado de la familia, el colegio no tiene que activar nada».")
item("caso", "Q549", "C423", "NOR-SIST", 2, "Alcance de la Ruta de Atención Integral para la Convivencia Escolar",
     "Según el artículo 29 de la Ley 1620 de 2013, la opinión del colega",
     [("A", "es acertada, porque la Ruta atiende solo los casos en que se vea afectada la convivencia escolar por violencia.",
       "Es incorrecta. Reduce el alcance de la Ruta. El artículo 29 menciona la violencia escolar y el acoso, pero también la vulneración de derechos sexuales y reproductivos y, de forma expresa, los casos de embarazo en adolescentes."),
      ("B", "es inexacta, porque la Ruta solo se activa en un embarazo cuando hay pruebas de un delito sexual.",
       "Es incorrecta. Es una verdad a medias: un posible delito sexual sí exige activar la Ruta y reportar a las autoridades, pero el artículo 29 no condiciona la atención del embarazo en adolescentes a que exista una prueba de delito."),
      ("C", "es inexacta, porque la Ruta exige garantizar también la atención de los casos de embarazo en adolescentes.",
       "Es correcta. El inciso segundo del artículo 29 dice que las entidades del Sistema deben garantizar la atención inmediata y pertinente de los casos de violencia escolar, acoso o vulneración de derechos sexuales y reproductivos, así como de casos de embarazo en adolescentes.")],
     "C",
     "El artículo 29 de la Ley 1620 de 2013 define la Ruta de Atención Integral como los procesos y protocolos que deben seguir las entidades del Sistema en todos los casos en que se vea afectada la convivencia escolar y los derechos humanos, sexuales y reproductivos de los estudiantes. Su segundo inciso precisa que deben garantizar la atención inmediata y pertinente de los casos de violencia escolar, acoso o vulneración de derechos sexuales y reproductivos, así como de casos de embarazo en adolescentes. Por eso el embarazo de una estudiante de 15 años no es un asunto ajeno a la Ruta. En la CNSC, la Ruta no se limita a la violencia: también protege los derechos sexuales y reproductivos.",
     "Ley 1620 de 2013, art. 29", "La Ruta atiende violencia, acoso, vulneración de derechos sexuales y reproductivos y embarazo en adolescentes.",
     [(L1620, "deben garantizar la atención inmediata y pertinente de los casos de violencia escolar, acoso o vulneración de derechos sexuales y reproductivos que se presenten en los establecimientos educativos o en sus alrededores", "Ley 1620 de 2013, art. 29"),
      (L1620, "así como de casos de embarazo en adolescentes", "Ley 1620 de 2013, art. 29")])

caso("C424", "En el paradero",
     "A diez minutos de terminar la jornada, en el paradero de bus que queda frente a la institución, un grupo de estudiantes de 8.° golpea y graba a un compañero, y el video circula en un chat del curso. Al día siguiente, la madre del estudiante agredido pide ayuda al colegio. Un docente responde: «Lo que pasa fuera de la portería no es asunto nuestro; eso le toca a la familia».")
item("caso", "Q550", "C424", "NOR-SIST", 3, "La Ruta de Atención Integral frente a hechos en los alrededores del establecimiento",
     "Según el artículo 29 de la Ley 1620 de 2013, la respuesta del docente",
     [("A", "es inexacta, porque la Ley 1620 cubre los hechos de violencia ocurridos en el establecimiento o en sus alrededores.",
       "Es correcta. El artículo 29 dice que las entidades del Sistema deben garantizar la atención inmediata y pertinente de los casos de violencia escolar o acoso que se presenten en los establecimientos educativos o en sus alrededores. El paradero frente al colegio está en sus alrededores."),
      ("B", "es inexacta, porque el colegio debe remitir el caso a la Policía, ya que los hechos ocurrieron fuera de su sede.",
       "Es incorrecta. Supone que todo lo que ocurre fuera de la sede pasa directamente a la Policía. La Ley 1620 obliga a garantizar la atención de los casos en los alrededores del establecimiento, según el protocolo que corresponda a la situación."),
      ("C", "es acertada, porque la Ley 1620 cubre solo los hechos que ocurren dentro de la jornada y en la sede escolar.",
       "Es incorrecta. El artículo 29 no limita la atención a la sede ni a la jornada escolar. Al contrario, incluye de forma expresa los casos que se presentan en los alrededores del establecimiento, como el paradero de bus frente a la institución.")],
     "A",
     "Las opciones A y B coinciden en que el docente se equivoca, pero difieren en lo que procede. El inciso segundo del artículo 29 de la Ley 1620 de 2013 dice que las instituciones y entidades del Sistema deben garantizar la atención inmediata y pertinente de los casos de violencia escolar, acoso o vulneración de derechos sexuales y reproductivos que se presenten en los establecimientos educativos o en sus alrededores. El paradero frente al colegio está en sus alrededores, de modo que el caso entra en la Ruta y el colegio aplica el protocolo correspondiente; la Policía interviene solo si la situación lo exige. En la CNSC, la portería no marca el límite de la responsabilidad del colegio.",
     "Ley 1620 de 2013, art. 29", "La Ruta cubre los casos que ocurren en el establecimiento o en sus alrededores.",
     [(L1620, "que se presenten en los establecimientos educativos o en sus alrededores y que involucren a niños, niñas y adolescentes de los niveles de educación preescolar, básica y media", "Ley 1620 de 2013, art. 29")])

caso("C425", "Las reglas de la sala",
     "Al iniciar el año, la docente de Tecnología e Informática construye con sus estudiantes de 6.° los acuerdos de convivencia para la sala de informática: cómo se piden los turnos, cómo se cuidan los equipos y cómo se resuelven los desacuerdos. Además, crea un comité de estudiantes que, cada periodo, revisa con ella si los acuerdos se cumplen y propone cambios. No ha ocurrido ningún conflicto en el grupo.")
item("caso", "Q551", "C425", "NOR-CONV-RUTA", 3, "Componentes de la Ruta de Atención Integral",
     "Según el artículo 30 de la Ley 1620 de 2013, la acción de la docente corresponde principalmente al componente de",
     [("A", "prevención, porque se adelanta a los conflictos que podrían presentarse más adelante en la sala.",
       "Es incorrecta. Es el distractor más cercano. La prevención, según el artículo 30, es un proceso continuo de formación que incide sobre las causas y los factores del contexto que pueden originar violencia; la acción de la docente define criterios de convivencia y mecanismos de participación."),
      ("B", "promoción, porque define criterios de convivencia y mecanismos de participación en un espacio escolar.",
       "Es correcta. El artículo 30 dice que el componente de promoción define los criterios de convivencia que deben seguir los miembros de la comunidad educativa en los diferentes espacios del establecimiento y los mecanismos e instancias de participación del mismo."),
      ("C", "seguimiento, porque el comité de estudiantes revisa cada periodo si los acuerdos se están cumpliendo.",
       "Es incorrecta. El componente de seguimiento, según el artículo 30, se centra en el reporte oportuno al Sistema de Información Unificado del estado de los casos de atención reportados. Revisar acuerdos de clase no es el reporte de casos.")],
     "B",
     "Las opciones A y B son las más cercanas, porque cualquier acuerdo ayuda a evitar conflictos. La diferencia está en lo que el artículo 30 de la Ley 1620 de 2013 asigna a cada componente. El de promoción se centra en el desarrollo de competencias y el ejercicio de los derechos, y define los criterios de convivencia que deben seguir los miembros de la comunidad educativa en los diferentes espacios del establecimiento y los mecanismos e instancias de participación. El de prevención, en cambio, incide sobre las causas y los factores del contexto que pueden originar violencia. En la CNSC, acordar reglas de un espacio y crear instancias de participación, sin un riesgo identificado, es promoción.",
     "Ley 1620 de 2013, art. 30", "Promoción: criterios de convivencia en los espacios del colegio y mecanismos de participación.",
     [(L1620, "define los criterios de convivencia que deben seguir los miembros de la comunidad educativa en los diferentes espacios del establecimiento educativo y los mecanismos e instancias de participación del mismo", "Ley 1620 de 2013, art. 30"),
      (L1620, "El componente de seguimiento se centrará en el reporte oportuno de la información al Sistema de Información Unificado de Convivencia Escolar", "Ley 1620 de 2013, art. 30")])

caso("C426", "El mouse escondido",
     "Durante la clase de Tecnología e Informática de 5.°, dos estudiantes discuten a gritos porque uno le escondió el mouse al otro como broma. No hay golpes ni daños, y ambos aceptan hablar con la docente. Un colega que pasa por el aula le sugiere llamar de inmediato al ICBF y a la Policía de Infancia y Adolescencia, «porque la atención de los casos debe ser inmediata».")
item("caso", "Q552", "C426", "NOR-CONV-RUTA", 2, "Cuándo el componente de atención involucra actores externos",
     "Según el artículo 30 de la Ley 1620 de 2013, la sugerencia del colega",
     [("A", "es adecuada, porque el componente de atención exige asistir a los estudiantes de manera inmediata y pertinente.",
       "Es incorrecta. Es una verdad a medias: la atención sí debe ser inmediata y pertinente, pero el mismo artículo dice que solo involucra a actores externos cuando la gravedad del hecho sobrepasa la función misional del establecimiento. Una discusión sin daños no lo hace."),
      ("B", "es adecuada, porque toda discusión entre estudiantes debe quedar reportada ante las autoridades externas.",
       "Es incorrecta. La Ley 1620 no ordena reportar a autoridades externas cualquier discusión. El reporte que menciona el artículo 30 es al Sistema de Información Unificado en el componente de seguimiento, y la remisión a autoridades depende de la gravedad del caso."),
      ("C", "no es adecuada, porque solo se involucran actores externos si el hecho sobrepasa la función misional del colegio.",
       "Es correcta. El artículo 30 dice que el componente de atención involucra a actores diferentes a los de la comunidad educativa únicamente cuando la gravedad del hecho, sus circunstancias o los daños sobrepasan la función misional del establecimiento educativo.")],
     "C",
     "El artículo 30 de la Ley 1620 de 2013 dice que el componente de atención desarrolla estrategias para asistir al estudiante, a la familia o al educador de manera inmediata, pertinente, ética e integral, y agrega una condición clave: involucra a actores diferentes a los de la comunidad educativa únicamente cuando la gravedad del hecho denunciado, las circunstancias que lo rodean o los daños físicos y psicológicos de los menores involucrados sobrepasan la función misional del establecimiento. Una discusión por una broma, sin daños y con disposición al diálogo, la maneja la docente según el protocolo del colegio. En la CNSC, «inmediata» no significa «externa»: la gravedad decide quién interviene.",
     "Ley 1620 de 2013, art. 30", "Atención: actores externos únicamente cuando la gravedad o los daños sobrepasan la función misional del colegio.",
     [(L1620, "Este componente involucra a actores diferentes a los de la comunidad educativa únicamente cuando la gravedad del hecho denunciado, las circunstancias que lo rodean o los daños físicos y psicológicos de los menores involucrados sobrepasan la función misional del establecimiento educativo.", "Ley 1620 de 2013, art. 30")])

# ---------------- L138 · Decreto 1965 de 2013, art. 45 ----------------
caso("C427", "Sin Policía de Infancia",
     "En una sede rural de un municipio pequeño de Casanare, un estudiante de 10.° hiere con un arma blanca a un compañero durante el descanso. El rector, como presidente del comité escolar de convivencia, va a poner la situación en conocimiento de la policía, pero en el municipio no existe Policía de Infancia y Adolescencia. Un docente propone esperar a que llegue una patrulla especializada desde Yopal para no reportar ante la autoridad equivocada.")
item("caso", "Q553", "C427", "NOR-SIST", 3, "Activación de protocolos de otras entidades donde no hay Policía de Infancia",
     "Según el artículo 45 del Decreto 1965 de 2013, en ese municipio la situación debe",
     [("A", "reportarse primero a la Comisaría de Familia, que remitirá el caso a la Policía de Infancia de Yopal.",
       "Es incorrecta. Confunde dos reglas del mismo artículo. La sustitución por el comisario de familia aplica cuando no hay Defensor de Familia; cuando falta la Policía de Infancia y Adolescencia, la norma indica reportar ante la Policía de Vigilancia."),
      ("B", "reportarse ante la Policía de Vigilancia, porque en el municipio no existe Policía de Infancia y Adolescencia.",
       "Es correcta. El numeral 3 del artículo 45 dice que, en aquellos lugares donde no exista Policía de Infancia y Adolescencia, las situaciones tipo III serán reportadas o puestas en conocimiento ante la Policía de Vigilancia."),
      ("C", "reportarse a la Policía de Infancia y Adolescencia de Yopal, aunque deba esperar a que llegue la patrulla.",
       "Es incorrecta. Esperar contradice el carácter inmediato del reporte en las situaciones tipo III y desconoce que la norma ya resolvió este caso: donde no existe Policía de Infancia y Adolescencia, el reporte se hace ante la Policía de Vigilancia.")],
     "B",
     "Una lesión con arma blanca es una situación tipo III, que el presidente del comité debe poner de inmediato en conocimiento de la policía. El artículo 45 del Decreto 1965 de 2013 resuelve qué hacer cuando falta la autoridad especializada: en aquellos lugares donde no exista Policía de Infancia y Adolescencia, las situaciones tipo III serán reportadas o puestas en conocimiento ante la Policía de Vigilancia. El mismo artículo tiene otra regla de sustitución, la del Defensor de Familia por el Comisario, que es la que confunde la opción A. En la CNSC, la falta de la autoridad especializada nunca justifica esperar: la norma siempre indica quién la reemplaza.",
     "Decreto 1965 de 2013, art. 45, num. 3", "Sin Policía de Infancia y Adolescencia, la situación tipo III se reporta ante la Policía de Vigilancia.",
     [(D1965, "En aquellos lugares en donde no exista Policía de Infancia y Adolencencia para la atención de las situaciones tipo III", "Decreto 1965 de 2013, art. 45, num. 3"),
      (D1965, "las mismas serán reportadas o puestas en conocimiento ante la Policía de Vigilancia", "Decreto 1965 de 2013, art. 45, num. 3")])

caso("C428", "No está afiliado aquí",
     "Durante una práctica en el taller de Tecnología, un estudiante de 8.° se corta la mano con una segueta y sangra mucho. La docente lo lleva con el coordinador al centro de salud más cercano, a dos cuadras del colegio. En la recepción les dicen que no pueden atenderlo porque el estudiante está afiliado a otra EPS y que deben llevarlo a la clínica de su red, al otro lado de la ciudad.")
item("caso", "Q554", "C428", "NOR-SIST", 2, "Atención en salud en la activación de los protocolos",
     "Según el artículo 45 del Decreto 1965 de 2013, la respuesta del centro de salud",
     [("A", "es válida, porque cada EPS debe atender a sus afiliados en las instituciones de su propia red de servicios.",
       "Es incorrecta. La organización por redes existe, pero el artículo 45 dice que, frente a las situaciones que requieran atención en salud, el centro más cercano en ningún caso podrá abstenerse de prestar el servicio. La afiliación no justifica negar la atención."),
      ("B", "no es válida, porque el centro de salud más cercano en ningún caso puede abstenerse de prestar el servicio.",
       "Es correcta. El artículo 45 dice que frente a las situaciones que requieran atención en salud se deberá acudir al centro de salud, clínica u hospital más cercano, los cuales en ningún caso podrán abstenerse de prestar el servicio."),
      ("C", "es válida, siempre que el centro de salud deje constancia escrita de la remisión del estudiante a su EPS.",
       "Es incorrecta. La constancia es importante en los protocolos del colegio, pero no convierte en válida la negativa. La norma no permite que el centro de salud más cercano se abstenga de atender, ni siquiera dejando constancia de una remisión.")],
     "B",
     "El artículo 45 del Decreto 1965 de 2013 regula la activación de los protocolos de otras entidades y dice que, frente a las situaciones que requieran atención en salud, se deberá acudir al centro de salud, clínica u hospital más cercano, los cuales en ningún caso podrán abstenerse de prestar el servicio, conforme al artículo 27 de la Ley 1098 de 2006 y a la Ley 1438 de 2011. Por eso la docente y el coordinador actuaron bien al acudir al centro más cercano, y la negativa por la EPS no es válida. En la CNSC, recuerde la expresión «en ningún caso»: la salud de un estudiante herido no espera trámites de afiliación.",
     "Decreto 1965 de 2013, art. 45", "Atención en salud: el centro más cercano en ningún caso puede abstenerse de prestar el servicio.",
     [(D1965, "Frente a las situaciones que requieran atención en salud se deberá acudir al Centro de Salud, Clínica u Hospital más cercano, los cuales en ningún caso podrán abstenerse de prestar el servicio", "Decreto 1965 de 2013, art. 45")])

# ---------------- Ficha F50 · Decreto 1965, art. 45 (L138) ----------------
ficha = {
    "id": "F50", "familia": "NOR-SIST",
    "titulo": "Cuando el caso sale del colegio: protocolos de otras entidades (Decreto 1965, art. 45)",
    "lectura": "El artículo 45 del Decreto 1965 de 2013 dice qué deben hacer las autoridades que reciben por competencia las situaciones reportadas por los comités escolares de convivencia. Deben adelantar la actuación e imponer de inmediato las medidas de verificación, prevención o restablecimiento de derechos; reportar en el aplicativo del Sistema de Información Unificado de Convivencia Escolar, y hacer seguimiento hasta que se restablezcan los derechos. Además, el artículo resuelve los vacíos de autoridad: donde no existe Policía de Infancia y Adolescencia, las situaciones tipo III se reportan ante la Policía de Vigilancia; donde no hay Defensor de Familia, sus funciones las cumple el Comisario de Familia, y en ausencia de este, el Inspector de Policía. Para la salud, se acude al centro más cercano, que en ningún caso puede abstenerse de atender. Finalmente, el parágrafo 2 distingue por edad cuando la autoridad evidencia un delito: menores de 14 años (artículos 142 y 143 de la Ley 1098), entre 14 y 18 años (Sistema de Responsabilidad Penal para Adolescentes) y mayores de 18 años en básica y media (sistema penal de adultos).",
    "puntos": [
        "Las autoridades que reciben el caso actúan de inmediato, reportan al Sistema de Información y hacen seguimiento.",
        "Sin Policía de Infancia y Adolescencia → Policía de Vigilancia para las situaciones tipo III.",
        "Sin Defensor de Familia → Comisario de Familia; sin este → Inspector de Policía.",
        "Atención en salud: el centro más cercano en ningún caso puede abstenerse de prestar el servicio.",
        "Delitos: menores de 14, Ley 1098 arts. 142 y 143; de 14 a 18, SRPA; mayores de 18 en básica o media, sistema penal de adultos.",
    ],
    "citas": [
        {"doc": D1965, "texto": "Realizar el seguimiento a la situación puesta bajo su conocimiento hasta que se logre el restablecimiento de los derechos de los involucrados.", "ubicacion": "Decreto 1965 de 2013, art. 45, num. 3"},
        {"doc": D1965, "texto": "En los municipios donde no haya Defensor de Familia, las funciones que la Ley 1098 de 2006 le atribuye serán cumplidas por el Comisario de Familia. En ausencia de este último, las funciones asignadas al Defensor y al Comisario de Familia corresponderán al Inspector de Policía.", "ubicacion": "Decreto 1965 de 2013, art. 45"},
        {"doc": D1965, "texto": "Las personas mayores de 18 años que pertenezcan a los niveles educativos de básica y media, que incurran en conductas constitutivas de presuntos delitos, serán sometidas al sistema penal de adultos", "ubicacion": "Decreto 1965 de 2013, art. 45, par. 2"},
    ],
}

item("conocimiento", "K099", "F50", "NOR-SIST", 2, "Autoridades que suplen al Defensor de Familia",
     "Según el artículo 45 del Decreto 1965 de 2013, en un municipio donde no hay Defensor de Familia, las funciones que la Ley 1098 le atribuye las cumple",
     [("A", "el Inspector de Policía, y en ausencia de este, el Comisario de Familia del municipio.",
       "Es incorrecta. Invierte el orden que fija la norma. El artículo 45 dice que primero las cumple el Comisario de Familia, y que solo en ausencia de este último las funciones corresponden al Inspector de Policía."),
      ("B", "el Personero Municipal, y en ausencia de este, el Comité Municipal de Convivencia.",
       "Es incorrecta. El personero y el comité municipal de convivencia tienen funciones propias en el Sistema, pero el artículo 45 no los designa para suplir al Defensor de Familia. La norma nombra al Comisario de Familia y al Inspector de Policía."),
      ("C", "el Comisario de Familia, y en ausencia de este, el Inspector de Policía del municipio.",
       "Es correcta. El artículo 45 dice que, donde no haya Defensor de Familia, sus funciones serán cumplidas por el Comisario de Familia, y que, en ausencia de este último, corresponderán al Inspector de Policía.")],
     "C",
     "El artículo 45 del Decreto 1965 de 2013 prevé una cadena de sustitución para que los casos no queden sin autoridad en los municipios pequeños. En los municipios donde no haya Defensor de Familia, las funciones que la Ley 1098 de 2006 le atribuye serán cumplidas por el Comisario de Familia. En ausencia de este último, las funciones asignadas al Defensor y al Comisario de Familia corresponderán al Inspector de Policía. El orden importa: la opción A tiene las mismas autoridades, pero invertidas. En la CNSC, memorice la secuencia completa: Defensor de Familia, luego Comisario de Familia, luego Inspector de Policía.",
     "Decreto 1965 de 2013, art. 45", "Sin Defensor de Familia → Comisario de Familia → Inspector de Policía (en ese orden).",
     [(D1965, "En los municipios donde no haya Defensor de Familia, las funciones que la Ley 1098 de 2006 le atribuye serán cumplidas por el Comisario de Familia.", "Decreto 1965 de 2013, art. 45"),
      (D1965, "En ausencia de este último, las funciones asignadas al Defensor y al Comisario de Familia corresponderán al Inspector de Policía.", "Decreto 1965 de 2013, art. 45")])

item("conocimiento", "K100", "F50", "NOR-SIST", 3, "Sistema que conoce los presuntos delitos según la edad",
     "Según el parágrafo 2 del artículo 45 del Decreto 1965 de 2013, si un estudiante de 11.° que tiene 19 años incurre en una conducta constitutiva de presunto delito, será sometido",
     [("A", "al sistema penal de adultos, porque es mayor de 18 años aunque todavía curse la educación media.",
       "Es correcta. El parágrafo 2 dice que las personas mayores de 18 años que pertenezcan a los niveles de básica y media y que incurran en conductas constitutivas de presuntos delitos serán sometidas al sistema penal de adultos, sin perjuicio de las excepciones legales."),
      ("B", "al Sistema de Responsabilidad Penal para Adolescentes, porque todavía es estudiante de la educación media.",
       "Es incorrecta. El criterio de la norma es la edad, no el nivel educativo. El Sistema de Responsabilidad Penal para Adolescentes aplica a quienes tienen entre 14 y 18 años; sería correcta para un compañero de 16 años del mismo grado."),
      ("C", "a las medidas de los artículos 142 y 143 de la Ley 1098, porque todavía depende de su familia y del colegio.",
       "Es incorrecta. Los artículos 142 y 143 de la Ley 1098 se aplican, según el parágrafo 2, a las personas menores de catorce años. La dependencia familiar no cambia la regla, que se basa en la edad de quien comete la conducta.")],
     "A",
     "Las opciones A y B son las más cercanas, porque el estudiante sigue en la educación media. El parágrafo 2 del artículo 45 del Decreto 1965 de 2013 decide por la edad: si se trata de menores de catorce años, se aplican los artículos 142 y 143 de la Ley 1098; si tienen entre catorce y dieciocho años, el Sistema de Responsabilidad Penal para Adolescentes, y las personas mayores de 18 años que pertenezcan a los niveles de básica y media serán sometidas al sistema penal de adultos, sin perjuicio de las excepciones de ley. Un estudiante de 19 años es mayor de edad. En la CNSC, ante un presunto delito, pregúntese primero la edad, no el grado.",
     "Decreto 1965 de 2013, art. 45, par. 2", "Presunto delito: decide la edad. Mayor de 18 en básica o media → sistema penal de adultos.",
     [(D1965, "Las personas mayores de 18 años que pertenezcan a los niveles educativos de básica y media, que incurran en conductas constitutivas de presuntos delitos, serán sometidas al sistema penal de adultos", "Decreto 1965 de 2013, art. 45, par. 2"),
      (D1965, "si se trata de personas menores de catorce (14) años se aplicará lo establecido en los artículos 142, 143 y concordantes de la Ley 1098 de 2006", "Decreto 1965 de 2013, art. 45, par. 2")])

# ---------------- DIS-CTS · Guía 30 y Orientaciones Curriculares ----------------
caso("C429", "El robot de las pilas",
     "En 9.°, los estudiantes construyen robots seguidores de línea para la feria de la ciencia. Cada robot gasta cuatro pilas por semana de pruebas, y al final del primer mes hay una caja llena de pilas usadas en un rincón del aula. La docente de Tecnología e Informática quiere aprovechar la situación para trabajar el componente Tecnología y sociedad de la Guía 30.")
item("caso", "Q555", "C429", "DIS-CTS", 2, "Actitud crítica frente a los productos contaminantes y su disposición final",
     "Según los desempeños de la Guía 30 para 8.° y 9.° en ese componente, la actividad más pertinente es que los estudiantes",
     [("A", "calculen la autonomía de cada tipo de pila y elijan la que permita más horas de prueba de su robot.",
       "Es incorrecta. Es una actividad valiosa, pero corresponde más a la solución de problemas con tecnología, porque compara soluciones según su eficiencia. No aborda el uso de un producto contaminante ni su disposición final, que es lo que pide el componente."),
      ("B", "analicen críticamente el uso de pilas en su proyecto y decidan qué hacer con las pilas ya usadas.",
       "Es correcta. La Guía 30 incluye en Tecnología y sociedad para 8.° y 9.° el desempeño «Mantengo una actitud analítica y crítica con relación al uso de productos contaminantes (pilas, plástico, etc.) y su disposición final». La actividad trabaja justo ese desempeño."),
      ("C", "aprendan las normas de seguridad para manipular pilas y baterías sin dañar los circuitos del robot.",
       "Es incorrecta. Manipular con seguridad es un propósito real del área, pero se relaciona con la apropiación y el uso de la tecnología. La actividad no lleva a los estudiantes a analizar el uso de las pilas como producto contaminante ni su destino final.")],
     "B",
     "La Guía 30 organiza los desempeños por componentes. En Tecnología y sociedad, para 8.° y 9.°, incluye: «Mantengo una actitud analítica y crítica con relación al uso de productos contaminantes (pilas, plástico, etc.) y su disposición final». La caja de pilas usadas es la ocasión perfecta: los estudiantes revisan críticamente cuántas pilas consume su proyecto y deciden qué hacer con las que ya usaron. Calcular la autonomía y aprender a manipularlas son actividades válidas, pero responden a otros componentes. En la CNSC, cuando el enunciado nombra un componente, la opción correcta es la que trabaja la evidencia de ese componente, no cualquier actividad buena del área.",
     "Guía 30 MEN (2008), 8.° y 9.°, Tecnología y sociedad", "Tecnología y sociedad (8.°-9.°): actitud crítica frente a los productos contaminantes y su disposición final.",
     [(G30, "Mantengo una actitud analítica y crítica con relación al uso de productos contaminantes (pilas, plástico, etc.) y su disposición final.", "Guía 30 MEN (2008), p. 23")])

caso("C430", "La torre de datos",
     "Una empresa anuncia que instalará en las afueras de Yopal un gran centro de datos que consumirá mucha energía y agua para refrigerar sus equipos y que generará algunos empleos. Para 11.°, tres docentes del área proponen actividades del componente Tecnología, informática y sociedad: uno, una exposición sobre la historia de los centros de datos; otra, un debate en el que los estudiantes argumenten a favor y en contra del proyecto a partir de sus efectos éticos, sociales y ambientales; y el tercero, un informe en el que los estudiantes expliquen los beneficios que el centro traerá a la región.")
item("caso", "Q556", "C430", "DIS-CTS", 3, "Actuación crítica y argumentada frente a las implicaciones de los productos tecnológicos",
     "Según la competencia que las Orientaciones Curriculares (2022) formulan para ese componente en 10.° y 11.°, la propuesta más pertinente es",
     [("A", "el informe sobre los beneficios, porque exige a los estudiantes argumentar con datos sobre el proyecto.",
       "Es incorrecta. Es el distractor más cercano: sí exige argumentar, pero solo en una dirección. La competencia pide actuar críticamente frente a las implicaciones éticas, sociales y ambientales, lo que supone examinar también los costos, como el consumo de energía y agua."),
      ("B", "la exposición sobre la historia, porque permite comprender cómo han cambiado los centros de datos.",
       "Es incorrecta. La historia de los centros de datos se relaciona más con el componente de naturaleza y evolución de la tecnología y la informática. No pide a los estudiantes tomar una postura crítica frente a las implicaciones de este proyecto concreto."),
      ("C", "el debate a favor y en contra, porque exige a los estudiantes examinar críticamente sus implicaciones.",
       "Es correcta. La competencia del componente para 10.° y 11.° es «Actúo críticamente y de forma argumentada frente a las implicaciones éticas, sociales y ambientales» de los productos tecnológicos. El debate obliga a argumentar y a sopesar beneficios y costos del proyecto.")],
     "C",
     "Las opciones A y C piden argumentar; la diferencia está en la mirada crítica. Las Orientaciones Curriculares (2022) formulan para 10.° y 11.°, en el componente Tecnología, informática y sociedad, la competencia «Actúo críticamente y de forma argumentada frente a las implicaciones éticas, sociales y ambientales del desarrollo, implementación, uso y disposición final de los productos tecnológicos», y explican que el componente aporta una perspectiva ético-política y crítica. Un informe que solo enumera beneficios no es crítico; el debate obliga a examinar también el consumo de energía y de agua. En la CNSC, en este componente la respuesta correcta pone a los estudiantes a valorar efectos a favor y en contra.",
     "Orientaciones Curriculares de Tecnología e Informática (2022), competencias de 10.° y 11.°", "Tecnología, informática y sociedad (10.°-11.°): actuar críticamente y de forma argumentada frente a implicaciones éticas, sociales y ambientales.",
     [(OC, "Actúo críticamente y de forma argumentada frente a las implicaciones éticas, sociales y ambientales del desarrollo, implementación, uso y disposición final de los productos tecnológicos", "Orientaciones Curriculares (2022), p. 56"),
      (OC, "El componente tecnología, informática y sociedad aporta al desarrollo de una perspectiva ético-política y crítica", "Orientaciones Curriculares (2022), p. 55")])

lote = {"id": "2026-12-07", "fecha": "2026-12-07", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-07.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
