"""Lote 2026-12-03 (lecturas L112, L113, L114, L115, L116 y adelanto de L121; ficha F46)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D1965 = "decreto_1965_2013"; L1620 = "ley_1620_2013"; OC = "orientaciones_tecnologia_2022"; R3842 = "resolucion_3842_2022_ocr"
OCN = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"
RN = "Resolución 3842 de 2022, 2.1.4"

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


# ---------------- L112 · Orientaciones 2022, aspectos éticos y estéticos; producto tecnológico ----------------
caso("C341", "La presentación con imágenes ajenas",
     "En 9.°, cada equipo elabora una presentación digital sobre las fuentes de energía de Casanare. La docente de Tecnología e Informática descubre que varios equipos usaron fotos y textos de internet sin citar a sus autores. Quiere evaluar, además del producto, cómo se posicionan los estudiantes frente a la manipulación de información, los derechos de autor y el plagio.")
item("caso", "Q467", "C341", "DIS-CTS", 2, "Evaluación de los aspectos éticos en Tecnología e Informática",
     "Según las Orientaciones Curriculares (2022), una estrategia pertinente para evaluar este aspecto ético es",
     [("A", "un cuestionario de definiciones sobre derechos de autor y plagio, porque verifica si conocen los conceptos.",
       "Es incorrecta. Conocer las definiciones es útil, pero un cuestionario no pone al estudiante frente a un conflicto ni le exige tomar postura. El documento valora la capacidad de emitir juicios éticos, no solo de recordar los conceptos."),
      ("B", "un estudio de caso o un debate sobre el uso de obras ajenas, porque los obliga a tomar una postura crítica.",
       "Es correcta. Las Orientaciones mencionan los juegos de roles, las simulaciones, el estudio de caso y los debates, entre otros, porque posicionan al estudiante frente a conflictos con diversas visiones y lo obligan a tomar posturas críticas."),
      ("C", "una rúbrica sobre el diseño y la claridad de la presentación, porque el producto refleja su manera de proceder.",
       "Es incorrecta. Una rúbrica de diseño evalúa la calidad formal del producto, que es otro aspecto. La docente quiere valorar la manera de proceder frente al plagio y los derechos de autor, y para eso se necesita una situación que exija emitir un juicio ético.")],
     "B",
     "La palabra clave es «aspecto ético». Las Orientaciones Curriculares dicen que la evaluación de los aspectos éticos y estéticos valora la manera de proceder frente a hechos como la manipulación de información, los derechos de autor, la protección de datos o el plagio. Para evaluarlos proponen juegos de roles, simulaciones, estudio de caso, matrices de seguimiento, exposiciones y debates, porque ponen a la niña, niño o adolescente frente a conflictos y lo obligan a tomar posturas críticas. Un cuestionario mide recuerdo y una rúbrica de diseño mide el producto. En la CNSC, lo ético se evalúa con situaciones que exijan tomar postura.",
     f"{OCN}, 5.2.1", "Aspectos éticos y estéticos → juegos de roles, simulaciones, estudio de caso, debates: exigen tomar postura crítica.",
     [(OC, "Los juegos de roles, las simulaciones, el estudio de caso, las matrices de seguimiento, las exposiciones, los debates y la evaluación y análisis de los productos tecnológicos pueden permitir su evaluación", f"{OCN}, 5.2.1"),
      (OC, "(manipulación de información, derechos de autor, protección de datos, plagio, piratería, robo de identidad, entre otras)", f"{OCN}, 5.2.1")])

caso("C342", "¿Y la nota del liderazgo?",
     "Durante la fase de diseño de un proyecto de robótica en 8.°, la docente de Tecnología e Informática observa avances en el liderazgo, la responsabilidad y la manera en que los estudiantes manejan sus emociones cuando el prototipo falla. Un colega le propone asignar una nota numérica de 1 a 5 a la «parte socioemocional» de cada estudiante; otro le dice que eso no es del área y que lo deje por fuera de la evaluación.")
item("caso", "Q468", "C342", "PED-EVAL", 3, "Retroalimentación de los aprendizajes socioemocionales",
     "De acuerdo con las Orientaciones Curriculares (2022), frente a lo socioemocional la docente debería",
     [("A", "asignarle una nota numérica en cada periodo, porque todo lo que se evidencia en el proyecto debe calificarse.",
       "Es incorrecta. Es la propuesta del primer colega. El documento dice que lo socioemocional puede evidenciarse en estas estrategias, pero aclara que no necesariamente debe ser calificado; lo que sí pide es retroalimentarlo."),
      ("B", "dejarlo fuera del proceso evaluativo del área, porque solo se evalúan los conocimientos de tecnología e informática.",
       "Es incorrecta. Es la propuesta del segundo colega. Las Orientaciones incluyen expresamente el compromiso, la responsabilidad, el trabajo en equipo y el liderazgo entre los aprendizajes que estas estrategias permiten valorar, así que no se dejan por fuera."),
      ("C", "evidenciarlo y retroalimentarlo durante el proyecto, aunque no necesariamente tenga que convertirlo en una nota.",
       "Es correcta. El documento dice que estas estrategias permiten evidenciar el tema socioemocional, que no necesariamente debe ser calificado, pero sí retroalimentado. La docente puede comentarlo con cada estudiante sin estar obligada a ponerle una nota.")],
     "C",
     "Las dos propuestas del caso son extremos y ambos fallan. Las Orientaciones Curriculares dicen que estrategias como los juegos de roles, el estudio de caso o los debates permiten valorar el compromiso, la responsabilidad, la creatividad, el trabajo en equipo y el liderazgo, así como evidenciar el tema socioemocional, que no necesariamente debe ser calificado, pero sí retroalimentado. Por eso no se excluye del proceso, pero tampoco se exige convertirlo en nota. En la CNSC, distinga evaluar de calificar: la evaluación formativa incluye retroalimentar aspectos que no siempre se traducen en una calificación.",
     f"{OCN}, 5.2.1", "Lo socioemocional: se evidencia y se retroalimenta; no necesariamente se califica.",
     [(OC, "evidenciar el tema socioemocional (que no necesariamente debe ser calificado, pero si retroalimentado)", f"{OCN}, 5.2.1"),
      (OC, "permiten valorar otros aprendizajes como el compromiso, la responsabilidad, la creatividad, el trabajo en equipo, el liderazgo", f"{OCN}, 5.2.1")])

caso("C343", "La rúbrica del filtro de agua",
     "Estudiantes de 7.° construyen un filtro de agua casero para una vereda de Yopal. La docente arma una rúbrica con los criterios de evaluación del producto tecnológico que proponen las Orientaciones Curriculares. Para el criterio «el producto tecnológico es resultado de un proceso creativo», necesita escribir la pregunta orientadora que corresponde.")
item("caso", "Q469", "C343", "DIS-DISENO", 3, "Criterios para evaluar el producto tecnológico",
     "Según las Orientaciones Curriculares (2022), la pregunta que corresponde a ese criterio es",
     [("A", "¿Cómo se dio el paso del problema a la solución y de qué modo emergieron las ideas, los diseños y los materiales?",
       "Es correcta. Para el criterio del proceso creativo, el documento pregunta cómo se dio el paso del problema a la solución y de qué modo emergieron las ideas, los diseños, la selección de formas, estructuras, materiales y procesos."),
      ("B", "¿Qué saberes se seleccionaron como útiles para concretar el funcionamiento del filtro y de cada una de sus partes?",
       "Es incorrecta. Es una pregunta real del documento, pero corresponde a otro criterio: el producto cumple con una función específica. Allí se pregunta por los saberes útiles para concretar el funcionamiento, no por el proceso creativo."),
      ("C", "¿Qué decisiones se tomaron para argumentar que esta es la solución más adecuada para la vereda en este momento?",
       "Es incorrecta. También es una pregunta del documento, pero del criterio que dice que el producto brinda una alternativa de solución a un problema o necesidad, en un contexto temporal y geográfico, no del criterio del proceso creativo.")],
     "A",
     "Las tres preguntas salen del mismo listado de criterios de las Orientaciones Curriculares, por eso los distractores son muy cercanos. El criterio 1 dice que el producto tecnológico es resultado de un proceso creativo y pregunta cómo se dio el paso del problema a la solución y de qué modo emergieron las ideas, diseños, formas, estructuras, materiales y procesos. La pregunta sobre decisiones y contexto corresponde al criterio de alternativa de solución, y la de los saberes útiles para el funcionamiento, al de función específica. En la CNSC, asocie «proceso creativo» con el recorrido del problema a la solución y con el origen de las ideas.",
     f"{OCN}, 5.2.2", "Proceso creativo → ¿cómo se pasó del problema a la solución y cómo emergieron las ideas?",
     [(OC, "1. El producto tecnológico es resultado de un proceso creativo. ¿Cómo se dio el paso del problema a la solución? ¿De qué modo emergieron las ideas, diseños, la selección de formas, estructuras, materiales, procesos?", f"{OCN}, 5.2.2"),
      (OC, "3. Cumple con una función específica. ¿Qué saberes se seleccionaron como útiles para concretar el funcionamiento del producto?", f"{OCN}, 5.2.2")])

# ---------------- L113 · Resolución 3842 de 2022, requisitos (lengua castellana y ciencias naturales) ----------------
caso("C344", "Tres títulos, un cargo",
     "En un grupo de estudio para el concurso docente de Yopal hay tres profesionales: una ingeniera de petróleos, una comunicadora social y un ingeniero de sistemas. Los tres quieren saber si su título les permitiría aspirar al cargo de docente de ciencias naturales y educación ambiental. Abren la Resolución 3842 de 2022 en los requisitos de ese cargo.")
item("caso", "Q470", "C344", "NOR-ESTATUTO", 2, "Requisitos de título para el cargo de ciencias naturales",
     "Según los requisitos de la Resolución 3842 de 2022 para ese cargo, cumple el requisito de título",
     [("A", "la comunicadora social, porque los títulos profesionales se admiten en cualquier cargo de área.",
       "Es incorrecta. Comunicación Social sí aparece en la Resolución, pero en la lista de títulos profesionales del docente de humanidades y lengua castellana. En la lista del cargo de ciencias naturales y educación ambiental no aparece ese programa."),
      ("B", "el ingeniero de sistemas, porque las ingenierías se admiten en el cargo de ciencias naturales.",
       "Es incorrecta. La Resolución no admite cualquier ingeniería para este cargo: enumera ingenierías específicas, como la ambiental, la química, la agronómica o la de petróleos, y la ingeniería de sistemas no está entre ellas."),
      ("C", "la ingeniera de petróleos, porque su programa está entre las ingenierías listadas para el cargo.",
       "Es correcta. Entre los títulos profesionales universitarios del cargo de ciencias naturales y educación ambiental, la Resolución enumera varias ingenierías, entre ellas la petroquímica, la de petróleos y la química.")],
     "C",
     "En los requisitos, la Resolución 3842 enumera los títulos que habilitan cada cargo; por eso hay que buscar el programa concreto en la lista del cargo, no razonar por la categoría general. Para el docente de ciencias naturales y educación ambiental, la lista de títulos profesionales incluye ingenierías como la bioquímica, sanitaria y ambiental, agronómica, forestal, petroquímica, de petróleos y química. No incluye la ingeniería de sistemas, y Comunicación Social aparece en otro cargo, el de humanidades y lengua castellana. En la CNSC, la verificación de requisitos mínimos se hace contra la lista del empleo al que se inscribe.",
     f"{RN}.6", "Requisitos de título: busque el programa exacto en la lista del cargo; «ingeniería» no basta.",
     [(R3842, "forestal, petroquímica, de petróleos, química, agroindustrial", f"{RN}.6 Docente de ciencias naturales y educación ambiental"),
      (R3842, "Ingenierías: bioquímica, sanitaria y ambiental, en procesos agroindustriales, geográfica y ambiental, agroforestal, agrícola, agropecuaria, agronómica, agroindustrial, forestal, petroquímica, de petróleos, química, agroindustrial, agronómica, ambiental, del desarrollo ambiental y del medio ambiente", f"{RN}.6 (lista completa de ingenierías del cargo)")])

caso("C345", "La licenciada en producción agropecuaria",
     "Una licenciada en producción agropecuaria que trabaja con jóvenes rurales de Yopal piensa inscribirse en el concurso docente. Una amiga le dice que su licenciatura solo le serviría para un cargo de educación técnica agropecuaria, y otra le sugiere que revise los cargos de área de la Resolución 3842 de 2022.")
item("caso", "Q471", "C345", "NOR-ESTATUTO", 1, "Requisitos de título para el cargo de ciencias naturales",
     "Según la Resolución 3842 de 2022, la Licenciatura en producción agropecuaria aparece entre los requisitos del cargo de docente de",
     [("A", "ciencias naturales y educación ambiental, en la lista de licenciaturas admitidas para el cargo.",
       "Es correcta. La lista de licenciaturas del cargo de ciencias naturales y educación ambiental incluye, en su numeral 10, la Licenciatura en producción agropecuaria, y también la Licenciatura en ciencias agropecuarias."),
      ("B", "humanidades y lengua castellana, en la lista de licenciaturas admitidas para el cargo.",
       "Es incorrecta. La lista de humanidades y lengua castellana contiene licenciaturas en lengua castellana, literatura, lingüística, idiomas o español, entre otras, pero no la Licenciatura en producción agropecuaria."),
      ("C", "ciencias naturales y educación ambiental, en la lista de títulos profesionales universitarios.",
       "Es incorrecta. Acierta en el cargo, pero no en la lista. La producción agropecuaria aparece como licenciatura en la lista de licenciaturas; en la de títulos profesionales del cargo aparecen programas como Ecología, Agronomía o Biología.")],
     "A",
     "Es una pregunta de reconocimiento del dato. En los requisitos del docente de ciencias naturales y educación ambiental, la Resolución 3842 enumera primero las licenciaturas en educación admitidas; allí aparecen la Licenciatura en producción agropecuaria y la Licenciatura en ciencias agropecuarias. Después viene una lista separada de títulos profesionales universitarios, como Ecología, Agronomía, Biología o algunas ingenierías. La amiga se equivoca al pensar que la licenciatura solo serviría para la educación técnica. En la CNSC, revise en qué cargo y en qué lista (licenciaturas o profesionales) aparece el título antes de inscribirse.",
     f"{RN}.6", "Producción agropecuaria y ciencias agropecuarias: licenciaturas admitidas para ciencias naturales y educación ambiental.",
     [(R3842, "10.Licenciatura en producción agropecuaria.", f"{RN}.6 Docente de ciencias naturales y educación ambiental"),
      (R3842, "12.Licenciatura en ciencias agropecuarias (solo o con otra opción, con énfasis).", f"{RN}.6"),
      (R3842, "2.1.4.6 Docente de ciencias naturales y educación ambiental. Licenciatura en Educación", f"{RN}.6 (encabezado de la lista de licenciaturas)")])

caso("C346", "Etnoeducación en dos listas",
     "Una licenciada en etnoeducación para básica con énfasis en ciencias naturales y educación ambiental, que ha trabajado con comunidades indígenas de Casanare, quiere aspirar al cargo de docente de humanidades y lengua castellana. Argumenta que «la licenciatura en etnoeducación aparece en la lista de ese cargo». Un compañero revisa con ella las dos listas de la Resolución 3842 de 2022.")
item("caso", "Q472", "C346", "NOR-ESTATUTO", 3, "Requisitos de título: el énfasis de la licenciatura",
     "Según la Resolución 3842 de 2022, la conclusión correcta sobre su título es que cumple el requisito",
     [("A", "de los dos cargos, porque una licenciatura en etnoeducación aparece en las listas de ambos.",
       "Es incorrecta. Es una verdad a medias: la etnoeducación aparece en las dos listas, pero cada una con un énfasis distinto. La de lengua castellana exige el énfasis en lengua castellana y bilingüismo, que no es el de su título."),
      ("B", "del cargo de ciencias naturales, porque es el énfasis que la lista de ese cargo nombra.",
       "Es correcta. La lista de ciencias naturales y educación ambiental incluye la Licenciatura en etnoeducación para básica con énfasis en ciencias naturales y educación ambiental, que coincide exactamente con su título."),
      ("C", "del cargo de lengua castellana, porque su experiencia con comunidades suple el énfasis.",
       "Es incorrecta. La Resolución verifica el título y no permite que la experiencia reemplace el énfasis exigido. La lista de lengua castellana pide la etnoeducación con énfasis en lengua castellana y bilingüismo, que ella no tiene.")],
     "B",
     "El caso exige leer el título completo y no solo su primera palabra. La Resolución 3842 incluye dos licenciaturas en etnoeducación, cada una en un cargo distinto: la Licenciatura en etnoeducación para básica con énfasis en lengua castellana y bilingüismo, en humanidades y lengua castellana, y la Licenciatura en etnoeducación para básica con énfasis en ciencias naturales y educación ambiental, en ciencias naturales. El énfasis define el cargo. Por eso ella cumple el requisito de ciencias naturales, pero no el de lengua castellana. En la CNSC, compare el nombre completo del título con el de la lista, palabra por palabra.",
     f"{RN}.5 y 2.1.4.6", "Mismo tipo de licenciatura en dos listas: el énfasis del título decide el cargo.",
     [(R3842, "14.Licenciatura en etnoeducación para básica con énfasis en ciencias naturales y educación ambiental.", f"{RN}.6 Docente de ciencias naturales y educación ambiental"),
      (R3842, "14.Licenciatura en etnoeducación para básica con énfasis en lengua castellana y bilingúismo.", f"{RN}.5 Docente de humanidades y lengua castellana")])

caso("C347", "El paréntesis de la lista",
     "En el grupo de estudio leen este fragmento de la lista de títulos profesionales para el cargo de docente de ciencias naturales y educación ambiental: «Ecología. Agronomía. Bioingeniería. Biología (solo, con otra opción o con énfasis). Microbiología (solo, con otra opción o con énfasis).». Una bióloga con énfasis en biotecnología pregunta si su título queda incluido.")
item("caso", "Q473", "C347", "LC-LIT", 2, "Lectura literal de una lista con aclaraciones entre paréntesis",
     "De acuerdo con una lectura literal del fragmento, la respuesta correcta para la bióloga es que su título",
     [("A", "queda incluido, porque el paréntesis admite el programa de Biología también cuando tiene un énfasis.",
       "Es correcta. El paréntesis que acompaña a Biología dice «solo, con otra opción o con énfasis», es decir, admite el programa por sí solo, combinado con otra opción o con un énfasis, como el de biotecnología."),
      ("B", "queda excluido, porque el fragmento solo admite el programa de Biología cuando se cursa sin énfasis.",
       "Es incorrecta. Lee el paréntesis al revés: la palabra «solo» es una de tres posibilidades, no una restricción. El mismo paréntesis agrega «con otra opción o con énfasis», de modo que un énfasis no excluye el título."),
      ("C", "queda incluido, porque el paréntesis acompaña a todos los programas de la lista, incluida Ecología.",
       "Es incorrecta. La conclusión coincide, pero la razón no está en el texto: en el fragmento, el paréntesis acompaña solo a Biología y a Microbiología, no a Ecología, Agronomía ni Bioingeniería. Una razón que no está en el texto invalida la opción.")],
     "A",
     "Es una pregunta de lectura literal sobre una aclaración entre paréntesis. En el fragmento, Biología va seguida de «(solo, con otra opción o con énfasis)»: el texto admite el programa por sí solo, combinado con otra opción o con un énfasis. Por eso el título de bióloga con énfasis en biotecnología queda incluido. Una opción lee «solo» como una restricción y otra llega a la conclusión correcta con una razón que el fragmento no dice, porque el paréntesis no acompaña a todos los programas. En lectura crítica, la CNSC premia la opción cuya conclusión y cuya razón salen literalmente del texto.",
     f"{RN}.6", "Lectura literal: «(solo, con otra opción o con énfasis)» son tres posibilidades; verifique a qué palabra acompaña el paréntesis.",
     [(R3842, "Biología (solo, con otra opción o con énfasis).", f"{RN}.6 Docente de ciencias naturales y educación ambiental"),
      (R3842, "Microbiología (solo, con otra opción o con énfasis).", f"{RN}.6")])

# ---------------- L114 · Orientaciones 2022, objeto de la evaluación del producto ----------------
caso("C348", "El robot más bonito",
     "En una muestra de 10.°, dos equipos presentan un brazo robótico. El del equipo A tiene acabados impecables y funciona con rapidez, pero sus integrantes no logran explicar por qué eligieron sus materiales ni cómo programaron los movimientos. El del equipo B es más rústico y lento, pero el equipo argumenta cada decisión de diseño y explica los saberes que usó para construirlo.")
item("caso", "Q474", "C348", "DIS-DISENO", 3, "Objeto de la evaluación del producto tecnológico",
     "Según las Orientaciones Curriculares (2022), el énfasis de la evaluación de estos productos debe estar en",
     [("A", "los acabados y la eficiencia del brazo, porque muestran la calidad final del producto que se fabricó.",
       "Es incorrecta. Es lo que favorecería al equipo A. El documento dice expresamente que el énfasis de la evaluación no será el producto, sus acabados, su eficiencia o eficacia, aunque la calidad sí sea una categoría de análisis."),
      ("B", "el saber puesto en la materialización, es decir, las decisiones y saberes que hicieron posible el brazo.",
       "Es correcta. Las Orientaciones dicen que el objeto de evaluación será la determinación de la materialización del producto y el saber puesto en su concretización, que es lo que el equipo B logra explicar."),
      ("C", "la eficacia del brazo en la tarea, porque el producto debe responder a la necesidad que se planteó.",
       "Es incorrecta. Responder a la necesidad es importante, pero el texto también excluye la eficacia como énfasis de la evaluación. Lo que se evalúa es el saber que hay detrás de la materialización, no si el brazo cumple su tarea mejor que otro.")],
     "B",
     "Las opciones A y C son atractivas porque la calidad y la respuesta a la necesidad son valiosas en un producto. Pero las Orientaciones Curriculares son explícitas: el énfasis de la evaluación no será el producto, sus acabados, su eficiencia o eficacia, sino la determinación de su materialización, el saber puesto en su concretización; ese será el objeto de evaluación. El equipo B, aunque tenga un brazo más rústico, muestra ese saber al argumentar sus decisiones. En la CNSC, en Tecnología e Informática el producto es una evidencia del aprendizaje, y lo que se evalúa es el conocimiento que lo hizo posible.",
     f"{OCN}, 5.2.2", "Producto tecnológico: se evalúa el saber puesto en su materialización, no los acabados, la eficiencia ni la eficacia.",
     [(OC, "el énfasis de la evaluación no será el producto, sus acabados, su eficiencia o eficacia, sino la determinación de su materialización", f"{OCN}, 5.2.2")])

caso("C349", "La misma escala para todas las sedes",
     "La institución tiene una sede urbana con laboratorio de robótica y una sede rural con dos computadores y materiales de reciclaje. Para evaluar los productos tecnológicos de 6.° a 11.°, la coordinación propone usar en las dos sedes y en todos los grados una única escala de valoración, la misma que usa la sede urbana con 11.°.")
item("caso", "Q475", "C349", "PED-EVAL", 2, "Escala de valoración del producto tecnológico",
     "Según las Orientaciones Curriculares (2022), la escala de valoración del producto debería definirse de acuerdo con",
     [("A", "el grado escolar, la complejidad de la problemática y la disponibilidad de los recursos y medios.",
       "Es correcta. El documento dice que resta definir la escala de valoración de acuerdo con tres criterios: grado escolar, complejidad de la problemática y disponibilidad de los recursos y medios para su concreción."),
      ("B", "el resultado de las pruebas externas, la complejidad de la problemática y el número de estudiantes.",
       "Es incorrecta. Solo acierta en uno de los tres criterios. Las Orientaciones no mencionan las pruebas externas ni el número de estudiantes; mencionan el grado escolar y la disponibilidad de recursos y medios, que son las diferencias del caso."),
      ("C", "el nivel más alto de la institución, para que todas las sedes y grados apunten a la misma meta.",
       "Es incorrecta. Es la propuesta de la coordinación. Una escala única tomada de 11.° en la sede con laboratorio ignora el grado escolar y los recursos disponibles, dos de los tres criterios que el documento pide tener en cuenta.")],
     "A",
     "El caso muestra dos diferencias: los grados son distintos y las sedes no tienen los mismos recursos. Las Orientaciones Curriculares dicen que, una vez definido el objeto de evaluación del producto, resta definir cuál es la escala de valoración de acuerdo con tres criterios: grado escolar, complejidad de la problemática y disponibilidad de los recursos y medios para su concreción. Por eso una escala única tomada de 11.° en la sede con laboratorio no es pertinente. En la CNSC, la evaluación se contextualiza: lo que se espera del producto depende del grado, del problema planteado y de los medios disponibles.",
     f"{OCN}, 5.2.2", "Escala de valoración del producto: grado escolar + complejidad del problema + recursos y medios disponibles.",
     [(OC, "resta definir cuál es la escala de valoración de acuerdo con tres criterios: grado escolar, complejidad de la problemática y disponibilidad de los recursos y medios para su concreción", f"{OCN}, 5.2.2")])

caso("C350", "¿Hay que evaluar todo lo de la tabla?",
     "Al planear la evaluación de un proyecto de huerta con riego por goteo en una sede rural, un docente nuevo le dice a la docente de Tecnología e Informática que, para cumplir las Orientaciones Curriculares, cada producto debe evaluarse en todas las categorías y todos los objetos de evaluación de la tabla del documento, sin excepción.")
item("caso", "Q476", "C350", "PED-CURR", 2, "Uso contextualizado de las categorías de evaluación",
     "Según las Orientaciones Curriculares (2022), la afirmación del docente nuevo es",
     [("A", "acertada, porque la tabla define el conjunto obligatorio de objetos que se evalúan en todo producto.",
       "Es incorrecta. Es lo que cree el docente nuevo. El documento aclara que no se pretende que las categorías ni todos los objetos de evaluación deban ser considerados en su totalidad; la tabla presenta opciones, no una lista obligatoria."),
      ("B", "inexacta, porque el docente elige con su visión crítica y su contexto cuáles categorías le son útiles.",
       "Es correcta. Las Orientaciones dicen que estas categorías deben complementarse con la visión crítica de los docentes según sus contextos locales y regionales, para determinar cuáles le son útiles en el trabajo con sus estudiantes."),
      ("C", "inexacta, porque las categorías de la tabla solo se usan en los grados de la educación media técnica.",
       "Es incorrecta. Llega a la conclusión correcta con una razón inventada. El documento no limita las categorías a la media técnica; lo que dice es que no deben considerarse en su totalidad y que el docente decide cuáles usar según su contexto.")],
     "B",
     "La tabla de las Orientaciones Curriculares presenta algunas categorías de análisis (función, efectos e impactos, decisiones de diseño y calidad) con sus objetos de evaluación. El mismo documento aclara que no se pretende que estas categorías o todos los objetos de evaluación deban ser considerados en su totalidad; deben complementarse con la visión crítica de los docentes según sus contextos locales y regionales, que determinan cuáles le son útiles. Por eso la afirmación del docente nuevo es inexacta. En la CNSC, las orientaciones del MEN son referentes flexibles que el docente adapta a su contexto, no listas de chequeo obligatorias.",
     f"{OCN}, 5.2.2", "Tabla de objetos de evaluación: opciones que el docente elige según su contexto; no se aplican en su totalidad.",
     [(OC, "no se pretende que estas categorías o todos los objetos de evaluación que aquí se indican deban ser considerados en su totalidad", f"{OCN}, 5.2.2"),
      (OC, "deben ser complementadas con la visión crítica de los docentes según sus contextos locales y regionales", f"{OCN}, 5.2.2")])

# ---------------- L116 · Orientaciones 2022, Tabla 7: estrategias didácticas y qué evaluar ----------------
caso("C351", "El comedero de los planos",
     "En 6.°, los estudiantes construyen un comedero para aves a partir de unos planos que preparó la docente de Tecnología e Informática. Durante varias clases miden, cortan y ensamblan madera reciclada. Al definir qué evaluar, la docente consulta la estrategia de Construcción - Fabricación de las Orientaciones Curriculares.")
item("caso", "Q477", "C351", "DIS-DIDAC", 2, "Qué evaluar en la estrategia de construcción y fabricación",
     "Según las Orientaciones Curriculares (2022), en esta estrategia la docente debe valorar el avance de los estudiantes en",
     [("A", "la capacidad propositiva y creativa para formular varias alternativas de solución al diseño del comedero.",
       "Es incorrecta. Ese aspecto corresponde a las actividades de diseño y rediseño, en las que el estudiante configura alternativas de respuesta. Aquí el comedero ya fue diseñado por la docente y los estudiantes lo construyen a partir de los planos."),
      ("B", "la interpretación de los planos y la selección de los recursos, los materiales y las herramientas.",
       "Es correcta. Para Construcción - Fabricación, el documento pide valorar, entre otros aspectos, la interpretación de los planos de construcción y la selección de los recursos, los materiales y las herramientas para la fabricación."),
      ("C", "el desarrollo histórico de los comederos y su evolución a través del tiempo y sus perfeccionamientos.",
       "Es incorrecta. El desarrollo histórico del producto es un aspecto de la estrategia de análisis de productos tecnológicos, en la que se estudia un producto existente. En la fabricación lo central es materializar el producto con técnicas y herramientas.")],
     "B",
     "En la Construcción - Fabricación, dicen las Orientaciones Curriculares, el estudiante alcanza las competencias mediante la construcción de algo diseñado por él mismo u otra persona, aprendiendo técnicas, uso de herramientas y selección de materiales. Por eso la evaluación compara su avance en la interpretación de planos, la selección de recursos, materiales y herramientas, la apropiación de técnicas de fabricación, las condiciones de calidad y la argumentación del proceso. Las otras opciones son aspectos reales, pero de otras estrategias: diseño y rediseño, y análisis de productos. En la CNSC, empareje cada estrategia con lo que se evalúa en ella.",
     f"{OCN}, 5.2.3, Tabla 7", "Fabricación → planos, selección de materiales y herramientas, técnicas, calidad y argumentación del proceso.",
     [(OC, "Interpretación de los planos de construcción o de los esquemas de elaboración o producción.", f"{OCN}, 5.2.3, Tabla 7"),
      (OC, "Selección de los recursos, los materiales y las herramientas, para proceder a la fabricación del producto.", f"{OCN}, 5.2.3, Tabla 7")])

caso("C352", "El mouse desarmado",
     "En 8.°, la docente entrega a cada equipo un mouse que la sala de informática dio de baja. Los estudiantes lo desarman, identifican sus partes, explican cómo se relacionan la forma, la función y la estructura de cada una y derivan los principios que le permiten registrar el movimiento. Al final comparan ese mouse con modelos más antiguos y más recientes.")
item("caso", "Q478", "C352", "DIS-DIDAC", 3, "Reconocer la estrategia didáctica y lo que se evalúa en ella",
     "Según la Tabla 7 de las Orientaciones Curriculares (2022), la estrategia usada y un aspecto pertinente para evaluarla son",
     [("A", "la fabricación, evaluando la apropiación de los métodos y técnicas que se usan para producir el mouse.",
       "Es incorrecta. Los estudiantes no fabrican nada: desarman un producto existente. La apropiación de técnicas de fabricación es propia de la estrategia de Construcción - Fabricación, en la que se materializa un producto a partir de un diseño."),
      ("B", "el diseño y rediseño, evaluando la identificación de las condiciones del problema de diseño del mouse.",
       "Es incorrecta. Sería correcta si los estudiantes propusieran un mouse nuevo o mejorado para un problema. En el caso no hay problema de diseño que resolver: se estudia un producto que ya existe para comprender sus principios."),
      ("C", "el análisis de productos, evaluando el dominio de los conceptos de forma, función y estructura del mouse.",
       "Es correcta. En el análisis de productos tecnológicos el estudiante deriva los principios que rigen un producto, y la Tabla 7 incluye como aspecto el dominio independiente de los conceptos forma, función y estructura.")],
     "C",
     "Hay que hacer dos pasos: reconocer la estrategia y elegir lo que se evalúa en ella. Los estudiantes estudian un producto existente, derivan sus principios y lo comparan con versiones anteriores; eso es análisis de productos tecnológicos, en el que el estudiante adquiere el saber subyacente a su concepción, diseño y fabricación. La Tabla 7 indica, entre los aspectos a evaluar, el dominio independiente de los conceptos forma, función y estructura y el desarrollo histórico del producto. Las otras opciones nombran estrategias reales, pero el caso no tiene fabricación ni problema de diseño. En la CNSC, identifique primero qué hacen los estudiantes con el artefacto.",
     f"{OCN}, 5.2.3, Tabla 7", "Desarmar y explicar un producto existente = análisis de productos → forma, función, estructura e historia.",
     [(OC, "Dominio independiente de los conceptos forma, función y estructura tanto para artefactos concretos como informáticos.", f"{OCN}, 5.2.3, Tabla 7"),
      (OC, "La niña, niño o adolescente alcanza las competencias del área mediante el análisis de un producto tecnológico del cual deriva los principios que lo rigen", f"{OCN}, 5.2.3, Tabla 7")])

caso("C353", "Solo el dibujo de la silla",
     "En 9.°, los estudiantes rediseñan las sillas de la biblioteca escolar porque varios compañeros con baja estatura no alcanzan a apoyar los pies. Cada equipo entrega un dibujo de su propuesta. El docente de Tecnología e Informática los califica solo por la limpieza y la estética del dibujo; la docente del área le sugiere revisar qué aspectos señalan las Orientaciones Curriculares para las actividades de diseño y rediseño.")
item("caso", "Q479", "C353", "DIS-DISENO", 2, "Qué evaluar en las actividades de diseño y rediseño",
     "Según las Orientaciones Curriculares (2022), un aspecto que también debería evaluar el docente es",
     [("A", "la aplicación de condiciones de calidad, de estética y de acabados en la silla que se fabrica.",
       "Es incorrecta. Ese aspecto pertenece a la estrategia de Construcción - Fabricación, que valora el producto fabricado. Además, sigue centrado en la estética, que es justo lo único que el docente ya está calificando del dibujo."),
      ("B", "la implementación del plan de trabajo, conforme a los momentos de desarrollo que se establecieron.",
       "Es incorrecta. Implementar un plan de trabajo por momentos es un aspecto de la estrategia de solución de problemas. En una actividad de diseño y rediseño el foco está en comprender el problema de diseño y proponer alternativas."),
      ("C", "la identificación de las condiciones del problema de diseño para definir una solución tecnológica.",
       "Es correcta. Para las actividades de diseño y rediseño, el documento incluye la identificación de las condiciones del problema de diseño, la capacidad propositiva, la búsqueda de información, la presentación y la argumentación.")],
     "C",
     "El docente reduce la evaluación a la apariencia del dibujo, que es solo el recurso para presentar la propuesta. Las Orientaciones Curriculares dicen que en las actividades de diseño y rediseño se valora el avance en la identificación de las condiciones del problema de diseño, la capacidad propositiva y creativa para formular alternativas, la búsqueda y selección de información, la presentación de la alternativa y la argumentación sobre el proceso. En este caso, comprender que el problema es la estatura de los usuarios es lo esencial. Las otras opciones son aspectos de otras estrategias. En la CNSC, en diseño se evalúa la comprensión del problema y el proceso, no solo la presentación.",
     f"{OCN}, 5.2.3, Tabla 7", "Diseño/Rediseño → condiciones del problema, alternativas, información, presentación y argumentación.",
     [(OC, "Identificación de las condiciones del problema de diseño para definir una solución tecnológica o informática.", f"{OCN}, 5.2.3, Tabla 7"),
      (OC, "Capacidad propositiva y creativa para formular alternativas de solución considerando las características del problema de diseño planteado.", f"{OCN}, 5.2.3, Tabla 7")])

caso("C354", "Lo que sabemos y lo que nos falta",
     "Estudiantes de 11.° deben resolver un problema real: el restaurante escolar pierde tiempo contando a mano cuántos estudiantes almuerzan cada día. Antes de proponer cualquier herramienta, la docente les pide escribir dos columnas: qué saben ya de hojas de cálculo y formularios digitales, y qué tendrían que aprender para resolver el problema.")
item("caso", "Q480", "C354", "DIS-DIDAC", 1, "Qué evaluar en la estrategia de solución de problemas",
     "Según la Tabla 7 de las Orientaciones Curriculares (2022), la actividad de las dos columnas corresponde al aspecto de evaluación llamado",
     [("A", "búsqueda y selección de la información para sustentar la solución al problema de diseño planteado.",
       "Es incorrecta. La búsqueda y selección de información es un aspecto de las actividades de diseño y rediseño. En el caso, los estudiantes aún no buscan información: primero reconocen qué saben y qué les falta aprender."),
      ("B", "reconocimiento de los saberes que se tienen y de los que se deben aprender para solucionar el problema.",
       "Es correcta. En la estrategia de solución de problemas, la Tabla 7 incluye el reconocimiento de los saberes que se tienen y de los que se deben aprender, que es exactamente lo que piden las dos columnas."),
      ("C", "implementación del plan de trabajo conforme a los momentos de desarrollo establecidos para el problema.",
       "Es incorrecta. Es un aspecto real de la misma estrategia, pero de un momento posterior. Implementar el plan requiere primero haberlo planteado, y antes de eso los estudiantes deben reconocer los saberes con que cuentan y los que necesitan.")],
     "B",
     "En la solución de problemas, dicen las Orientaciones Curriculares, el estudiante alcanza las competencias resolviendo un problema específico donde reconoce los saberes con que cuenta y los que necesita aprender, busca información, propone un plan de trabajo, lo ejecuta y evalúa la respuesta. Entre los aspectos de evaluación, la Tabla 7 incluye el reconocimiento de los saberes que se tienen y de los que se deben aprender para solucionar el problema. Las dos columnas de la docente corresponden a ese aspecto. En la CNSC, ubique cada actividad en el momento de la estrategia: primero reconocer saberes, después planear e implementar.",
     f"{OCN}, 5.2.3, Tabla 7", "Solución de problemas: variables del problema → saberes que tengo y que me faltan → plan → implementación.",
     [(OC, "Reconocimiento de los saberes que se tienen y de los que se deben aprender para solucionar el problema.", f"{OCN}, 5.2.3, Tabla 7"),
      (OC, "Implementación del plan de trabajo conforme a los momentos de desarrollo establecidos.", f"{OCN}, 5.2.3, Tabla 7")])

# ---------------- L115 · Decreto 1965 de 2013, arts. 38 y 39 ----------------
caso("C355", "¿Atender es remitir?",
     "Tras una agresión entre estudiantes de 7.° en la sala de informática, el comité escolar de convivencia discute qué significa el componente de atención de la ruta. Una docente dice que «atender» es remitir siempre el caso a las entidades externas, porque el colegio no es competente. Otro docente responde que el colegio debe resolver todo internamente, sin acudir nunca a otras entidades.")
item("caso", "Q481", "C355", "NOR-SIST", 3, "Acciones del componente de atención de la ruta",
     "Según el artículo 38 del Decreto 1965 de 2013, las acciones de atención consisten en asistir a la comunidad educativa mediante",
     [("A", "los protocolos de las entidades externas del sistema, que asumen siempre el caso cuando hay una agresión.",
       "Es incorrecta. Es la postura de la primera docente. El artículo pone en primer lugar los protocolos internos del establecimiento y prevé activar los de otros actores solo cuando fuere necesario, no en todos los casos."),
      ("B", "los protocolos internos del establecimiento, que resuelven el caso sin acudir nunca a otros actores del sistema.",
       "Es incorrecta. Es la postura del segundo docente. El artículo sí incluye la activación, cuando fuere necesario, de los protocolos de atención de los demás actores del Sistema Nacional de Convivencia Escolar."),
      ("C", "los protocolos internos del establecimiento y, cuando fuere necesario, la activación de los de otros actores.",
       "Es correcta. El artículo 38 define la atención como asistir mediante la aplicación de los protocolos internos y la activación, cuando fuere necesario, de los protocolos de los demás actores del Sistema Nacional de Convivencia Escolar.")],
     "C",
     "Las dos posturas del caso toman solo una mitad de la norma. El artículo 38 del Decreto 1965 define las acciones de atención como aquellas que permiten asistir a los miembros de la comunidad educativa mediante la implementación y aplicación de los protocolos internos de los establecimientos educativos y la activación, cuando fuere necesario, de los protocolos de atención de los demás actores del Sistema Nacional de Convivencia Escolar, en el ámbito de su competencia. El colegio actúa primero con sus protocolos y remite cuando la situación lo exige. En la CNSC, desconfíe de las opciones con «siempre» o «nunca» frente a la ruta de atención.",
     "Decreto 1965 de 2013, art. 38", "Atención = protocolos internos + activación de otros actores del sistema cuando fuere necesario.",
     [(D1965, "mediante la implementación y aplicación de los protocolos internos de los establecimientos educativos y la activación cuando fuere necesario, de los protocolos de atención que para el efecto se tengan implementados por parte de los demás actores que integran el Sistema Nacional de Convivencia Escolar", "Decreto 1965 de 2013, art. 38")])

caso("C356", "Un solo comentario en el grupo",
     "Un estudiante de 9.° publica una vez, en el grupo de WhatsApp del curso, un comentario insultante sobre el aspecto físico de una compañera. Al día siguiente lo borra y no vuelve a hacerlo; no hay antecedentes de otros mensajes ni de otras conductas contra ella. Un docente propone tratarlo como ciberacoso escolar «porque ocurrió por redes sociales».")
item("caso", "Q482", "C356", "NOR-CONV-TIPO", 3, "Agresión electrónica y ciberacoso escolar",
     "Según las definiciones del artículo 39 del Decreto 1965 de 2013, la conducta descrita corresponde a",
     [("A", "ciberacoso escolar, porque es una forma de intimidación con uso de tecnologías como las redes sociales.",
       "Es incorrecta. Es la propuesta del docente. El ciberacoso exige el uso deliberado de tecnologías para ejercer maltrato psicológico y continuado. Un solo comentario, borrado y sin repetición, no cumple la condición de continuidad."),
      ("B", "agresión electrónica, porque es un comentario insultante sobre otra persona hecho a través de redes sociales.",
       "Es correcta. El decreto define la agresión electrónica como toda acción que busque afectar negativamente a otros por medios electrónicos, e incluye realizar comentarios insultantes u ofensivos sobre otros a través de redes sociales."),
      ("C", "conflicto manejado inadecuadamente, porque no hubo ninguna afectación al cuerpo o a la salud de la compañera.",
       "Es incorrecta. La ausencia de afectación al cuerpo es una condición de esa definición, pero no basta. El conflicto manejado inadecuadamente parte de una incompatibilidad de intereses no resuelta, y aquí hay una acción que busca afectar a la compañera.")],
     "B",
     "El caso enfrenta dos definiciones cercanas del artículo 39 del Decreto 1965. La agresión electrónica es toda acción que busque afectar negativamente a otros a través de medios electrónicos, e incluye realizar comentarios insultantes u ofensivos sobre otros a través de redes sociales. El ciberacoso escolar, en cambio, es toda forma de intimidación con uso deliberado de tecnologías para ejercer maltrato psicológico y continuado. El dato clave es que el comentario fue único, se borró y no se repitió: falta la continuidad. En la CNSC, que algo ocurra en redes no basta para hablar de ciberacoso; busque la reiteración.",
     "Decreto 1965 de 2013, art. 39, nums. 3 y 5", "Un comentario ofensivo en redes = agresión electrónica; ciberacoso exige maltrato psicológico y continuado.",
     [(D1965, "Es toda acción que busque afectar negativamente a otros a través de medios electrónicos. Incluye la divulgación de fotos o videos íntimos o humillantes en Internet, realizar comentarios insultantes u ofensivos sobre otros a través de redes sociales", "Decreto 1965 de 2013, art. 39, num. 3, lit. e"),
      (D1965, "para ejercer maltrato psicológico y continuado", "Decreto 1965 de 2013, art. 39, num. 5")])

ficha = {
    "id": "F46", "familia": "NOR-CONV-TIPO",
    "titulo": "Conflicto, conflicto manejado inadecuadamente y agresión escolar (Decreto 1965, art. 39)",
    "lectura": "El artículo 39 del Decreto 1965 de 2013 define los conceptos con los que se clasifican las situaciones de convivencia. Un conflicto es una situación en la que hay una incompatibilidad real o percibida entre una o varias personas frente a sus intereses; el conflicto en sí no es una falta, es parte de la vida escolar. Se habla de conflicto manejado inadecuadamente cuando el conflicto no se resuelve de manera constructiva y da lugar a hechos que afectan la convivencia, como altercados, enfrentamientos o riñas entre dos o más miembros de la comunidad educativa, de los cuales por lo menos uno es estudiante, siempre y cuando no exista una afectación al cuerpo o a la salud de los involucrados. La agresión escolar es distinta: es toda acción que busca afectar negativamente a otros miembros de la comunidad educativa, y puede ser física, verbal, gestual, relacional o electrónica. El acoso escolar y el ciberacoso añaden la reiteración. En la prueba, ubique primero si hay una incompatibilidad de intereses o una acción que busca afectar a alguien, y después revise si hubo afectación al cuerpo o a la salud.",
    "puntos": [
        "Conflicto: incompatibilidad real o percibida frente a los intereses.",
        "Conflicto manejado inadecuadamente: no se resuelve de forma constructiva y genera altercados, enfrentamientos o riñas.",
        "Condición: por lo menos uno es estudiante y no hay afectación al cuerpo o a la salud.",
        "Agresión escolar: acción que busca afectar negativamente a otros; física, verbal, gestual, relacional o electrónica.",
        "Acoso y ciberacoso: además, reiteración o continuidad.",
    ],
    "citas": [
        {"doc": D1965, "texto": "Son situaciones que se caracterizan porque hay una incompatibilidad real o percibida entre una o varias personas frente a sus intereses.", "ubicacion": "Decreto 1965 de 2013, art. 39, num. 1"},
        {"doc": D1965, "texto": "Son situaciones en las que los conflictos no son resueltos de manera constructiva y dan lugar a hechos que afectan la convivencia escolar, como altercados, enfrentamientos o riñas", "ubicacion": "Decreto 1965 de 2013, art. 39, num. 2"},
        {"doc": D1965, "texto": "La agresión escolar puede ser física, verbal, gestual, relacional y electrónica.", "ubicacion": "Decreto 1965 de 2013, art. 39, num. 3"},
    ],
}

item("conocimiento", "K091", "F46", "NOR-CONV-TIPO", 1, "Definición de conflicto en el Decreto 1965",
     "Según el artículo 39 del Decreto 1965 de 2013, un conflicto es una situación que se caracteriza porque",
     [("A", "hay una incompatibilidad real o percibida entre una o varias personas frente a sus intereses.",
       "Es correcta. Es la definición literal del numeral 1 del artículo 39. El conflicto se define por la incompatibilidad de intereses, real o percibida, y no por la existencia de un daño o de una agresión."),
      ("B", "hay una acción de uno o varios integrantes que busca afectar negativamente a otros miembros.",
       "Es incorrecta. Esa es la definición de agresión escolar, del numeral 3 del mismo artículo. La agresión se caracteriza por la intención de afectar a otros, mientras que el conflicto solo supone intereses incompatibles."),
      ("C", "hay una conducta negativa, intencional, metódica y sistemática contra un estudiante o una estudiante.",
       "Es incorrecta. Esa descripción corresponde al acoso escolar, que el decreto toma del artículo 2 de la Ley 1620 de 2013. El acoso exige reiteración y relación de poder asimétrica; el conflicto no exige ninguna de las dos.")],
     "A",
     "El artículo 39 del Decreto 1965 de 2013 define los conceptos de la convivencia escolar en orden de gravedad. El conflicto aparece primero: son situaciones que se caracterizan porque hay una incompatibilidad real o percibida entre una o varias personas frente a sus intereses. No implica agresión ni daño, y por eso puede tramitarse pedagógicamente. La agresión escolar, en cambio, es una acción que busca afectar negativamente a otros, y el acoso añade la conducta metódica, sistemática y reiterada. En la CNSC, reconocer que el conflicto es normal y no una falta es la base para clasificar bien las situaciones.",
     "Decreto 1965 de 2013, art. 39, num. 1", "Conflicto = intereses incompatibles (reales o percibidos); no supone agresión.",
     [(D1965, "Son situaciones que se caracterizan porque hay una incompatibilidad real o percibida entre una o varias personas frente a sus intereses.", "Decreto 1965 de 2013, art. 39, num. 1")])

item("conocimiento", "K092", "F46", "NOR-CONV-TIPO", 2, "Conflicto manejado inadecuadamente",
     "Según el artículo 39 del Decreto 1965 de 2013, un altercado entre dos estudiantes por un conflicto no resuelto se considera conflicto manejado inadecuadamente siempre y cuando",
     [("A", "ocurra dentro del establecimiento y durante la jornada escolar, y no por fuera de él.",
       "Es incorrecta. La definición del numeral 2 no pone como condición el lugar ni el horario. Las condiciones que nombra son que por lo menos uno de los involucrados sea estudiante y que no exista afectación al cuerpo o a la salud."),
      ("B", "sea la primera vez que ocurre entre los mismos estudiantes y no se haya repetido.",
       "Es incorrecta. La definición no habla de primera vez ni de repetición; la reiteración es un rasgo del acoso escolar. Lo que exige el numeral 2 es que no exista una afectación al cuerpo o a la salud de los involucrados."),
      ("C", "no exista una afectación al cuerpo o a la salud de cualquiera de los involucrados.",
       "Es correcta. El numeral 2 termina con esa condición: los altercados, enfrentamientos o riñas son conflictos manejados inadecuadamente siempre y cuando no exista una afectación al cuerpo o a la salud de cualquiera de los involucrados.")],
     "C",
     "El numeral 2 del artículo 39 del Decreto 1965 define los conflictos manejados inadecuadamente como situaciones en las que los conflictos no se resuelven de manera constructiva y dan lugar a hechos que afectan la convivencia, como altercados, enfrentamientos o riñas entre dos o más miembros de la comunidad educativa, de los cuales por lo menos uno es estudiante. La definición se cierra con la condición clave: siempre y cuando no exista una afectación al cuerpo o a la salud de cualquiera de los involucrados. Si hay esa afectación, la situación ya no encaja en esta definición. En la CNSC, la afectación al cuerpo o a la salud es una frontera que cambia la clasificación.",
     "Decreto 1965 de 2013, art. 39, num. 2", "Conflicto manejado inadecuadamente: altercado o riña sin afectación al cuerpo ni a la salud.",
     [(D1965, "siempre y cuando no exista una afectación al cuerpo o a la salud de cualquiera de los involucrados", "Decreto 1965 de 2013, art. 39, num. 2"),
      (D1965, "como altercados, enfrentamientos o riñas entre dos o más miembros de la comunidad educativa de los cuales por lo menos uno es estudiante", "Decreto 1965 de 2013, art. 39, num. 2")])

# ---------------- L121 (adelanto) · Ley 1620 de 2013, art. 22, participación de la familia ----------------
caso("C357", "La madre que quiere la expulsión",
     "La hija de una madre de familia de 8.° es víctima de mensajes humillantes que varios compañeros difunden por redes sociales. La madre llega a la institución exigiendo que expulsen de inmediato a los responsables y anuncia que, si no lo hacen, publicará los nombres de los estudiantes en redes. La docente de Tecnología e Informática, directora de grupo, la escucha y le explica qué le corresponde a la familia según la Ley 1620.")
item("caso", "Q483", "C357", "NOR-SIST", 2, "Deberes de la familia frente a la Ruta de Atención Integral",
     "Según el artículo 22 de la Ley 1620 de 2013, frente a esta situación a la familia le corresponde",
     [("A", "conocer y seguir la Ruta de Atención Integral, de acuerdo con las instrucciones del manual de convivencia.",
       "Es correcta. El numeral 7 del artículo 22 dice que la familia deberá conocer y seguir la Ruta de Atención Integral cuando se presente un caso de violencia escolar, de acuerdo con las instrucciones del manual de convivencia."),
      ("B", "decidir con el rector la sanción de los responsables, porque la familia de la víctima participa en el proceso.",
       "Es incorrecta. La familia sí participa, pero la ley no le asigna decidir sanciones. Su papel es conocer y seguir la ruta y usar los mecanismos establecidos; las decisiones se toman en las instancias y con el debido proceso del manual."),
      ("C", "acudir primero a las redes sociales para alertar a otras familias, porque así se protege a los demás estudiantes.",
       "Es incorrecta. Exponer a otros estudiantes en redes no es un mecanismo de la ruta y puede vulnerar sus derechos. La ley pide utilizar los mecanismos legales y los de la Ruta de Atención Integral para restituir los derechos de la hija.")],
     "A",
     "La reacción de la madre es comprensible, pero la Ley 1620 le indica otro camino. El artículo 22 dice que la familia deberá conocer y seguir la Ruta de Atención Integral cuando se presente un caso de violencia escolar, de acuerdo con las instrucciones impartidas en el manual de convivencia, y utilizar los mecanismos legales existentes y los de la ruta para restituir los derechos de sus hijos cuando sean agredidos. La familia participa activamente, pero dentro de la ruta y sin reemplazar a las instancias. En la CNSC, la respuesta correcta encauza a la familia hacia la ruta y el debido proceso, no hacia la sanción inmediata o la exposición pública.",
     "Ley 1620 de 2013, art. 22, nums. 7 y 8", "Familia: conocer y seguir la ruta según el manual y usar sus mecanismos para restituir derechos.",
     [(L1620, "Conocer y seguir la Ruta de Atención Integral cuando se presente un caso de violencia escolar, la vulneración de los derechos sexuales y reproductivos o una situación que lo amerite, de acuerdo con las instrucciones impartidas en el manual de convivencia del respectivo establecimiento educativo.", "Ley 1620 de 2013, art. 22, num. 7"),
      (L1620, "Utilizar los mecanismos legales existentes y los establecidos en la Ruta de Atención Integral a que se refiere esta ley, para restituir los derechos de sus hijos cuando estos sean agredidos.", "Ley 1620 de 2013, art. 22, num. 8")])

caso("C358", "Las firmas para cambiar el manual",
     "Un grupo de padres de 10.° recoge firmas para que el manual de convivencia prohíba por completo los celulares en la institución, incluso en las clases de Tecnología e Informática. Entregan las firmas al rector y le piden que adopte el cambio al día siguiente. Otro grupo de docentes opina que los padres no tienen nada que decir sobre el manual, porque es un asunto exclusivo del colegio.")
item("caso", "Q484", "C358", "NOR-SIST", 3, "Participación de la familia en el ajuste del manual de convivencia",
     "Según el artículo 22 de la Ley 1620 de 2013, la participación de las familias en el ajuste del manual debe darse",
     [("A", "mediante las firmas de la mayoría de los padres, que obligan al rector a adoptar el cambio de inmediato.",
       "Es incorrecta. Es lo que piden los padres. La ley reconoce su participación, pero la canaliza a través de las instancias de participación definidas en el PEI; reunir firmas no reemplaza ese procedimiento ni obliga al rector a adoptar el cambio."),
      ("B", "a través de las instancias de participación definidas en el proyecto educativo institucional del colegio.",
       "Es correcta. El numeral 4 del artículo 22 dice que la familia deberá participar en la revisión y ajuste del manual de convivencia a través de las instancias de participación definidas en el proyecto educativo institucional."),
      ("C", "solo por medio de los docentes, porque la revisión del manual es una tarea exclusiva del equipo del colegio.",
       "Es incorrecta. Es la postura del grupo de docentes. La ley no reserva el manual al equipo del colegio: dice expresamente que la familia, como parte de la comunidad educativa, deberá participar en su revisión y ajuste.")],
     "B",
     "Las dos posturas del caso fallan por extremos opuestos: una salta el procedimiento y la otra excluye a las familias. El artículo 22 de la Ley 1620 dice que la familia, como parte de la comunidad educativa, deberá participar en la revisión y ajuste del manual de convivencia a través de las instancias de participación definidas en el proyecto educativo institucional del establecimiento. Es decir, la participación es un deber y un derecho, pero se ejerce por los canales institucionales que el propio PEI define. En la CNSC, busque la opción que reconoce la participación y la encauza por las instancias del PEI.",
     "Ley 1620 de 2013, art. 22, num. 4", "Familia y manual: participa en su revisión y ajuste a través de las instancias de participación del PEI.",
     [(L1620, "Participar en la revisión y ajuste del manual de convivencia a través de las instancias de participación definidas en el proyecto educativo institucional del establecimiento educativo.", "Ley 1620 de 2013, art. 22, num. 4")])

lote = {"id": "2026-12-03", "fecha": "2026-12-03", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-03.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
