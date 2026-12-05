"""Lote 2026-12-05 (cierre de L122; lecturas L123, L124, L126, L127; ficha F48 sobre L128)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; L1620 = "ley_1620_2013"; OC = "orientaciones_tecnologia_2022"; D1421 = "decreto_1421_2017"; D1278 = "decreto_1278_2002"
OCN = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"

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


# ---------------- L122 (cierre) · Orientaciones 2022, 6.6 y 6.8 ----------------
caso("C377", "Exentos de la sala de informática",
     "En una institución de Yopal que atiende estudiantes con discapacidad, el rector propone que tres estudiantes de 8.° con discapacidad dejen de asistir a Tecnología e Informática y pasen esas horas en actividades de refuerzo de lectura, porque, según él, «la tecnología no les va a servir». La docente del área revisa las recomendaciones de las Orientaciones Curriculares para estos establecimientos.")
item("caso", "Q503", "C377", "PED-INCL", 2, "Implementación del área en establecimientos que atienden estudiantes con discapacidad",
     "Según las Orientaciones Curriculares (2022), la propuesta del rector",
     [("A", "procede, porque el refuerzo de lectura es una prioridad mayor para estudiantes con discapacidad en la básica.",
       "Es incorrecta. Fortalecer la lectura puede ser valioso, pero no a costa de excluir a estos estudiantes del área. El documento pide que los establecimientos implementen Tecnología e Informática para ellos, no que los retiren de ella."),
      ("B", "procede si la familia firma su aceptación, porque así se respeta la corresponsabilidad en la decisión tomada.",
       "Es incorrecta. La firma de la familia no cambia el sentido de la recomendación. El documento busca la igualdad de oportunidades de las personas con discapacidad en los beneficios de la tecnología, y una exclusión aceptada sigue siendo una exclusión."),
      ("C", "no procede, porque el área busca que participen de los beneficios sociales y culturales de la tecnología.",
       "Es correcta. El documento dice que, para asegurar la implicación social e igualdad de oportunidades de las personas con discapacidad, de modo que puedan participar de los beneficios sociales y culturales de la tecnología, los establecimientos deben implementar el área.")],
     "C",
     "La idea del rector parte de un prejuicio: que la tecnología no les sirve a estos estudiantes. Las Orientaciones Curriculares dicen lo contrario: con el fin de asegurar la implicación social e igualdad de oportunidades de las personas con discapacidad, de modo que puedan participar de todos los beneficios sociales y culturales que la tecnología y la informática generan, los establecimientos que atienden niñas, niños o adolescentes con discapacidad deben considerar recomendaciones para implementar el área. Es decir, se ajusta la forma de enseñar, no se retira al estudiante. En la CNSC, desconfíe de cualquier opción que resuelva la discapacidad excluyendo al estudiante de un área.",
     f"{OCN}, 6.8", "Estudiantes con discapacidad: se implementa el área para ellos (igualdad de oportunidades), no se les exime.",
     [(OC, "Con el fin de asegurar la implicación social e igualdad de oportunidades de las personas con discapacidad, y de los demás colombianos, de modo que puedan participar de todos los beneficios sociales y culturales que la tecnología y la informática generan", f"{OCN}, 6.8")])

caso("C378", "Nativa digital",
     "Una docente recién nombrada en Tecnología e Informática, de 24 años, creció usando teléfonos inteligentes, redes sociales y plataformas en línea. En una reunión dice que no necesita formación en didáctica del área, porque «domina la tecnología desde niña» y sus estudiantes también. El coordinador recuerda lo que dicen las Orientaciones Curriculares sobre la formación de los docentes del área.")
item("caso", "Q504", "C378", "DIS-DIDAC", 3, "Formación en pedagogía y didáctica de la tecnología",
     "De acuerdo con las Orientaciones Curriculares (2022), la afirmación de la docente",
     [("A", "es inexacta, porque crecer en entornos tecnologizados no reemplaza la formación en didáctica de la tecnología.",
       "Es correcta. El documento dice que, aunque los maestros en formación hayan crecido en entornos totalmente tecnologizados, requieren una pronta formación en pedagogía y didáctica de la tecnología y la informática para enseñar el área con éxito."),
      ("B", "es acertada, porque quien creció en entornos tecnologizados ya domina las herramientas que va a enseñar.",
       "Es incorrecta. Dominar las herramientas como usuaria no es lo mismo que saber enseñarlas. El documento reconoce que muchos docentes crecieron en esos entornos y, aun así, afirma que requieren formación en pedagogía y didáctica del área."),
      ("C", "es inexacta, porque lo que le falta es actualizarse en las herramientas más recientes de la informática.",
       "Es incorrecta. Es una verdad a medias: también es útil actualizarse en herramientas, pero el documento señala otra carencia. Lo que la formación inicial necesita, según el texto, es pedagogía y didáctica de la tecnología y la informática.")],
     "A",
     "Las opciones A y C coinciden en que la docente se equivoca, pero difieren en el motivo. Las Orientaciones Curriculares dicen que la formación inicial de docentes no ha ido al mismo ritmo de las transformaciones de la infraestructura tecnológica y que, aunque los maestros en formación hayan crecido en entornos totalmente tecnologizados, requieren una pronta formación en pedagogía y didáctica de la tecnología y la informática para ejercer con éxito su responsabilidad de enseñar. El faltante no es técnico sino pedagógico. En la CNSC, recuerde que saber usar la tecnología no equivale a saber enseñarla: el perfil del docente del área es pedagógico y disciplinar.",
     f"{OCN}, 6.6", "Haber crecido con tecnología ≠ saber enseñarla: se requiere formación en pedagogía y didáctica de la T&I.",
     [(OC, "aunque los maestros en formación hayan crecido en entornos totalmente tecnologizados (Maggio, 2012), requieren una pronta formación en pedagogía y didáctica de la tecnología y la informática para ejercer con éxito su responsabilidad de enseñar T&I a las generaciones actuales y futuras", f"{OCN}, 6.6")])

# ---------------- L123 · Ley 115 de 1994, art. 22 ----------------
caso("C379", "Un oficio con sentido",
     "En 9.°, la docente de Tecnología e Informática organiza un proyecto en el que los estudiantes aprenden a programar placas de control para automatizar el sistema de riego de la huerta escolar, cuyos productos se entregan al restaurante escolar. Un padre de familia pregunta qué tiene que ver eso con lo que la ley espera de la secundaria. La docente revisa los objetivos específicos del ciclo en la Ley 115.")
item("caso", "Q505", "C379", "DIS-CTS", 2, "Objetivos de la secundaria relacionados con la tecnología",
     "El objetivo del artículo 22 de la Ley 115 de 1994 que mejor respalda este proyecto es",
     [("A", "la valoración de la salud y de los hábitos relacionados con ella, porque los productos llegan al restaurante.",
       "Es incorrecta. Ese objetivo existe en el artículo 22, pero el proyecto no se centra en hábitos de salud. Su núcleo es aprender técnicas tecnológicas avanzadas para cumplir una función útil a la comunidad, que corresponde a otro literal."),
      ("B", "la iniciación en los campos avanzados de la tecnología moderna para una función socialmente útil.",
       "Es correcta. El literal g) del artículo 22 propone la iniciación en los campos más avanzados de la tecnología moderna y el entrenamiento en disciplinas, procesos y técnicas que le permitan el ejercicio de una función socialmente útil."),
      ("C", "la conservación de la naturaleza y el ambiente, porque el proyecto se desarrolla dentro de la huerta escolar.",
       "Es incorrecta. Las actitudes favorables hacia la naturaleza y el ambiente son otro objetivo de la secundaria, y la huerta se relaciona con él. Pero lo central del proyecto es la automatización con tecnología moderna para un servicio a la comunidad.")],
     "B",
     "El artículo 22 de la Ley 115 enumera los objetivos específicos de los cuatro grados de la secundaria. El literal g) habla de la iniciación en los campos más avanzados de la tecnología moderna y el entrenamiento en disciplinas, procesos y técnicas que le permitan el ejercicio de una función socialmente útil. Programar placas para automatizar el riego (tecnología moderna) y servir al restaurante escolar (función socialmente útil) encaja de forma directa. Los otros literales se relacionan con el contexto, pero no con el propósito del proyecto. En la CNSC, busque el objetivo que corresponde al núcleo de la actividad, no a un detalle del escenario.",
     "Ley 115 de 1994, art. 22, lit. g", "Secundaria, lit. g): tecnología moderna + técnicas para una función socialmente útil.",
     [(L115, "g) La iniciación en los campos más avanzados de la tecnología moderna y el entrenamiento en disciplinas, procesos y técnicas que le permitan el ejercicio de una función socialmente útil;", "Ley 115 de 1994, art. 22, lit. g")])

caso("C380", "Copiado y pegado",
     "En 8.°, los estudiantes deben investigar sobre el reciclaje de residuos electrónicos. La mayoría entrega textos copiados del primer resultado del buscador, incluidos datos de un video viral que nadie verificó. La docente de Tecnología e Informática quiere justificar ante el consejo académico una unidad sobre el uso de la información con base en los objetivos de la secundaria de la Ley 115.")
item("caso", "Q506", "C380", "DIS-SEG", 2, "Uso crítico de la información en la secundaria",
     "El objetivo del artículo 22 de la Ley 115 de 1994 que sustenta mejor esa unidad es",
     [("A", "la utilización con sentido crítico de los contenidos y formas de información y la búsqueda de conocimientos.",
       "Es correcta. El literal n) del artículo 22 propone la utilización con sentido crítico de los distintos contenidos y formas de información y la búsqueda de nuevos conocimientos con su propio esfuerzo, que es lo que falla en el caso."),
      ("B", "la capacidad para comprender textos y expresar mensajes complejos, orales y escritos, en lengua castellana.",
       "Es incorrecta. Ese objetivo, del literal a), se relaciona con la lectura, pero el problema del caso no es comprender el texto, sino aceptar sin examen lo que aparece en el buscador o en un video viral y copiarlo sin esfuerzo propio."),
      ("C", "el estudio científico de los fenómenos físicos, químicos y biológicos, mediante la observación experimental.",
       "Es incorrecta. El literal d) habla del conocimiento científico de los fenómenos naturales. El reciclaje electrónico podría tocar ese campo, pero la unidad que propone la docente se refiere al manejo crítico de la información, no a la experimentación.")],
     "A",
     "El caso muestra dos fallas: los estudiantes aceptan sin examinar la información del buscador y de un video viral, y la copian en lugar de construir conocimiento con su propio esfuerzo. El literal n) del artículo 22 de la Ley 115 nombra exactamente esas dos cosas: la utilización con sentido crítico de los distintos contenidos y formas de información y la búsqueda de nuevos conocimientos con su propio esfuerzo. Las otras opciones citan objetivos reales de la secundaria que tocan el escenario, pero no el problema. En la CNSC, la ciudadanía digital se apoya en este objetivo legal: usar la información con criterio, no solo encontrarla.",
     "Ley 115 de 1994, art. 22, lit. n", "Secundaria, lit. n): información con sentido crítico + nuevos conocimientos con esfuerzo propio.",
     [(L115, "n) La utilización con sentido crítico de los distintos contenidos y formas de información y la búsqueda de nuevos conocimientos con su propio esfuerzo", "Ley 115 de 1994, art. 22, lit. n")])

caso("C381", "Eso no es de matemáticas",
     "La docente de Tecnología e Informática propone al docente de Matemáticas de 7.° un proyecto conjunto: los estudiantes medirán el consumo eléctrico de los equipos de la sala de informática, lo representarán en gráficas y calcularán costos para proponer ahorros. Él responde que en su clase solo trabaja ejercicios del libro, porque «los problemas de tecnología no son de matemáticas». Ella revisa el artículo 22 de la Ley 115.")
item("caso", "Q507", "C381", "PED-CURR", 3, "Integración de las matemáticas con la tecnología en la secundaria",
     "Según el artículo 22 de la Ley 115 de 1994, el argumento más sólido para la propuesta de la docente es que",
     [("A", "la ley pide desarrollar el razonamiento lógico con los sistemas numéricos, métricos y de conjuntos.",
       "Es incorrecta. Es una verdad a medias: el literal c) sí habla de desarrollar el razonamiento lógico mediante esos sistemas, pero esa parte no responde al colega. El argumento decisivo está en la segunda mitad del literal, sobre su utilización en problemas de la tecnología."),
      ("B", "la ley pide comprender la dimensión práctica de los conocimientos teóricos en la solución de problemas.",
       "Es incorrecta. El literal f) es un buen apoyo general para el aprendizaje práctico, pero no menciona las matemáticas ni la tecnología. El literal c) es más preciso porque une el razonamiento lógico matemático con los problemas de la tecnología."),
      ("C", "la ley pide usar el razonamiento lógico en la solución de problemas de la ciencia, de la tecnología y de la vida.",
       "Es correcta. El literal c) del artículo 22 propone desarrollar el razonamiento lógico mediante los sistemas numéricos, métricos y otros, así como para su utilización en la interpretación y solución de los problemas de la ciencia, de la tecnología y de la vida cotidiana.")],
     "C",
     "Hay dos opciones que suenan bien. La B usa el literal f), que habla de la dimensión práctica de los conocimientos teóricos, pero no menciona la tecnología. La A usa el literal c), pero solo su primera mitad. La respuesta completa es la segunda mitad del literal c): el razonamiento lógico, mediante el dominio de los sistemas numéricos, geométricos, métricos y otros, se desarrolla también para su utilización en la interpretación y solución de los problemas de la ciencia, de la tecnología y los de la vida cotidiana. Eso contradice directamente al colega. En la CNSC, elija la opción que responde al argumento del caso, no solo la que cita una norma verdadera.",
     "Ley 115 de 1994, art. 22, lit. c", "Secundaria, lit. c): razonamiento lógico para resolver problemas de la ciencia, de la tecnología y de la vida.",
     [(L115, "así como para su utilización en la interpretación y solución de los problemas de la ciencia, de la tecnología y los de la vida cotidiana", "Ley 115 de 1994, art. 22, lit. c")])

caso("C382", "La dimensión práctica",
     "En la lectura del artículo 22 de la Ley 115 de 1994, la docente de Tecnología e Informática subraya el literal f), que dice: «La comprensión de la dimensión práctica de los conocimientos teóricos, así como la dimensión teórica del conocimiento práctico y la capacidad para utilizarla en la solución de problemas». Quiere usarlo para explicar a sus estudiantes de 10.° por qué en el área se combinan el taller y la teoría.")
item("caso", "Q508", "C382", "LC-LIT", 2, "Identificar lo que dice literalmente un enunciado normativo",
     "De acuerdo con el literal f), uno de los objetivos de la secundaria es la comprensión de",
     [("A", "la dimensión práctica de la teoría y también la dimensión teórica de lo práctico, para resolver problemas.",
       "Es correcta. El literal f) pide las dos direcciones a la vez: la dimensión práctica de los conocimientos teóricos y la dimensión teórica del conocimiento práctico, junto con la capacidad para utilizarla en la solución de problemas."),
      ("B", "la dimensión práctica de los conocimientos, de modo que la teoría quede subordinada al trabajo de taller.",
       "Es incorrecta. Toma solo la primera mitad del literal y agrega una idea que el texto no contiene. El literal no subordina la teoría a la práctica: también pide comprender la dimensión teórica del conocimiento práctico, en igualdad de condiciones."),
      ("C", "la dimensión teórica de los conocimientos, de modo que la práctica se aplique después de dominar la teoría.",
       "Es incorrecta. Invierte el error de la opción B. El literal no establece un orden en el que primero se domina la teoría y después se practica; pide comprender las dos dimensiones de manera recíproca y usarlas para resolver problemas.")],
     "A",
     "Es una pregunta de lectura literal: hay que fijarse en la expresión «así como», que une dos ideas recíprocas. El literal f) del artículo 22 habla de la comprensión de la dimensión práctica de los conocimientos teóricos, así como la dimensión teórica del conocimiento práctico, y de la capacidad para utilizarla en la solución de problemas. Las opciones B y C se quedan con una sola dirección y añaden una jerarquía o un orden que el texto no menciona. En la CNSC, en las preguntas de lectura crítica, desconfíe de las opciones que agregan una relación (subordinación, secuencia) que no está escrita en el texto.",
     "Ley 115 de 1994, art. 22, lit. f", "Lit. f): práctica de la teoría «así como» teoría de la práctica; no hay jerarquía ni orden.",
     [(L115, "f) La comprensión de la dimensión práctica de los conocimientos teóricos, así como la dimensión teórica del conocimiento práctico y la capacidad para utilizarla en la solución de problemas;", "Ley 115 de 1994, art. 22, lit. f")])

# ---------------- L124 · Orientaciones 2022, indicadores (Parte 49) ----------------
caso("C383", "¿Quién lidera el ajuste?",
     "En una institución de Yopal, el consejo académico decide actualizar el plan de área de Tecnología e Informática y el sistema institucional de evaluación según las Orientaciones Curriculares de 2022. Los docentes discuten quién debe liderar dentro del colegio el estudio del documento y las adaptaciones en la formación de los profesores. Una docente recuerda que la Secretaría de Educación tiene su plan territorial de formación.")
item("caso", "Q509", "C383", "PED-CURR", 3, "Actores responsables de la implementación de las Orientaciones",
     "Según los indicadores de las Orientaciones Curriculares (2022), dentro del establecimiento ese liderazgo corresponde a",
     [("A", "la Secretaría de Educación, porque incluye la formación sobre el documento en su Plan Territorial.",
       "Es incorrecta. La Secretaría sí incluye acciones de formación en su Plan Territorial de Formación Docente, pero esa es su responsabilidad territorial. La pregunta es quién lidera dentro del establecimiento, y para eso el documento nombra a otro actor."),
      ("B", "los coordinadores académicos, que lideran el estudio, la discusión y las adaptaciones en su institución.",
       "Es correcta. El documento dice que los coordinadores académicos lideran el estudio, discusión y adaptaciones necesarias en la formación y cualificación de docentes de su establecimiento, para la actualización curricular y el sistema integrado de evaluación."),
      ("C", "las facultades de educación, porque socializan el documento para actualizar a sus propios egresados.",
       "Es incorrecta. Las facultades de educación socializan y estudian las orientaciones para renovar sus programas y actualizar a sus egresados, pero no lideran el proceso dentro de cada colegio. Esa función interna la asigna el documento al coordinador académico.")],
     "B",
     "Las tres opciones mencionan actores reales de los indicadores de las Orientaciones Curriculares, y por eso la palabra clave del enunciado es «dentro del establecimiento». La Secretaría de Educación actúa en el territorio con su plan de formación, y las facultades de educación renuevan programas y actualizan a sus egresados. Dentro del colegio, el documento dice que los coordinadores académicos lideran el estudio, discusión y adaptaciones necesarias en la formación y cualificación de docentes de su establecimiento, de manera que los colectivos de docentes realicen los ajustes para su actualización curricular y el sistema de evaluación institucional. En la CNSC, ubique a cada actor en su nivel.",
     f"{OCN}, 6.9", "Indicadores: Secretaría → plan territorial; coordinador académico → lidera el ajuste dentro del colegio.",
     [(OC, "Los Coordinadores Académicos de los Establecimientos Educativos lideran el estudio, discusión y adaptaciones necesarias en la formación y cualificación de docentes de su EE", f"{OCN}, 6.9")])

caso("C384", "Empezar de cero",
     "Al conocer las Orientaciones Curriculares de 2022, un docente de Tecnología e Informática con quince años de experiencia anuncia que botará todo su plan de área y las guías que ha construido, para «empezar de cero» con el documento nuevo. Una colega, en cambio, opina que el documento es solo una referencia y que no hace falta revisar nada de lo que ya tienen.")
item("caso", "Q510", "C384", "DIS-DIDAC", 3, "Papel del docente en la implementación de las Orientaciones",
     "Según los indicadores de las Orientaciones Curriculares (2022), lo que se espera de los docentes del área es que",
     [("A", "sustituyan su propuesta curricular vigente por una nueva, construida desde cero a partir del documento.",
       "Es incorrecta. Es la postura del primer docente. El documento no pide desechar lo construido: habla de ajustes e integración a las propuestas curriculares vigentes, lo que supone partir de lo que la institución ya tiene."),
      ("B", "consulten el documento como referencia general, sin necesidad de modificar la propuesta que ya aplican.",
       "Es incorrecta. Es la postura de la colega. El documento sí espera cambios: que los docentes estudien, comprendan y realicen ajustes e integración, y que adapten ambientes y actividades tecnológicas escolares a los propósitos de formación."),
      ("C", "realicen ajustes e integración en su propuesta vigente y adapten ambientes y actividades del área.",
       "Es correcta. El documento dice que los docentes del área estudian, comprenden y realizan los ajustes e integración necesarios a sus propuestas curriculares vigentes, así como adaptaciones a los ambientes para el aprendizaje y el diseño de actividades tecnológicas escolares.")],
     "C",
     "Las dos posturas del caso fallan por extremos. Entre los indicadores de implementación, las Orientaciones Curriculares dicen que los docentes del área, en cada establecimiento, estudian, comprenden y realizan los ajustes e integración necesarios a sus propuestas curriculares vigentes, así como adaptaciones a los ambientes para el aprendizaje de la tecnología y el diseño de actividades tecnológicas escolares acordes con los propósitos de formación del capítulo 3. La palabra «vigentes» descarta empezar de cero, y la palabra «ajustes» descarta no cambiar nada. En la CNSC, cuando aparece un referente nuevo, la respuesta correcta suele ser actualizar e integrar lo existente.",
     f"{OCN}, 6.9", "Docentes del área: ajustes e integración a la propuesta vigente + adaptar ambientes y actividades tecnológicas.",
     [(OC, "estudian, comprenden y realizan los ajustes e integración necesarios a sus propuestas curriculares vigentes, así como adaptaciones a los Ambientes para el Aprendizaje de la Tecnología y el diseño de Actividades Tecnológicas Escolares", f"{OCN}, 6.9")])

caso("C385", "La escuela de padres",
     "La docente de Tecnología e Informática quiere organizar un grupo de padres de familia de 6.° y 7.° para que conozcan cómo se trabaja el área. El rector le pregunta si eso tiene algún respaldo, porque cree que la relación con las familias es solo asunto de orientación escolar. Ella revisa los indicadores de implementación de las Orientaciones Curriculares.")
item("caso", "Q511", "C385", "PED-CURR", 2, "Participación de las familias en la implementación del área",
     "Según las Orientaciones Curriculares (2022), la iniciativa de la docente",
     [("A", "corresponde a orientación escolar, porque el trabajo con familias no hace parte de las funciones del área.",
       "Es incorrecta. Es la idea del rector. El documento menciona expresamente a los grupos de padres de familia liderados por los docentes del área, así que la relación con las familias sí hace parte de la implementación de Tecnología e Informática."),
      ("B", "tiene respaldo, porque los grupos de padres liderados por los docentes del área asumen responsabilidades.",
       "Es correcta. Uno de los indicadores dice que colectivos, redes y grupos de padres de familia, liderados por los docentes del área, estudian y comprenden sus implicaciones y asumen responsabilidades en su fortalecimiento con el acompañamiento en casa."),
      ("C", "tiene respaldo, porque los padres deben aprobar el plan de área antes de que el consejo académico lo adopte.",
       "Es incorrecta. Tiene la conclusión correcta, pero un motivo falso. El documento no dice que los padres aprueben el plan de área. Su papel es estudiar y comprender las implicaciones del área y asumir responsabilidades con el acompañamiento en casa.")],
     "B",
     "La opción C es una trampa típica: llega a la conclusión correcta con un argumento que el documento no respalda. Los indicadores de las Orientaciones Curriculares dicen que colectivos, redes y grupos de padres de familia, liderados por los docentes responsables del área de Tecnología e Informática, estudian y comprenden las implicaciones del área y asumen responsabilidades en su fortalecimiento con su acompañamiento en casa. El líder es el docente del área y el papel de la familia es acompañar, no aprobar el plan. En la CNSC, revise siempre el «porque» de cada opción: una conclusión correcta con una razón falsa sigue siendo incorrecta.",
     f"{OCN}, 6.9", "Grupos de padres liderados por los docentes del área: comprenden el área y acompañan en casa.",
     [(OC, "Colectivos, redes y grupos de padres de familia, liderados por los docentes responsables de las Área de Tecnología e Informática de los Establecimientos Educativos del País, estudian y comprenden las implicaciones de área y asumen responsabilidades en su fortalecimiento con su acompañamiento en casa.", f"{OCN}, 6.9")])

caso("C386", "Para qué sirven los indicadores",
     "En el cierre de la lectura de las Orientaciones Curriculares, el grupo de estudio del concurso discute para qué se establecieron los indicadores de implementación del documento. Un aspirante dice que sirven para sancionar a los colegios que no apliquen las orientaciones; otro, que sirven para clasificar a los docentes en la evaluación anual de desempeño.")
item("caso", "Q512", "C386", "PED-CURR", 1, "Finalidad de los indicadores de implementación",
     "Según las Orientaciones Curriculares (2022), estos indicadores se establecen con el fin de",
     [("A", "sancionar a los establecimientos que no apliquen el documento en el plazo fijado por el Ministerio.",
       "Es incorrecta. El documento no habla de sanciones ni de plazos para los establecimientos. Los indicadores tienen un propósito de seguimiento y de acceso a la información para renovar las orientaciones y las prácticas del área."),
      ("B", "clasificar a los docentes del área en la evaluación anual de desempeño de cada establecimiento.",
       "Es incorrecta. La evaluación de desempeño es un proceso distinto, regulado por el estatuto docente. El documento no vincula estos indicadores con la clasificación de los docentes, sino con el seguimiento a la implementación de las orientaciones."),
      ("C", "realizar seguimiento permanente a la implementación y acceder a la información para renovar el área.",
       "Es correcta. El documento dice que estos indicadores se establecen con el fin de realizar seguimiento permanente a la implementación y tener acceso oportuno a la información necesaria para la renovación de las orientaciones y sus prácticas.")],
     "C",
     "Las Orientaciones Curriculares cierran la lista de indicadores con su propósito: se establecen con el fin de realizar seguimiento permanente a la implementación y tener acceso oportuno a la información necesaria para la renovación de las orientaciones curriculares para el área, sus prácticas pedagógicas en el aula, la formación y actualización de docentes en las regiones, la generación de material didáctico y la renovación de los ambientes de aprendizaje. Es un propósito de mejora, no de sanción ni de calificación individual. En la CNSC, los indicadores de un referente curricular se leen como herramientas de seguimiento y mejoramiento, no como mecanismos de castigo.",
     f"{OCN}, 6.9", "Indicadores de las Orientaciones = seguimiento permanente + información para renovar el área (no sanción).",
     [(OC, "Estos indicadores se establecen con el fin de realizar seguimiento permanente a la implementación, y tener acceso oportuno a la información necesaria para la renovación de las orientaciones curriculares para el área", f"{OCN}, 6.9")])

# ---------------- L126 · Decreto 1278 de 2002, arts. 20 a 22 ----------------
caso("C387", "La ingeniera que estudió pedagogía",
     "Una ingeniera de sistemas cursó un programa de pedagogía para profesionales y fue nombrada mediante concurso como docente de Tecnología e Informática. Acaba de superar satisfactoriamente la evaluación del período de prueba. Un compañero le dice que, como todos los docentes nuevos, debe inscribirse primero en el Grado Uno y esperar para ascender.")
item("caso", "Q513", "C387", "NOR-ESTATUTO", 3, "Inscripción en el Escalafón Docente según el título",
     "Según los artículos 20 y 21 del Decreto 1278 de 2002, ella puede inscribirse en",
     [("A", "el Grado Uno, Nivel Salarial A, porque todo docente que supera el período de prueba inicia en el primer grado.",
       "Es incorrecta. Es lo que dice el compañero. El parágrafo del artículo 21 permite que quien reúna los requisitos de los Grados Dos o Tres se inscriba directamente en uno de ellos, previa superación de la evaluación del período de prueba."),
      ("B", "el Grado Dos, Nivel Salarial A, porque es profesional con programa de pedagogía y superó el período de prueba.",
       "Es correcta. El Grado Dos exige ser profesional con título diferente más programa de pedagogía, haber sido nombrado por concurso y superar el período de prueba; y quienes lo superan se ubican en el Nivel Salarial A del grado que corresponda."),
      ("C", "el Grado Dos, en el nivel salarial que corresponda a los años de experiencia profesional que acredite.",
       "Es incorrecta. Acierta en el grado, pero no en el nivel. El artículo 20 dice que quienes superen el período de prueba se ubicarán en el Nivel Salarial A del grado correspondiente; la experiencia previa no define el nivel de entrada.")],
     "B",
     "El caso exige dos pasos. Primero, el grado: el artículo 21 dice que el Grado Dos exige ser licenciado en Educación o profesional con título diferente más programa de pedagogía o especialización en educación, y su parágrafo permite inscribirse directamente en ese grado a quien reúna los requisitos, previa superación del período de prueba. Segundo, el nivel: el artículo 20 dice que quienes superen el período de prueba se ubicarán en el Nivel Salarial A del grado correspondiente, según el título que acrediten. La opción C acierta en el grado pero falla en el nivel. En la CNSC, en el escalafón el grado lo define el título y la entrada siempre es en el nivel A.",
     "Decreto 1278 de 2002, arts. 20 y 21", "Escalafón: el grado lo define el título; quien supera el período de prueba entra en el Nivel Salarial A.",
     [(D1278, "a) Ser licenciado en Educación o profesional con título diferente más programa de pedagogía o un título de especialización en educación.", "Decreto 1278 de 2002, art. 21, Grado Dos"),
      (D1278, "Quien reúna los requisitos de los Grados Dos o Tres puede aspirar a inscribirse directamente a uno de éstos grados, previa superación de la evaluación del período de prueba.", "Decreto 1278 de 2002, art. 21, parágrafo"),
      (D1278, "Quienes superen el período de prueba se ubicarán en el Nivel Salarial A del correspondiente grado, según el título académico que acrediten", "Decreto 1278 de 2002, art. 20")])

caso("C388", "Grados y niveles",
     "En la sala de profesores, un docente del Decreto 1278 explica a una compañera nueva que el escalafón tiene muchos grados y que se sube un grado por cada año de servicio, sin importar los estudios. La compañera, que se prepara para el concurso, quiere verificar cómo está estructurado realmente el Escalafón Docente.")
item("caso", "Q514", "C388", "NOR-ESTATUTO", 2, "Estructura del Escalafón Docente",
     "Según el artículo 20 del Decreto 1278 de 2002, el Escalafón Docente está conformado por",
     [("A", "tres grados establecidos con base en la formación académica, cada uno con cuatro niveles salariales.",
       "Es correcta. El artículo 20 dice que el Escalafón Docente estará conformado por tres grados, que los grados se establecen con base en formación académica y que cada grado estará compuesto por cuatro niveles salariales (A-B-C-D)."),
      ("B", "tres grados establecidos con base en los años de servicio, cada uno con cuatro niveles salariales.",
       "Es incorrecta. Acierta en el número de grados y de niveles, pero no en el criterio. Los grados se establecen con base en la formación académica, no en los años de servicio; el tiempo de servicio es solo una de las condiciones para reubicarse o ascender."),
      ("C", "cuatro grados establecidos con base en la formación académica, cada uno con tres niveles salariales.",
       "Es incorrecta. Invierte las cifras del artículo 20. El escalafón tiene tres grados, no cuatro, y cada grado tiene cuatro niveles salariales identificados con las letras A, B, C y D, no tres.")],
     "A",
     "El artículo 20 del Decreto 1278 de 2002 tiene tres datos que conviene memorizar juntos: el escalafón está conformado por tres grados; los grados se establecen con base en formación académica; y cada grado está compuesto por cuatro niveles salariales (A, B, C y D). Las opciones incorrectas cambian solo uno de esos datos: el criterio (años de servicio) o las cifras (cuatro grados y tres niveles). Por eso hay que leer cada parte de la opción. En la CNSC, en el estatuto 1278 el grado depende del título y el nivel salarial depende de la evaluación de competencias y del tiempo de servicio.",
     "Decreto 1278 de 2002, art. 20", "Escalafón 1278: 3 grados (por formación académica) × 4 niveles salariales (A-B-C-D).",
     [(D1278, "El Escalafón Docente estará conformado por tres (3) grados. Los grados se establecen con base en formación académica. Cada grado estará compuesto por cuatro (4) niveles salariales (A-B-C-D).", "Decreto 1278 de 2002, art. 20")])

caso("C389", "La maestría recién terminada",
     "Un docente de Tecnología e Informática inscrito en el Grado Dos, Nivel Salarial A, lleva dos años de servicio. Acaba de graduarse de una maestría en educación y radica al día siguiente una solicitud para que lo asciendan de inmediato al Grado Tres, porque «ya cumple el requisito del título».")
item("caso", "Q515", "C389", "NOR-ESTATUTO", 3, "Condiciones para el ascenso en el Escalafón Docente",
     "Según los artículos 20 y 21 del Decreto 1278 de 2002, la solicitud del docente",
     [("A", "procede de inmediato, porque la maestría por sí sola acredita el requisito del Grado Tres y produce el ascenso.",
       "Es incorrecta. El título es un requisito, pero no basta. El artículo 20 exige además tres años de servicio y el puntaje indicado en la evaluación de competencias, y el parágrafo del artículo 21 añade la disponibilidad presupuestal."),
      ("B", "procede si la aprueba el consejo directivo, porque el ascenso de grado se decide en cada establecimiento.",
       "Es incorrecta. El consejo directivo no decide el ascenso en el escalafón. Las condiciones están fijadas en el decreto: requisitos, tiempo de servicio, evaluaciones de desempeño y de competencias, y disponibilidad presupuestal."),
      ("C", "aún no procede, porque el ascenso exige tres años de servicio y el puntaje en la evaluación de competencias.",
       "Es correcta. El artículo 20 dice que se puede ascender de grado después de tres años de servicio, siempre que se obtenga en la evaluación de competencias el puntaje indicado; con dos años, el docente todavía no cumple esa condición.")],
     "C",
     "El docente confunde tener el título con cumplir todas las condiciones del ascenso. El artículo 20 del Decreto 1278 dice que los docentes pueden ser reubicados en el nivel siguiente o ascender de grado después de tres años de servicio, siempre y cuando obtengan en la respectiva evaluación de competencias el puntaje indicado para ello. El parágrafo del artículo 21 agrega que el ascenso requiere acreditación de requisitos, superación de las evaluaciones de desempeño y de competencias, y existencia de disponibilidad presupuestal. Con dos años de servicio no cumple. En la CNSC, recuerde que en el 1278 el ascenso nunca es automático por el título.",
     "Decreto 1278 de 2002, art. 20 y art. 21, parágrafo", "Ascenso 1278: título + 3 años de servicio + puntaje en evaluación de competencias + disponibilidad presupuestal.",
     [(D1278, "pudiendo ser reubicados en el nivel siguiente o ascender de grado, después de tres (3) años de servicio, siempre y cuando obtengan en la respectiva evaluación de competencias el puntaje indicado para ello", "Decreto 1278 de 2002, art. 20"),
      (D1278, "previa acreditación de requisitos y superación de las correspondientes evaluaciones de desempeño y de competencias, y existencia de disponibilidad presupuestal", "Decreto 1278 de 2002, art. 21, parágrafo")])

caso("C390", "De docente a coordinadora",
     "Una docente de Tecnología e Informática, inscrita en el Grado Dos del Escalafón Docente, gana el concurso para el cargo de coordinadora y supera la evaluación del período de prueba en el nuevo cargo. Una colega le advierte que, al cambiar de cargo, perderá su grado y tendrá que inscribirse de nuevo desde el principio.")
item("caso", "Q516", "C390", "NOR-ESTATUTO", 2, "Escalafón de los directivos docentes",
     "Según el artículo 22 del Decreto 1278 de 2002, en el escalafón la nueva coordinadora",
     [("A", "debe inscribirse de nuevo en el Grado Uno, porque el cargo directivo inicia un escalafón distinto al docente.",
       "Es incorrecta. Es la advertencia de la colega. El artículo 22 no crea un escalafón aparte ni obliga a empezar de nuevo: los directivos que provienen de la docencia estatal y ya están inscritos conservan el grado que tenían."),
      ("B", "conserva el grado que tenía, porque proviene de la docencia estatal y ya estaba inscrita en el escalafón.",
       "Es correcta. El artículo 22 dice que los directivos docentes, superado el concurso y el período de prueba, conservarán el grado que tenían en caso de que provengan de la docencia estatal y estén ya inscritos en el Escalafón Docente."),
      ("C", "asciende de inmediato al Grado Tres, porque la promoción a un cargo directivo equivale a un ascenso de grado.",
       "Es incorrecta. El artículo 22 dice que la promoción a un cargo directivo estará representada por una mejor remuneración, según el decreto de salarios, no por un ascenso de grado. El grado depende de la formación académica.")],
     "B",
     "El artículo 22 del Decreto 1278 regula el escalafón de los directivos docentes. Una vez superado el concurso y la evaluación del período de prueba, se inscriben en el grado que les corresponda según su título, o conservan el grado que tenían si provienen de la docencia estatal y ya están inscritos. Además, la promoción a un cargo directivo se representa con una mejor remuneración, de acuerdo con el decreto de salarios. Por eso la coordinadora ni pierde su grado ni asciende de grado por el nuevo cargo. En la CNSC, distinga el grado del escalafón (formación académica) de la remuneración del cargo directivo.",
     "Decreto 1278 de 2002, art. 22", "Directivo que viene de la docencia estatal: conserva su grado; la promoción se refleja en la remuneración.",
     [(D1278, "o conservarán el grado que tenían, en caso de que provengan de la docencia estatal y estén ya inscritos en el Escalafón Docente.", "Decreto 1278 de 2002, art. 22"),
      (D1278, "La promoción a cada uno de los cargos Directivos Docentes estará representada por una mejor remuneración", "Decreto 1278 de 2002, art. 22")])

# ---------------- L127 · Decreto 1421 de 2017, art. 5 (num. 3) a art. 7 ----------------
caso("C391", "Que se lo lleve a otro salón",
     "Llega a la institución un docente de apoyo pedagógico. El docente de Tecnología e Informática de 6.° le pide que se lleve a un estudiante con discapacidad a otro salón durante sus clases y que él mismo elabore y aplique el PIAR, porque «para eso lo nombraron». El docente de apoyo le propone, en cambio, trabajar juntos en la planeación de la clase.")
item("caso", "Q517", "C391", "PED-INCL", 3, "Función del docente de apoyo pedagógico",
     "Según el artículo 2.4.6.3.3 del Decreto 1075 de 2015, modificado por el Decreto 1421 de 2017, la función principal del docente de apoyo pedagógico es",
     [("A", "acompañar pedagógicamente a los docentes de aula que atienden estudiantes con discapacidad, articulando el PIAR.",
       "Es correcta. El decreto dice que su función principal es acompañar pedagógicamente a los docentes de aula que atienden estudiantes con discapacidad, mediante el diseño, el acompañamiento a la implementación y el seguimiento a los PIAR y su articulación con la planeación pedagógica."),
      ("B", "atender por separado a los estudiantes con discapacidad, con un plan propio distinto al de la clase del grupo.",
       "Es incorrecta. Es lo que pide el docente del caso y contradice el sentido del cargo. El decreto no le asigna atender por separado a los estudiantes, sino acompañar a los docentes de aula y articular el PIAR con la planeación pedagógica."),
      ("C", "diseñar y aplicar el PIAR en lugar del docente de aula, que se ocupa solo de las clases del grupo regular.",
       "Es incorrecta. Es una verdad a medias: el docente de apoyo sí participa en el diseño y seguimiento del PIAR, pero acompañando al docente de aula, no reemplazándolo. El PIAR se articula con la planeación de la clase que sigue a cargo del docente de aula.")],
     "A",
     "Las opciones A y C mencionan el PIAR, pero difieren en quién lo lleva a la práctica. El decreto dice que los docentes de apoyo pedagógico tienen como función principal acompañar pedagógicamente a los docentes de aula que atienden estudiantes con discapacidad, fortaleciendo los procesos de educación inclusiva mediante el diseño, el acompañamiento a la implementación y el seguimiento a los PIAR y su articulación con la planeación pedagógica y el Plan de Mejoramiento Institucional. El verbo clave es «acompañar»: el docente de aula sigue a cargo de su clase y del estudiante. En la CNSC, el apoyo pedagógico fortalece al docente de aula, nunca lo sustituye ni separa al estudiante.",
     "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 3", "Docente de apoyo pedagógico: acompaña al docente de aula y articula el PIAR con la planeación; no lo reemplaza.",
     [(D1421, "Docentes de apoyo pedagógico: Son los docentes que tienen como función principal acompañar pedagógicamente a los docentes de aula que atienden estudiantes con discapacidad", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 3"),
      (D1421, "a través del diseño, acompañamiento a la implementación y seguimiento a los Planes Individuales de Apoyos y Ajustes Razonables (PIAR) y su articulación con la planeación pedagógica y el Plan de Mejoramiento Institucional (PMI)", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 3")])

caso("C392", "El informe de fin de año",
     "Al terminar el año escolar, la institución debe consolidar y refrendar el informe anual de proceso pedagógico de los estudiantes con discapacidad. El rector pregunta en el consejo académico qué docente tiene esa tarea entre sus funciones. La docente de Tecnología e Informática, que hace parte del consejo, revisa el Decreto 1421 de 2017.")
item("caso", "Q518", "C392", "PED-INCL", 2, "Funciones del docente de apoyo pedagógico frente al informe anual",
     "Según el artículo 2.4.6.3.3 del Decreto 1075 de 2015, modificado por el Decreto 1421 de 2017, esa tarea hace parte de las funciones del",
     [("A", "docente líder de apoyo, porque desarrolla proyectos pedagógicos de orientación y de convivencia escolar.",
       "Es incorrecta. Los docentes líderes de apoyo desarrollan proyectos pedagógicos, por ejemplo de orientación y convivencia, pero el decreto no les asigna el informe anual. Esa función aparece en la definición del docente de apoyo pedagógico."),
      ("B", "docente de apoyo pedagógico, que debe consolidar y refrendar el informe anual de proceso pedagógico.",
       "Es correcta. Entre lo que deben hacer los docentes de apoyo pedagógico, el decreto incluye la consolidación y refrendación del Informe Anual de proceso pedagógico o de competencias, además del trabajo con familias y la formación de docentes."),
      ("C", "docente de aula de cada grado, porque es quien califica a sus estudiantes en cada uno de los periodos.",
       "Es incorrecta. El docente de aula evalúa a sus estudiantes y aporta información, pero la consolidación y refrendación del informe anual figura expresamente entre las funciones del docente de apoyo pedagógico en el decreto.")],
     "B",
     "El numeral 3 del artículo 2.4.6.3.3 del Decreto 1075, modificado por el Decreto 1421, enumera lo que deben hacer los docentes de apoyo pedagógico: fortalecer la educación inclusiva mediante el diseño, acompañamiento y seguimiento de los PIAR; la consolidación y refrendación del Informe Anual de proceso pedagógico o de competencias; el trabajo con familias; la sensibilización y formación de docentes, y los ajustes institucionales. Los otros dos cargos existen y tienen funciones reales, pero el informe anual está asignado expresamente al de apoyo pedagógico. En la CNSC, asocie al docente de apoyo pedagógico con el PIAR, el informe anual y el trabajo con familias y docentes.",
     "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 3", "Apoyo pedagógico: PIAR + informe anual (consolida y refrenda) + familias + formación de docentes.",
     [(D1421, "la consolidación y refrendación del Informe Anual de proceso pedagógico o de competencias; el trabajo con familias; la sensibilización y formación de docentes y los ajustes institucionales para garantizar la atención pertinente a esta población", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 3")])

caso("C393", "La maestría de Madrid",
     "Un aspirante al concurso docente de Yopal obtuvo una maestría en una universidad de España y quiere presentarla como título de educación superior para participar en el concurso de méritos. Dice que no ha hecho ningún trámite en Colombia, porque «una universidad europea tiene más prestigio que cualquiera».")
item("caso", "Q519", "C393", "NOR-ESTATUTO", 2, "Títulos obtenidos en el extranjero para el concurso docente",
     "Según el Decreto 1421 de 2017, que modificó el artículo 2.4.6.3.3 del Decreto 1075 de 2015, para participar en el concurso con ese título",
     [("A", "basta con presentar el diploma original, porque fue expedido por una universidad legalmente reconocida en España.",
       "Es incorrecta. Que la universidad esté reconocida en su país no reemplaza el trámite colombiano. El decreto exige que los títulos de educación superior obtenidos en el extranjero estén debidamente convalidados ante el Ministerio de Educación Nacional."),
      ("B", "debe estar debidamente convalidado ante el Ministerio de Educación Nacional antes de participar en el concurso.",
       "Es correcta. El decreto dice que, para participar en el concurso de méritos que se convoque para la provisión del cargo, los títulos de educación superior obtenidos en el extranjero deben estar debidamente convalidados ante el Ministerio de Educación Nacional."),
      ("C", "debe estar traducido y apostillado, porque con esos requisitos el título extranjero queda habilitado en Colombia.",
       "Es incorrecta. La traducción y el apostille pueden ser parte de otros trámites, pero el decreto exige expresamente otra condición para el concurso: que el título esté debidamente convalidado ante el Ministerio de Educación Nacional.")],
     "B",
     "El parágrafo 2 del artículo 2.4.6.3.3 del Decreto 1075, en la versión del Decreto 1421 de 2017, se refiere a los títulos que acreditan los aspirantes a cargos docentes. Exige que hayan sido expedidos por una institución legalmente habilitada y añade que, para participar en el concurso de méritos que se convoque para la provisión del cargo, los títulos de educación superior obtenidos en el extranjero deben estar debidamente convalidados ante el Ministerio de Educación Nacional. El prestigio de la universidad o los trámites de traducción no reemplazan la convalidación. En la CNSC y en la etapa de verificación de requisitos, un título extranjero sin convalidar no se tiene en cuenta.",
     "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), par. 2", "Título extranjero para el concurso docente → debe estar convalidado ante el MEN.",
     [(D1421, "Para participar en el concurso de méritos que se convoque para la provisión del cargo respectivo, los títulos de educación superior obtenidos en el extranjero deben estar debidamente convalidados ante el Ministerio de Educación Nacional", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), par. 2")])

caso("C394", "La reubicación",
     "En una secretaría de educación se revisan las reglas de reubicación de docentes establecidas en el artículo 2.4.6.3.4 del Decreto 1075 de 2015. Una funcionaria pregunta si esas mismas reglas se aplican a los docentes de apoyo pedagógico que atienden a estudiantes con discapacidad en varias instituciones.")
item("caso", "Q520", "C394", "NOR-ESTATUTO", 1, "Reglas de reubicación y docentes de apoyo pedagógico",
     "Según el artículo 6 del Decreto 1421 de 2017, que adicionó un parágrafo al artículo 2.4.6.3.4 del Decreto 1075 de 2015, los docentes de apoyo pedagógico",
     [("A", "están sujetos a esas reglas en las mismas condiciones que cualquier otro docente de aula de la entidad.",
       "Es incorrecta. Es justamente lo que el decreto descarta. El artículo 6 adicionó un parágrafo para establecer una excepción: los docentes de apoyo pedagógico no están sujetos a las reglas de reubicación de ese artículo."),
      ("B", "están sujetos a esas reglas solo cuando el rector de cada institución lo solicita a la secretaría de educación.",
       "Es incorrecta. El decreto no condiciona la excepción a una solicitud del rector. El parágrafo es general: los docentes de apoyo pedagógico no están sujetos a las reglas de reubicación establecidas en el artículo 2.4.6.3.4."),
      ("C", "no están sujetos a las reglas de reubicación establecidas en ese artículo, según el parágrafo adicionado.",
       "Es correcta. El artículo 6 del Decreto 1421 adicionó al artículo 2.4.6.3.4 del Decreto 1075 un parágrafo que dice: los docentes de apoyo pedagógico no están sujetos a las reglas de reubicación establecidas en el presente artículo.")],
     "C",
     "El artículo 6 del Decreto 1421 de 2017 adicionó un parágrafo al artículo 2.4.6.3.4 del Decreto 1075 de 2015 con una regla breve: los docentes de apoyo pedagógico no están sujetos a las reglas de reubicación establecidas en ese artículo. Es una excepción general, que no depende de la solicitud de un rector ni iguala a estos docentes con los de aula. Tiene sentido con su función, porque acompañan a docentes de aula que atienden estudiantes con discapacidad. En la CNSC, este tipo de pregunta es de reconocimiento: hay que recordar que el decreto creó una excepción expresa para el docente de apoyo pedagógico frente a la reubicación.",
     "Decreto 1421 de 2017, art. 6 (parágrafo del art. 2.4.6.3.4 del Decreto 1075 de 2015)", "Docentes de apoyo pedagógico: excepción expresa a las reglas de reubicación.",
     [(D1421, "Los docentes de apoyo pedagógico no están sujetos a las reglas de reubicación establecidas en el presente artículo", "Decreto 1421 de 2017, art. 6 (parágrafo del art. 2.4.6.3.4 del Decreto 1075 de 2015)")])

# ---------------- Ficha F48 · Ley 1620, arts. 24 a 26 (L128) ----------------
ficha = {
    "id": "F48", "familia": "NOR-SIST",
    "titulo": "ICBF, Ministerio de Cultura y personeros en el Sistema de Convivencia Escolar (Ley 1620, arts. 24 a 26)",
    "lectura": "Los artículos 24 a 26 de la Ley 1620 de 2013 completan el mapa de quién hace qué fuera del colegio. El Instituto Colombiano de Bienestar Familiar, como coordinador del Sistema Nacional de Bienestar Familiar, da lineamientos a las autoridades administrativas, atiende y orienta a niños, niñas y adolescentes en el restablecimiento de sus derechos, recibe denuncias y adopta medidas de emergencia y protección en los casos que llegan por la activación de la ruta que hacen los rectores, y, a través del comisario de familia, adopta medidas de prevención o protección una vez agotada la instancia del comité escolar de convivencia. También hace seguimiento y reporta al Sistema de Información Unificado de Convivencia Escolar. El Ministerio de Cultura promueve estrategias de arte, recreación, cultura y deporte que aporten a la prevención y mitigación de la violencia escolar. Y el personero municipal o distrital atiende los casos que no hayan podido ser resueltos por el Comité Escolar de Convivencia, orienta a los habitantes en el ejercicio de sus derechos y hace seguimiento y reporte de los casos remitidos. En la prueba, recuerde el orden: primero actúa el comité escolar; cuando su instancia se agota o el caso no se resuelve, intervienen el comisario de familia o el personero.",
    "puntos": [
        "ICBF: lineamientos, atención y restablecimiento de derechos, denuncias y medidas de protección.",
        "Comisario de familia: medidas de prevención o protección una vez agotada la instancia del comité escolar.",
        "Ministerio de Cultura: arte, recreación, cultura y deporte para prevenir la violencia escolar.",
        "Personero: atiende los casos que el Comité Escolar de Convivencia no haya podido resolver.",
        "ICBF y personeros hacen seguimiento y reportan al Sistema de Información Unificado.",
    ],
    "citas": [
        {"doc": L1620, "texto": "Adoptar medidas de prevención o protección, a través de la acción del comisario de familia, una vez agotada la instancia del comité escolar de convivencia de que trata la presente ley.", "ubicacion": "Ley 1620 de 2013, art. 24, num. 4"},
        {"doc": L1620, "texto": "Atender aquellos casos que no hayan podido ser resueltos por el Comité Escolar de Convivencia.", "ubicacion": "Ley 1620 de 2013, art. 26, num. 1"},
        {"doc": L1620, "texto": "promoverá estrategias que mediante el arte, la recreación, la cultura y el deporte, aporten a la prevención y mitigación de situaciones de violencia escolar", "ubicacion": "Ley 1620 de 2013, art. 25"},
    ],
}

item("conocimiento", "K095", "F48", "NOR-SIST", 2, "Papel del personero en el Sistema Nacional de Convivencia Escolar",
     "Según el artículo 26 de la Ley 1620 de 2013, al personero municipal o distrital le corresponde",
     [("A", "atender los casos que no hayan podido ser resueltos por el Comité Escolar de Convivencia.",
       "Es correcta. El numeral 1 del artículo 26 dice que al personero municipal o distrital le corresponde atender aquellos casos que no hayan podido ser resueltos por el Comité Escolar de Convivencia, en cumplimiento de sus funciones de Ministerio Público."),
      ("B", "atender en primera instancia los casos, antes de que los conozca el Comité Escolar de Convivencia.",
       "Es incorrecta. Invierte el orden de la ley. El personero no actúa antes que el comité: interviene en los casos que el Comité Escolar de Convivencia no haya podido resolver, después de que la instancia escolar haya actuado."),
      ("C", "presidir el Comité Escolar de Convivencia cuando el caso implica una vulneración de derechos.",
       "Es incorrecta. El artículo 26 no le asigna al personero municipal presidir el comité escolar. Sus funciones son atender los casos no resueltos por el comité, orientar a los habitantes en sus derechos y hacer seguimiento y reporte de los casos remitidos.")],
     "A",
     "El artículo 26 de la Ley 1620 de 2013 dice que al personero municipal o distrital, en cumplimiento de sus funciones de Ministerio Público y de guarda y promoción de los derechos humanos, le corresponde atender aquellos casos que no hayan podido ser resueltos por el Comité Escolar de Convivencia, orientar e instruir a los habitantes en el ejercicio de sus derechos y referir a la autoridad competente, y hacer seguimiento y reportar al Sistema de Información Unificado de Convivencia Escolar. La clave es la secuencia: primero el comité escolar, después el personero. En la CNSC, las autoridades externas suelen intervenir cuando la instancia escolar no resolvió el caso.",
     "Ley 1620 de 2013, art. 26, num. 1", "Personero: atiende los casos que el Comité Escolar de Convivencia no pudo resolver.",
     [(L1620, "Atender aquellos casos que no hayan podido ser resueltos por el Comité Escolar de Convivencia.", "Ley 1620 de 2013, art. 26, num. 1")])

item("conocimiento", "K096", "F48", "NOR-SIST", 3, "Momento de intervención del comisario de familia",
     "Según el artículo 24 de la Ley 1620 de 2013, el ICBF adopta medidas de prevención o protección a través del comisario de familia",
     [("A", "una vez agotada la instancia del comité escolar de convivencia previsto en la misma ley.",
       "Es correcta. El numeral 4 del artículo 24 dice que el ICBF debe adoptar medidas de prevención o protección, a través de la acción del comisario de familia, una vez agotada la instancia del comité escolar de convivencia de que trata la ley."),
      ("B", "antes de que actúe el comité escolar de convivencia, cuando el rector lo solicita por escrito.",
       "Es incorrecta. La ley ubica la acción del comisario de familia después del comité, una vez agotada su instancia. La activación de la ruta por parte de los rectores aparece en otro numeral, referido a recibir denuncias y medidas de emergencia."),
      ("C", "en reemplazo del comité escolar de convivencia, cuando el caso involucra a un estudiante menor.",
       "Es incorrecta. El comisario de familia no reemplaza al comité escolar. La ley dice que actúa una vez agotada la instancia del comité, de modo que las dos instancias se suceden y no se sustituyen entre sí.")],
     "A",
     "El artículo 24 de la Ley 1620 asigna varias funciones al ICBF, y dos se confunden con facilidad. El numeral 3 habla de recibir denuncias y adoptar medidas de emergencia y de protección, entre otros, en los casos que provienen de la activación de la ruta de atención integral por parte de los rectores. El numeral 4, en cambio, dice que el ICBF adopta medidas de prevención o protección, a través de la acción del comisario de familia, una vez agotada la instancia del comité escolar de convivencia. Esa expresión marca el orden: primero el comité y después el comisario. En la CNSC, fíjese en las palabras que indican el momento en que actúa cada instancia.",
     "Ley 1620 de 2013, art. 24, num. 4", "Comisario de familia (ICBF): actúa una vez agotada la instancia del comité escolar de convivencia.",
     [(L1620, "Adoptar medidas de prevención o protección, a través de la acción del comisario de familia, una vez agotada la instancia del comité escolar de convivencia de que trata la presente ley.", "Ley 1620 de 2013, art. 24, num. 4")])

lote = {"id": "2026-12-05", "fecha": "2026-12-05", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-05.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")

# ---------------- Verificación ciega: a cuarentena ----------------
# Q507: el verificador encontró defendible también la opción B (lit. f del art. 22).
CUARENTENA = {"Q507": "Verificación ciega: B (lit. f) también defendible como respaldo del proyecto."}
lote = json.load(open(os.path.join(RAIZ, "data", "lotes", "2026-12-05.json"), encoding="utf-8"))
fuera = [it for it in lote["items"] if it["id"] in CUARENTENA]
for it in fuera: it["motivo_cuarentena"] = CUARENTENA[it["id"]]
lote["items"] = [it for it in lote["items"] if it["id"] not in CUARENTENA]
usados = {it.get("caso") for it in lote["items"]}
casos_fuera = [c for c in lote["casos"] if c["id"] not in usados]
lote["casos"] = [c for c in lote["casos"] if c["id"] in usados]
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-05.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"id": "2026-12-05", "fecha": "2026-12-05", "casos": casos_fuera, "fichas": [], "items": fuera},
          open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-05.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cuarentena:", [it["id"] for it in fuera], "· publicados:", len(lote["items"]))
