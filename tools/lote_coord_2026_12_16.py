# -*- coding: utf-8 -*-
"""Decimocuarto lote de coordinación (2026-12-16). Cubre la lectura K028 (Guía 34: definiciones de las áreas de gestión
académica, administrativa y financiera y de la comunidad, y Cuadro No. 3 con los procesos de la gestión directiva) con cinco
ítems: GDI-AREAS (3) y GDI-MEJORA (2). Rota además GAC-SIEE (Decreto 1075: promoción y cupo, estudiantes con discapacidad),
GAC-SEGUIM (Decreto 1075: funciones del consejo académico sobre los consejos de docentes), GAF-FONDOS (Decreto 1075:
utilización de recursos y prohibiciones del gasto), GDI-AUTON (Guía 34: autonomía escolar y nuevas formas de trabajo),
GCO-COMUN (Ley 1620: participación de la familia), GCO-INCL (Decreto 1421: responsabilidades de los establecimientos) y
PSI-NEGM (Resolución 3842 y Guía 34: negociación y mediación).
Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la
de nivel avanzado).
Genera data/lotes/coord-2026-12-16.json. Citas: texto literal de fuentes/."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
casos, items = [], []


def caso(id, titulo, texto):
    casos.append({"id": id, "titulo": titulo, "texto": texto})


def item(id, caso, familia, dif, enunciado, ops, clave, explicacion, fuente, consejo, citas, competencia, formato="ingreso 2022"):
    items.append({"id": id, "tipo": "caso", "caso": caso, "familia": familia, "dificultad": dif, "enunciado": enunciado,
                  "opciones": [{"l": l, "t": t, "j": j} for l, (t, j) in zip("ABC", ops)], "clave": clave,
                  "explicacion": explicacion, "fuente": fuente, "consejo": consejo,
                  "citas": [{"doc": d, "texto": t, "ubicacion": u} for d, t, u in citas], "competencia": competencia,
                  "cargo": "coordinador", "formato": formato})


G34, D1075, D1278 = "guia34_mineducacion_2008", "decreto_1075_2015", "decreto_1278_2002"
L1620, D1421, R3842 = "ley_1620_2013", "decreto_1421_2017", "resolucion_3842_2022_ocr"

# ------------------------------------------------------------ K028 · Guía 34, Cuadro No. 3 y áreas de gestión
caso("CK146", "Cinco proyectos, cinco caminos",
     "En la autoevaluación institucional, el equipo encuentra que la misión y la visión son conocidas por todos, pero que los cinco "
     "proyectos pedagógicos (ambiental, lectura, democracia, emprendimiento y tiempo libre) se planean por separado y no se articulan "
     "entre sí ni con el plan de estudios. Además, la institución no hace seguimiento a sus planes y no usa los resultados de las "
     "evaluaciones internas ni de las pruebas externas para tomar decisiones.")
item("CO180", "CK146", "GDI-AREAS", 3,
     "Según el Cuadro No. 3 de la Guía 34, el hallazgo se ubica en el proceso de la gestión directiva denominado",
     [("direccionamiento estratégico y horizonte institucional, porque cada proyecto debe responder a la misión, la visión y las metas de la institución.",
       "Es incorrecta. Ese proceso agrupa la misión, la visión, los principios, las metas y su apropiación, y el caso dice que la misión y la visión sí son conocidas. El problema no está en el horizonte, sino en cómo se articulan y se siguen las acciones."),
      ("gestión estratégica, porque comprende la articulación de planes, proyectos y acciones, el uso de información para decidir y el seguimiento.",
       "Es correcta. El Cuadro No. 3 pone en la gestión estratégica la articulación de planes, proyectos y acciones, el uso de información interna y externa para la toma de decisiones y el seguimiento, que son justo las tres fallas del hallazgo."),
      ("cultura institucional, porque la falta de articulación entre proyectos muestra que no hay mecanismos de comunicación ni trabajo en equipo.",
       "Es incorrecta. Comunicación y trabajo en equipo son componentes de la cultura institucional, pero el caso no describe problemas de comunicación: describe proyectos desarticulados, ausencia de seguimiento y decisiones sin datos, que pertenecen a la gestión estratégica.")],
     "B",
     "El Cuadro No. 3 de la Guía 34 define la gestión estratégica como el proceso de «tener las herramientas esenciales para liderar, articular y coordinar todas las acciones institucionales», y le asigna como componentes el liderazgo, la articulación de planes, proyectos y acciones, la estrategia pedagógica, el uso de información interna y externa para la toma de decisiones, el seguimiento y la autoevaluación. El hallazgo reúne tres de ellos: proyectos desarticulados, ausencia de seguimiento y decisiones sin usar resultados. La trampa es el direccionamiento estratégico, que suena parecido, pero el caso aclara que la misión y la visión sí se conocen.",
     "Guía 34 MEN (2008), Cuadro No. 3, gestión directiva, proceso de gestión estratégica.",
     "Gestión estratégica = liderar, articular y coordinar: articulación de planes y proyectos, uso de información para decidir, seguimiento y autoevaluación.",
     [(G34, "Tener las herramientas esenciales para liderar, articular y coordinar todas las acciones institucionales.", "Guía 34, Cuadro No. 3"),
      (G34, "Liderazgo, articulación de planes, proyectos y acciones, estrategia pedagógica, uso de información (interna y externa) para la toma de decisiones, seguimiento y autoevaluación.", "Guía 34, Cuadro No. 3")],
     "Áreas de gestión")

caso("CK147", "La inclusión no está en la misión",
     "La institución atiende estudiantes indígenas y estudiantes con discapacidad, y en las aulas se hacen algunos ajustes para ellos. "
     "Sin embargo, al revisar el PEI en la autoevaluación, el equipo nota que la misión, la visión y los principios institucionales no "
     "mencionan la inclusión ni la diversidad cultural. Una docente propone registrar este hallazgo en la gestión de la comunidad, "
     "«porque allí está la inclusión».")
item("CO181", "CK147", "GDI-AREAS", 3,
     "De acuerdo con la Guía 34, el hallazgo sobre lo que no dicen la misión, la visión y los principios corresponde a",
     [("el direccionamiento estratégico de la gestión directiva, cuyo planteamiento estratégico incluye la política de inclusión.",
       "Es correcta. El Cuadro No. 3 incluye en el planteamiento estratégico la misión, la visión, los principios y la política de inclusión de personas con capacidades disímiles y diversidad cultural. Un horizonte que omite la inclusión es un hallazgo de ese proceso directivo."),
      ("la gestión de la comunidad, porque se encarga de la atención educativa a grupos poblacionales con necesidades especiales desde la inclusión.",
       "Es incorrecta. Es una verdad a medias: la gestión de la comunidad sí atiende a los grupos poblacionales con perspectiva de inclusión, y allí iría un hallazgo sobre esa atención. Pero el hallazgo trata de lo que dicen la misión, la visión y los principios."),
      ("el clima escolar de la gestión directiva, porque sus componentes son la pertenencia y la participación y la inducción a los nuevos estudiantes.",
       "Es incorrecta. Acierta en que es un proceso de la gestión directiva, pero el clima escolar se refiere al ambiente sano, la pertenencia, la inducción y el bienestar de los estudiantes, no a la formulación de la misión, la visión y los principios.")],
     "A",
     "La palabra clave del enunciado es «misión, visión y principios». El Cuadro No. 3 de la Guía 34 ubica esos elementos en el planteamiento estratégico del proceso de direccionamiento estratégico y horizonte institucional, y entre sus componentes incluye expresamente la «política de inclusión de personas con capacidades disímiles y diversidad cultural». Por eso, un horizonte institucional que no menciona la inclusión es un hallazgo de la gestión directiva. La gestión de la comunidad también tiene que ver con la inclusión, pero con la atención educativa a los grupos poblacionales; si el hallazgo fuera sobre esa atención, allí se registraría. La CNSC suele usar esta frontera entre áreas como distractor.",
     "Guía 34 MEN (2008), Cuadro No. 3 y definición de la gestión de la comunidad.",
     "Inclusión en el horizonte (misión, visión, principios) → direccionamiento estratégico. Atención a grupos poblacionales → gestión de la comunidad.",
     [(G34, "Planteamiento estratégico: misión, visión, valores institucionales (principios), metas, conocimiento y apropiación del direccionamiento, política de inclusión de personas con capacidades disímiles y diversidad cultural.", "Guía 34, Cuadro No. 3"),
      (G34, "la atención educativa a grupos poblacionales con necesidades especiales bajo una perspectiva de inclusión, y la prevención de riesgos.", "Guía 34, 1.10, gestión de la comunidad")],
     "Áreas de gestión")

caso("CK148", "Este año, solo lo académico",
     "Para ahorrar tiempo, el rector propone que la autoevaluación institucional de este año se haga únicamente sobre la gestión "
     "académica, «que es la esencia del colegio», y que las demás áreas se evalúen dentro de unos años. Antes de presentarlo al "
     "consejo directivo, le pide a usted, como coordinador, su concepto.")
item("CO182", "CK148", "GDI-MEJORA", 2,
     "Con base en la Guía 34, el concepto que usted le da al rector es que la propuesta",
     [("es adecuada, porque la gestión académica es la esencia del trabajo del establecimiento y las demás áreas dependen de sus resultados.",
       "Es incorrecta. Toma una frase literal de la Guía 34, que sí llama a la gestión académica la esencia del trabajo, pero de allí no se sigue que las demás áreas puedan dejar de evaluarse: sus procesos también son referentes de la ruta de mejoramiento."),
      ("no es adecuada, porque los procesos y componentes de todas las áreas deben evaluarse periódicamente para ver avances y dificultades.",
       "Es correcta. La Guía 34 indica que en el interior de las áreas hay procesos y componentes que deben ser evaluados periódicamente para identificar avances y dificultades y establecer las acciones que permitan superar los problemas."),
      ("es adecuada si se incluye la gestión directiva, porque las otras dos áreas solo apoyan procesos que no inciden en los aprendizajes.",
       "Es incorrecta. La Guía 34 dice que la gestión administrativa da soporte a la gestión académica y que la de la comunidad atiende la convivencia, la inclusión y la prevención de riesgos: ambas inciden en los aprendizajes y también deben evaluarse.")],
     "B",
     "La Guía 34 afirma que en el interior de las cuatro áreas de gestión «hay un conjunto de procesos y componentes que deben ser evaluados periódicamente», a fin de identificar los avances y las dificultades y establecer las acciones que permitan superar los problemas, y que tanto los procesos como los componentes son los referentes para emprender la ruta del mejoramiento. Por eso, evaluar una sola área deja sin diagnóstico procesos que también afectan el aprendizaje. La trampa más fuerte es la opción que cita literalmente la idea de que la gestión académica es la esencia del establecimiento: es verdad, pero no justifica dejar de evaluar las demás áreas.",
     "Guía 34 MEN (2008), 1.10, áreas de gestión y Cuadro No. 3.",
     "Autoevaluación: todos los procesos y componentes de las cuatro áreas, periódicamente. La gestión académica es la esencia, no la única.",
     [(G34, "En el interior de estas áreas hay un conjunto de procesos y componentes (Cuadro No. 3) que deben ser evaluados periódicamente, a fin de identificar los avances y las dificultades, y de esta forma establecer las acciones que permitan superar los problemas.", "Guía 34, 1.10"),
      (G34, "Tanto los procesos como los componentes son los referentes para emprender la ruta del mejoramiento", "Guía 34, 1.10"),
      (G34, "ésta es la esencia del trabajo de un establecimiento educativo", "Guía 34, 1.10, gestión académica")],
     "Gestión directiva")

caso("CK149", "El proceso más débil",
     "En la autoevaluación, el proceso de clima escolar quedó entre los más débiles: los estudiantes dicen que no se sienten parte del "
     "colegio, casi no hay actividades extracurriculares, no existe ninguna acción de bienestar estudiantil y los conflictos se atienden "
     "solo con anotaciones en el observador. El rector le encarga a usted, como coordinador, proponer las acciones del plan de "
     "mejoramiento para este proceso.")
item("CO183", "CK149", "GDI-MEJORA", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("proponer con estudiantes y docentes acciones de pertenencia, bienestar, actividades y manejo de conflictos, con seguimiento.",
       "Es correcta (nivel avanzado). Responde a cada dificultad hallada con los componentes que el Cuadro No. 3 asigna al clima escolar, involucra a estudiantes y docentes y prevé metas y seguimiento para comprobar que las acciones superan el problema."),
      ("reforzar el control de la disciplina con más turnos de vigilancia en los descansos y con anotaciones inmediatas en el observador del alumno.",
       "Es incorrecta (nivel inferior). Insiste en la misma respuesta que el diagnóstico mostró como insuficiente: atender los conflictos solo con anotaciones. No genera pertenencia, bienestar ni actividades, y no se orienta a un ambiente sano."),
      ("actualizar el manual de convivencia con los docentes y socializarlo en todos los cursos al iniciar el próximo periodo académico del año.",
       "Es incorrecta (nivel satisfactorio). El manual de convivencia es un componente del clima escolar y actualizarlo ayuda, pero la acción deja por fuera la pertenencia, las actividades extracurriculares y el bienestar, y no prevé metas ni seguimiento.")],
     "A",
     "El Cuadro No. 3 de la Guía 34 define el clima escolar como el proceso que busca «generar un ambiente sano y agradable que propicie el desarrollo de los estudiantes», y le asigna componentes como la pertenencia y participación, el manual de convivencia, las actividades extracurriculares, el bienestar de los alumnos y el manejo de conflictos y casos difíciles. La misma guía indica que la evaluación de los procesos sirve para establecer las acciones que permitan superar los problemas. El nivel avanzado actúa sobre cada dificultad hallada, con participación y seguimiento; el satisfactorio atiende un solo componente y la respuesta más baja repite la sanción que el diagnóstico ya mostró insuficiente.",
     "Guía 34 MEN (2008), Cuadro No. 3, proceso de clima escolar, y 1.10.",
     "Plan de mejoramiento del clima escolar: actuar sobre cada componente débil (pertenencia, extracurriculares, bienestar, conflictos) con metas y seguimiento.",
     [(G34, "Generar un ambiente sano y agradable que propicie el desarrollo de los estudiantes, así como los aprendizajes y la convivencia entre todos los integrantes de la institución.", "Guía 34, Cuadro No. 3"),
      (G34, "Pertenencia y participación, ambiente físico, inducción a los nuevos estudiantes, motivación hacia el aprendizaje, manual de convivencia, actividades extracurriculares, bienestar de los alumnos, manejo de conflictos y casos difíciles.", "Guía 34, Cuadro No. 3"),
      (G34, "establecer las acciones que permitan superar los problemas", "Guía 34, 1.10")],
     "Gestión directiva", "ascenso 2024")

caso("CK150", "El inventario de la sala",
     "En la autoevaluación aparecen tres dificultades relacionadas: el inventario de los computadores de la sala de informática está "
     "desactualizado y nadie sabe cuáles funcionan; no existe un programa de mantenimiento de pupitres, baños y techos; y el servicio "
     "de restaurante escolar no tiene ningún seguimiento. Los docentes de tecnología dicen que el hallazgo es académico, porque sin "
     "equipos no pueden enseñar.")
item("CO191", "CK150", "GDI-AREAS", 1,
     "Según la definición de las áreas de gestión de la Guía 34, estas dificultades corresponden a la gestión",
     [("académica, porque los computadores y los espacios de la sede son recursos que los docentes usan para el desarrollo de sus clases.",
       "Es incorrecta. Es cierto que los equipos se usan en clase, pero la gestión académica se encarga del diseño curricular, las prácticas pedagógicas, la gestión de clases y el seguimiento académico, no de inventarios, mantenimiento ni servicios."),
      ("de la comunidad, porque el restaurante escolar y el estado de la planta física afectan directamente a las familias de los estudiantes.",
       "Es incorrecta. La gestión de la comunidad atiende las relaciones con la comunidad, la participación, la convivencia, la inclusión y la prevención de riesgos. La planta física, los recursos y los servicios están a cargo de la gestión administrativa y financiera."),
      ("administrativa y financiera, porque tiene a su cargo la planta física, los recursos y los servicios de la institución.",
       "Es correcta. La Guía 34 define esta área como la que da soporte al trabajo institucional y tiene a su cargo la administración de la planta física, los recursos y los servicios, que es donde están el inventario, el mantenimiento y el restaurante.")],
     "C",
     "La Guía 34 define la gestión administrativa y financiera como el área que «da soporte al trabajo institucional» y que tiene a su cargo los procesos de apoyo a la gestión académica, la administración de la planta física, los recursos y los servicios, el manejo del talento humano y el apoyo financiero y contable. El inventario de computadores, el mantenimiento de la planta física y el restaurante escolar encajan en esa definición. El distractor académico se apoya en que los equipos se usan en clase, pero la propia definición dice que esta área apoya a la académica: el soporte no la convierte en gestión académica.",
     "Guía 34 MEN (2008), 1.10, gestión administrativa y financiera.",
     "Gestión administrativa y financiera: soporte institucional, planta física, recursos y servicios, talento humano y apoyo financiero y contable.",
     [(G34, "esta área da soporte al trabajo institucional. Tiene a su cargo todos los procesos de apoyo a la gestión académica, la administración de la planta física, los recursos y los servicios, el manejo del talento humano, y el apoyo financiero y contable.", "Guía 34, 1.10"),
      (G34, "Esta área de la gestión se encarga de los procesos de diseño curricular, prácticas pedagógicas institucionales, gestión de clases y seguimiento académico.", "Guía 34, 1.10")],
     "Áreas de gestión")

# ------------------------------------------------------------ GAC-SIEE · promoción con discapacidad y cupo (K027)
caso("CK151", "La comisión de séptimo",
     "En la comisión de evaluación y promoción de fin de año se analiza el caso de Samuel, estudiante de séptimo con discapacidad "
     "intelectual y PIAR, que ya repitió sexto. Un docente propone no promoverlo y sugerir a la familia que busque «un colegio "
     "especializado». Otro docente propone promoverlo sin más análisis, porque «a los niños con discapacidad no se les puede hacer "
     "perder». Usted orienta la sesión.")
item("CO184", "CK151", "GAC-SIEE", 3,
     "De acuerdo con el artículo 2.3.3.3.3.6 del Decreto 1075, la orientación que usted le da a la comisión es",
     [("promoverlo al grado siguiente, porque a los estudiantes con discapacidad no se les aplican los criterios de promoción del sistema institucional.",
       "Es incorrecta. El artículo dice lo contrario: la promoción de los estudiantes con discapacidad está regida por las mismas disposiciones. La diferencia está en que se tiene en cuenta la flexibilización curricular y la situación del estudiante, no en una promoción automática."),
      ("no promoverlo y orientar a la familia hacia otra institución, porque el colegio no debe mantener el cupo de quien reprueba dos veces un grado.",
       "Es incorrecta. El artículo ordena que, si el establecimiento determina que un estudiante no puede ser promovido, le garantice en todos los casos el cupo para que continúe su proceso formativo. Remitirlo a otro colegio vulnera esa garantía."),
      ("decidir con las reglas del SIEE, teniendo en cuenta la flexibilización curricular, su trayectoria, la repitencia y el riesgo de deserción.",
       "Es correcta. Aplica el artículo: la promoción de estudiantes con discapacidad se rige por las mismas disposiciones, considerando la flexibilización curricular, la trayectoria, el proyecto de vida, las competencias desarrolladas, la repitencia y el riesgo de deserción.")],
     "C",
     "El artículo 2.3.3.3.3.6 del Decreto 1075, modificado por el Decreto 1421, establece que la promoción de estudiantes con discapacidad «está regida por las mismas disposiciones» del sistema de evaluación, pero que tendrá en cuenta la flexibilización curricular hecha con base en la valoración pedagógica, la trayectoria educativa, el proyecto de vida, las competencias desarrolladas, las situaciones de repitencia y el riesgo de deserción. El mismo artículo exige garantizar el cupo, en todos los casos, al estudiante que no sea promovido. Las dos propuestas de los docentes son errores típicos y opuestos: la promoción automática y la exclusión disfrazada de remisión. El caso tiene dos condiciones clave: Samuel ya repitió y tiene PIAR.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.6 (modificado por el Decreto 1421 de 2017, art. 3).",
     "Promoción con discapacidad: mismas reglas del SIEE + flexibilización, trayectoria, repitencia y riesgo de deserción. Si no se promueve, cupo garantizado.",
     [(D1075, "La promoción de estudiantes con discapacidad en la educación básica y media está regida por las mismas disposiciones establecidas en la presente sección, la cual tendrá en cuenta la flexibilización curricular que realice el establecimiento educativo con base en los resultados de la valoración pedagógica de estos estudiantes, su trayectoria educativa, proyecto de vida, las competencias desarrolladas, las situaciones de repitencia y el riesgo de deserción escolar.", "Decreto 1075, art. 2.3.3.3.3.6"),
      (D1075, "Cuando un establecimiento educativo determine que un estudiante no puede ser promovido al grado siguiente, debe garantizarle, en todos los casos, el cupo para que continúe con su proceso formativo.", "Decreto 1075, art. 2.3.3.3.3.6")],
     "Evaluación y promoción")

# ------------------------------------------------------------ GAC-SEGUIM · consejo académico y consejos de docentes
caso("CK152", "Cada consejo a su manera",
     "Al cerrar el primer periodo, los consejos de docentes que evalúan el rendimiento de cada grado funcionan de forma distinta: unos "
     "solo leen la lista de estudiantes con áreas perdidas, otros no se reunieron y ninguno revisa qué pasó con lo que acordó en el "
     "periodo anterior. Usted, como coordinador, es integrante del consejo académico.")
item("CO185", "CK152", "GAC-SEGUIM", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("diseñar un formato único de acta para los consejos de docentes y pedir que cada uno lo entregue diligenciado al terminar el periodo.",
       "Es incorrecta (nivel satisfactorio). Unifica el registro, que es útil, pero no define qué deben hacer los consejos ni quién supervisa el proceso de evaluación: el acta puede llenarse sin analizar casos ni revisar los compromisos."),
      ("proponer en el consejo académico asignar funciones a los consejos de docentes y supervisar el proceso, con análisis de casos y seguimiento.",
       "Es correcta (nivel avanzado). Lleva el problema a la instancia competente: el consejo académico integra los consejos de docentes, les asigna funciones y supervisa el proceso general de evaluación, y el coordinador participa en él."),
      ("informar al rector qué consejos de docentes no se reunieron, para que haga un llamado de atención a quienes no cumplieron la tarea.",
       "Es incorrecta (nivel mínimo). Reporta el incumplimiento, pero no corrige el funcionamiento de los consejos: aun si todos se reúnen, seguirían limitándose a leer listas y sin revisar los acuerdos del periodo anterior.")],
     "B",
     "El artículo 2.3.3.1.5.7 del Decreto 1075 le asigna al consejo académico la función de «integrar los consejos de docentes para la evaluación periódica del rendimiento de los educandos y para la promoción, asignarles sus funciones y supervisar el proceso general de evaluación». La Resolución 3842 señala que el coordinador participa en el consejo académico. En el caso, el problema es que los consejos no tienen funciones claras ni supervisión. El nivel avanzado lleva la solución a esa instancia y define análisis y seguimiento; el satisfactorio solo unifica el registro y el mínimo se limita a reportar a quien incumplió.",
     "Decreto 1075 de 2015, art. 2.3.3.1.5.7, literal e); Resolución 3842 de 2022, 1.3.1.",
     "Consejo académico: integra los consejos de docentes, les asigna funciones y supervisa el proceso general de evaluación.",
     [(D1075, "e) Integrar los consejos de docentes para la evaluación periódica del rendimiento de los educandos y para la promoción, asignarles sus funciones y supervisar el proceso general de evaluación;", "Decreto 1075, art. 2.3.3.1.5.7"),
      (R3842, "Participar en el Comité de Convivencia Escolar y en el Consejo Académico.", "Resolución 3842, 1.3.1")],
     "Seguimiento académico", "ascenso 2024")

# ------------------------------------------------------------ GAF-FONDOS · utilización de recursos y prohibiciones
caso("CK153", "Tres propuestas para el fondo",
     "Mientras se prepara el presupuesto del Fondo de Servicios Educativos, llegan tres propuestas al equipo directivo: comprar libros "
     "y materiales didácticos para el plan de lectura, que hace parte del PEI; pagar a los docentes de primaria un diplomado en "
     "didáctica de la lectura; y entregar un auxilio en dinero a las familias de estudiantes damnificados por la creciente del río. "
     "El rector le pide a usted revisar cuál puede financiarse con el Fondo.")
item("CO186", "CK153", "GAF-FONDOS", 2,
     "Según los artículos 2.3.1.6.3.11 y 2.3.1.6.3.13 del Decreto 1075, la propuesta que puede financiarse con el Fondo es",
     [("comprar los libros y materiales didácticos del plan de lectura, porque son dotaciones pedagógicas relacionadas con el proyecto educativo.",
       "Es correcta. El artículo 2.3.1.6.3.11 permite usar los recursos en dotaciones pedagógicas como textos, libros y materiales didácticos, siempre que guarden estricta relación con el PEI, condición que el plan de lectura cumple."),
      ("pagar el diplomado de los docentes de primaria, porque mejora la enseñanza de la lectura y hace parte de las acciones del plan de mejoramiento.",
       "Es incorrecta. Aunque las acciones de mejoramiento son un concepto de gasto permitido, el artículo 2.3.1.6.3.13 prohíbe expresamente al ordenador del gasto financiar la capacitación de funcionarios, y los docentes lo son."),
      ("entregar el auxilio en dinero a las familias damnificadas, porque atiende una emergencia que pone en riesgo la permanencia de los estudiantes.",
       "Es incorrecta. La intención es solidaria, pero el artículo 2.3.1.6.3.13 prohíbe otorgar donaciones y subsidios con cargo a los recursos del Fondo. Para la emergencia, la institución debe gestionar apoyos con otras entidades.")],
     "A",
     "El artículo 2.3.1.6.3.11 del Decreto 1075 dispone que los recursos del Fondo «sólo pueden utilizarse» en los conceptos que enumera, siempre que guarden estricta relación con el PEI; el primero son las dotaciones pedagógicas, como textos, libros y materiales didácticos. El artículo 2.3.1.6.3.13 enumera lo que el ordenador del gasto no puede hacer, entre otras cosas otorgar donaciones y subsidios y financiar la capacitación de funcionarios. Las dos propuestas incorrectas son atractivas porque tienen fines valiosos, pero caen en prohibiciones expresas. La lógica de la CNSC: un buen propósito no habilita un gasto prohibido.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.11 (num. 1) y 2.3.1.6.3.13 (num. 1 y 6).",
     "Fondo de Servicios Educativos: sí dotaciones pedagógicas ligadas al PEI; no donaciones ni subsidios, no capacitación de funcionarios.",
     [(D1075, "Los recursos sólo pueden utilizarse en los siguientes conceptos, siempre que guarden estricta relación con el Proyecto Educativo Institucional:", "Decreto 1075, art. 2.3.1.6.3.11"),
      (D1075, "1. Dotaciones pedagógicas del establecimiento educativo tales como mobiliario, textos, libros, materiales didácticos y audiovisuales", "Decreto 1075, art. 2.3.1.6.3.11, num. 1"),
      (D1075, "El ordenador del gasto del Fondo de Servicios Educativos no puede:", "Decreto 1075, art. 2.3.1.6.3.13"),
      (D1075, "1. Otorgar donaciones y subsidios con cargo a los recursos del Fondo de Servicios Educativos.", "Decreto 1075, art. 2.3.1.6.3.13, num. 1"),
      (D1075, "capacitación de funcionarios.", "Decreto 1075, art. 2.3.1.6.3.13, num. 6")],
     "Gestión financiera")

# ------------------------------------------------------------ GDI-AUTON · autonomía escolar (Guía 34, 1.3 y 1.4)
caso("CK154", "«La autonomía me lo permite»",
     "En la reunión de área, un docente que llegó este año anuncia que no aplicará el aprendizaje basado en problemas, el enfoque que "
     "la institución adoptó en su PEI, porque «la autonomía escolar» le permite enseñar con el método que él prefiera. Otros docentes "
     "le dan la razón. Le piden a usted, como coordinador, aclarar el alcance de la autonomía escolar.")
item("CO187", "CK154", "GDI-AUTON", 2,
     "Según la Guía 34, usted explica que la autonomía escolar",
     [("le permite a cada docente adoptar el enfoque de enseñanza que prefiera, siempre que en su área cubra los estándares básicos de competencias.",
       "Es incorrecta. Traslada al docente una facultad que la Guía 34 le reconoce al establecimiento. Cubrir los estándares es necesario, pero no autoriza a cada docente a apartarse del enfoque que la institución adoptó en su PEI."),
      ("no incluye los métodos de enseñanza, porque los enfoques pedagógicos los define la secretaría de educación para todos los colegios oficiales.",
       "Es incorrecta. La Guía 34 dice lo contrario: la autonomía permitió a los establecimientos adoptar los enfoques y métodos más apropiados. La secretaría orienta y asesora, pero no fija un método único para todos los colegios."),
      ("es del establecimiento, que adopta en su PEI los enfoques y métodos, y la planeación y el seguimiento dan sentido común al trabajo.",
       "Es correcta. La autonomía le permitió a cada establecimiento definir su identidad en el PEI y adoptar los enfoques y métodos apropiados; por eso la planeación y el seguimiento buscan que lo que hace cada integrante pertenezca a un proyecto común.")],
     "C",
     "La Guía 34 explica que la autonomía escolar, instituida por la Ley General de Educación, «brindó a cada establecimiento educativo la facultad para definir su identidad y plasmarla en su Proyecto Educativo Institucional», y que les permitió adoptar los enfoques y métodos de enseñanza más apropiados para cumplir los objetivos de su proyecto pedagógico. El titular de la autonomía es el establecimiento, no cada docente. Por eso la guía añade que la planeación, el seguimiento y la evaluación son herramientas para que lo que haga cada integrante tenga sentido y pertenencia dentro de un proyecto común. El distractor más atractivo convierte la autonomía institucional en libertad individual de método.",
     "Guía 34 MEN (2008), 1.3 La autonomía escolar y 1.4 Las nuevas formas de trabajo.",
     "Autonomía escolar = del establecimiento, plasmada en el PEI (identidad, enfoques y métodos). Planeación y seguimiento para un proyecto común.",
     [(G34, "Instituida por la Ley General de Educación, la autonomía escolar brindó a cada establecimiento educativo la facultad para definir su identidad y plasmarla en su Proyecto Educativo Institucional.", "Guía 34, 1.3"),
      (G34, "Asimismo, les permitió adoptar los enfoques y métodos de enseñanza más apropiados para cumplir los objetivos de su proyecto pedagógico", "Guía 34, 1.3"),
      (G34, "la planeación, el seguimiento y la evaluación se convierten en herramientas básicas para garantizar que lo que haga cada integrante de la institución tenga sentido y pertenencia dentro de un proyecto común.", "Guía 34, 1.4")],
     "Autonomía escolar")

# ------------------------------------------------------------ GCO-COMUN · participación de la familia (Ley 1620)
caso("CK155", "«Eso es problema del colegio»",
     "Después de una situación tipo II en la que su hijo agredió a un compañero, un padre de familia no asiste a la citación y responde "
     "por mensaje: «lo que pase en el colegio es problema del colegio; en la casa él se porta bien». El orientador le pide a usted, "
     "como coordinador, preparar la comunicación que se le enviará al padre.")
item("CO188", "CK155", "GCO-COMUN", 2,
     "Según el artículo 22 de la Ley 1620 de 2013, el mensaje central que usted le transmite al padre es que la familia",
     [("debe cumplir las obligaciones del manual de convivencia, responder cuando su hijo incumple sus normas y seguir la Ruta de Atención Integral.",
       "Es correcta. El artículo 22 de la Ley 1620 obliga a la familia a cumplir las obligaciones del manual de convivencia, responder cuando su hijo incumple las normas allí definidas y conocer y seguir la Ruta de Atención Integral."),
      ("puede dejar la atención de la situación en manos del comité escolar de convivencia, que es la instancia que resuelve los casos en el colegio.",
       "Es incorrecta. El comité escolar de convivencia tiene funciones propias, pero la ley no exime a la familia: el artículo 22 le asigna deberes concretos en la atención de las situaciones, como responder por el incumplimiento de su hijo."),
      ("debe asistir solo si la situación escala a tipo III, porque en las situaciones tipo II la atención le corresponde únicamente al colegio.",
       "Es incorrecta. Inventa una condición que la ley no establece. El deber de la familia de conocer y seguir la Ruta de Atención Integral aplica cuando se presenta un caso de violencia escolar, sin distinguir el tipo de situación.")],
     "A",
     "El artículo 22 de la Ley 1620 de 2013 establece que la familia, como parte de la comunidad educativa, tiene deberes en el Sistema Nacional de Convivencia Escolar. Entre ellos, «cumplir con las condiciones y obligaciones establecidas en el manual de convivencia y responder cuando su hijo incumple alguna de las normas allí definidas», y conocer y seguir la Ruta de Atención Integral cuando se presente un caso de violencia escolar. La frase del padre desconoce esos deberes. Los distractores trasladan toda la responsabilidad al colegio o inventan una condición sobre el tipo de situación que la ley no contempla.",
     "Ley 1620 de 2013, art. 22, numerales 6 y 7.",
     "Familia en la Ley 1620: cumple el manual, responde cuando su hijo lo incumple y conoce y sigue la Ruta de Atención Integral.",
     [(L1620, "6. Cumplir con las condiciones y obligaciones establecidas en el manual de convivencia y responder cuando su hijo incumple alguna de las normas allí definidas.", "Ley 1620, art. 22, num. 6"),
      (L1620, "7. Conocer y seguir la Ruta de Atención Integral cuando se presente un caso de violencia escolar", "Ley 1620, art. 22, num. 7")],
     "Familias y comunidad")

# ------------------------------------------------------------ GCO-INCL · seguimiento del PIAR (Decreto 1421)
caso("CK156", "Un PIAR que se queda en el papel",
     "Al revisar el seguimiento del primer semestre, usted encuentra que Valentina, estudiante con discapacidad auditiva, tiene un PIAR "
     "bien elaborado, pero la docente de aula dice que aplica los ajustes «cuando puede», la docente de apoyo no ha vuelto a la sede "
     "desde marzo y la familia solo fue citada para firmar el acta. La madre pide una reunión porque su hija dice que no entiende las "
     "explicaciones orales.")
item("CO189", "CK156", "GCO-INCL", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("atender a la madre, explicarle los ajustes del PIAR y pedirle a la docente de aula que los aplique en todas las clases durante el resto del año.",
       "Es incorrecta (nivel satisfactorio). Escucha a la familia y exige cumplir el PIAR, pero deja la tarea en una sola docente, sin la docente de apoyo ni encuentros posteriores con la familia, y sin un seguimiento que permita verificar el cumplimiento."),
      ("informar a la secretaría de educación que la docente de apoyo no asiste y esperar su regreso para revisar con ella el cumplimiento del PIAR.",
       "Es incorrecta (nivel mínimo). Reportar la ausencia es pertinente, pero condicionar el cumplimiento del PIAR al regreso de la docente de apoyo deja a Valentina sin ajustes mientras tanto. El establecimiento debe garantizar el cumplimiento del PIAR."),
      ("organizar el seguimiento del PIAR con la docente de aula, la de apoyo y la familia, con encuentros periódicos y acuerdos para cumplir los ajustes.",
       "Es correcta (nivel avanzado). Cumple el Decreto 1421: garantiza el cumplimiento del PIAR, hace el seguimiento con participación de docentes de aula, de apoyo y directivos, y establece una conversación permanente y constructiva con la familia.")],
     "C",
     "El artículo 2.3.3.5.2.3.1 del Decreto 1075, incorporado por el Decreto 1421, asigna a los establecimientos educativos responsabilidades concretas: garantizar el cumplimiento de los PIAR, hacer seguimiento al desarrollo y los aprendizajes de los estudiantes con discapacidad con la participación de los docentes de aula, los docentes de apoyo y los directivos, y establecer una conversación permanente, dinámica y constructiva con las familias. En el caso fallan las tres. El nivel avanzado las atiende juntas; el satisfactorio exige el cumplimiento pero lo deja en una sola docente, y el mínimo aplaza los ajustes hasta que vuelva la docente de apoyo. Un PIAR bien escrito no basta si no se cumple.",
     "Decreto 1421 de 2017 (art. 2.3.3.5.2.3.1 del Decreto 1075, literal c, numerales 7, 8 y 9).",
     "PIAR: el establecimiento garantiza su cumplimiento, lo sigue con docentes de aula, de apoyo y directivos, y conversa permanentemente con la familia.",
     [(D1421, "7. Garantizar el cumplimiento de los PIAR y los Informes anuales de Competencias Desarrolladas.", "Decreto 1421, art. 2.3.3.5.2.3.1, c), num. 7"),
      (D1421, "Hacer seguimiento al desarrollo y los aprendizajes de los estudiantes con discapacidad de acuerdo con lo establecido en su sistema institucional de evaluación de los aprendizajes, con la participación de los docentes de aula, docentes de apoyo y directivos docentes", "Decreto 1421, art. 2.3.3.5.2.3.1, c), num. 8"),
      (D1421, "Establecer conversación permanente, dinámica y constructiva con las familias o acudientes del estudiante con discapacidad, para fortalecer el proceso de educación inclusiva.", "Decreto 1421, art. 2.3.3.5.2.3.1, c), num. 9")],
     "Inclusión y equidad", "ascenso 2024")

# ------------------------------------------------------------ PSI-NEGM · negociación y mediación
caso("CK157", "Los turnos del descanso",
     "Dos docentes de la jornada de la tarde discuten en la sala de profesores por los turnos de acompañamiento del descanso: uno dice "
     "que el otro siempre escoge los días más tranquilos y el otro responde que el primero cambia los turnos sin avisar. La discusión "
     "ya afecta el trabajo del equipo y ambos le piden a usted, como coordinador, que intervenga.")
item("CO190", "CK157", "PSI-NEGM", 2,
     "La actuación que mejor demuestra la competencia de negociación y mediación es",
     [("definir usted mismo la distribución de los turnos por sorteo, para que la decisión sea imparcial y el conflicto termine cuanto antes.",
       "Es incorrecta. El sorteo es imparcial, pero impone una solución sin escuchar las razones de cada docente: no hay diálogo ni negociación, y el desacuerdo de fondo, los cambios sin aviso, queda sin resolver."),
      ("reunir a los dos docentes, escuchar las razones de cada uno y facilitar que acuerden una distribución de turnos que ambos puedan cumplir.",
       "Es correcta. Abre un espacio para escuchar, dialogar y concertar, y deja que las partes construyan el acuerdo, que es lo propio de la mediación. Un acuerdo construido por ellos genera más compromiso con su cumplimiento."),
      ("llevar el desacuerdo al consejo directivo, para que esa instancia del gobierno escolar decida cuál propuesta de turnos se debe adoptar.",
       "Es incorrecta. Escala un desacuerdo cotidiano entre dos docentes a una instancia de gobierno escolar que no está para eso, y sustituye la mediación por una decisión externa que no recoge el diálogo entre las partes.")],
     "B",
     "La negociación y la mediación es una de las competencias comportamentales que la Resolución 3842 exige al directivo docente. La Guía 34 describe una institución que dispone de estrategias claras para la mediación y solución de conflictos, que «se resuelven a través del diálogo y la negociación permanente», lo que contribuye a un buen clima laboral, y un directivo que establece canales de comunicación que permiten informar, escuchar, dialogar, debatir y concertar. La respuesta correcta media sin imponer: escucha a las partes y facilita que acuerden. El sorteo resuelve rápido pero no media, y el consejo directivo es una instancia equivocada para este conflicto.",
     "Resolución 3842 de 2022, 1.1.3; Guía 34 MEN (2008), Cuadro No. 2 y autoevaluación del talento humano.",
     "Mediación: escuchar a las partes, dialogar y facilitar que ellas acuerden. Ni imponer la solución ni escalarla a otra instancia.",
     [(R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3"),
      (G34, "La institución dispone de estrategias claras para mediación y solución de conflictos y éstos se resuelven a través del diálogo y la negociación permanente. Esto contribuye a que exista un buen clima laboral.", "Guía 34, Anexo, gestión administrativa y financiera"),
      (G34, "Establece canales de comunicación apropiados que permiten informar, escuchar, dialogar, debatir y concertar.", "Guía 34, Cuadro No. 2")],
     "Psicotécnica directiva")

orden = ["CO180", "CO181", "CO182", "CO183", "CO191", "CO184", "CO185", "CO186", "CO187", "CO188", "CO189", "CO190"]
items.sort(key=lambda it: orden.index(it["id"]))
lote = {"id": "coord-2026-12-16", "fecha": "2026-12-16", "cargo": "coordinador",
        "nota": "Lectura K028 (Guía 34: definiciones de las áreas de gestión y Cuadro No. 3 de la gestión directiva) con cinco ítems: GDI-AREAS (3) y GDI-MEJORA (2). Rota GAC-SIEE, GAC-SEGUIM, GAF-FONDOS, GDI-AUTON, GCO-COMUN, GCO-INCL y PSI-NEGM. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-16.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
