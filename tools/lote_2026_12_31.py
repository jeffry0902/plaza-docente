"""Lote 2026-12-31 (ficha F75 sobre las TIC y su lugar en el área; DIS, PED, NOR, LC, RC, CB, PSI).

Plan de lectura: la aspirante va en L037; sus próximas lecturas (L038-L042) ya tienen 4 o más ítems. Hoy se refuerzan
L038, L041, L046, L048, L049 y L050 con pasajes que aún no tenían preguntas.
Prioridad por fallos de la aspirante (últimos 7 días): PED-INCL, NOR-SIST, DIS-DIDAC; familias con pocos ítems:
PSI-INIC, CB-ETICA, RC-INT, LC-CRIT.
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OC = "orientaciones_tecnologia_2022"; D1421 = "decreto_1421_2017"; D1965 = "decreto_1965_2013"
R3842 = "resolucion_3842_2022_ocr"
FECHA = "2026-12-31"
OCU = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"
DEC = "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, lit. c (Decreto 1421 de 2017)"

casos, items = [], []


def caso(cid, titulo, texto):
    casos.append({"id": cid, "titulo": titulo, "texto": texto})


def item(tipo, iid, ref, familia, dif, comp, enun, ops, clave, expl, fuente, consejo, citas):
    """ops: la primera opción con 'Es correcta' se ubica en la letra 'clave'."""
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
T_DOBLE = "Las tecnologías de información y comunicación cumplen un doble propósito: apoyar la administración de la información y facilitar el proceso de comunicación de manera efectiva."
T_ANTE = "las TIC anteceden a la informática, pues su naturaleza no se restringe únicamente a los soportes digitales como el software, sino que envuelve soportes físicos analógicos como libro."
T_ANDI = "las TIC se refieren tanto a tecnologías análogas como digitales usadas para producir y divulgar información y comunicarla."
T_QUIPU = "desde los papiros, el ábaco, los quipus empleados por diferentes civilizaciones andinas"
T_TRANS = "es de aclarar que esta es una tarea transversal y obligatoria para todas las áreas escolares y no es exclusiva ni excluyente del área de tecnología e informática."
T_OBJ = "las dos primeras constituyen objeto de estudio del área de Tecnología e Informática, mientras que las TIC se reconocen tanto como recurso didáctico y herramientas de apoyo para la gestión escolar"
T_DISR = "Esta disrupción debe preparar a los ciudadanos para trabajos que aún, ni siquiera se conocen"
T_NODES = "Ello, no significa que el estudio y apropiación de las tecnologías que conocemos, y con las que hemos convividos por casi un siglo, desaparezcan así no más"
T_4RI = "El área de T&I es la llamada a atender esta emergencia, por ejemplo, anticipar usos, efectos y desarrollos de la cuarta revolución industrial (4RI)"
T_TEC = "La tecnología representa un cuerpo de conocimientos, de naturaleza fáctica y lógica, que a través del diseño, planeación y elaboración de sistemas materializa la actividad cognitiva de la persona o de una comunidad en procura de establecer soluciones que mejoran la calidad de vida"
T_ESC = "el Área de T&I sitúa el estudio de estas manifestaciones tecnológicas, sus productos e impactos en la escuela, como escenario cultural, y en la familia, como agente potencializador"
T_INFIMP = "su impacto en las actividades humanas como la educación, el comercio, el trabajo, el ocio, la salud, la comunicación, el deporte, entre otras, es innegable"
T_MEC = "a) mecanismos, para la transmisión de fuerza y potencia; b) de control eléctrico, electrónico, hidráulico, neumático, entre otros;"
T_CONINF = "El conocimiento informático, por su parte, es un conocimiento tecnológico que surge de la reflexión sistémica que hacemos de los productos de naturaleza informática, algorítmico-digital y sus condiciones particulares para desentrañar la base de conocimientos relacional que subyace a estos (software, hardware, usos, aplicaciones, beneficios, entre otros) con el fin de usar este conocimiento en la generación de nuevos y mejorados productos informáticos"
T_SABINF = "el saber informático es una enunciación sobre los usos prácticos de estos dispositivos sin una explicación profunda de sus razones"
T_ADAP = "Este conocimiento informático nos habilita para adoptar un producto digital sobre otro, adaptarlo a tareas para las que no estaba pensado, y generar nuevas aplicaciones informáticas y computacionales"
T_AGRO = "la automatización de sistemas de cultivo, riego y cosecha, entre otras, representan avances y aplicaciones del saber y el conocimiento informático y están asociadas a la cuarta revolución industrial"
T_SIGNOS = "1. Contribuir a la identificación de signos de alerta en el desarrollo o una posible situación de discapacidad de los estudiantes."
T_AJD = "Los ajustes razonables pueden ser materiales e inmateriales y su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que se puedan presentar e impedir un pleno goce del derecho a la educación."
T_PIAR5 = "5. Proveer las condiciones para que los docentes, el orientador o los directivos docentes, según la organización escolar, elaboren los PIAR."
T_PIAR6 = "6. Garantizar la articulación de los PIAR con la planeación de aula y el Plan de Mejoramiento Institucional (PMI)."
T_SEG8 = "8. Hacer seguimiento al desarrollo y los aprendizajes de los estudiantes con discapacidad de acuerdo con lo establecido en su sistema institucional de evaluación de los aprendizajes, con la participación de los docentes de aula, docentes de apoyo y directivos docentes"
T_SIEE11 = "11. Revisar el sistema institucional de evaluación de los aprendizajes, con enfoque de educación inclusiva y diseño universal de los aprendizajes."
T_FAM9 = "9. Establecer conversación permanente, dinámica y constructiva con las familias o acudientes del estudiante con discapacidad, para fortalecer el proceso de educación inclusiva."
T_PREV = "Se consideran acciones de prevención las que buscan intervenir oportunamente en los comportamientos que podrían afectar la realización efectiva de los Derechos Humanos, sexuales y reproductivos en el contexto escolar, con el fin de evitar que se constituyan en patrones de interacción que alteren la convivencia de los miembros de la comunidad educativa."
T_PREV1 = "1. La identificación de los riesgos de ocurrencia de las situaciones más comunes que afectan la convivencia escolar y el ejercicio de los Derechos Humanos, sexuales y reproductivos, a partir de las particularidades del clima escolar"
T_PREV3 = "3. El diseño de protocolos para la atención oportuna e integral de las situaciones más comunes que afectan la convivencia escolar"
T_SEG47 = "El componente de seguimiento se centrará en el registro y seguimiento de las situaciones de tipo II y III de que trata el artículo 40 del presente Decreto a través del Sistema de Información Unificado de Convivencia Escolar."
T_SEG47B = "los Comités Escolares de Convivencia harán seguimiento y evaluación de las acciones para la promoción y fortalecimiento de la formación para la ciudadanía"
T_G30 = "Por estas razones, el área de tecnología e informática actualiza sus orientaciones curriculares y principios educativos, pues las actuales, o Guía #30 como se le conoce, deja por fuera muchas de estas necesidades de formación pues fueron diseñadas en 2005 bajo un marco social donde la informática apenas comenzaba a despuntar."
T_G30B = "Así, esta actualización curricular mantendrá en foco la enseñanza y estudio de otras manifestaciones tecnológicas que son esenciales para el desarrollo de las comunidades"
T_COMP = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."

# ======================= Ficha F75 · DIS-DATOS =======================
ficha = {"id": "F75", "familia": "DIS-DATOS", "titulo": "Las TIC y su lugar en el área de Tecnología e Informática (Orientaciones Curriculares, 2.1.3)",
         "lectura": "Las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) explican que las tecnologías de información y comunicación cumplen un doble propósito: apoyar la administración de la información y facilitar la comunicación de manera efectiva. No se reducen a lo digital: las TIC anteceden a la informática, porque incluyen soportes físicos analógicos como el libro, y en la historia aparecen los papiros, el ábaco y los quipus andinos, luego el telégrafo, la radio y la televisión, y solo al final el computador e internet. Por eso el documento aclara que las TIC se refieren tanto a tecnologías análogas como digitales. En la escuela, la tecnología y la informática son el objeto de estudio del área, mientras que las TIC se reconocen como recurso didáctico y herramienta de apoyo para la gestión escolar. La alfabetización en TIC es necesaria, pero es una tarea transversal y obligatoria para todas las áreas, no exclusiva del área de Tecnología e Informática.",
         "puntos": ["Doble propósito de las TIC: administrar la información y facilitar la comunicación.",
                    "Las TIC anteceden a la informática: incluyen soportes analógicos como el libro.",
                    "Las TIC abarcan tecnologías análogas y digitales.",
                    "Tecnología e informática son objeto de estudio del área; las TIC son recurso didáctico y apoyo a la gestión.",
                    "La alfabetización en TIC es transversal y obligatoria para todas las áreas."],
         "citas": [{"doc": OC, "texto": T_DOBLE, "ubicacion": f"{OCU}, 2.1.3"},
                   {"doc": OC, "texto": T_ANTE, "ubicacion": f"{OCU}, 2.1.3"},
                   {"doc": OC, "texto": T_ANDI, "ubicacion": f"{OCU}, 2.1.3"},
                   {"doc": OC, "texto": T_OBJ, "ubicacion": f"{OCU}, 2.2"},
                   {"doc": OC, "texto": T_TRANS, "ubicacion": f"{OCU}, 2.1.3"}]}

item("conocimiento", "K149", "F75", "DIS-DATOS", 2, "Reconocer que las TIC incluyen tecnologías análogas y digitales",
     "En una clase de sexto, los estudiantes afirman que las TIC «son el computador, el celular e internet». La docente les muestra un quipu andino, un libro y un radio antiguo. Según las Orientaciones Curriculares (MEN, 2022), la conclusión correcta para la clase es que las TIC",
     [("incluyen tecnologías análogas y digitales usadas para producir, divulgar y comunicar información.",
       "Es correcta. Las Orientaciones dicen que las TIC se refieren tanto a tecnologías análogas como digitales usadas para producir y divulgar información y comunicarla, y que anteceden a la informática porque incluyen soportes analógicos como el libro."),
      ("son las tecnologías digitales que surgieron con el computador y se expandieron después con internet.",
       "Es incorrecta. Repite la idea de los estudiantes, que el documento señala como un supuesto equivocado. Las TIC no se restringen a los soportes digitales: el libro, el ábaco o los quipus también sirvieron para registrar y comunicar información."),
      ("son una rama de la informática dedicada a transmitir datos por redes y medios electrónicos.",
       "Es incorrecta. Invierte la relación que plantea el documento: las TIC anteceden a la informática, no son una parte de ella. Solo en las últimas décadas del siglo XX el concepto de TIC se asoció con las tecnologías informáticas.")],
     "A",
     "Las Orientaciones Curriculares advierten que se da por sentado que hablar de TIC es hablar solo de tecnologías digitales, pero aclaran que las TIC se refieren tanto a tecnologías análogas como digitales usadas para producir, divulgar y comunicar información. Además, las TIC anteceden a la informática, pues incluyen soportes físicos analógicos como el libro; el documento menciona los papiros, el ábaco y los quipus andinos. Por eso los objetos que muestra la docente sirven para corregir la idea de los estudiantes. Los distractores repiten el supuesto digital o ponen las TIC dentro de la informática. En la CNSC, recuerde: las TIC son más antiguas y más amplias que el computador.",
     f"{OCU}, 2.1.3. Las TIC y su lugar en el desarrollo del área",
     "TIC = tecnologías análogas y digitales para información y comunicación; anteceden a la informática.",
     [(OC, T_ANDI, f"{OCU}, 2.1.3"), (OC, T_ANTE, f"{OCU}, 2.1.3"), (OC, T_QUIPU, f"{OCU}, 2.1.3")])

item("conocimiento", "K150", "F75", "DIS-DATOS", 1, "Alfabetización en TIC como tarea transversal",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), la alfabetización en TIC en la escuela es una tarea",
     [("propia del área de Tecnología e Informática, que la ofrece como su objeto central de formación.",
       "Es incorrecta. El documento aclara que, si bien es necesario saber de TIC, no es el objeto de la formación que ofrece el área. El objeto de estudio del área son la tecnología y la informática; las TIC son recurso didáctico."),
      ("transversal y obligatoria para todas las áreas, y no exclusiva del área de Tecnología e Informática.",
       "Es correcta. Las Orientaciones dicen que la alfabetización en TIC es una tarea transversal y obligatoria para todas las áreas escolares, y que no es exclusiva ni excluyente del área de Tecnología e Informática."),
      ("opcional para cada área, que la incluye en su plan de estudios solo si cuenta con equipos.",
       "Es incorrecta. El documento no la presenta como opcional ni la condiciona a la dotación: la llama tarea obligatoria para todas las áreas. Además, recuerda que las TIC incluyen tecnologías análogas, no solo computadores.")],
     "B",
     "Las Orientaciones Curriculares reconocen que las TIC favorecen competencias necesarias para desenvolverse en los ámbitos personal, social y laboral, y que por eso es necesaria su alfabetización en la escuela. Pero aclaran que es una tarea transversal y obligatoria para todas las áreas escolares, no exclusiva ni excluyente del área de Tecnología e Informática, y que saber de TIC no es el objeto de formación del área. El objeto de estudio del área son la tecnología y la informática; las TIC se reconocen como recurso didáctico y herramienta de apoyo para la gestión escolar. En la CNSC, desconfíe de las opciones que convierten el área en la clase de manejo de TIC.",
     f"{OCU}, 2.1.3 y 2.2",
     "Alfabetización TIC: transversal y obligatoria para todas las áreas; no es el objeto del área de T&I.",
     [(OC, T_TRANS, f"{OCU}, 2.1.3"), (OC, T_OBJ, f"{OCU}, 2.2")])

# ======================= DIS-CTS · L038 =======================
caso("C845", "¿Inteligencia artificial en Yopal?",
     "En la entrega de informes de grado décimo, un padre de familia le pregunta a la docente de Tecnología por qué la unidad del periodo trató sobre inteligencia artificial y analítica de datos, «si en Yopal esos trabajos casi no existen y aquí lo que hay es campo y petróleo». La docente quiere responderle con lo que dicen las Orientaciones Curriculares del MEN.")
item("caso", "Q974", "C845", "DIS-CTS", 2, "Sentido formativo del estudio de la Revolución 4.0",
     f"Según las {OCU}, la respuesta más fiel al documento es que",
     [("la Revolución 4.0 exige preparar a los ciudadanos para trabajos que aún ni siquiera se conocen.",
       "Es correcta. Las Orientaciones dicen que esta disrupción debe preparar a los ciudadanos para trabajos que aún ni siquiera se conocen. Por eso el área estudia la inteligencia artificial y la analítica de datos aunque esos empleos no existan hoy en la región."),
      ("los estudiantes tendrán que migrar a las ciudades grandes, donde sí existen empleos digitales.",
       "Es incorrecta. El documento no plantea la migración como propósito. Al contrario, espera que lo aprendido sirva para el desarrollo de la vida diaria de los estudiantes, el de sus regiones y el país, reduciendo la desigualdad entre lo rural y lo urbano."),
      ("la inteligencia artificial reemplazará pronto las tecnologías del campo y del petróleo en la región.",
       "Es incorrecta. Las Orientaciones aclaran que las tecnologías que conocemos no desaparecerán así no más: se espera que los sistemas actuales se enriquezcan con automatización, inteligencia artificial y analítica de datos, no que sean reemplazados.")],
     "A",
     "Las Orientaciones Curriculares (MEN, 2022) explican que la Revolución 4.0 y la anunciada revolución 5.0 traerán cambios que exigen nuevas competencias: esta disrupción debe preparar a los ciudadanos para trabajos que aún ni siquiera se conocen. El documento también aclara que las tecnologías actuales no desaparecen, sino que se enriquecen con automatización digital, inteligencia artificial y analítica de datos; por eso el distractor del reemplazo es falso, y el de la migración contradice el propósito de aportar al desarrollo de las regiones. En la CNSC, cuando le pregunten por qué enseñar tecnologías emergentes, la respuesta del documento mira al futuro y al territorio, no a la sustitución ni al desarraigo.",
     f"{OCU}, 1.3. Contexto de la actualización",
     "Revolución 4.0: preparar para trabajos que aún no se conocen; las tecnologías actuales se enriquecen, no desaparecen.",
     [(OC, T_DISR, f"{OCU}, 1.3"), (OC, T_NODES, f"{OCU}, 1.3")])

caso("C846", "Una unidad sobre internet de las cosas",
     "Una docente de grado once planea una unidad sobre internet de las cosas. En la reunión de área, tres colegas le proponen objetivos distintos para la unidad y ella debe escoger el que mejor corresponde a lo que las Orientaciones Curriculares le piden al área frente a la cuarta revolución industrial.")
item("caso", "Q975", "C846", "DIS-CTS", 3, "Anticipar usos, efectos y desarrollos de la cuarta revolución industrial",
     f"Según las {OCU}, el objetivo más adecuado para la unidad es que los estudiantes",
     [("dominen el manejo de los dispositivos de internet de las cosas más vendidos para usarlos en casa.",
       "Es incorrecta. Saber usar los dispositivos tiene valor, pero se queda en el uso instrumental que el documento espera superar. No incluye anticipar efectos ni desarrollos, que es lo que el área debe atender frente a la cuarta revolución industrial."),
      ("anticipen usos, efectos y desarrollos del internet de las cosas en su vida diaria y en la región.",
       "Es correcta. Las Orientaciones dicen que el área de T&I es la llamada a atender esta emergencia, por ejemplo, anticipando usos, efectos y desarrollos de la cuarta revolución industrial, entre cuyas manifestaciones nombra el internet de las cosas."),
      ("identifiquen los riesgos de seguridad del internet de las cosas para evitar instalarlo en su casa.",
       "Es incorrecta. Analizar riesgos es parte de anticipar efectos, pero el objetivo termina en evitar la tecnología. El documento busca que los estudiantes aprovechen los beneficios con criterio, no que renuncien a ella; por eso esta opción solo cubre una parte.")],
     "B",
     "Las Orientaciones Curriculares (MEN, 2022) afirman que el área de Tecnología e Informática es la llamada a atender la emergencia de la cuarta revolución industrial, por ejemplo, anticipando usos, efectos y desarrollos de manifestaciones como el internet de las cosas, la inteligencia artificial o el Big Data. La opción correcta incluye los tres elementos. Los distractores son tentadores porque cada uno toma una parte: el manejo de dispositivos se queda en el uso instrumental, y el análisis de riesgos termina en evitar la tecnología, cuando el documento busca aprovechar sus beneficios con criterio. En la CNSC, prefiera la opción que mira la tecnología de forma completa: usos, efectos y desarrollos.",
     f"{OCU}, 1.3. Contexto de la actualización",
     "Frente a la 4RI, el área anticipa usos, efectos y desarrollos; ni solo manejo, ni solo riesgos.",
     [(OC, T_4RI, f"{OCU}, 1.3")])

# ======================= DIS-INNOV · L041 =======================
caso("C847", "¿Qué es tecnología?",
     "Al iniciar el año en grado séptimo, la docente pide a los estudiantes que definan «tecnología». La mayoría escribe que son «los aparatos electrónicos modernos, como celulares y computadores». La docente quiere construir con ellos una definición fiel a las Orientaciones Curriculares del MEN.")
item("caso", "Q976", "C847", "DIS-INNOV", 2, "Concepto de tecnología según las Orientaciones Curriculares",
     f"La definición que corresponde a las {OCU} es que la tecnología es",
     [("el conjunto de artefactos y aparatos que la humanidad ha fabricado a lo largo de toda su historia.",
       "Es incorrecta. Amplía la idea de los estudiantes a todos los artefactos, pero sigue confundiendo la tecnología con sus productos. El documento la define como un cuerpo de conocimientos que se materializa en sistemas para resolver problemas."),
      ("la aplicación práctica de los descubrimientos de la ciencia para fabricar productos útiles.",
       "Es incorrecta. Es una idea muy difundida que reduce la tecnología a ciencia aplicada. Las Orientaciones la definen como un cuerpo de conocimientos propio, de naturaleza fáctica y lógica, que se materializa mediante el diseño y la elaboración de sistemas."),
      ("un cuerpo de conocimientos que, mediante el diseño de sistemas, busca soluciones para la vida.",
       "Es correcta. Las Orientaciones dicen que la tecnología representa un cuerpo de conocimientos, de naturaleza fáctica y lógica, que a través del diseño, planeación y elaboración de sistemas busca soluciones que mejoran la calidad de vida.")],
     "C",
     "Las Orientaciones Curriculares (MEN, 2022) definen la tecnología como un cuerpo de conocimientos, de naturaleza fáctica y lógica, que a través del diseño, planeación y elaboración de sistemas materializa la actividad cognitiva de una persona o comunidad en procura de soluciones que mejoran la calidad de vida de las personas y de otras especies. Los artefactos son materializaciones de ese conocimiento, no la tecnología misma. Los distractores representan las dos confusiones más comunes: tecnología igual a aparatos y tecnología igual a ciencia aplicada. En la CNSC, cuando le pidan definir tecnología, busque las palabras «conocimiento», «diseño» y «solución», no «aparatos».",
     f"{OCU}, 2.1.1. ¿Qué es tecnología?",
     "Tecnología = cuerpo de conocimientos que diseña sistemas para resolver problemas; no son los aparatos.",
     [(OC, T_TEC, f"{OCU}, 2.1.1")])

# ======================= DIS-DIDAC · L041 =======================
caso("C848", "La informática en la vida del barrio",
     "En grado sexto, la docente de Tecnología quiere que los estudiantes comprendan cómo la informática ha cambiado actividades como el comercio, el trabajo y la salud en su entorno. Tiene tres semanas y piensa en tres estrategias posibles.")
item("caso", "Q977", "C848", "DIS-DIDAC", 2, "La escuela y la familia en el estudio de las manifestaciones tecnológicas",
     f"Según el lugar que las {OCU} dan a la escuela y a la familia en el estudio de estas manifestaciones, la estrategia más coherente es que los estudiantes",
     [("entrevisten a sus familias sobre cómo la informática cambió su oficio y analicen los relatos en clase.",
       "Es correcta. Las Orientaciones sitúan el estudio de las manifestaciones tecnológicas, sus productos e impactos en la escuela, como escenario cultural, y en la familia, como agente potencializador. Las entrevistas llevan el tema a la familia y el análisis lo trae a la escuela."),
      ("escuchen una exposición de la docente con ejemplos de cómo la informática cambió esas actividades.",
       "Es incorrecta. La exposición puede ofrecer buenos ejemplos, pero deja a los estudiantes como receptores y no vincula a la familia, que el documento reconoce como agente potencializador del estudio de las manifestaciones tecnológicas."),
      ("busquen en internet casos de cómo la informática cambió esas actividades y los presenten en diapositivas.",
       "Es incorrecta. La consulta en internet es útil, pero ubica el estudio en ejemplos lejanos y deja por fuera a la familia y el entorno. Sería adecuada como complemento, no como la estrategia que responde al enfoque del documento.")],
     "A",
     "Las Orientaciones Curriculares (MEN, 2022) reconocen que el impacto de la informática en actividades como la educación, el comercio, el trabajo y la salud es innegable, y sitúan su estudio en la escuela, como escenario cultural, y en la familia, como agente potencializador. Por eso la estrategia de entrevistar a las familias y analizar los relatos en clase es la más coherente: vincula el entorno cercano con la reflexión escolar. La exposición y la consulta en internet son estrategias válidas en otros momentos, pero no responden a lo que pide el enunciado. En la CNSC, si el enunciado menciona a la familia o al contexto, la opción correcta suele involucrarlos directamente.",
     f"{OCU}, 2.1. Saber y conocimiento tecnológico en la escuela",
     "La escuela es escenario cultural y la familia agente potencializador del estudio de la tecnología.",
     [(OC, T_ESC, f"{OCU}, 2.1"), (OC, T_INFIMP, f"{OCU}, 2.1")])

# ======================= DIS-SIST · L046 =======================
caso("C849", "La bicicleta desarmada",
     "En grado séptimo, los estudiantes desarman una bicicleta en el aula taller. Observan que, al pedalear, la fuerza de las piernas pasa por los pedales, el plato, la cadena y el piñón hasta llegar a la rueda trasera. La docente les pide clasificar ese sistema según las Orientaciones Curriculares.")
item("caso", "Q978", "C849", "DIS-SIST", 1, "Tipos de sistemas en las manifestaciones tecnológicas",
     f"Según la clasificación de sistemas de las {OCU}, el conjunto de pedales, plato, cadena y piñón es un sistema de",
     [("control eléctrico, electrónico, hidráulico o neumático, porque regula el movimiento de la rueda.",
       "Es incorrecta. Los sistemas de control regulan un proceso mediante energía eléctrica, electrónica, hidráulica o neumática. El conjunto de pedales, cadena y piñón no regula nada con esas energías: transmite la fuerza de las piernas hasta la rueda."),
      ("comunicación e información, porque lleva la señal del pedaleo desde el ciclista hasta la rueda.",
       "Es incorrecta. Los sistemas de comunicación e información, según el documento, son las bases de datos, las redes, los servidores y los periféricos. La cadena no transmite información ni señales, sino fuerza mecánica entre el plato y el piñón."),
      ("mecanismos, porque transmite la fuerza y la potencia del pedaleo desde el plato hasta la rueda.",
       "Es correcta. Las Orientaciones nombran los mecanismos como sistemas para la transmisión de fuerza y potencia. Pedales, plato, cadena y piñón llevan la fuerza de las piernas hasta la rueda trasera, que es exactamente esa función.")],
     "C",
     "Las Orientaciones Curriculares (MEN, 2022) explican que las manifestaciones tecnológicas obligan al estudio y empleo de distintos sistemas: mecanismos, para la transmisión de fuerza y potencia; de control eléctrico, electrónico, hidráulico o neumático; de comunicación e información, como bases de datos y redes; cibernéticos; y biotecnológicos. El conjunto de pedales, plato, cadena y piñón de la bicicleta transmite la fuerza de las piernas hasta la rueda, así que es un mecanismo. Los distractores usan palabras que suenan bien («regula», «señal»), pero describen otros tipos de sistema. En la prueba, pregúntese qué hace el sistema: si transmite fuerza, es un mecanismo; si regula, es de control.",
     f"{OCU}, 2.1.1. ¿Qué es tecnología?",
     "Mecanismos = transmiten fuerza y potencia; sistemas de control = regulan con energía eléctrica, hidráulica o neumática.",
     [(OC, T_MEC, f"{OCU}, 2.1.1")])

# ======================= DIS-DATOS · L046 y L048 =======================
caso("C850", "Dos grupos, una hoja de cálculo",
     "En grado noveno, dos grupos trabajan con la hoja de cálculo que usa la cooperativa lechera de la vereda. El grupo 1 explica en una cartelera para qué sirve la hoja en la contabilidad de la cooperativa y cómo se registra una venta. El grupo 2 analiza cómo están organizados los datos, qué hacen las fórmulas y qué equipo se necesita para correr el archivo, y con eso propone una plantilla mejorada que evita errores de digitación.")
item("caso", "Q979", "C850", "DIS-DATOS", 3, "Distinguir el saber informático del conocimiento informático",
     f"Según las {OCU}, el trabajo que corresponde al conocimiento informático es el del",
     [("grupo 2, porque reflexiona sobre la base de la hoja de cálculo para generar un producto mejorado.",
       "Es correcta. Las Orientaciones dicen que el conocimiento informático surge de la reflexión sistémica sobre los productos informáticos para desentrañar su base (software, hardware, usos) con el fin de generar nuevos y mejorados productos. Es lo que hace el grupo 2."),
      ("grupo 1, porque explica para qué sirve la hoja de cálculo y cómo se usa en una tarea real.",
       "Es incorrecta. Explicar para qué sirve una hoja de cálculo en contabilidad y cómo se usa es, según el documento, saber informático: una enunciación de usos prácticos sin una explicación profunda de sus razones. Es valioso, pero no es conocimiento informático."),
      ("grupo 1 y del grupo 2 por igual, porque los dos usan un producto informático en el contexto real de la vereda.",
       "Es incorrecta. Ambos grupos usan la hoja de cálculo, pero el documento distingue dos niveles: el saber informático enuncia usos prácticos y el conocimiento informático reflexiona sobre la base del producto para mejorarlo. Solo el grupo 2 llega a este segundo nivel.")],
     "A",
     "Las Orientaciones Curriculares (MEN, 2022) distinguen dos niveles. El saber informático es una enunciación sobre los usos prácticos de los dispositivos sin una explicación profunda de sus razones; el documento da como ejemplo señalar para qué sirve una hoja de cálculo en contabilidad. El conocimiento informático surge de la reflexión sistémica sobre los productos informáticos para desentrañar su base (software, hardware, usos, aplicaciones) y generar productos nuevos y mejorados. El grupo 1 llega al saber; el grupo 2, al conocimiento. El distractor «por igual» es tentador porque ambos trabajan en contexto real, pero el criterio es la profundidad de la reflexión. En la CNSC: saber = para qué y cómo se usa; conocimiento = por qué funciona y cómo mejorarlo.",
     f"{OCU}, 2.1.2. ¿Qué es la informática?",
     "Saber informático: usos prácticos. Conocimiento informático: reflexión sobre la base del producto para mejorarlo.",
     [(OC, T_CONINF, f"{OCU}, 2.1.2"), (OC, T_SABINF, f"{OCU}, 2.1.2")])

caso("C851", "Un formulario que no era para eso",
     "En grado noveno, los estudiantes notan que el préstamo de las tabletas del colegio se anota en un cuaderno que se pierde con frecuencia. Con una herramienta de formularios en línea, pensada para encuestas, construyen un sistema de préstamo: el formulario registra quién se lleva cada tableta y una hoja de cálculo vinculada muestra cuáles faltan por devolver. La docente debe escribir en su planeación qué capacidad desarrolla esta actividad.")
item("caso", "Q980", "C851", "DIS-DATOS", 2, "Capacidades que habilita el conocimiento informático",
     f"Según las {OCU}, la capacidad que mejor describe la actividad es",
     [("usar las TIC como herramienta de apoyo para la gestión escolar, en este caso el préstamo de tabletas.",
       "Es incorrecta. Es cierto que el sistema apoya la gestión escolar, pero eso describe el uso de las TIC como recurso. Lo que hacen los estudiantes va más allá: toman una herramienta pensada para encuestas y la adaptan a una tarea distinta, lo que el documento atribuye al conocimiento informático."),
      ("seguir correctamente las instrucciones del fabricante para crear formularios y hojas de cálculo.",
       "Es incorrecta. Seguir instrucciones es un uso instrumental de la herramienta. Los estudiantes no se limitaron a hacer lo que el fabricante previó: usaron el formulario para una tarea para la que no estaba pensado, que es lo que el documento destaca."),
      ("adaptar un producto digital a una tarea para la que no estaba pensado y generar una aplicación nueva.",
       "Es correcta. Las Orientaciones dicen que el conocimiento informático nos habilita para adoptar un producto digital sobre otro, adaptarlo a tareas para las que no estaba pensado y generar nuevas aplicaciones. El formulario de encuestas se convirtió en un sistema de préstamo.")],
     "C",
     "Las Orientaciones Curriculares (MEN, 2022) explican que el conocimiento informático nos habilita para adoptar un producto digital sobre otro, adaptarlo a tareas para las que no estaba pensado y generar nuevas aplicaciones informáticas, además de evaluar sus usos e impactos con criterios claros sobre sus límites y beneficios. En el caso, la herramienta estaba pensada para encuestas y los estudiantes la convirtieron en un sistema de préstamo: esa es la palabra clave del enunciado. El distractor de la gestión escolar es tentador porque el resultado sí apoya la gestión, pero describe el uso de las TIC como recurso, no la capacidad que desarrollan los estudiantes. En la CNSC, fíjese en qué hace el estudiante, no solo en para qué sirve el producto.",
     f"{OCU}, 2.1.2. ¿Qué es la informática?",
     "Conocimiento informático: adoptar, adaptar a tareas no previstas y generar nuevas aplicaciones.",
     [(OC, T_ADAP, f"{OCU}, 2.1.2")])

# ======================= DIS-INNOV · L048 =======================
caso("C852", "Riego automático para la huerta",
     "En un colegio rural de Yopal, los estudiantes de grado décimo construyen un prototipo de riego automático para la huerta escolar: un sensor mide la humedad del suelo y un microcontrolador programado abre la válvula cuando la tierra está seca. En la feria de la ciencia, un jurado pregunta cómo se relaciona el proyecto con lo que proponen las Orientaciones Curriculares del MEN.")
item("caso", "Q981", "C852", "DIS-INNOV", 3, "Aplicaciones del conocimiento informático en la cuarta revolución industrial",
     f"Según las {OCU}, la respuesta más precisa es que el prototipo es",
     [("una manifestación tecnológica del sector agropecuario, que se estudia desde la hidráulica y no desde la informática.",
       "Es incorrecta. El agro sí es una manifestación tecnológica que el área estudia, y la válvula es hidráulica. Pero el prototipo usa un sensor y un microcontrolador programado: la automatización del riego es, según el documento, una aplicación del conocimiento informático."),
      ("un ejemplo del uso de las TIC como recurso didáctico para enseñar ciencias naturales en la huerta.",
       "Es incorrecta. Las TIC como recurso didáctico apoyan la enseñanza de otras áreas. Aquí los estudiantes no usan una TIC para aprender ciencias, sino que diseñan y programan un sistema automatizado, que el documento ubica como aplicación del conocimiento informático."),
      ("una aplicación del saber y el conocimiento informático asociada a la cuarta revolución industrial.",
       "Es correcta. Las Orientaciones dicen que la automatización de sistemas de cultivo, riego y cosecha, entre otras, representa avances y aplicaciones del saber y el conocimiento informático asociadas a la cuarta revolución industrial. El prototipo automatiza el riego con un sensor y un programa.")],
     "C",
     "Las Orientaciones Curriculares (MEN, 2022) enumeran avances asociados a la cuarta revolución industrial, como el internet de las cosas, la robótica, la analítica de datos y la automatización de sistemas de cultivo, riego y cosecha, y los presentan como aplicaciones del saber y el conocimiento informático. El prototipo de la huerta usa un sensor y un microcontrolador programado para automatizar el riego, así que encaja en esa descripción. El primer distractor es muy cercano porque el agro sí es una manifestación tecnológica y la válvula es hidráulica, pero olvida la automatización programada. En la CNSC, cuando haya dos opciones verdaderas en parte, elija la que explica el rasgo central del caso.",
     f"{OCU}, 2.1.2. ¿Qué es la informática?",
     "Automatizar cultivo, riego y cosecha = aplicación del conocimiento informático asociada a la 4RI.",
     [(OC, T_AGRO, f"{OCU}, 2.1.2")])

# ======================= PED-INCL · L049 =======================
caso("C853", "El PIAR que nadie leyó",
     "Una docente de Tecnología de grado octavo planea el proyecto del periodo: diseñar una lámpara con materiales reciclados. En el grupo hay un estudiante con discapacidad que tiene PIAR. Cuando la coordinadora le pregunta cómo incluyó los ajustes del PIAR, la docente responde que no lo ha leído porque «eso lo maneja la docente de apoyo».")
item("caso", "Q982", "C853", "PED-INCL", 2, "Articulación del PIAR con la planeación de aula",
     "Según el Decreto 1421 de 2017, compilado en el Decreto 1075 de 2015, lo que corresponde es",
     [("dejar el PIAR en manos de la docente de apoyo y del orientador, que son quienes lo elaboran y aplican.",
       "Es incorrecta. El decreto dice que los docentes, el orientador o los directivos, según la organización escolar, elaboran los PIAR; no los deja solo a la docente de apoyo. Además, la institución debe garantizar su articulación con la planeación de aula."),
      ("articular los ajustes del PIAR con la planeación del proyecto de la lámpara para todo el grupo.",
       "Es correcta. El decreto obliga al establecimiento a garantizar la articulación de los PIAR con la planeación de aula y el Plan de Mejoramiento Institucional. La docente debe incorporar los ajustes del estudiante dentro del proyecto que trabaja todo el grupo."),
      ("diseñar para el estudiante un proyecto distinto y más sencillo, que realice aparte del grupo.",
       "Es incorrecta. Un proyecto paralelo y aparte aísla al estudiante y no articula el PIAR con la planeación de aula. Los ajustes deben permitirle participar en el mismo proyecto que sus compañeros, con los apoyos que necesita.")],
     "B",
     "El Decreto 1421 de 2017 establece responsabilidades de los establecimientos educativos: proveer las condiciones para que los docentes, el orientador o los directivos docentes, según la organización escolar, elaboren los PIAR, y garantizar la articulación de los PIAR con la planeación de aula y el Plan de Mejoramiento Institucional. Por eso la docente de aula no puede delegar el PIAR por completo: debe llevar sus ajustes al proyecto de la lámpara. El distractor de la docente de apoyo es tentador porque esa figura sí acompaña, pero no reemplaza al docente de aula. En la CNSC, ante un estudiante con PIAR, la respuesta correcta lo mantiene en la clase común con ajustes, no en un plan aparte.",
     DEC,
     "PIAR: lo elaboran docentes, orientador o directivos y se articula con la planeación de aula.",
     [(D1421, T_PIAR6, DEC + ", num. 6"), (D1421, T_PIAR5, DEC + ", num. 5")])

caso("C854", "La nota de Samuel",
     "En el consejo académico, el coordinador propone que las calificaciones de Samuel, estudiante con discapacidad de grado noveno, las defina únicamente la docente de apoyo con una escala especial que no aparece en el sistema institucional de evaluación. Otra docente responde que lo justo es evaluarlo exactamente igual que a los demás, sin ningún cambio.")
item("caso", "Q983", "C854", "PED-INCL", 3, "Seguimiento a los aprendizajes de estudiantes con discapacidad",
     "Según el Decreto 1421 de 2017, compilado en el Decreto 1075 de 2015, la posición correcta es",
     [("que la docente de apoyo defina las notas con su escala, porque conoce mejor las necesidades de Samuel.",
       "Es incorrecta. La docente de apoyo participa en el seguimiento, pero el decreto no le entrega sola esa tarea ni permite una escala fuera del sistema institucional de evaluación. El seguimiento se hace según el SIEE y con varios actores."),
      ("hacer el seguimiento según el sistema institucional de evaluación, con docentes de aula, de apoyo y directivos.",
       "Es correcta. El decreto ordena hacer seguimiento a los aprendizajes de los estudiantes con discapacidad de acuerdo con el sistema institucional de evaluación, con la participación de los docentes de aula, docentes de apoyo y directivos docentes."),
      ("aplicar a Samuel el mismo sistema institucional de evaluación sin cambios, para no darle un trato distinto.",
       "Es incorrecta. Acierta en usar el sistema institucional, pero olvida que el decreto ordena revisarlo con enfoque de educación inclusiva y diseño universal de los aprendizajes. Evaluar sin ningún ajuste puede mantener las barreras que el PIAR busca eliminar.")],
     "B",
     "El Decreto 1421 de 2017 ordena a los establecimientos hacer seguimiento al desarrollo y los aprendizajes de los estudiantes con discapacidad de acuerdo con su sistema institucional de evaluación de los aprendizajes, con la participación de los docentes de aula, docentes de apoyo y directivos docentes. También ordena revisar ese sistema con enfoque de educación inclusiva y diseño universal de los aprendizajes. Las dos posiciones del caso fallan por extremos: una saca la evaluación del SIEE y la deja a una sola persona; la otra usa el SIEE pero niega cualquier ajuste. En la CNSC, la respuesta correcta suele combinar la norma institucional con la participación de varios actores y el enfoque inclusivo.",
     DEC,
     "Seguimiento según el SIEE, con docentes de aula, de apoyo y directivos; SIEE revisado con enfoque inclusivo.",
     [(D1421, T_SEG8, DEC + ", num. 8"), (D1421, T_SIEE11, DEC + ", num. 11")])

caso("C855", "Laura no ve el tablero",
     "En las primeras semanas de grado sexto, la docente de Tecnología observa que Laura se acerca mucho a la pantalla, copia con errores lo que se proyecta y se queja de dolor de cabeza en las prácticas con computador. Laura no tiene ningún diagnóstico y no aparece en el registro de estudiantes con discapacidad.")
item("caso", "Q984", "C855", "PED-INCL", 3, "Signos de alerta y ajustes sin diagnóstico",
     "Según el Decreto 1421 de 2017, compilado en el Decreto 1075 de 2015, la actuación más adecuada de la docente es",
     [("esperar a que la familia traiga un diagnóstico médico, porque sin él no puede hacer ajustes en la clase.",
       "Es incorrecta. El decreto dice que los ajustes razonables no dependen de un diagnóstico médico de deficiencia, sino de las barreras que se presentan. Esperar el diagnóstico deja a Laura con las barreras durante semanas sin ninguna respuesta pedagógica."),
      ("reportarla en el Simat como estudiante con discapacidad, para que la institución active los apoyos.",
       "Es incorrecta. El reporte en el Simat se hace en la matrícula, el retiro o el traslado de estudiantes con discapacidad; no es el paso que le corresponde a la docente ante unos signos observados en clase. Primero se contribuye a identificar los signos de alerta."),
      ("registrar los signos observados, comunicarlos a la familia y a orientación, y ajustar la clase según las barreras.",
       "Es correcta. El decreto pide contribuir a la identificación de signos de alerta en el desarrollo o una posible situación de discapacidad, y aclara que los ajustes razonables no dependen de un diagnóstico médico, sino de las barreras que se presenten.")],
     "C",
     "El Decreto 1421 de 2017 asigna a los establecimientos la responsabilidad de contribuir a la identificación de signos de alerta en el desarrollo o una posible situación de discapacidad. También aclara que los ajustes razonables no dependen de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que impidan el goce del derecho a la educación. Por eso la docente debe registrar lo que observa, comunicarlo y, mientras tanto, ajustar la clase (por ejemplo, ubicación cercana o material ampliado). El distractor del Simat es tentador porque suena institucional, pero ese reporte corresponde a la matrícula de estudiantes con discapacidad. En la CNSC, ante barreras evidentes, la respuesta no espera un diagnóstico.",
     DEC,
     "Signos de alerta: identificarlos y comunicarlos; los ajustes razonables no esperan un diagnóstico.",
     [(D1421, T_SIGNOS, DEC + ", num. 1"), (D1421, T_AJD, "Decreto 1075 de 2015, art. 2.3.3.5.1.4, num. 4 (Decreto 1421 de 2017)")])

caso("C856", "Solo nos llaman para quejas",
     "Los padres de Andrés, estudiante con discapacidad de grado séptimo, le dicen a la docente de Tecnología que el colegio solo los llama cuando hay un problema de comportamiento y que no saben cómo va su hijo ni qué apoyos recibe en clase. Piden que eso cambie.")
item("caso", "Q985", "C856", "PED-INCL", 2, "Comunicación con las familias en la educación inclusiva",
     "Según el Decreto 1421 de 2017, compilado en el Decreto 1075 de 2015, la respuesta más adecuada es",
     [("acordar con la familia encuentros periódicos para revisar avances y apoyos, y mantener ese diálogo.",
       "Es correcta. El decreto ordena establecer una conversación permanente, dinámica y constructiva con las familias o acudientes del estudiante con discapacidad, para fortalecer el proceso de educación inclusiva. Los encuentros periódicos convierten la queja en un canal estable."),
      ("informar a la familia en las reuniones de entrega de boletines, igual que a las demás familias del curso.",
       "Es incorrecta. Las reuniones de boletines son necesarias, pero son esporádicas y generales. El decreto pide una conversación permanente, dinámica y constructiva con la familia del estudiante con discapacidad, que va más allá del calendario común."),
      ("remitir a la familia a orientación escolar, para que esa dependencia maneje toda la comunicación.",
       "Es incorrecta. Orientación puede apoyar, pero concentrar allí toda la comunicación aleja a la familia de los docentes que trabajan a diario con Andrés. El decreto pide una conversación constructiva para fortalecer la inclusión, no delegarla en una sola oficina.")],
     "A",
     "El Decreto 1421 de 2017 incluye entre las responsabilidades de los establecimientos establecer una conversación permanente, dinámica y constructiva con las familias o acudientes del estudiante con discapacidad, para fortalecer el proceso de educación inclusiva. La queja de los padres muestra lo contrario: comunicación ocasional y solo para problemas. Los encuentros periódicos para revisar avances y apoyos responden a las tres palabras de la norma. Los distractores no son malas prácticas en sí, pero se quedan cortos: la reunión de boletines es esporádica y remitir todo a orientación delega la relación. En la CNSC, cuando aparezca la familia en un caso de inclusión, busque la opción de diálogo continuo con el docente.",
     DEC,
     "Familias de estudiantes con discapacidad: conversación permanente, dinámica y constructiva.",
     [(D1421, T_FAM9, DEC + ", num. 9")])

# ======================= NOR-CONV-RUTA · Decreto 1965 =======================
caso("C857", "Cada año, el mismo torneo",
     "El comité escolar de convivencia revisa sus actas y encuentra que, durante el torneo deportivo intercursos de cada año, aumentan las burlas y los insultos en los grupos de chat de los cursos, y algunas discusiones han terminado en empujones. Faltan dos meses para el próximo torneo y el comité quiere actuar desde el componente de prevención de la Ruta de Atención Integral.")
item("caso", "Q986", "C857", "NOR-CONV-RUTA", 3, "Acciones del componente de prevención de la Ruta de Atención Integral",
     "Según el artículo 37 del Decreto 1965 de 2013, la acción que corresponde a ese componente es",
     [("aplicar el protocolo de situaciones tipo II a cada caso de insultos o empujones que se reporte en el torneo.",
       "Es incorrecta. Aplicar los protocolos internos ante situaciones ya ocurridas es una acción del componente de atención, según el artículo 38. Es necesaria si se presentan casos, pero el comité quiere actuar antes, desde la prevención."),
      ("registrar los casos del torneo en el Sistema de Información Unificado y hacer seguimiento a cada uno.",
       "Es incorrecta. El registro y seguimiento de situaciones en el Sistema de Información Unificado corresponde al componente de seguimiento, según el artículo 47. No interviene antes de que ocurran las situaciones, que es lo que busca el comité."),
      ("identificar los riesgos a partir del clima escolar del torneo y diseñar protocolos para atender a tiempo.",
       "Es correcta. El artículo 37 incluye entre las acciones de prevención la identificación de los riesgos de las situaciones más comunes a partir de las particularidades del clima escolar y el diseño de protocolos para su atención oportuna.")],
     "C",
     "El artículo 37 del Decreto 1965 de 2013 define las acciones de prevención como las que buscan intervenir oportunamente en comportamientos que podrían afectar los derechos, para evitar que se vuelvan patrones de interacción. Incluye identificar los riesgos de las situaciones más comunes a partir del clima escolar, fortalecer acciones de mitigación y diseñar protocolos de atención oportuna. El comité detectó un patrón que se repite cada año y tiene tiempo antes del torneo: eso es prevención. Los distractores son acciones correctas, pero de otros componentes: aplicar protocolos es atención y registrar en el sistema es seguimiento. En la CNSC, ubique el momento: antes es prevención; durante, atención; después, seguimiento.",
     "Decreto 1965 de 2013, arts. 37, 38 y 47",
     "Prevención: identificar riesgos del clima escolar y diseñar protocolos antes de que ocurran las situaciones.",
     [(D1965, T_PREV, "Decreto 1965 de 2013, art. 37"), (D1965, T_PREV1, "Decreto 1965 de 2013, art. 37, num. 1"),
      (D1965, T_PREV3, "Decreto 1965 de 2013, art. 37, num. 3")])

# ======================= NOR-SIST · Decreto 1965 =======================
caso("C858", "¿Todo va al sistema?",
     "Un docente nuevo, integrante del comité escolar de convivencia, cree que el componente de seguimiento de la Ruta de Atención Integral obliga a registrar en el Sistema de Información Unificado de Convivencia Escolar cada conflicto del aula, incluso una discusión entre dos estudiantes que se resolvió con diálogo en la misma clase. Pide al comité que se lo aclaren.")
item("caso", "Q987", "C858", "NOR-SIST", 2, "Componente de seguimiento y Sistema de Información Unificado",
     "Según el artículo 47 del Decreto 1965 de 2013, la aclaración correcta es que el componente de seguimiento",
     [("exige registrar en el sistema todas las situaciones, incluidas las de tipo I, para tener datos completos.",
       "Es incorrecta. El artículo 47 centra el registro y seguimiento en el sistema en las situaciones de tipo II y III, no en todas. Una discusión resuelta con diálogo en clase se atiende con el protocolo de tipo I, sin que el decreto exija subirla al sistema."),
      ("se centra en registrar y seguir en el sistema las situaciones de tipo II y III que trata el artículo 40.",
       "Es correcta. El artículo 47 dice que el componente de seguimiento se centrará en el registro y seguimiento de las situaciones de tipo II y III a través del Sistema de Información Unificado de Convivencia Escolar."),
      ("lo realiza el comité municipal de convivencia, que registra en el sistema los casos que le remiten.",
       "Es incorrecta. El artículo 47 también asigna a los comités escolares de convivencia el seguimiento y evaluación de las acciones de promoción, prevención y atención. El seguimiento no es una tarea exclusiva del comité municipal.")],
     "B",
     "El artículo 47 del Decreto 1965 de 2013 dice que el componente de seguimiento se centrará en el registro y seguimiento de las situaciones de tipo II y III a través del Sistema de Información Unificado de Convivencia Escolar. Además, los comités escolares de convivencia hacen seguimiento y evaluación de las acciones de promoción, prevención y atención. Por eso el docente nuevo exagera: una discusión resuelta con diálogo es tipo I y se maneja con su protocolo. El tercer distractor confunde los niveles del sistema al dar el seguimiento solo al comité municipal. En la CNSC, recuerde la pareja: Sistema de Información Unificado, situaciones tipo II y III.",
     "Decreto 1965 de 2013, art. 47",
     "Seguimiento: registro en el Sistema de Información Unificado de las situaciones tipo II y III.",
     [(D1965, T_SEG47, "Decreto 1965 de 2013, art. 47"), (D1965, T_SEG47B, "Decreto 1965 de 2013, art. 47")])

# ======================= LC-CRIT · L038 =======================
caso("C859", "Un fragmento de las Orientaciones Curriculares",
     "Lea este fragmento de las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022): «Por estas razones, el área de tecnología e informática actualiza sus orientaciones curriculares y principios educativos, pues las actuales, o Guía #30 como se le conoce, deja por fuera muchas de estas necesidades de formación pues fueron diseñadas en 2005 bajo un marco social donde la informática apenas comenzaba a despuntar. Así, esta actualización curricular mantendrá en foco la enseñanza y estudio de otras manifestaciones tecnológicas que son esenciales para el desarrollo de las comunidades y que están asociadas a contextos como la construcción, el campo agropecuario, la industria, la electrónica, la mecánica, la hidráulica, neumática, las telecomunicaciones, la salud, la biotecnología, entre otros; pero resaltará el destacado lugar que la informática, sus beneficios y limites nos ofrecen actualmente, así como espera superar el uso instrumental de las TIC.»")
item("caso", "Q988", "C859", "LC-CRIT", 3, "Evaluar la postura del autor frente a un documento anterior",
     "La afirmación que describe mejor la postura del texto frente a la Guía 30 es que los autores",
     [("la consideran insuficiente para las necesidades actuales y la actualizan sin abandonar otras tecnologías.",
       "Es correcta. El texto dice que la Guía 30 deja por fuera muchas necesidades de formación, pero también que la actualización mantendrá en foco otras manifestaciones tecnológicas. Es una actualización que amplía, no una ruptura total."),
      ("la reemplazan por completo para centrar el área de manera exclusiva en la informática y las TIC.",
       "Es incorrecta. El texto resalta el lugar de la informática, pero dice expresamente que mantendrá en foco otras manifestaciones como la construcción, el agro o la mecánica. Además, busca superar el uso instrumental de las TIC, no centrarse en ellas."),
      ("la consideran vigente en lo esencial y solo le añaden algunos contenidos sobre informática y TIC.",
       "Es incorrecta. Es una lectura cercana, pero suaviza la crítica del texto: los autores afirman que la Guía 30 deja por fuera muchas necesidades de formación porque se diseñó cuando la informática apenas despuntaba. No hablan de añadir contenidos a un documento vigente.")],
     "A",
     "La pregunta pide evaluar la postura del autor, no solo localizar datos. El fragmento combina una crítica y una continuidad: critica a la Guía 30 porque deja por fuera muchas necesidades de formación, ya que se diseñó cuando la informática apenas despuntaba; y a la vez anuncia que mantendrá en foco otras manifestaciones tecnológicas esenciales. Los conectores lo muestran: «pues» introduce la razón de la crítica, «así» y «pero» equilibran lo que se conserva y lo que se resalta. Los distractores exageran en sentidos opuestos: uno convierte la actualización en ruptura total y el otro reduce la crítica a un simple añadido. En lectura crítica, descarte las opciones que fuerzan el tono del texto.",
     "Lectura crítica sobre las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 1.3",
     "Postura del autor: atienda a los conectores y descarte las opciones que exageran o suavizan el tono.",
     [(OC, T_G30, f"{OCU}, 1.3"), (OC, T_G30B, f"{OCU}, 1.3")])

# ======================= RC-INT =======================
caso("C860", "Resultados de la prueba diagnóstica",
     "La docente de Tecnología aplicó una prueba diagnóstica de pensamiento computacional en los tres grupos de grado noveno. Los resultados fueron: grupo 901, 32 estudiantes, 20 aprobaron; grupo 902, 25 estudiantes, 17 aprobaron; grupo 903, 30 estudiantes, 18 aprobaron. En la reunión de área, un colega afirma que el grupo 901 tuvo el mejor desempeño porque fue el que más estudiantes aprobó.")
item("caso", "Q989", "C860", "RC-INT", 3, "Comparar proporciones en grupos de distinto tamaño",
     "A partir de los datos, la conclusión correcta es que",
     [("el grupo 901 tuvo el mejor desempeño, porque 20 aprobados es la mayor cantidad entre los tres grupos.",
       "Es incorrecta. Repite el error del colega: compara cantidades absolutas en grupos de distinto tamaño. El 901 tiene más aprobados, pero también más estudiantes; su porcentaje de aprobación es 62,5 %, menor que el 68 % del 902."),
      ("el grupo 902 tuvo la mayor proporción de aprobados, aunque el 901 tuvo más aprobados en número.",
       "Es correcta. Las proporciones son 20 de 32 (62,5 %) en el 901, 17 de 25 (68 %) en el 902 y 18 de 30 (60 %) en el 903. El 902 tiene la mayor proporción, aunque el 901 tenga más aprobados en número absoluto."),
      ("los tres grupos juntos superaron el 65 % de aprobación, aunque el grupo 903 quedó por debajo de esa cifra.",
       "Es incorrecta. En total aprobaron 55 de 87 estudiantes (20 + 17 + 18 de 32 + 25 + 30), es decir, cerca del 63,2 %. El conjunto no supera el 65 %, aunque es cierto que el 903, con 60 %, queda por debajo de esa cifra.")],
     "B",
     "Cuando los grupos tienen tamaños distintos, el desempeño se compara con proporciones, no con cantidades absolutas. El 901 aprobó 20 de 32 (62,5 %), el 902 aprobó 17 de 25 (68 %) y el 903 aprobó 18 de 30 (60 %). El 902 tiene la mayor proporción de aprobados, aunque el 901 tenga más aprobados en número. El total es 55 de 87, cerca del 63,2 %, así que la tercera opción falla en su primera parte, aunque la segunda sea cierta: basta un dato falso para descartarla. En la CNSC, ante tablas institucionales, calcule porcentajes antes de comparar y revise cada parte de las opciones compuestas.",
     "Razonamiento cuantitativo: interpretación de datos institucionales",
     "Grupos de distinto tamaño: compare porcentajes, no cantidades; revise cada parte de la opción.",
     [])

# ======================= PSI-INIC · Res. 3842 =======================
caso("C861", "Computadores olvidados",
     "La docente de Tecnología encuentra que ocho de los treinta computadores de la sala no se usan desde hace meses por fallas menores (cables sueltos, un teclado dañado, un sistema que no arranca) y que el inventario de la sala está desactualizado. Nadie tiene asignada esa tarea y el técnico de la secretaría viene una vez al año.")
item("caso", "Q990", "C861", "PSI-INIC", 2, "Iniciativa con coordinación institucional",
     "La actuación que mejor demuestra la competencia de iniciativa es",
     [("esperar la visita anual del técnico de la secretaría, porque el mantenimiento no es función docente.",
       "Es incorrecta. Es cierto que el mantenimiento técnico no es una función propia del docente, pero esperar un año deja la sala con menos equipos sin intentar ninguna solución. La iniciativa implica anticiparse y proponer, dentro de los canales institucionales."),
      ("proponer a la coordinación un plan para diagnosticar las fallas con los estudiantes y actualizar el inventario.",
       "Es correcta. La docente se anticipa al problema, propone una solución viable y la canaliza por la coordinación. Además, aprovecha la situación como oportunidad de aprendizaje: diagnosticar fallas sencillas con los estudiantes es un contenido propio del área."),
      ("reparar ella misma los equipos durante los fines de semana, sin avisar, para no generar más trámites.",
       "Es incorrecta. Muestra disposición, pero actúa por fuera de los canales institucionales: intervenir equipos del inventario sin informar puede crear problemas de responsabilidad. La iniciativa en la institución se ejerce proponiendo y coordinando, no a escondidas.")],
     "B",
     "La Resolución 3842 de 2022 incluye la iniciativa entre las competencias comportamentales del docente. En los casos de la CNSC, la iniciativa se reconoce en la opción que se anticipa a un problema, propone una solución viable y la canaliza por las instancias de la institución. El caso presenta las dos trampas típicas: la pasividad, que espera a que otro resuelva, y la acción aislada, que resuelve sin informar a nadie. La opción correcta además convierte el problema en una oportunidad de aprendizaje para los estudiantes. En la prueba, cuando vea un problema que nadie atiende, busque la respuesta que propone y coordina, no la que espera ni la que actúa a escondidas.",
     "Res. 3842 de 2022 (competencias comportamentales del docente: iniciativa)",
     "Iniciativa: anticiparse, proponer una solución y canalizarla por la institución.",
     [(R3842, T_COMP, "Resolución 3842 de 2022, competencias comportamentales")])

# ======================= CB-ETICA =======================
caso("C862", "Un error en la plataforma",
     "Al revisar las calificaciones del segundo periodo, que ya se publicaron en la plataforma del colegio, la docente de Tecnología descubre que digitó mal la nota de un estudiante: le puso 2,8 cuando había obtenido 3,8, y con eso quedó reprobando el periodo. Ni el estudiante ni su familia han reclamado.")
item("caso", "Q991", "C862", "CB-ETICA", 1, "Responsabilidad ante un error propio",
     "La actuación que corresponde a la ética profesional docente es",
     [("corregir la nota cuanto antes por el procedimiento institucional e informar al estudiante del ajuste.",
       "Es correcta. Reconocer el error propio y corregirlo por el canal institucional protege el derecho del estudiante a una evaluación justa y la confianza en el docente. Informarle evita que tome decisiones con una nota equivocada."),
      ("dejar la nota como está, porque el periodo ya se cerró y nadie ha presentado hasta ahora ningún reclamo.",
       "Es incorrecta. Que nadie reclame no hace justa una nota equivocada. El estudiante quedó reprobando por un error de la docente; mantenerlo por comodidad afecta sus derechos y la transparencia de la evaluación."),
      ("compensar el error en silencio sumándole puntos al estudiante en las notas del tercer periodo.",
       "Es incorrecta. Parece reparar el daño, pero mezcla periodos, oculta el error y altera otra calificación sin justificación. La ética profesional exige transparencia: corregir la nota equivocada, no maquillarla en otra parte.")],
     "A",
     "La ética profesional del docente incluye responder por los propios errores con transparencia. En el caso, la docente sabe que la nota publicada es incorrecta y que perjudica al estudiante. La actuación correcta es corregirla por el procedimiento institucional e informar al estudiante, aunque nadie haya reclamado. Los distractores muestran dos formas de evitar la responsabilidad: dejar el error porque nadie lo notó y compensarlo en silencio en otro periodo, lo que oculta el error y altera otra calificación. En la CNSC, ante un error propio, la respuesta correcta lo reconoce, lo corrige por el canal formal y comunica el cambio a quien afecta.",
     "Competencias básicas: ética profesional del docente",
     "Error propio: reconocerlo, corregirlo por el canal institucional y comunicarlo.",
     [])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = {"Q980"}
MOTIVO = "Verificación ciega: Q980 con dos opciones defendibles (A: el producto también apoya la gestión escolar; C: capacidad de adaptar un producto digital)."
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F75" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F75" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
