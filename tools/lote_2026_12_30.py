"""Lote 2026-12-30 (ficha F74 sobre ABJ, gamificación y juegos serios; DIS, PED, NOR, LC, RC, CB, PSI).

Plan de lectura: la aspirante va en L036; todas sus próximas lecturas ya tienen 4 o más ítems (salvo las omitidas
por vigencia en lotes anteriores: L210, L212-L215, L217, L219, L226, L228). Hoy se refuerzan L037, L039, L040 y L042
con pasajes que aún no tenían preguntas.
Prioridad por fallos de la aspirante (últimos 7 días): PED-INCL, NOR-SIST, LC-LIT, DIS-DIDAC; familias con pocos
ítems: PSI-LID, CB-CIUD, RC-ARG, LC-CRIT.
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OC = "orientaciones_tecnologia_2022"; G30 = "guia30_mineducacion_2008"; D1421 = "decreto_1421_2017"
L1620 = "ley_1620_2013"; L1098 = "ley_1098_2006"; R3842 = "resolucion_3842_2022_ocr"
FECHA = "2026-12-30"
OCU = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"

casos, items = [], []


def caso(cid, titulo, texto):
    casos.append({"id": cid, "titulo": titulo, "texto": texto})


def item(tipo, iid, ref, familia, dif, comp, enun, ops, clave, expl, fuente, consejo, citas):
    """ops: la primera opción es la correcta; se ubica en la letra 'clave'."""
    ops = sorted(ops, key=lambda o: not o[1].startswith("Es correcta"))
    corr, *otras = ops
    orden = {"A": [corr] + otras, "B": [otras[0], corr, otras[1]], "C": otras + [corr]}[clave]
    it = {"tipo": tipo, "id": iid}
    it["caso" if tipo == "caso" else "ficha"] = ref
    it.update({"familia": familia, "dificultad": dif, "competencia": comp, "enunciado": enun,
               "opciones": [{"l": l, "t": t, "j": j} for l, (t, j) in zip("ABC", orden)], "clave": clave,
               "explicacion": expl, "fuente": fuente, "consejo": consejo,
               "citas": [{"doc": d, "texto": t, "ubicacion": u} for d, t, u in citas]})
    items.append(it)


# ======================= Textos literales =======================
T_GAM = "La gamificación consiste en implementar elementos típicos del juego para atraer, motivar y dinamizar la realización de actividades de aprendizaje"
T_GAM2 = "Esto implica que no se utilizan directamente juegos, sino sus elementos para incentivar a los estudiantes a generar estructuras narrativas, enriquecer y motivar la experiencia de aprendizaje y generar compromiso con las actividades de aula"
T_GAM3 = "por ejemplo, a partir de obtener puntos o penitencias por la realización de actividades, adoptar roles para su desarrollo, implementar niveles de reto en las tareas"
T_SER = "la estrategia didáctica de juegos serios requiere de la creación de juegos originales para desarrollar un conocimiento o habilidad específica, por lo tanto, es difícil utilizarlo en una situación diferente para la cual fue creado."
T_ABJ = "El aprendizaje basado en juegos (ABJ), propicia la construcción de conocimiento mediante la implementación de diferentes tipos de juegos que ya existen y que permiten aplicar los conceptos aprendidos"
T_CIUDC = "el área de T&I asume la responsabilidad frente a la formación de ciudadanos capaces y críticos respecto al uso, participación y generación de procesos de transformación e innovación tecnológica para el país."
T_CIUDG = "El desempeño exitoso, ético, político y crítico de sus ciudadanos para reconocer, reclamar y ejercer sus derechos en el marco de una ciudadanía global, cada vez más digital."
T_INNOV = "La innovación puede involucrar nuevas tecnologías o basarse en la combinación de las ya existentes para nuevos usos."
T_INV = "La invención corresponde a un nuevo producto, sistema o proceso inexistente hasta el momento."
T_PROC = "los procesos tecnológicos contemplan decisiones asociadas a complejas correlaciones entre propósitos, recursos y procedimientos para la obtención de un producto o servicio."
T_PROC2 = "Por lo tanto, involucran actividades de diseño, planificación, logística, manufactura, mantenimiento, metrología, evaluación, calidad y control."
T_FAL = "Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones."
T_PROG = "La programación es una forma de expresión y una estrategia que permite dar forma a las ideas"
T_PROG2 = "la proponemos como estrategia didáctica en tanto contribuye a cerrar la brecha digital, mejorando la fluidez en la creación y uso de la tecnología"
T_RVA = "Las redes virtuales de aprendizaje se basan en la producción conjunta de conocimiento colaborativo en situaciones formales de formación, mediante la determinación de los conocimientos previos de las y los estudiantes, el planteamiento de un reto inicial y de preguntas orientadoras para relacionar los conocimientos previos con los conocimientos por construir"
T_CPR = "Las comunidades de práctica buscan resolver problemas que se presentan a partir de intereses comunes"
T_QUE = "Atender las quejas, reclamos o denuncias por el incumplimiento de las disposiciones previstas en la presente sección por parte de los establecimientos educativos de preescolar, básica y media y las instituciones que ofrezcan educación de adultos, ya sean de carácter público o privado."
T_DOT = "Considerar en la dotación a los establecimientos educativos oficiales, los materiales pedagógicos, didácticos, técnicos y tecnológicos accesibles para promover una educación pertinente y de calidad para los estudiantes con discapacidad."
T_AJD = "Los ajustes razonables pueden ser materiales e inmateriales y su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que se puedan presentar e impedir un pleno goce del derecho a la educación."
T_AJE = "se ponen en marcha tras una rigurosa evaluación de las características del estudiante con discapacidad"
T_AI0 = "antes de la enseñanza directa se plantean las intencionalidades, recursos y actividades que son objeto de estudio por parte de las y los estudiantes en espacios de trabajo autónomo como la casa"
T_AI1 = "durante la enseñanza directa, en clase, se establece un tiempo para resolver dudas, se revisan y aseguran conceptos, se complementan actividades colaborativas, entre otras cosas"
T_SAL = "El Secretario de Salud departamental, distrital o municipal, según corresponda."
T_CUL = "El Secretario de Cultura o quien haga sus veces, en el nivel departamental, distrital o municipal."
T_CAT = "Proponer ajustes pedagógicos a la cátedra de educación emocional según los niveles educativos, contextos territoriales y evolución de las necesidades psicoemocionales de la población estudiantil."
T_ART8 = "ARTÍCULO 8o. FUNCIONES DEL COMITÉ NACIONAL DE CONVIVENCIA ESCOLAR."
T_IND = "En el caso de los pueblos indígenas, la capacidad para el ejercicio de derechos, se regirá por sus propios sistemas normativos, los cuales deben guardar plena armonía con la Constitución Política."
T_SINC = "Esta estrategia se presenta como alternativa para los establecimientos educativos que no cuentan con infraestructura computacional, tabletas o smartphones o donde su acceso es limitado o nulo, más no pretende sustituir el desarrollo de competencias tecnológicas soportadas en el uso de equipos de cómputo, sino servir de solución para su desarrollo."
T_MAN = "Es una herramienta construida, evaluada y ajustada por la comunidad educativa, con la participación activa de los estudiantes y padres de familia"
T_COMP = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."

# ======================= Ficha F74 · DIS-DIDAC =======================
ficha = {"id": "F74", "familia": "DIS-DIDAC", "titulo": "Aprendizaje basado en juegos, gamificación y juegos serios (Orientaciones Curriculares, 4.4.3)",
         "lectura": "Las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) agrupan tres estrategias didácticas que aprovechan el juego para motivar la participación de los estudiantes y mantener su atención mientras aprenden. El aprendizaje basado en juegos (ABJ) usa juegos que ya existen y que permiten aplicar los conceptos aprendidos, con una estructura de reglas, metas, tareas e información, roles asignados a los estudiantes y recursos educativos digitales. La gamificación no usa juegos directamente, sino sus elementos: puntos o penitencias por la realización de actividades, roles y niveles de reto en las tareas, para atraer, motivar y dinamizar las actividades de aprendizaje y generar compromiso con ellas. Los juegos serios, en cambio, exigen crear juegos originales para desarrollar un conocimiento o una habilidad específica; por eso es difícil usarlos en una situación diferente de aquella para la que fueron creados.",
         "puntos": ["ABJ: se usan juegos que ya existen y que permiten aplicar los conceptos aprendidos.",
                    "Gamificación: no se usan juegos, sino sus elementos (puntos, roles, niveles de reto) en las actividades de aula.",
                    "Juegos serios: se crean juegos originales para un conocimiento o habilidad específica.",
                    "Un juego serio es difícil de usar en una situación diferente de aquella para la que fue creado."],
         "citas": [{"doc": OC, "texto": T_ABJ, "ubicacion": f"{OCU}, 4.4.3"},
                   {"doc": OC, "texto": T_GAM, "ubicacion": f"{OCU}, 4.4.3"},
                   {"doc": OC, "texto": T_GAM2, "ubicacion": f"{OCU}, 4.4.3"},
                   {"doc": OC, "texto": T_SER, "ubicacion": f"{OCU}, 4.4.3"}]}

item("conocimiento", "K147", "F74", "DIS-DIDAC", 2, "Reconocer la gamificación entre las estrategias basadas en el juego",
     "Durante el periodo, una docente de octavo convierte las prácticas de hojas de cálculo en «misiones»: cada misión entregada da puntos, los equipos tienen roles y las tareas suben de nivel de reto. No usa ningún juego. Según las Orientaciones Curriculares (MEN, 2022), esta estrategia es",
     [("gamificación, porque usa elementos del juego en las actividades de aula sin usar un juego.",
       "Es correcta. Las Orientaciones dicen que la gamificación no utiliza directamente juegos, sino sus elementos, como obtener puntos por las actividades, adoptar roles e implementar niveles de reto. Es lo que hace la docente con las prácticas de hojas de cálculo."),
      ("aprendizaje basado en juegos, porque los estudiantes aplican conceptos mientras juegan.",
       "Es incorrecta. El ABJ usa juegos que ya existen y que permiten aplicar los conceptos aprendidos. En el caso la docente no usa ningún juego: transforma actividades normales con puntos, roles y niveles. Sería ABJ si los estudiantes jugaran un juego existente."),
      ("juego serio, porque la docente crea una dinámica propia para una habilidad específica.",
       "Es incorrecta. Un juego serio exige crear un juego original para desarrollar un conocimiento o habilidad específica. La docente no diseñó un juego, sino que añadió elementos lúdicos a las prácticas habituales; por eso no encaja en esta estrategia.")],
     "A",
     "Las Orientaciones Curriculares distinguen tres estrategias basadas en el juego. La gamificación consiste en implementar elementos típicos del juego para atraer, motivar y dinamizar las actividades de aprendizaje: no se usan juegos, sino sus elementos, por ejemplo puntos o penitencias, roles y niveles de reto. La clave del caso está en la frase «no usa ningún juego»: descarta el aprendizaje basado en juegos, que usa juegos existentes, y los juegos serios, que exigen crear un juego original. En la CNSC, cuando las opciones nombran estrategias parecidas, busque el rasgo que las separa: ¿se juega un juego, se crea uno o solo se toman sus elementos?",
     f"{OCU}, 4.4.3. Aprendizaje basado en juegos, gamificación y juegos serios",
     "Gamificación = elementos del juego (puntos, roles, niveles) sin jugar un juego.",
     [(OC, T_GAM, f"{OCU}, 4.4.3"), (OC, T_GAM3, f"{OCU}, 4.4.3")])

item("conocimiento", "K148", "F74", "DIS-DIDAC", 1, "Característica de los juegos serios",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), una característica de la estrategia de juegos serios es que",
     [("usa juegos comerciales ya existentes para que los estudiantes apliquen lo aprendido.",
       "Es incorrecta. Describe el aprendizaje basado en juegos, que usa juegos que ya existen y permiten aplicar los conceptos aprendidos. Los juegos serios hacen lo contrario: exigen crear un juego original pensado para un aprendizaje específico."),
      ("añade puntos, roles y niveles de reto a las actividades corrientes de la clase.",
       "Es incorrecta. Describe la gamificación, que no usa juegos sino sus elementos para motivar y generar compromiso con las actividades de aula. Los juegos serios no consisten en añadir elementos lúdicos, sino en crear un juego completo."),
      ("crea un juego original para una habilidad específica y es difícil usarlo en otra situación.",
       "Es correcta. Las Orientaciones dicen que los juegos serios requieren la creación de juegos originales para desarrollar un conocimiento o habilidad específica y que, por lo tanto, es difícil utilizarlos en una situación diferente de aquella para la que fueron creados.")],
     "C",
     "Las Orientaciones Curriculares presentan tres estrategias que aprovechan el juego para motivar la participación y mantener la atención. Los juegos serios se distinguen porque requieren la creación de juegos originales para desarrollar un conocimiento o una habilidad específica; por eso, dice el documento, es difícil utilizarlos en una situación diferente de aquella para la que fueron creados. Su diseño pasa por etapas como el análisis de usuarios, el diseño técnico, el prototipo y la evaluación. Los distractores describen las otras dos estrategias: el ABJ usa juegos existentes y la gamificación usa solo elementos del juego. Memorice el contraste: existente, elementos u original.",
     f"{OCU}, 4.4.3. Juegos serios",
     "Juego serio = juego original para una habilidad específica; poco transferible a otra situación.",
     [(OC, T_SER, f"{OCU}, 4.4.3"), (OC, T_ABJ, f"{OCU}, 4.4.3")])

# ======================= DIS-CTS · L040 =======================
caso("C827", "¿Para qué sirve la clase de Tecnología?",
     "En la reunión de inicio de año, un docente de otra área opina que Tecnología e Informática debería limitarse a enseñar los programas de oficina que piden las empresas. La docente de Tecnología responde que el área tiene un propósito más amplio y lo sustenta con las Orientaciones Curriculares del MEN.")
item("caso", "Q956", "C827", "DIS-CTS", 2, "Responsabilidad formativa del área de Tecnología e Informática",
     f"Según las {OCU}, el argumento más fiel al documento es que el área",
     [("forma operadores hábiles en los programas de oficina más usados por las empresas del país.",
       "Es incorrecta. Reduce el área al manejo instrumental de programas, que es justo la postura del colega. Las Orientaciones hablan de formar ciudadanos capaces y críticos frente al uso, la participación y la generación de transformación e innovación tecnológica."),
      ("forma ciudadanos capaces y críticos frente al uso, la participación y la innovación tecnológica.",
       "Es correcta. Las Orientaciones dicen que el área asume la responsabilidad de formar ciudadanos capaces y críticos respecto al uso, la participación y la generación de procesos de transformación e innovación tecnológica para el país."),
      ("forma usuarios que apoyan con herramientas digitales las tareas de las demás áreas del plan.",
       "Es incorrecta. Apoyar a otras áreas con herramientas digitales es un uso posible de las TIC, pero no es la responsabilidad formativa propia del área. Convierte a Tecnología e Informática en un servicio instrumental y deja de lado la mirada crítica y la innovación.")],
     "B",
     "Las Orientaciones Curriculares (MEN, 2022) definen la responsabilidad formativa del área: formar ciudadanos capaces y críticos respecto al uso, la participación y la generación de procesos de transformación e innovación tecnológica para el país. Por eso el área estudia manifestaciones tecnológicas nacionales, regionales, locales e internacionales, y no se limita al manejo de software. Los dos distractores reducen el área a lo instrumental: uno al mercado laboral y otro al servicio de las demás áreas. En la CNSC, desconfíe de las opciones que presentan Tecnología e Informática como clase de manejo de programas; la palabra que distingue al área en el documento es «críticos».",
     f"{OCU}, 2.1. ¿Qué es el área de Tecnología e Informática?",
     "El área forma ciudadanos capaces y críticos frente a la tecnología, no solo operadores de software.",
     [(OC, T_CIUDC, f"{OCU}, 2.1")])

# ======================= DIS-SEG · L040 =======================
caso("C828", "Tres proyectos de ciudadanía digital",
     "Para el proyecto de grado once, el área de Tecnología e Informática revisa tres propuestas: que los estudiantes identifiquen qué datos personales pide la plataforma de trámites del municipio y, si encuentran un problema, presenten por el canal digital de la entidad una solicitud para corregirlo; que aprendan a ganar seguidores en redes sociales para promocionar emprendimientos; o que asistan a una charla que recomienda evitar los trámites en línea por los riesgos de internet.")
item("caso", "Q957", "C828", "DIS-SEG", 2, "Ciudadanía digital como ejercicio de derechos",
     f"La propuesta más coherente con la prospectiva de las {OCU} es la de",
     [("revisar la plataforma y usar el canal digital para pedir correcciones, porque ejercen sus derechos.",
       "Es correcta. Las Orientaciones esperan el desempeño ético, político y crítico de los ciudadanos para reconocer, reclamar y ejercer sus derechos en una ciudadanía global cada vez más digital. Revisar la plataforma y reclamar por el canal digital hace exactamente eso."),
      ("aprender a ganar seguidores en redes sociales, porque prepara para la economía cada vez más digital.",
       "Es incorrecta. Puede ser útil para un emprendimiento, pero se queda en un uso instrumental de las redes. No implica reconocer ni reclamar derechos, que es lo que el documento asocia con el desempeño ciudadano en un mundo digital."),
      ("asistir a la charla sobre riesgos y evitar los trámites en línea, porque así protegen sus datos.",
       "Es incorrecta. Conocer los riesgos es necesario, pero renunciar a los trámites en línea aleja a los estudiantes de la ciudadanía digital. El documento propone ejercer los derechos en ese entorno de forma crítica, no evitarlo.")],
     "A",
     "En su prospectiva, las Orientaciones Curriculares (MEN, 2022) aseguran el desempeño exitoso, ético, político y crítico de los ciudadanos para reconocer, reclamar y ejercer sus derechos en el marco de una ciudadanía global, cada vez más digital. La propuesta de la plataforma municipal tiene los tres verbos: los estudiantes reconocen qué datos se piden, identifican un problema y reclaman por el canal digital. Los distractores representan dos extremos frecuentes: el uso instrumental sin mirada crítica y el miedo que lleva a renunciar al entorno digital. En la CNSC, la ciudadanía digital se entiende como participación crítica y ejercicio de derechos, no como evitar la tecnología.",
     f"{OCU}, 1.3. Prospectiva a 2030",
     "Ciudadanía digital = reconocer, reclamar y ejercer derechos en el entorno digital.",
     [(OC, T_CIUDG, f"{OCU}, 1.3. Prospectiva a 2030")])

# ======================= DIS-INNOV · Guía 30 =======================
caso("C829", "El riego que avisa por mensaje",
     "En la feria de la ciencia, un equipo de noveno presenta su proyecto: conectaron un sensor de humedad del suelo que ya venía en el kit de robótica del colegio con un temporizador de riego comercial y con un celular, de modo que la huerta escolar se riega solo cuando el suelo está seco y la familia recibe un mensaje. El jurado discute si el proyecto es una invención o una innovación.")
item("caso", "Q958", "C829", "DIS-INNOV", 3, "Diferencia entre innovación e invención",
     "Según la Guía 30 del MEN (2008), el proyecto es",
     [("una invención, porque el sistema completo no existía en la huerta antes del trabajo del equipo.",
       "Es incorrecta. Es el distractor más cercano. Para la Guía 30, la invención es un producto, sistema o proceso inexistente hasta el momento, no algo que faltaba en un lugar concreto. Sistemas de riego automático con sensores ya existen; el equipo combinó tecnologías conocidas."),
      ("un descubrimiento, porque el equipo encontró la relación entre la humedad del suelo y el riego.",
       "Es incorrecta. Un descubrimiento es el hallazgo de un fenómeno que estaba oculto o era desconocido, como la gravedad o la penicilina. La relación entre humedad y riego ya era conocida; el equipo no halló un fenómeno, sino que construyó una solución."),
      ("una innovación, porque combina tecnologías ya existentes para darles un uso nuevo en la huerta.",
       "Es correcta. La Guía 30 dice que la innovación puede involucrar nuevas tecnologías o basarse en la combinación de las ya existentes para nuevos usos. El equipo combinó un sensor, un temporizador y un celular, todos existentes, para regar y avisar.")],
     "C",
     "La Guía 30 (MEN, 2008) diferencia tres conceptos. La invención es un nuevo producto, sistema o proceso inexistente hasta el momento, como la primera bombilla. La innovación introduce cambios para mejorar artefactos, procesos y sistemas existentes, y puede basarse en la combinación de tecnologías ya existentes para nuevos usos. El descubrimiento es el hallazgo de un fenómeno oculto o desconocido. El proyecto de noveno combina un sensor, un temporizador y un celular: es innovación. Es nivel 3 porque «no existía en la huerta» suena a invención; la clave es que la invención exige algo inexistente en el mundo, no solo en un lugar.",
     "Guía 30 MEN (2008), Tecnología, innovación, invención y descubrimiento",
     "Combinar tecnologías existentes para un nuevo uso = innovación; inexistente hasta el momento = invención.",
     [(G30, T_INNOV, "Guía 30 MEN (2008), Tecnología, innovación, invención y descubrimiento"),
      (G30, T_INV, "Guía 30 MEN (2008), Tecnología, innovación, invención y descubrimiento")])

# ======================= DIS-CONC · Guía 30 =======================
caso("C830", "La visita a la quesera",
     "Séptimo grado visita la planta de una cooperativa que produce queso llanero en Yopal. De regreso, los estudiantes entregan una lista de las máquinas que vieron: la marmita, la prensa y el cuarto frío. La docente de Tecnología quiere que, en la siguiente sesión, analicen la producción del queso como un proceso tecnológico y no solo como un conjunto de máquinas.")
item("caso", "Q959", "C830", "DIS-CONC", 2, "Analizar un proceso tecnológico",
     "De acuerdo con la Guía 30 del MEN (2008), la actividad más adecuada es pedir que",
     [("relacionen propósitos, recursos y procedimientos, e incluyan planificación, calidad y control.",
       "Es correcta. La Guía 30 dice que los procesos tecnológicos contemplan decisiones entre propósitos, recursos y procedimientos para obtener un producto, e involucran actividades como planificación, logística, mantenimiento, evaluación, calidad y control."),
      ("describan cada máquina de la lista con su función, sus partes y los materiales de que está hecha.",
       "Es incorrecta. Describir máquinas es analizar artefactos, que la Guía 30 define como dispositivos y herramientas que potencian la acción humana. Sigue siendo la mirada de la lista inicial y no muestra las decisiones ni las fases del proceso de producción."),
      ("comparen el queso de la cooperativa con otros quesos del mercado según su sabor, su precio y su empaque.",
       "Es incorrecta. Comparar productos terminados puede servir para otra actividad, pero se centra en el resultado y no en cómo se obtiene. El análisis de un proceso exige mirar las decisiones y actividades que transforman los recursos en el producto.")],
     "A",
     "La Guía 30 (MEN, 2008) distingue artefactos, procesos y sistemas. Los procesos tecnológicos contemplan decisiones asociadas a complejas correlaciones entre propósitos, recursos y procedimientos para la obtención de un producto o servicio, y por eso involucran actividades de diseño, planificación, logística, manufactura, mantenimiento, metrología, evaluación, calidad y control. La lista de máquinas de los estudiantes se queda en los artefactos. Para pasar al proceso hay que preguntar qué se busca, con qué recursos y con qué procedimientos, y cómo se controla la calidad. En la CNSC, cuando el enunciado dice «proceso», busque la opción que habla de decisiones y fases, no de objetos.",
     "Guía 30 MEN (2008), 1. La tecnología: conceptos básicos (procesos)",
     "Proceso tecnológico = decisiones entre propósitos, recursos y procedimientos, con planificación, calidad y control.",
     [(G30, T_PROC, "Guía 30 MEN (2008), conceptos básicos: procesos"), (G30, T_PROC2, "Guía 30 MEN (2008), conceptos básicos: procesos")])

# ======================= DIS-FALLAS · Guía 30 =======================
caso("C831", "La bomba de la huerta no arranca",
     "En octavo grado, el sistema de riego de la huerta escolar dejó de funcionar: la pequeña bomba no saca agua del tanque. El sistema tiene un panel solar, una batería, un interruptor, cables y la bomba. Los estudiantes proponen comprar una bomba nueva de inmediato, y el rector ofrece llamar a un técnico externo.")
item("caso", "Q960", "C831", "DIS-FALLAS", 2, "Detección de fallas por prueba y descarte",
     "Según los desempeños de la Guía 30 del MEN (2008) para octavo y noveno grado, la docente debe orientar a los estudiantes para que",
     [("compren una bomba nueva, porque es la pieza que más se daña en estos sistemas de riego.",
       "Es incorrecta. Supone la causa sin comprobarla. La falla podría estar en la batería, el interruptor o un cable, y la compra no resolvería el problema. La Guía 30 pide detectar la falla con un proceso de prueba y descarte antes de proponer la solución."),
      ("revisen cada componente con un proceso de prueba y descarte y luego propongan una solución.",
       "Es correcta. La Guía 30 incluye para octavo y noveno el desempeño de detectar fallas en sistemas tecnológicos sencillos mediante un proceso de prueba y descarte y proponer soluciones. Revisar el panel, la batería, el interruptor, los cables y la bomba es ese proceso."),
      ("observen al técnico externo mientras repara el sistema y luego escriban un informe del arreglo.",
       "Es incorrecta. Observar a un experto puede enseñar algo, pero los estudiantes no desarrollan el desempeño de detectar la falla ni de proponer la solución. El técnico podría intervenir si, después de la prueba y descarte, el arreglo supera lo que el grupo puede hacer.")],
     "B",
     "La Guía 30 (MEN, 2008) incluye, para octavo y noveno grado, el desempeño «Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones». El sistema de riego es un sistema sencillo con varios componentes: la falla puede estar en cualquiera de ellos. Probar uno por uno y descartar los que funcionan permite ubicarla antes de gastar dinero o llamar a alguien. Comprar la bomba supone la causa; llamar al técnico quita a los estudiantes la oportunidad de aprender. En la CNSC, cuando un artefacto falla en clase, la respuesta suele ser convertir la falla en una experiencia de aprendizaje con un procedimiento sistemático.",
     "Guía 30 MEN (2008), grados 8.° y 9.°, solución de problemas con tecnología",
     "Ante una falla: probar y descartar componentes, luego proponer la solución.",
     [(G30, T_FAL, "Guía 30 MEN (2008), desempeños de 8.° y 9.°")])

# ======================= DIS-ALGO · Orientaciones =======================
caso("C832", "¿Programar en quinto grado?",
     "En la reunión de padres de quinto grado, un acudiente pregunta por qué los niños programan en Scratch historias animadas sobre los temas de otras áreas, si la mayoría no va a ser programador. La docente de Tecnología quiere responder con el sentido que las Orientaciones Curriculares del MEN dan a la programación en la escuela.")
item("caso", "Q961", "C832", "DIS-ALGO", 2, "La programación como estrategia didáctica",
     f"Según las {OCU}, la respuesta más fiel al documento es que la programación",
     [("prepara desde temprano a los futuros programadores que necesita la industria del software.",
       "Es incorrecta. Es la idea que preocupa al acudiente y no es la que propone el documento. Las Orientaciones presentan la programación como estrategia didáctica para todos los estudiantes, no como formación temprana de programadores profesionales."),
      ("es un requisito del mercado laboral actual que el colegio debe atender desde la primaria.",
       "Es incorrecta. Justifica la programación por una demanda externa, no por su valor formativo. Las Orientaciones la proponen porque permite expresar ideas, contribuye a cerrar la brecha digital y desarrolla capacidades útiles para resolver problemas."),
      ("es una forma de expresión que da forma a las ideas y ayuda a cerrar la brecha digital.",
       "Es correcta. Las Orientaciones dicen que la programación es una forma de expresión y una estrategia que permite dar forma a las ideas, y la proponen como estrategia didáctica porque contribuye a cerrar la brecha digital y mejora la fluidez en el uso de la tecnología.")],
     "C",
     "Las Orientaciones Curriculares (MEN, 2022) presentan la programación como estrategia para desarrollar el pensamiento computacional. Dicen que es una forma de expresión y una estrategia que permite dar forma a las ideas, lo que coincide con la teoría constructivista, y la proponen porque contribuye a cerrar la brecha digital, mejora la fluidez en la creación y uso de la tecnología y fortalece la lógica, la creatividad y la autonomía. Las historias animadas de quinto expresan ideas de otras áreas: ese es el sentido formativo. Los distractores justifican la programación por la industria o el mercado. En la CNSC, la respuesta suele ser la razón pedagógica, no la económica.",
     f"{OCU}, 4.3.3. La programación como estrategia para el desarrollo del pensamiento computacional",
     "Programar en la escuela = expresar y dar forma a las ideas; no es formar programadores.",
     [(OC, T_PROG, f"{OCU}, 4.3.3"), (OC, T_PROG2, f"{OCU}, 4.3.3")])

# ======================= DIS-DIDAC · Orientaciones =======================
caso("C833", "Una red virtual sobre energías",
     "La docente de Tecnología abre un espacio virtual para que noveno estudie las energías renovables. Sube videos, lecturas y un foro, y pide a los estudiantes explorar el material libremente durante dos semanas. Su colega le dice que eso todavía no funciona como una red virtual de aprendizaje, según las Orientaciones Curriculares.")
item("caso", "Q962", "C833", "DIS-DIDAC", 3, "Elementos de una red virtual de aprendizaje",
     f"De acuerdo con las {OCU}, para que el espacio funcione como red virtual de aprendizaje la docente debe",
     [("asignar a los estudiantes roles de líder, integrador, documentalista y multimedialista.",
       "Es incorrecta. Es el distractor cercano: esos roles aparecen en el mismo apartado, pero para las redes sociales con fines educativos. La red virtual de aprendizaje se define por partir de los conocimientos previos y de un reto inicial con preguntas orientadoras."),
      ("determinar los conocimientos previos y plantear un reto inicial con preguntas orientadoras.",
       "Es correcta. Las Orientaciones dicen que las redes virtuales de aprendizaje determinan los conocimientos previos de los estudiantes y plantean un reto inicial y preguntas orientadoras para relacionar lo previo con lo que se va a construir. Eso le falta al espacio."),
      ("construir con el grupo metas comunes a partir de los intereses que comparten sus miembros.",
       "Es incorrecta. Construir metas conjuntas desde intereses comunes caracteriza a las comunidades de práctica, que buscan resolver problemas compartidos. Es otra estrategia del mismo apartado y no la que define a una red virtual de aprendizaje.")],
     "B",
     "Las Orientaciones Curriculares (MEN, 2022) describen tres estrategias con TIC basadas en el trabajo en red. Las redes virtuales de aprendizaje se basan en la producción conjunta de conocimiento mediante la determinación de los conocimientos previos de los estudiantes, el planteamiento de un reto inicial y de preguntas orientadoras que relacionan lo previo con lo que se va a construir, la exploración de contenidos y actividades desde la negociación de saberes. El espacio de la docente solo tiene la exploración. Es nivel 3 porque los distractores vienen del mismo apartado: los roles de las redes sociales y las metas comunes de las comunidades de práctica. En la CNSC, ubique qué rasgo es exclusivo de la estrategia nombrada.",
     f"{OCU}, 4.4.1. Redes y comunidades virtuales",
     "Red virtual de aprendizaje = conocimientos previos + reto inicial + preguntas orientadoras.",
     [(OC, T_RVA, f"{OCU}, 4.4.1"), (OC, T_CPR, f"{OCU}, 4.4.1")])

# ======================= PED-INCL · L039 =======================
caso("C834", "El colegio no aplica el PIAR",
     "Mariana tiene discapacidad visual y estudia en un colegio privado de Yopal. Su madre denuncia que, durante todo el semestre, el colegio no ha aplicado los ajustes razonables acordados en el PIAR. Ya habló con el rector, que no le dio solución. Le pregunta a una vecina, docente de Tecnología de un colegio oficial, ante quién puede presentar la queja según el Decreto 1421 de 2017.")
item("caso", "Q963", "C834", "PED-INCL", 3, "Quién atiende las quejas por incumplimiento del Decreto 1421",
     "Según el Decreto 1421 de 2017 (art. 2.3.3.5.2.3.1 del Decreto 1075 de 2015), la queja corresponde atenderla a",
     [("la secretaría de educación, que atiende las quejas contra colegios públicos o privados.",
       "Es correcta. El decreto asigna a la secretaría de educación atender las quejas, reclamos o denuncias por el incumplimiento de sus disposiciones por parte de los establecimientos educativos, ya sean de carácter público o privado. El colegio de Mariana es privado y queda incluido."),
      ("el Ministerio de Educación Nacional, porque los colegios privados no dependen de la secretaría.",
       "Es incorrecta. Es el distractor más atractivo, porque supone que lo privado escapa a la entidad territorial. El decreto dice expresamente que la secretaría atiende las quejas contra establecimientos de carácter público o privado; el Ministerio tiene otras responsabilidades."),
      ("el comité escolar de convivencia del colegio, porque la falta de ajustes es una forma de exclusión.",
       "Es incorrecta. El comité escolar atiende situaciones de convivencia entre miembros de la comunidad educativa, no el incumplimiento institucional del Decreto 1421. Además, es un órgano del mismo colegio que no ha respondido; la norma asigna la queja a la secretaría.")],
     "A",
     "El Decreto 1421 de 2017 reparte responsabilidades entre el Ministerio, las secretarías de educación y los establecimientos. Entre las de la secretaría de educación está atender las quejas, reclamos o denuncias por el incumplimiento de las disposiciones de la sección por parte de los establecimientos de preescolar, básica y media, ya sean de carácter público o privado. Por eso la madre de Mariana, después de agotar el diálogo con el rector, acude a la secretaría. Es nivel 3 porque el carácter privado del colegio induce a pensar en el Ministerio, y la palabra «exclusión» induce a pensar en el comité de convivencia. En la CNSC, lea las condiciones del caso contra el texto exacto.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, literal b), numeral 14 (Decreto 1421 de 2017)",
     "Queja por incumplimiento del Decreto 1421 (colegio público o privado) → secretaría de educación.",
     [(D1421, T_QUE, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, b), num. 14")])

caso("C835", "Un teclado y un lector de pantalla",
     "Andrés tiene baja visión y cursa séptimo en una institución educativa oficial de Yopal. En la sala de informática necesita un teclado de alto contraste y un software lector de pantalla, que el colegio no tiene. El coordinador sugiere pedir a la familia que los compre, y otro docente propone que la docente de Tecnología los pague con su sueldo para no frenar el proceso.")
item("caso", "Q964", "C835", "PED-INCL", 2, "Dotación de materiales tecnológicos accesibles",
     "Según el Decreto 1421 de 2017 (art. 2.3.3.5.2.3.1 del Decreto 1075 de 2015), lo que corresponde es",
     [("solicitar a la familia que compre los equipos, porque son apoyos de uso personal de Andrés.",
       "Es incorrecta. Traslada a la familia una responsabilidad que el decreto asigna al sector educativo. La secretaría de educación debe considerar en la dotación de los establecimientos oficiales los materiales tecnológicos accesibles para los estudiantes con discapacidad."),
      ("que la docente de Tecnología los adquiera con sus propios recursos, porque el área los necesita.",
       "Es incorrecta. Muestra compromiso, pero no es la vía que establece la norma y no garantiza la continuidad del apoyo. El decreto pone en cabeza de la secretaría la dotación de materiales accesibles para los establecimientos educativos oficiales."),
      ("gestionar ante la secretaría su inclusión en la dotación, porque le corresponde considerarlos.",
       "Es correcta. El decreto ordena a la secretaría de educación considerar en la dotación de los establecimientos oficiales los materiales pedagógicos, didácticos, técnicos y tecnológicos accesibles. El teclado y el lector de pantalla son materiales tecnológicos accesibles.")],
     "C",
     "El Decreto 1421 de 2017 asigna a la secretaría de educación de la entidad territorial certificada, entre otras responsabilidades, considerar en la dotación a los establecimientos educativos oficiales los materiales pedagógicos, didácticos, técnicos y tecnológicos accesibles, para promover una educación pertinente y de calidad para los estudiantes con discapacidad. El teclado de alto contraste y el lector de pantalla de Andrés son materiales tecnológicos accesibles, y su colegio es oficial. Por eso el camino es gestionar su inclusión en la dotación. Los distractores trasladan la carga a la familia o a la docente. En la CNSC, la educación inclusiva es responsabilidad del sistema educativo, no de la buena voluntad individual.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, literal b), numeral 10 (Decreto 1421 de 2017)",
     "Materiales tecnológicos accesibles en colegios oficiales → dotación de la secretaría de educación.",
     [(D1421, T_DOT, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, b), num. 10")])

# ======================= PED-INCL · Decreto 1421 (definiciones) =======================
caso("C836", "Sin diagnóstico todavía",
     "En sexto grado, la docente de Tecnología nota que Samuel se acerca mucho a la pantalla, no logra leer los textos pequeños y deja las prácticas sin terminar. La familia cuenta que la cita con el especialista de la EPS será en cinco meses. La docente propone ampliar la fuente, ubicarlo cerca del tablero y darle más tiempo, pero el coordinador responde que sin diagnóstico médico no se puede hacer ningún ajuste.")
item("caso", "Q965", "C836", "PED-INCL", 3, "Los ajustes razonables no dependen del diagnóstico médico",
     "Según el Decreto 1421 de 2017 (art. 2.3.3.5.1.4 del Decreto 1075 de 2015), lo que corresponde es",
     [("esperar el diagnóstico de la EPS y entonces elaborar el PIAR con los ajustes que este indique.",
       "Es incorrecta. Es la postura del coordinador. El decreto dice que la realización de los ajustes razonables no depende de un diagnóstico médico de deficiencia, sino de las barreras que impiden el pleno goce del derecho a la educación. Esperar cinco meses prolonga la barrera."),
      ("evaluar sus características y las barreras que enfrenta, y poner en marcha los ajustes razonables.",
       "Es correcta. El decreto dice que los ajustes razonables se ponen en marcha tras una rigurosa evaluación de las características del estudiante y que su realización no depende de un diagnóstico médico, sino de las barreras visibles e invisibles que se presenten."),
      ("aplicar los ajustes solo en la clase de Tecnología, mientras llega el diagnóstico de la EPS.",
       "Es incorrecta. Es una verdad a medias: reconoce que Samuel necesita ajustes, pero los limita a una sola área y los sigue atando al diagnóstico. Las barreras de lectura aparecen en todas las clases y los ajustes deben responder a ellas, no a la llegada del concepto médico.")],
     "B",
     "El Decreto 1421 de 2017 define los ajustes razonables como acciones, adaptaciones, estrategias, apoyos o recursos basados en las necesidades específicas de cada estudiante, que se ponen en marcha tras una rigurosa evaluación de sus características. Y agrega algo decisivo: su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que impidan el pleno goce del derecho a la educación. Samuel enfrenta barreras evidentes para leer; por eso se evalúan sus características y se ponen en marcha los ajustes sin esperar a la EPS. Es nivel 3 porque la tercera opción parece prudente. En la CNSC, la palabra clave es «barreras», no «diagnóstico».",
     "Decreto 1075 de 2015, art. 2.3.3.5.1.4, numeral 4 (Decreto 1421 de 2017)",
     "Ajustes razonables: dependen de las barreras, no de un diagnóstico médico.",
     [(D1421, T_AJD, "Decreto 1075 de 2015, art. 2.3.3.5.1.4, num. 4"), (D1421, T_AJE, "Decreto 1075 de 2015, art. 2.3.3.5.1.4, num. 4")])

# ======================= PED-ENSENAR · Orientaciones =======================
caso("C837", "La clase invertida que no cambió nada",
     "Un docente de Tecnología quiere aplicar el aula invertida en décimo: envía a casa un video sobre circuitos en serie y en paralelo. Al día siguiente, en clase, vuelve a explicar todo el contenido del video en el tablero durante la hora completa, porque teme que algunos no lo hayan entendido. Los estudiantes dicen que la clase fue igual a las anteriores.")
item("caso", "Q966", "C837", "PED-ENSENAR", 2, "Momentos del aula invertida",
     f"Según las {OCU}, el tiempo de clase en el aula invertida debe usarse principalmente para",
     [("resolver dudas, revisar y asegurar conceptos y complementar con actividades colaborativas.",
       "Es correcta. Las Orientaciones dicen que, durante la enseñanza directa en clase, se establece un tiempo para resolver dudas, se revisan y aseguran conceptos y se complementan actividades colaborativas. Repetir el video en el tablero no aprovecha el trabajo hecho en casa."),
      ("repetir la explicación completa del video, para asegurar que todo el grupo tenga la base.",
       "Es incorrecta. Es lo que hizo el docente y por eso la clase fue igual a las anteriores. El aula invertida traslada la enseñanza directa al trabajo autónomo; en clase se resuelven dudas puntuales, no se repite todo el contenido."),
      ("aplicar una prueba escrita sobre el video, para verificar quiénes cumplieron la tarea en casa.",
       "Es incorrecta. Verificar el trabajo previo puede ser útil, pero dedicar la clase a una prueba de control no cumple lo que el documento propone para ese momento: resolver dudas, asegurar conceptos y desarrollar actividades colaborativas.")],
     "A",
     "Las Orientaciones Curriculares (MEN, 2022) describen el aula invertida en tres momentos. Antes de la enseñanza directa, los estudiantes estudian intencionalidades, recursos y actividades en espacios de trabajo autónomo, como la casa. Durante la enseñanza directa, en clase, se resuelven dudas, se revisan y aseguran conceptos y se complementan actividades colaborativas. Después se profundiza en la aplicación. El docente del caso envió el video, pero en clase repitió la exposición y anuló el sentido de la estrategia. El otro distractor convierte la clase en control de tareas. En la CNSC, aula invertida significa que el tiempo presencial se usa para interactuar y aplicar, no para exponer de nuevo.",
     f"{OCU}, 4.4.4. Aula invertida",
     "Aula invertida: en casa se estudia; en clase se resuelven dudas y se trabaja en colaboración.",
     [(OC, T_AI0, f"{OCU}, 4.4.4"), (OC, T_AI1, f"{OCU}, 4.4.4")])

# ======================= NOR-SIST · L042 =======================
caso("C838", "Consumo de alcohol a la salida del colegio",
     "Varias instituciones de Yopal reportan estudiantes que consumen alcohol a la salida de la jornada, y el tema llegará al comité municipal de convivencia escolar. En una reunión de docentes, una colega afirma que ese comité solo lo integran funcionarios de educación y rectores, por lo que no podrá coordinar acciones de salud ni actividades culturales para los jóvenes.")
item("caso", "Q967", "C838", "NOR-SIST", 2, "Integrantes del comité municipal de convivencia escolar",
     "Según el artículo 9 de la Ley 1620 de 2013, la afirmación de la colega es errada porque el comité municipal también lo integran",
     [("el personero estudiantil y el presidente del consejo de padres de cada colegio.",
       "Es incorrecta. Confunde el comité municipal con el comité escolar de convivencia, que sí integra al personero estudiantil y al presidente del consejo de padres. En el comité municipal está el Personero Municipal, una autoridad distinta."),
      ("los secretarios de Salud y de Cultura, o quien haga sus veces, del municipio.",
       "Es correcta. El artículo 9 incluye entre los integrantes al Secretario de Salud y al Secretario de Cultura o quien haga sus veces, en el nivel que corresponda. Por eso el comité municipal sí puede coordinar acciones de salud y actividades culturales."),
      ("el orientador escolar y el coordinador de convivencia de cada institución.",
       "Es incorrecta. Esos cargos hacen parte del comité escolar de convivencia de cada institución, no del comité municipal. El artículo 9 conforma el comité territorial con secretarios, ICBF, comisario, personero, defensor, Policía de Infancia y dos rectores.")],
     "B",
     "La Ley 1620 de 2013, en su artículo 9, crea los comités municipales, distritales y departamentales de convivencia escolar, de carácter permanente. Su conformación es intersectorial: secretarios de Gobierno, Educación, Salud y Cultura, el ICBF, el Comisario de Familia, el Personero, el Defensor del Pueblo, el Comandante de la Policía de Infancia y Adolescencia y dos rectores. Como el Secretario de Salud y el de Cultura están en el comité, este puede coordinar acciones de salud y culturales. Los distractores mezclan integrantes del comité escolar, como el personero estudiantil o el orientador. En la CNSC, distinga siempre el nivel: escolar, territorial o nacional.",
     "Ley 1620 de 2013, art. 9",
     "Comité municipal = intersectorial (Gobierno, Educación, Salud, Cultura, ICBF, comisario, personero…).",
     [(L1620, T_SAL, "Ley 1620 de 2013, art. 9, num. 3"), (L1620, T_CUL, "Ley 1620 de 2013, art. 9, num. 4")])

caso("C839", "La cátedra de educación emocional en la vereda",
     "Los docentes de una sede rural de Yopal consideran que las actividades de la cátedra de educación emocional no se ajustan a la realidad de sus estudiantes, que viven en fincas alejadas y trabajan con sus familias. Quieren que se revisen los ajustes pedagógicos de la cátedra según el contexto territorial, y discuten a qué instancia del Sistema le asigna la Ley 1620 esa función.")
item("caso", "Q968", "C839", "NOR-SIST", 3, "Funciones del Comité Nacional sobre la cátedra de educación emocional",
     "Según la Ley 1620 de 2013, con sus numerales adicionados, la función de proponer ajustes pedagógicos a la cátedra según los contextos territoriales es del",
     [("comité municipal de convivencia escolar, porque coordina las acciones del Sistema en su territorio.",
       "Es incorrecta. Es el distractor más cercano: el comité municipal coordina las funciones y acciones del Sistema en su jurisdicción. Pero la función de proponer ajustes pedagógicos a la cátedra, incluso por contextos territoriales, está en la lista del Comité Nacional."),
      ("comité escolar de convivencia de la institución, porque conoce de cerca a sus estudiantes.",
       "Es incorrecta. El comité escolar puede promover estrategias de convivencia en la institución, pero la ley no le asigna proponer ajustes pedagógicos a la cátedra de educación emocional. Los docentes pueden llevar su inquietud, pero la función es de otra instancia."),
      ("Comité Nacional de Convivencia Escolar, que propone esos ajustes según niveles y contextos.",
       "Es correcta. Entre las funciones del Comité Nacional que adicionó la Ley 2503 de 2025 está proponer ajustes pedagógicos a la cátedra de educación emocional según los niveles educativos, los contextos territoriales y la evolución de las necesidades psicoemocionales.")],
     "C",
     "El artículo 8 de la Ley 1620 de 2013 enumera las funciones del Comité Nacional de Convivencia Escolar. La Ley 2503 de 2025 le adicionó varias sobre la cátedra de educación emocional: formular sus lineamientos, emitir conceptos técnicos semestrales y proponer ajustes pedagógicos según los niveles educativos, los contextos territoriales y la evolución de las necesidades psicoemocionales de los estudiantes. Es nivel 3 porque la expresión «contextos territoriales» lleva a pensar en el comité municipal, que coordina el Sistema en su jurisdicción. La CNSC suele preguntar por la instancia exacta: lea la lista de funciones de cada comité y no se guíe solo por la cercanía geográfica.",
     "Ley 1620 de 2013, art. 8, num. 18 (adicionado por la Ley 2503 de 2025)",
     "Ajustes pedagógicos a la cátedra de educación emocional → Comité Nacional de Convivencia Escolar.",
     [(L1620, T_ART8, "Ley 1620 de 2013, art. 8"), (L1620, T_CAT, "Ley 1620 de 2013, art. 8, num. 18")])

# ======================= NOR-DERECHOS · L037 =======================
caso("C840", "Representante en la asamblea de su pueblo",
     "Un estudiante de 15 años pertenece a una comunidad indígena de la región. Las autoridades tradicionales de su pueblo lo designaron, según sus propias normas, para representar a los jóvenes en la asamblea comunitaria. Un docente opina que, por ser menor de edad, el Código de Infancia y Adolescencia le impide ejercer esa representación, y otro responde que solo cuentan las normas del pueblo, sin importar ninguna otra.")
item("caso", "Q969", "C840", "NOR-DERECHOS", 3, "Capacidad para el ejercicio de derechos en los pueblos indígenas",
     "Según el artículo 3 de la Ley 1098 de 2006, la capacidad del estudiante para ejercer sus derechos se rige por",
     [("los sistemas normativos propios de su pueblo, en plena armonía con la Constitución Política.",
       "Es correcta. El parágrafo 2 del artículo 3 dice que, en el caso de los pueblos indígenas, la capacidad para el ejercicio de derechos se regirá por sus propios sistemas normativos, los cuales deben guardar plena armonía con la Constitución Política."),
      ("las reglas generales del Código para menores de edad, iguales en todo el territorio nacional.",
       "Es incorrecta. Es la postura del primer docente. El Código se aplica a todos los niños y adolescentes del territorio, pero el mismo artículo 3 establece que en los pueblos indígenas la capacidad para el ejercicio de derechos se rige por sus propios sistemas normativos."),
      ("los sistemas normativos propios de su pueblo, aunque alguna de sus reglas contradiga la Constitución.",
       "Es incorrecta. Es la postura del segundo docente y omite la condición de la norma. Los sistemas normativos propios rigen la capacidad para el ejercicio de derechos, pero deben guardar plena armonía con la Constitución Política; no están por encima de ella.")],
     "A",
     "El artículo 3 de la Ley 1098 de 2006 define como titulares de derechos a todas las personas menores de 18 años. Su parágrafo 2 añade una regla especial: en el caso de los pueblos indígenas, la capacidad para el ejercicio de derechos se regirá por sus propios sistemas normativos, los cuales deben guardar plena armonía con la Constitución Política. Por eso no basta con aplicar la regla general del Código, ni se puede ignorar la Constitución. Es nivel 3 porque las dos opciones incorrectas reproducen posturas extremas de los docentes del caso, y una de ellas copia casi toda la norma. En la CNSC, revise si la opción conserva todas las condiciones del texto.",
     "Ley 1098 de 2006, art. 3, parágrafo 2",
     "Pueblos indígenas: sistemas normativos propios + plena armonía con la Constitución.",
     [(L1098, T_IND, "Ley 1098 de 2006, art. 3, parágrafo 2")])

# ======================= LC-CRIT · Orientaciones =======================
caso("C841", "Juegos desconectados en lugar de computadores",
     "En el consejo académico se lee este fragmento de las Orientaciones Curriculares del MEN sobre el pensamiento computacional sin computadores: «Esta estrategia se presenta como alternativa para los establecimientos educativos que no cuentan con infraestructura computacional, tabletas o smartphones o donde su acceso es limitado o nulo, más no pretende sustituir el desarrollo de competencias tecnológicas soportadas en el uso de equipos de cómputo, sino servir de solución para su desarrollo». Después de la lectura, el rector concluye: «Entonces ya no tenemos que gestionar computadores para las sedes rurales: con los juegos desconectados es suficiente».")
item("caso", "Q970", "C841", "LC-CRIT", 3, "Evaluar si una conclusión se sigue del texto",
     "La conclusión del rector",
     [("se sigue del texto, porque el fragmento presenta la estrategia como solución para las sedes sin equipos.",
       "Es incorrecta. Toma solo la primera parte del fragmento. El texto dice que la estrategia es una alternativa cuando no hay equipos, pero enseguida aclara que no pretende sustituir el desarrollo de competencias soportadas en equipos de cómputo."),
      ("no se sigue del texto, porque el fragmento dice que la estrategia no sustituye el trabajo con equipos.",
       "Es correcta. El conector «más no» introduce una restricción: la estrategia no pretende sustituir las competencias tecnológicas soportadas en equipos de cómputo, sino servir de solución para su desarrollo. Concluir que ya no hay que gestionar computadores contradice esa restricción."),
      ("se sigue solo para las sedes rurales, porque el fragmento se refiere a lugares de acceso limitado o nulo.",
       "Es incorrecta. Parece una lectura matizada, pero mantiene el error: el texto no dice que en las sedes sin acceso los juegos basten. Incluso allí la estrategia es una alternativa que no reemplaza el desarrollo de competencias con equipos de cómputo.")],
     "B",
     "En lectura crítica se evalúa si una conclusión se sigue de lo que dice el texto. El fragmento tiene dos partes unidas por «más no»: la estrategia es una alternativa para los establecimientos sin infraestructura o con acceso limitado, pero no pretende sustituir el desarrollo de competencias tecnológicas soportadas en equipos de cómputo. El rector toma la primera parte y omite la restricción, por eso su conclusión no se sigue. Es nivel 3 porque el distractor de las sedes rurales parece una lectura cuidadosa, pero comete el mismo error. En la CNSC, preste atención a los conectores adversativos («pero», «sin embargo», «más no»): suelen cambiar el sentido de lo anterior.",
     f"{OCU}, 4.3.3 (pensamiento computacional sin computadores)",
     "Los conectores adversativos («más no», «pero») limitan lo que se dijo antes: no los omita.",
     [(OC, T_SINC, f"{OCU}, 4.3.3")])

# ======================= RC-ARG =======================
caso("C842", "¿Qué sede está mejor dotada?",
     "Para distribuir recursos, la coordinación compara las salas de informática de dos sedes. En la sede A hay 12 computadores y cada grupo que usa la sala tiene 36 estudiantes. En la sede B hay 8 computadores y cada grupo tiene 16 estudiantes. El coordinador afirma: «La sede A está mejor dotada que la sede B, porque tiene más computadores».")
item("caso", "Q971", "C842", "RC-ARG", 2, "Validar una afirmación con razones entre cantidades",
     "Sobre la afirmación del coordinador, es correcto decir que",
     [("se sostiene, porque la sede A tiene 4 computadores más que la sede B para atender a sus grupos.",
       "Es incorrecta. El cálculo es cierto (12 − 8 = 4), pero no responde a lo que importa para la dotación: cuántos estudiantes comparten cada equipo. Una diferencia absoluta no tiene en cuenta el tamaño de los grupos de cada sede."),
      ("no se sostiene, porque en la sede A hay 2 estudiantes por computador y en la sede B, 3.",
       "Es incorrecta. Llega a la conclusión correcta con una razón equivocada: invierte los resultados. En la sede A son 36 ÷ 12 = 3 estudiantes por computador, y en la sede B, 16 ÷ 8 = 2. Con esos datos, la razón dada no es válida."),
      ("no se sostiene, porque en la sede A hay 3 estudiantes por computador y en la sede B, 2.",
       "Es correcta. Para comparar la dotación hay que relacionar estudiantes y equipos: en la sede A, 36 ÷ 12 = 3 estudiantes por computador; en la sede B, 16 ÷ 8 = 2. La sede B tiene menos estudiantes por equipo, así que está mejor dotada.")],
     "C",
     "Para comparar la dotación de dos salas no basta con contar computadores: hay que relacionar cuántos estudiantes comparten cada uno. En la sede A, 36 ÷ 12 = 3 estudiantes por computador; en la sede B, 16 ÷ 8 = 2. Con menos estudiantes por equipo, la sede B está mejor dotada, así que la afirmación del coordinador no se sostiene. Un distractor usa una diferencia absoluta verdadera pero irrelevante; el otro llega a la conclusión correcta con los valores invertidos. En razonamiento cuantitativo hay que validar tanto la conclusión como la razón: una opción con el «no» correcto y una cuenta equivocada sigue siendo incorrecta.",
     "Razonamiento cuantitativo: razones y comparación de datos escolares.",
     "Para comparar recursos entre grupos de distinto tamaño, use razones (estudiantes por equipo).",
     [])

# ======================= CB-CIUD · Ley 1620 =======================
caso("C843", "Las reglas del celular",
     "El colegio debe actualizar el capítulo del manual de convivencia sobre el uso del celular en clase. Para terminar rápido, el rector propone que los docentes de Tecnología redacten las reglas, que el consejo directivo las apruebe y que luego se publiquen en la página web. La docente de Tecnología, que hace parte de la comisión, cree que el procedimiento no es el adecuado.")
item("caso", "Q972", "C843", "CB-CIUD", 2, "Participación de la comunidad en el manual de convivencia",
     "Según el artículo 21 de la Ley 1620 de 2013, la propuesta que debe hacer la docente es",
     [("construir y ajustar las reglas con la participación activa de estudiantes y padres de familia.",
       "Es correcta. La Ley 1620 dice que el manual de convivencia es una herramienta construida, evaluada y ajustada por la comunidad educativa, con la participación activa de los estudiantes y padres de familia. Las reglas del celular deben construirse con ellos."),
      ("redactar las reglas entre docentes y socializarlas después con estudiantes y padres de familia.",
       "Es incorrecta. Confunde participar con divulgar. Socializar unas reglas ya escritas informa a estudiantes y padres, pero no les permite construirlas ni ajustarlas, como exige la ley para el manual de convivencia."),
      ("pedir que el consejo directivo redacte y apruebe las reglas, porque allí están todos los estamentos.",
       "Es incorrecta. El consejo directivo tiene representantes de los estamentos, pero eso no reemplaza la participación activa de estudiantes y padres en la construcción del manual. La ley habla de una herramienta construida por la comunidad educativa, no solo por un órgano.")],
     "A",
     "El artículo 21 de la Ley 1620 de 2013 describe el manual de convivencia como una herramienta construida, evaluada y ajustada por la comunidad educativa, con la participación activa de los estudiantes y padres de familia, de obligatorio cumplimiento y componente esencial del PEI. Por eso la actualización del capítulo sobre el celular no puede quedar solo en manos de los docentes o del consejo directivo. El primer distractor confunde socializar con participar; el segundo confunde representación con participación activa. En la CNSC, cuando una decisión afecta a toda la comunidad educativa, la respuesta correcta incluye su participación en la construcción, no solo en la divulgación final.",
     "Ley 1620 de 2013, art. 21",
     "Manual de convivencia: construido, evaluado y ajustado con participación activa de estudiantes y padres.",
     [(L1620, T_MAN, "Ley 1620 de 2013, art. 21")])

# ======================= PSI-LID · Res. 3842 =======================
caso("C844", "Cuatro docentes, cuatro ferias",
     "La docente de Tecnología fue elegida jefe del área para este año. En el año anterior, cada uno de los cuatro docentes del área preparó por separado su parte de la feria tecnológica y el resultado fue desarticulado. Para la nueva feria, uno de sus compañeros le dice que lo mejor es que ella lo decida y lo haga todo, y otro sugiere que reparta las tareas por correo y espere los informes.")
item("caso", "Q973", "C844", "PSI-LID", 2, "Liderazgo pedagógico en el equipo de área",
     "La actuación que mejor demuestra la competencia de liderazgo es",
     [("decidir ella sola el tema y organizar toda la feria, para garantizar que quede articulada.",
       "Es incorrecta. Asegura la articulación a costa de la participación del equipo. Asumir todo uno mismo es una trampa frecuente: el liderazgo pedagógico construye la meta con el grupo y lo acompaña, en lugar de reemplazarlo."),
      ("acordar con el equipo una meta común, distribuir las tareas y hacer seguimiento a los avances.",
       "Es correcta. Construir la meta con los cuatro docentes da sentido común a la feria, distribuir las tareas aprovecha sus fortalezas y el seguimiento permite ajustar a tiempo. Así se corrige la desarticulación del año anterior con la participación de todos."),
      ("enviar por correo una tarea a cada docente y esperar los informes al final del proceso.",
       "Es incorrecta. Delegar es necesario, pero sin una meta común ni acompañamiento se repite el problema del año anterior: cada docente trabaja por separado. Es la trampa contraria a hacerlo todo: delegar todo sin acompañar.")],
     "B",
     "La Resolución 3842 de 2022 incluye el liderazgo entre las competencias comportamentales del docente. En los casos de la CNSC, el liderazgo pedagógico se reconoce en la opción que construye una meta común con el grupo, organiza el trabajo y acompaña hasta el final, reconociendo los aportes. El caso presenta las dos trampas típicas: hacerlo todo uno mismo, que excluye al equipo, y delegar todo sin acompañar, que repite la desarticulación. La opción correcta combina participación y seguimiento. En la prueba, cuando vea un cargo de coordinación de pares, busque la respuesta que involucra al equipo en la decisión y mantiene el acompañamiento durante el proceso.",
     "Res. 3842 de 2022 (competencias comportamentales del docente: liderazgo)",
     "Liderazgo: meta común con el equipo, tareas distribuidas y seguimiento; ni hacerlo todo ni soltarlo todo.",
     [(R3842, T_COMP, "Resolución 3842 de 2022, competencias comportamentales")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
MOTIVO = ""
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F74" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F74" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
