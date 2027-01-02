"""Lote 2027-01-02 (ficha F77 sobre la estrategia de construcción-fabricación; DIS, PED, NOR, LC, RC, CB, PSI).

Plan de lectura: la aspirante va en L039; sus próximas lecturas (L040-L044) ya tienen 4 o más ítems. Hoy se refuerzan
L041, L042, L043 y L044 con pasajes que aún no tenían preguntas.
Prioridad por fallos de la aspirante (últimos 7 días): PED-INCL, DIS-DIDAC, NOR-SIST, PED-CURR, NOR-SERV;
familias con pocos ítems: PSI-LOGRO, CB-EQUIPO, RC-INT. Fuentes nuevas: Tabla 2 de problemas de diseño (OC 4.2.2),
dinámicas de la estrategia CTS (OC 4.2.4), movimiento maker (OC 4.3.1), Guía 30 (alfabetización tecnológica).
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OC = "orientaciones_tecnologia_2022"; D1421 = "decreto_1421_2017"; D1075 = "decreto_1075_2015"
L1620 = "ley_1620_2013"; G30 = "guia30_mineducacion_2008"; L115 = "ley_115_1994"; R3842 = "resolucion_3842_2022_ocr"
FECHA = "2027-01-02"
OCU = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"
SIEE = "Decreto 1075 de 2015, art. 2.3.3.3.3.4 (Decreto 1290 de 2009, art. 4)"
PIAR = "Decreto 1075 de 2015, art. 2.3.3.5.2.3.5 (Decreto 1421 de 2017)"
ACTA = "Decreto 1075 de 2015, art. 2.3.3.5.2.3.6 (Decreto 1421 de 2017)"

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
# Ficha F77 (OC 4.2.1, L086)
T_CF = "La construcción-fabricación como estrategia didáctica para la enseñanza y el aprendizaje de la tecnología y la informática centra su interés en el paso del mundo de las ideas y los diseños, al mundo de las realizaciones gráficas, modelos, simulaciones, algoritmos, diagramas de procesos, programas computacionales"
T_CFDOM = "Esta estrategia didáctica orienta, dirige y genera un dominio en las formas de pensar, actuar y hacer previstas para el área de T&I"
T_INSUMOS = "el dominio sobre la elección y transformación de insumos (que pueden ser materiales como la cerámica, madera, fibras, metal, polímeros, entre otros; como puede ser información (datos, señales, diagramas, algoritmos) o procesos, medios y sistemas tecno-sociales existentes"
T_SISTR = "el manejo seguro y adecuado de los sistemas de transformación de la idea al producto, estos pueden ser herramientas como el bisturí, segueta, cautín, multímetro, o como los lenguajes de programación, computador y sus periféricos"
T_PROCS = "el seguimiento seguro y adecuado de los procesos que pueden ser técnico-instrumentales como sujetar, cortar, unir, programar, compilar, testear, entre otros"
T_CONOC = "construir-fabricar siempre deberá dar como resultado un conocimiento nuevo sobre los productos y su origen, sobre el diseño y sus posibilidades."
# Tabla 2 (OC 4.2.2, L090-L092)
T_FUE = "Fuertemente estructurados Definición clara y completa del problema. Los problemas son propuestos por los docentes. Las condiciones y restricciones del diseño son conocidas por los grupos de estudiantes."
T_FUE2 = "El docente aborda la orientación de la totalidad de los procesos de transformación y el estudio de los temas implicados."
T_MED = "Medianamente estructurados Definición difusa y parcial del problema. Los problemas los proponen los docentes con participación de los estudiantes. Se conocen de manera incompleta las condiciones y restricciones del problema."
T_MED2 = "Se conocen parte de los procesos de transformación. El docente orientará en la apropiación y uso de procesos previamente usados y en procesos completamente nuevos. No se conocen soluciones o alternativas de solución, pero el docente puede dar pistas para su desarrollo."
T_DEB = "Débilmente estructurados No hay definición del problema. Suele ser el propio estudiante quien identifica la necesidad y propone los problemas."
T_DEB2 = "Los procesos de apropiación y uso harán parte de los aprendizajes apoyados por el docente. Se desconocen soluciones o alternativas de solución y su desarrollo dependerá del proceso proyectual de diseño. Cada grupo generará soluciones propias."
# CTS (OC 4.2.4, L096) y maker (OC 4.3.1, L098)
T_CTS1 = "Se trata de favorecer la reflexión crítica sobre cuestiones de interés para los y las estudiantes en los que expresan sus modos de relacionamiento con la T&I, y que favorecen el desarrollo de su pensamiento crítico y la construcción propia de argumentos sobre la ciencia y la tecnología"
T_CTS2 = "Algunas de estas dinámicas pueden ser los juegos de rol, espacios de deliberación simulando organizaciones nacionales o internacionales, como la ONU, la OEA, la OIT, o ser consejos como el G-8 el G-20, o paneles de expertos"
T_MAKER = "Esta estrategia tiene origen en el movimiento “hágalo usted mismo”, basado en el aprendizaje lúdico mediante procesos de experimentación"
T_MAKER2 = "Se basa en la producción de artefactos casi artesanales hasta el uso abierto de programas para diseñar modelos tridimensionales que pueden ser creados, editados, distribuidos e impresos en laboratorios de fabricación digital."
# Guía 30 (alfabetización en tecnología)
T_G30CAP = "formar en tecnología es mucho más que ofrecer una capacitación para manejar artefactos"
T_G30EV = "Además del estudio de conceptos como el diseño, los materiales, los sistemas tecnológicos, las fuentes de energía y los procesos productivos, la evaluación de las transformaciones que produce la tecnología en el entorno deben ser parte esencial de su enseñanza."
# L044 (OC 2.1.1)
T_ACT = "Como actividad humana, la tecnología busca resolver problemas y satisfacer necesidades individuales y sociales, transformando la naturaleza y el entorno social mediante la utilización racional, crítica y creativa de recursos y conocimientos."
T_SUMA = "La tecnología, como forma de conocimiento, invita a repensar el hecho tecnológico y su naturaleza, para renovarlo y reinventarlo con el fin de mejorar, usar, manipular, estudiar, y generar nuevas creaciones tecnológicas"
# L041 (OC 2.1)
T_INF7 = "el estudio de la informática en el contexto escolar contribuye al desarrollo y uso del pensamiento computacional, algorítmico y sistémico en la búsqueda de soluciones relevantes que puedan ser ejecutadas por sistemas informáticos automatizados"
T_INF9 = "Genera teorías coherentes y válidas sobre los modos de ser y actuar en el mundo (sus objetos de estudio) sustentados en teoremas que permiten obtener y procesas datos y a analizar sus resultados con el fin de anticipan, sobre una sólida base matemática, posibles relaciones, estados de veracidad y sucesivas acciones lógicas susceptibles de programarse."
# Decreto 1421
T_PIARSEG = "Frente al mismo, el establecimiento educativo deberá hacer los seguimientos periódicos que establezca en el sistema institucional de evaluación de los aprendizajes existente. Incluirá el total de los ajustes razonables de manera individual y progresiva."
T_ACTA = "Una vez finalizado el diseño del PIAR, se elaborará un acta de acuerdo con los compromisos que se adquieren frente a las situaciones particulares requeridas por cada estudiante"
T_ACTA2 = "El acta de acuerdo se constituirá en el instrumento que permita a la familia hacer seguimiento, control y veeduría a la garantía del derecho a la educación inclusiva del estudiante con discapacidad."
# Ley 115
T_L14 = "c) La enseñanza de la protección del ambiente, la ecología y la preservación de los recursos naturales"
T_L14P = "El estudio de estos temas y la formación en tales valores, salvo los numerales a) y b), no exige asignatura específica. Esta formación debe incorporarse al currículo y desarrollarse a través de todo el plan de estudios."
T_ART3 = "El servicio educativo será prestado en las instituciones educativas del Estado. Igualmente los particulares podrán fundar establecimientos educativos en las condiciones que para su creación y gestión establezcan las normas pertinentes y la reglamentación del Gobierno Nacional."
# SIEE (L043)
T_SIEE = "El sistema de evaluación institucional de los estudiantes que hace parte del proyecto educativo institucional debe contener:"
T_SIEE11 = "11. Los mecanismos de participación de la comunidad educativa en la construcción del sistema institucional de evaluación de los estudiantes."
# Ley 1620 (L042)
T_CMCONF = "Los comités municipales, distritales y departamentales de convivencia escolar son de carácter permanente y están conformados por los representantes de:"
T_POL = "9. El Comandante de la Policía de Infancia y Adolescencia."
T_ART8 = "ARTÍCULO 8o. FUNCIONES DEL COMITÉ NACIONAL DE CONVIVENCIA ESCOLAR."
T_N17 = "Emitir conceptos técnicos semestrales sobre el desarrollo e impacto de la cátedra de educación emocional en las instituciones educativas del país."
# Resolución 3842
T_COMP = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."

U421 = OCU + ", 4.2.1"
U422 = OCU + ", 4.2.2, Tabla 2"
U8 = "Ley 1620 de 2013, art. 8, num. 17 (adicionado por la Ley 2503 de 2025)"
U9 = "Ley 1620 de 2013, art. 9"

# ======================= Ficha F77 =======================
ficha = {
    "id": "F77", "familia": "DIS-DIDAC",
    "titulo": "La estrategia de construcción-fabricación (Orientaciones Curriculares, 4.2.1)",
    "lectura": "Las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) presentan la construcción-fabricación como una estrategia didáctica que centra su interés en el paso del mundo de las ideas y los diseños al mundo de las realizaciones: gráficas, modelos, simulaciones, algoritmos, diagramas de procesos, programas computacionales y prototipos. La estrategia genera un dominio en las formas de pensar, actuar y hacer del área, que se ve en varios aspectos: la resolución de problemas, las formas de representación, la elección y transformación de insumos (que pueden ser materiales como la madera o el metal, pero también información: datos, señales, diagramas, algoritmos), el manejo seguro de los sistemas de transformación (herramientas como la segueta o el cautín, o lenguajes de programación y el computador) y el seguimiento seguro de procesos como cortar, unir, programar, compilar o testear. Su resultado no es solo un objeto: construir-fabricar siempre debe dejar un conocimiento nuevo sobre los productos y su origen, y sobre el diseño y sus posibilidades.",
    "puntos": [
        "Construcción-fabricación: paso de las ideas y los diseños a realizaciones concretas (modelos, algoritmos, programas, prototipos).",
        "Insumos: materiales (madera, metal, polímeros) o información (datos, señales, diagramas, algoritmos).",
        "Sistemas de transformación: herramientas (segueta, cautín, multímetro) o lenguajes de programación y computador.",
        "Procesos: técnico-instrumentales como cortar, unir, programar, compilar y testear.",
        "Resultado obligatorio: un conocimiento nuevo sobre los productos, su origen y el diseño."
    ],
    "citas": [
        {"doc": OC, "texto": T_CF, "ubicacion": U421},
        {"doc": OC, "texto": T_INSUMOS, "ubicacion": U421},
        {"doc": OC, "texto": T_SISTR, "ubicacion": U421},
        {"doc": OC, "texto": T_CONOC, "ubicacion": U421},
    ],
}

item("conocimiento", "K153", "F77", "DIS-DIDAC", 2, "Reconocer el resultado esperado de la construcción-fabricación",
     "Al cerrar una unidad en la que sus estudiantes de noveno construyeron un carro impulsado por un globo, la docente revisa qué debe quedar como resultado de la estrategia de construcción-fabricación. Según las Orientaciones Curriculares (MEN, 2022), construir-fabricar siempre debe dar como resultado",
     [("un conocimiento nuevo sobre los productos y su origen, y sobre el diseño y sus posibilidades.",
       "Es correcta. El documento lo dice de forma expresa: construir-fabricar siempre deberá dar como resultado un conocimiento nuevo sobre los productos y su origen, sobre el diseño y sus posibilidades. El carro es el medio; el aprendizaje es el resultado."),
      ("un prototipo terminado que funcione y que pueda exhibirse en la feria de la institución.",
       "Es incorrecta. Es una verdad a medias: la estrategia sí lleva de las ideas a realizaciones como prototipos, pero el documento no pone el objeto terminado como resultado obligatorio. Lo que siempre debe quedar es un conocimiento nuevo."),
      ("la destreza manual de cada estudiante en el uso de herramientas como la segueta, el cautín y el multímetro.",
       "Es incorrecta. El manejo seguro de herramientas es uno de los aspectos que la estrategia desarrolla, pero no es el resultado que el documento exige. Confunde un medio del proceso con lo que construir-fabricar siempre debe dejar.")],
     "B",
     "Las Orientaciones Curriculares describen la construcción-fabricación como el paso del mundo de las ideas y los diseños al de las realizaciones: modelos, algoritmos, programas o prototipos. En ese camino se desarrollan varios dominios, como la elección de insumos o el manejo seguro de herramientas. Pero el documento fija con claridad cuál debe ser el resultado: construir-fabricar siempre deberá dar como resultado un conocimiento nuevo sobre los productos y su origen, sobre el diseño y sus posibilidades. Los distractores toman elementos reales de la estrategia (el prototipo, las herramientas) y los presentan como el resultado. En la CNSC, recuerde que en T&I el objeto construido es el medio y el conocimiento nuevo es la meta.",
     U421, "Construir-fabricar siempre debe dejar conocimiento nuevo sobre los productos, su origen y el diseño.",
     [(OC, T_CONOC, U421), (OC, T_CF, U421)])

item("conocimiento", "K154", "F77", "DIS-DIDAC", 2, "Distinguir insumos, sistemas de transformación y procesos",
     "En grado octavo, un estudiante afirma que en la construcción-fabricación «los insumos son solo materiales como la madera y el metal, así que cuando programamos no hay insumos». Según las Orientaciones Curriculares (MEN, 2022), lo más fiel al documento es responderle que en programación",
     [("los insumos pueden ser información, como datos, señales, diagramas y algoritmos.",
       "Es correcta. El documento dice que los insumos pueden ser materiales como la cerámica, la madera o el metal, pero también información: datos, señales, diagramas, algoritmos. Por eso al programar sí se eligen y transforman insumos."),
      ("los insumos son el computador y sus periféricos, que transforman la idea en programa.",
       "Es incorrecta. El documento ubica el computador, sus periféricos y los lenguajes de programación entre los sistemas de transformación de la idea al producto, no entre los insumos. Confunde la herramienta con aquello que se transforma."),
      ("los insumos son los procesos de compilar y testear, que se siguen de forma segura.",
       "Es incorrecta. Compilar y testear aparecen en el documento como procesos técnico-instrumentales que se siguen de forma segura y adecuada, no como insumos. Confunde la acción que se realiza con aquello sobre lo que se actúa.")],
     "C",
     "La ficha distingue tres elementos de la construcción-fabricación. Los insumos son lo que se elige y transforma: materiales como la madera o el metal, o información como datos, señales, diagramas y algoritmos. Los sistemas de transformación son aquello con lo que se transforma: herramientas como la segueta o el cautín, o lenguajes de programación, el computador y sus periféricos. Los procesos son las acciones: cortar, unir, programar, compilar, testear. El estudiante cree que programar no tiene insumos porque solo piensa en materiales físicos. La respuesta fiel es que la información también es insumo. En la CNSC, ubique cada elemento en su categoría: insumo, sistema de transformación o proceso.",
     U421, "Insumo = lo que se transforma (materiales o información); sistema = con qué; proceso = qué acción.",
     [(OC, T_INSUMOS, U421), (OC, T_SISTR, U421), (OC, T_PROCS, U421)])

# ======================= DIS =======================
caso("C881", "Las ventas de la tienda escolar",
     "En grado décimo, la docente de Tecnología trabaja la estrategia de diseño y rediseño. Plantea a los grupos un problema que formuló junto con ellos: mejorar la forma como la tienda escolar registra sus ventas. El problema está definido de manera parcial y los estudiantes conocen solo algunas de sus restricciones. Ya han usado la hoja de cálculo, pero tendrán que aprender a crear formularios en línea, algo nuevo para ellos. No tienen una solución a la vista; la docente dará pistas durante el proceso.")
item("caso", "Q1010", "C881", "DIS-DIDAC", 3, "Clasificar un problema de diseño según su estructuración",
     "Según las recomendaciones de las Orientaciones Curriculares para estructurar problemas de diseño, el problema que planteó la docente es",
     [("medianamente estructurado, porque su definición es parcial y se conocen solo algunas restricciones.",
       "Es correcta. La Tabla 2 describe así estos problemas: definición difusa y parcial, propuestos por los docentes con participación de los estudiantes, condiciones y restricciones conocidas de manera incompleta, y el docente puede dar pistas. Todo coincide con el caso."),
      ("fuertemente estructurado, porque la docente lo propone y orienta los procesos de transformación.",
       "Es incorrecta. En los problemas fuertemente estructurados la definición es clara y completa y los estudiantes conocen las restricciones. Aquí la definición es parcial y el problema se formuló con los estudiantes, así que no cumple esas condiciones."),
      ("débilmente estructurado, porque no se conoce la solución y el grupo aprenderá procesos nuevos.",
       "Es incorrecta. Es una verdad a medias: en los problemas débilmente estructurados tampoco hay solución conocida, pero no hay definición del problema y suele ser el propio estudiante quien lo propone. Aquí hay una definición parcial y la docente participa.")],
     "A",
     "Las Orientaciones Curriculares recomiendan, siguiendo a Goel y Pirolli, tres tipos de problemas de diseño. Los fuertemente estructurados tienen una definición clara y completa, los proponen los docentes y las restricciones son conocidas. Los medianamente estructurados tienen una definición difusa y parcial, los proponen los docentes con participación de los estudiantes, las restricciones se conocen de manera incompleta, se conoce parte de los procesos y el docente puede dar pistas. Los débilmente estructurados no tienen definición y los propone el estudiante. El caso reúne las condiciones del tipo intermedio. En la CNSC, compare cada detalle del caso con los criterios: quién propone, qué tan definido está y qué se conoce.",
     U422, "Fuerte: definición completa, la propone el docente. Media: parcial, con estudiantes, hay pistas. Débil: sin definición, la propone el estudiante.",
     [(OC, T_MED, U422), (OC, T_MED2, U422), (OC, T_DEB, U422)])

caso("C882", "Un soporte para el celular",
     "En grado sexto, el docente de Tecnología plantea un reto de diseño: construir en cartón un soporte para celular. Entrega una definición clara y completa del problema, con medidas, materiales y tiempo disponible. Los estudiantes ya conocen los temas necesarios y los procesos de medición, corte, unión y plegado. Un colega le pregunta cuál debe ser su papel durante los procesos de transformación.")
item("caso", "Q1011", "C882", "DIS-DISENO", 3, "Reconocer el papel docente según el tipo de problema de diseño",
     "De acuerdo con la Tabla 2 de las Orientaciones Curriculares, en este tipo de problema de diseño el docente",
     [("acompaña esos procesos como parte de lo que se aprende, y cada grupo genera soluciones propias.",
       "Es incorrecta. Esa descripción corresponde a los problemas débilmente estructurados, en los que no hay definición del problema y los procesos de apropiación y uso hacen parte de los aprendizajes. El caso tiene una definición clara y completa."),
      ("aborda la orientación de todos los procesos de transformación y el estudio de los temas implicados.",
       "Es correcta. El problema del caso es fuertemente estructurado: definición clara y completa, propuesto por el docente y con procesos que los estudiantes conocen. Para ese tipo, la Tabla 2 indica que el docente aborda la orientación de la totalidad de los procesos de transformación."),
      ("orienta el uso de procesos ya usados y de otros nuevos, y da pistas porque no hay soluciones previas.",
       "Es incorrecta. Ese papel corresponde a los problemas medianamente estructurados, en los que se conoce solo parte de los procesos y no hay soluciones conocidas. En el caso los estudiantes ya dominan la medición, el corte, la unión y el plegado.")],
     "B",
     "El caso exige dos pasos. Primero, clasificar el problema: definición clara y completa, propuesto por el docente, con temas y procesos conocidos por los estudiantes; según la Tabla 2 de las Orientaciones Curriculares, es fuertemente estructurado. Segundo, ubicar el papel docente que la tabla asigna a ese tipo: abordar la orientación de la totalidad de los procesos de transformación y el estudio de los temas implicados. Los distractores describen el papel docente en los otros dos tipos: dar pistas y orientar procesos nuevos (medianamente) o acompañar procesos que hacen parte del aprendizaje mientras cada grupo genera soluciones propias (débilmente). En la CNSC, clasifique primero y responda después.",
     U422, "Problema fuertemente estructurado: el docente orienta la totalidad de los procesos de transformación.",
     [(OC, T_FUE, U422), (OC, T_FUE2, U422), (OC, T_DEB2, U422)])

caso("C883", "¿Drones para vigilar el colegio?",
     "En una institución de Yopal se propone comprar drones con cámara para vigilar los patios durante los descansos. La docente de Tecnología de grado once quiere aprovechar el tema para que sus estudiantes reflexionen de manera crítica, construyan argumentos propios y tomen posición, como lo plantea la estrategia didáctica de enfoque CTS de las Orientaciones Curriculares.")
item("caso", "Q1012", "C883", "DIS-CTS", 2, "Elegir una dinámica de deliberación del enfoque CTS",
     "La dinámica más coherente con lo que proponen las Orientaciones Curriculares para esta estrategia es",
     [("organizar un taller en el que cada grupo desarme un dron para identificar sus partes, materiales y funciones.",
       "Es incorrecta. Desarmar un producto para estudiar sus partes y funciones corresponde a la estrategia de análisis de productos. Es valiosa, pero no desarrolla la deliberación ni la toma de posición crítica que la docente busca con el enfoque CTS."),
      ("organizar un reto en el que cada grupo programe la ruta de vuelo de un dron en un simulador por bloques.",
       "Es incorrecta. Programar la ruta de un dron desarrolla el pensamiento computacional y se acerca a la construcción-fabricación, pero no pone a los estudiantes a argumentar ni a decidir sobre la vigilancia. No responde al propósito de la estrategia CTS."),
      ("organizar un juego de rol que simule un consejo en el que cada grupo defienda una postura sobre los drones.",
       "Es correcta. El documento propone, para favorecer la reflexión crítica y la construcción propia de argumentos, dinámicas como los juegos de rol y los espacios de deliberación que simulan organizaciones o consejos. Eso es exactamente lo que busca la docente.")],
     "C",
     "Las Orientaciones Curriculares describen la estrategia de enfoque CTS como una forma de favorecer la reflexión crítica sobre cuestiones de interés para los estudiantes y la construcción propia de argumentos sobre la ciencia y la tecnología. Para lograrlo, sugieren dinámicas como los juegos de rol, los espacios de deliberación que simulan organizaciones como la ONU o consejos como el G-20, y los paneles de expertos. En el caso, el tema de los drones es un dilema social y ético, y la docente quiere argumentos y posiciones. Los distractores son estrategias válidas del área, pero sirven a otros propósitos. En la CNSC, identifique el propósito del docente y elija la estrategia que lo cumple, no la más llamativa.",
     OCU + ", 4.2.4", "CTS: reflexión crítica y argumentos propios mediante juegos de rol, deliberación simulada o paneles.",
     [(OC, T_CTS1, OCU + ", 4.2.4"), (OC, T_CTS2, OCU + ", 4.2.4")])

caso("C884", "El club de los viernes",
     "En el club de tecnología de los viernes, los estudiantes de octavo aprenden jugando y experimentando. Construyen objetos casi artesanales y usan programas abiertos para diseñar modelos tridimensionales que luego editan, comparten e imprimen en el laboratorio de fabricación digital que se instaló en la institución.")
item("caso", "Q1013", "C884", "DIS-DIDAC", 1, "Reconocer el movimiento maker como estrategia emergente",
     "Según las Orientaciones Curriculares, la estrategia didáctica emergente que describe el caso es",
     [("el movimiento maker, que nace del «hágalo usted mismo» y se basa en el aprendizaje lúdico.",
       "Es correcta. El documento dice que el movimiento maker tiene origen en el «hágalo usted mismo», se basa en el aprendizaje lúdico mediante la experimentación y va de artefactos casi artesanales a modelos tridimensionales impresos en laboratorios de fabricación digital."),
      ("la deliberación argumentada, que parte de temas de interés para discutir sus impactos sociales.",
       "Es incorrecta. La deliberación argumentada pone a los estudiantes a discutir y tomar posición sobre cuestiones sociales de la tecnología. En el caso no hay debate: hay experimentación, diseño y fabricación de objetos, que es lo propio del movimiento maker."),
      ("el análisis de productos, que parte de un objeto terminado para estudiar sus partes.",
       "Es incorrecta. El análisis de productos descompone un objeto que ya existe para preguntarse por su función y materiales. En el caso los estudiantes crean objetos nuevos, los diseñan en 3D y los imprimen, lo cual describe el movimiento maker.")],
     "A",
     "Las Orientaciones Curriculares presentan el movimiento maker como una estrategia didáctica emergente. Según el documento, tiene origen en el movimiento «hágalo usted mismo», se basa en el aprendizaje lúdico mediante procesos de experimentación y va desde la producción de artefactos casi artesanales hasta el uso abierto de programas para diseñar modelos tridimensionales que pueden ser creados, editados, distribuidos e impresos en laboratorios de fabricación digital. El caso reúne todos esos rasgos: juego, experimentación, objetos artesanales, modelos 3D e impresión. Los distractores nombran otras estrategias del área que parten de un debate o de un producto ya terminado. En la CNSC, busque en el caso las palabras clave que definen cada estrategia.",
     OCU + ", 4.3.1", "Maker: «hágalo usted mismo», aprendizaje lúdico, experimentación, modelos 3D y fabricación digital.",
     [(OC, T_MAKER, OCU + ", 4.3.1"), (OC, T_MAKER2, OCU + ", 4.3.1")])

caso("C885", "Paneles solares en la vereda",
     "En una sede rural de Yopal, la docente planea para grado séptimo una unidad sobre fuentes de energía a partir de los paneles solares que se instalaron en la vereda. Su plan incluye el concepto de energía, los materiales de los paneles y el proceso de instalación. Al revisarlo con la Guía 30, la coordinadora le señala que al plan le falta un elemento que ese documento considera parte esencial de la enseñanza de la tecnología.")
item("caso", "Q1014", "C885", "DIS-CTS", 3, "Incluir la evaluación de los impactos de la tecnología en la planeación",
     "Según la Guía 30, el elemento que le falta al plan de la docente es",
     [("la capacitación de los estudiantes para operar los paneles y mantener en buen estado cada uno de sus componentes.",
       "Es incorrecta. La Guía 30 advierte que formar en tecnología es mucho más que ofrecer una capacitación para manejar artefactos. Enseñar a operar y mantener los paneles puede ser útil, pero no es el elemento que el documento considera esencial."),
      ("la evaluación de las transformaciones que produce la tecnología de los paneles en el entorno de la vereda.",
       "Es correcta. La Guía 30 dice que, además de conceptos como los materiales, los sistemas, las fuentes de energía y los procesos, la evaluación de las transformaciones que produce la tecnología en el entorno debe ser parte esencial de su enseñanza."),
      ("el estudio de las leyes físicas de la conversión de la energía solar para explicar cómo funcionan.",
       "Es incorrecta. Profundizar en las leyes físicas acerca la unidad a las ciencias naturales, pero no es lo que la Guía 30 señala como esencial. El plan ya tiene conceptos; lo que le falta es valorar cómo la tecnología transforma el entorno.")],
     "B",
     "La Guía 30 plantea que la alfabetización en tecnología es mucho más que capacitar para manejar artefactos. Entre sus desafíos, señala que además del estudio de conceptos como el diseño, los materiales, los sistemas tecnológicos, las fuentes de energía y los procesos productivos, la evaluación de las transformaciones que produce la tecnología en el entorno debe ser parte esencial de su enseñanza. El plan de la docente ya tiene conceptos, materiales y procesos; le falta valorar qué cambia en la vereda con los paneles. Un distractor reduce la unidad a una capacitación y el otro la convierte en una clase de física. En la CNSC, recuerde que en tecnología siempre se enseña a evaluar los impactos en el entorno.",
     "Guía 30 MEN (2008), El sentido y los alcances de la alfabetización en tecnología",
     "Guía 30: conceptos + evaluación de las transformaciones que la tecnología produce en el entorno.",
     [(G30, T_G30EV, "Guía 30 MEN (2008), alfabetización en tecnología"), (G30, T_G30CAP, "Guía 30 MEN (2008), alfabetización en tecnología")])

caso("C886", "¿Qué es tecnología?",
     "En la primera clase de grado sexto, la docente pide a los estudiantes definir la palabra tecnología. La mayoría responde: «son los aparatos modernos, como los celulares y los computadores». La docente quiere ampliar esa idea con lo que dicen las Orientaciones Curriculares sobre la tecnología como actividad humana.")
item("caso", "Q1015", "C886", "DIS-INNOV", 2, "Definir la tecnología como actividad humana",
     "La reformulación más fiel al documento es que la tecnología, como actividad humana,",
     [("aplica los conocimientos de la ciencia para fabricar aparatos cada vez más modernos, rápidos y eficientes.",
       "Es incorrecta. Reduce la tecnología a ciencia aplicada y a la fabricación de aparatos, que es justo la idea que la docente quiere ampliar. El documento la define por su propósito: resolver problemas y satisfacer necesidades transformando el entorno."),
      ("reúne el conjunto de aparatos digitales e intangibles que las personas usan en su vida diaria.",
       "Es incorrecta. Repite el error de los estudiantes con otras palabras: confunde la tecnología con sus productos. El documento dice que la tecnología incluye artefactos, pero como actividad humana la define por lo que busca y cómo lo hace."),
      ("busca resolver problemas y satisfacer necesidades, transformando la naturaleza y el entorno social.",
       "Es correcta. El documento dice que, como actividad humana, la tecnología busca resolver problemas y satisfacer necesidades individuales y sociales, transformando la naturaleza y el entorno social mediante el uso racional, crítico y creativo de recursos y conocimientos.")],
     "C",
     "Los estudiantes identifican la tecnología con los aparatos modernos, una idea muy común que confunde la tecnología con sus productos. Las Orientaciones Curriculares la definen de otra forma: como actividad humana, la tecnología busca resolver problemas y satisfacer necesidades individuales y sociales, transformando la naturaleza y el entorno social mediante la utilización racional, crítica y creativa de recursos y conocimientos. Esa definición incluye a un azadón y a una aplicación por igual. Un distractor repite el error de los estudiantes y el otro reduce la tecnología a ciencia aplicada, una confusión que la CNSC suele evaluar. En la CNSC, asocie la tecnología con un propósito (resolver problemas y necesidades) y no solo con objetos.",
     OCU + ", 2.1.1", "Tecnología como actividad humana: resolver problemas y necesidades transformando la naturaleza y el entorno.",
     [(OC, T_ACT, OCU + ", 2.1.1")])

caso("C887", "Datos del consumo de agua",
     "La docente de Tecnología, ingeniera de sistemas, planea con el docente de Matemáticas de grado noveno un proyecto: los estudiantes registran el consumo diario de agua del colegio, analizan los datos y escriben un programa que avisa cuando el consumo se sale de lo esperado. El coordinador les pide justificar, desde las Orientaciones Curriculares, el papel de las matemáticas en el estudio de la informática.")
item("caso", "Q1016", "C887", "DIS-ALGO", 2, "Justificar la integración de matemáticas e informática",
     "La justificación más fiel al documento es que el estudio de la informática",
     [("permite procesar datos y analizar resultados para anticipar, con base matemática, acciones lógicas programables.",
       "Es correcta. El documento dice que la informática genera teorías que permiten obtener y procesar datos y analizar sus resultados para anticipar, sobre una sólida base matemática, relaciones y acciones lógicas susceptibles de programarse. Eso hace el proyecto."),
      ("reemplaza los cálculos matemáticos por programas, para que los estudiantes no deban resolverlos a mano.",
       "Es incorrecta. El documento no plantea la informática como un sustituto de las matemáticas. Al contrario, la apoya en una sólida base matemática para anticipar relaciones y acciones lógicas; el razonamiento matemático sigue siendo necesario."),
      ("usa las matemáticas solo como un contenido de apoyo para aprender a manejar las fórmulas de la hoja de cálculo.",
       "Es incorrecta. Reduce las matemáticas al manejo instrumental de una herramienta. El documento les da un papel más profundo: son la base para analizar datos, anticipar relaciones y definir acciones lógicas que luego se programan.")],
     "A",
     "Las Orientaciones Curriculares señalan que el estudio de la informática en la escuela contribuye al desarrollo del pensamiento computacional, algorítmico y sistémico para encontrar soluciones que puedan ejecutar sistemas informáticos automatizados. Además, dicen que genera teorías que permiten obtener y procesar datos y analizar sus resultados para anticipar, sobre una sólida base matemática, posibles relaciones y acciones lógicas susceptibles de programarse. El proyecto del agua sigue esa lógica: datos, análisis matemático y un programa que actúa según lo esperado. Los distractores ven las matemáticas como algo que se reemplaza o como un simple apoyo instrumental. En la CNSC, la integración de áreas se justifica cuando una aporta la base conceptual de la otra.",
     OCU + ", 2.1", "Informática escolar: datos + análisis con base matemática → acciones lógicas programables.",
     [(OC, T_INF9, OCU + ", 2.1"), (OC, T_INF7, OCU + ", 2.1")])

# ======================= PED =======================
caso("C888", "El seguimiento al PIAR de Samuel",
     "Samuel, estudiante de grado octavo con discapacidad, tiene un PIAR con ajustes en Tecnología e Informática. En la reunión de área, un docente propone revisar esos ajustes una sola vez, al finalizar el año, cuando la comisión defina la promoción. La docente de Tecnología considera que esa propuesta no se ajusta al Decreto 1421 de 2017.")
item("caso", "Q1017", "C888", "PED-INCL", 3, "Reconocer cómo se hace el seguimiento al PIAR",
     "Según el Decreto 1421 de 2017, el seguimiento al PIAR de Samuel debe hacerse",
     [("al final del año escolar, en la comisión que define la promoción del estudiante con discapacidad.",
       "Es incorrecta. Revisar el PIAR una sola vez al final impide ajustar los apoyos a tiempo. El decreto pide seguimientos periódicos según el sistema institucional de evaluación, no una revisión única ligada a la decisión de promoción."),
      ("de forma periódica, según lo que establezca el sistema institucional de evaluación de los aprendizajes.",
       "Es correcta. El decreto dice que, frente al PIAR, el establecimiento deberá hacer los seguimientos periódicos que establezca en el sistema institucional de evaluación de los aprendizajes, e incluirá los ajustes razonables de manera individual y progresiva."),
      ("cuando la familia lo solicite, con base en el acta de acuerdo firmada con el establecimiento.",
       "Es incorrecta. Es una verdad a medias: el acta de acuerdo sí le permite a la familia hacer seguimiento y veeduría. Pero el seguimiento institucional del PIAR no depende de que la familia lo pida: el establecimiento debe hacerlo periódicamente.")],
     "B",
     "El Decreto 1421 de 2017 define el PIAR como el proyecto para el estudiante durante el año académico. Sobre su seguimiento es claro: el establecimiento educativo deberá hacer los seguimientos periódicos que establezca en el sistema institucional de evaluación de los aprendizajes existente, e incluirá el total de los ajustes razonables de manera individual y progresiva. Por eso la propuesta de una sola revisión al final del año no se ajusta a la norma. El distractor del acta de acuerdo es atractivo porque esa acta sí sirve para que la familia haga veeduría, pero no reemplaza el seguimiento institucional. En la CNSC, asocie PIAR con seguimiento periódico articulado al SIEE.",
     PIAR, "PIAR: seguimientos periódicos según el SIEE; ajustes individuales y progresivos.",
     [(D1421, T_PIARSEG, PIAR)])

caso("C889", "La veeduría de la familia",
     "La madre de Valentina, estudiante de grado sexto con discapacidad auditiva, participó en el diseño del PIAR de su hija y firmó los compromisos con la institución. Ahora le pregunta a la docente de Tecnología con qué instrumento puede hacer seguimiento, control y veeduría a que se cumpla el derecho de Valentina a una educación inclusiva.")
item("caso", "Q1018", "C889", "PED-INCL", 2, "Identificar el instrumento de veeduría de la familia",
     "Según el Decreto 1421 de 2017, la docente debe explicarle que ese instrumento es",
     [("el informe de periodo, que muestra los desempeños de la estudiante en cada una de las áreas.",
       "Es incorrecta. El informe de periodo comunica los desempeños académicos según el sistema institucional de evaluación, pero el decreto no lo define como el instrumento de veeduría de la familia sobre el derecho a la educación inclusiva."),
      ("el plan de mejoramiento institucional, que recoge las metas de la institución para la educación inclusiva.",
       "Es incorrecta. Es una verdad a medias: los requerimientos del PIAR sí deben incluirse en el plan de mejoramiento institucional. Pero ese plan es una herramienta de la institución, no el instrumento que el decreto le da a la familia para hacer veeduría."),
      ("el acta de acuerdo, que recoge los compromisos del PIAR firmados por la familia y la institución.",
       "Es correcta. El decreto dice que, finalizado el diseño del PIAR, se elabora un acta de acuerdo con los compromisos adquiridos, y que esa acta se constituye en el instrumento que permite a la familia hacer seguimiento, control y veeduría.")],
     "C",
     "El Decreto 1421 de 2017 establece que, una vez finalizado el diseño del PIAR, se elaborará un acta de acuerdo con los compromisos que se adquieren frente a las situaciones particulares de cada estudiante. El parágrafo del mismo artículo precisa su función: el acta de acuerdo se constituirá en el instrumento que permita a la familia hacer seguimiento, control y veeduría a la garantía del derecho a la educación inclusiva. La madre firmó esos compromisos, así que el acta es su herramienta. Los distractores nombran documentos reales del establecimiento, pero con otro propósito. En la CNSC, asocie: acta de acuerdo = compromisos del PIAR + veeduría de la familia.",
     ACTA, "Acta de acuerdo: compromisos del PIAR; instrumento de seguimiento, control y veeduría de la familia.",
     [(D1421, T_ACTA2, ACTA + ", parágrafo"), (D1421, T_ACTA, ACTA)])

caso("C890", "El ambiente en todas las áreas",
     "En la revisión del plan de estudios, la docente de Tecnología propone que sus proyectos de grado séptimo incluyan la protección del ambiente y el manejo de los residuos electrónicos. Un colega responde que eso no le corresponde al área, porque la Ley 115 de 1994 exige una asignatura específica de educación ambiental y solo allí debe enseñarse.")
item("caso", "Q1019", "C890", "PED-CURR", 3, "Reconocer la enseñanza obligatoria transversal de la Ley 115",
     "Frente a la posición del colega, lo que establece la Ley 115 de 1994 es que la enseñanza de la protección del ambiente",
     [("no exige asignatura específica y debe incorporarse al currículo y desarrollarse en todo el plan de estudios.",
       "Es correcta. La ley incluye la protección del ambiente entre las enseñanzas obligatorias y aclara que, salvo los literales a) y b), estos temas no exigen asignatura específica: deben incorporarse al currículo y desarrollarse a través de todo el plan de estudios."),
      ("exige asignatura específica, como el estudio de la Constitución, y debe dictarla un docente de ciencias.",
       "Es incorrecta. Confunde las excepciones: solo los literales a) (Constitución e instrucción cívica) y b) (tiempo libre, educación física, deporte) quedan por fuera de la regla. La protección del ambiente es el literal c) y no exige asignatura."),
      ("es optativa y cada institución decide en su PEI si la incluye como proyecto o como asignatura propia.",
       "Es incorrecta. La ley dice que en todos los establecimientos oficiales o privados es obligatorio cumplir con esa enseñanza. La institución define cómo la desarrolla en el currículo, pero no puede decidir si la incluye o no.")],
     "A",
     "El artículo 14 de la Ley 115 de 1994 fija enseñanzas obligatorias en preescolar, básica y media, entre ellas la enseñanza de la protección del ambiente, la ecología y la preservación de los recursos naturales (literal c). Su parágrafo primero aclara que el estudio de estos temas, salvo los literales a) y b), no exige asignatura específica: esta formación debe incorporarse al currículo y desarrollarse a través de todo el plan de estudios. Por eso la propuesta de la docente es coherente con la ley y la del colega no. Los distractores cambian la excepción o vuelven optativa una enseñanza obligatoria. En la CNSC, recuerde: temas obligatorios transversales, salvo Constitución y educación física.",
     "Ley 115 de 1994, art. 14, lit. c y parágrafo primero",
     "Art. 14 Ley 115: obligatorio y transversal (todo el plan de estudios), salvo los literales a) y b).",
     [(L115, T_L14, "Ley 115 de 1994, art. 14, lit. c"), (L115, T_L14P, "Ley 115 de 1994, art. 14, parágrafo primero")])

caso("C891", "Ajustes al sistema de evaluación",
     "El consejo académico de una institución de Yopal va a ajustar el sistema institucional de evaluación de los estudiantes. Para avanzar rápido, el coordinador propone que solo los directivos y los jefes de área redacten el nuevo texto y que luego se publique en la página web. La docente de Tecnología, que integra el consejo, recuerda lo que el sistema debe contener según el Decreto 1075 de 2015.")
item("caso", "Q1020", "C891", "PED-EVAL-NORM", 2, "Reconocer la participación en la construcción del SIEE",
     "Según el Decreto 1075 de 2015, la propuesta del coordinador desconoce que el sistema institucional de evaluación debe contener",
     [("la aprobación previa de la secretaría de educación antes de que se adopte en la institución.",
       "Es incorrecta. La lista de lo que debe contener el sistema no incluye una aprobación previa de la secretaría de educación. Es un requisito que no está en la norma citada y que no responde al problema de la propuesta."),
      ("los mecanismos de participación de la comunidad educativa en la construcción del propio sistema.",
       "Es correcta. El decreto dice que el sistema institucional de evaluación debe contener, entre otros, los mecanismos de participación de la comunidad educativa en su construcción. Redactarlo solo entre directivos y jefes de área omite ese elemento."),
      ("la escala de valoración nacional sin cambios, sin definir una escala propia para la institución educativa.",
       "Es incorrecta. Es lo contrario de la norma: cada establecimiento define y adopta su propia escala de valoración con su equivalencia en la escala nacional. Además, no es lo que falla en la propuesta del coordinador.")],
     "B",
     "El Decreto 1075 de 2015 (Decreto 1290 de 2009) enumera lo que debe contener el sistema institucional de evaluación de los estudiantes, que hace parte del PEI. Además de criterios, escala, estrategias, autoevaluación e informes, incluye los mecanismos de participación de la comunidad educativa en la construcción del sistema institucional de evaluación. La propuesta del coordinador deja la construcción en manos de directivos y jefes de área, sin estudiantes, padres ni demás docentes, y solo informa el resultado. Los distractores inventan un requisito o contradicen la escala propia. En la CNSC, recuerde que el SIEE se construye con participación de la comunidad educativa.",
     SIEE, "SIEE: incluye mecanismos de participación de la comunidad educativa en su construcción.",
     [(D1075, T_SIEE, SIEE), (D1075, T_SIEE11, SIEE + ", num. 11")])

# ======================= NOR =======================
caso("C892", "¿Quién integra el comité municipal?",
     "En la instalación del comité municipal de convivencia escolar de Yopal, un asistente afirma que el comandante de la Policía de Infancia y Adolescencia no debe tener asiento, porque se trata de un comité educativo y no de seguridad. La secretaría de educación revisa la Ley 1620 de 2013 antes de responder.")
item("caso", "Q1021", "C892", "NOR-SIST", 2, "Reconocer la conformación de los comités territoriales de convivencia",
     "Según la Ley 1620 de 2013, frente a esa afirmación es correcto señalar que el comandante de la Policía de Infancia y Adolescencia",
     [("no integra el comité, porque la ley solo incluye a los secretarios municipales y al ICBF entre sus miembros.",
       "Es incorrecta. La lista de integrantes es más amplia: además de secretarios y del ICBF, incluye, entre otros, al comisario de familia, al personero, al defensor del pueblo regional y al comandante de la Policía de Infancia y Adolescencia."),
      ("integra solo el comité escolar de convivencia, porque allí se atienden las situaciones de cada colegio.",
       "Es incorrecta. Cambia la instancia: la ley ubica al comandante de la Policía de Infancia y Adolescencia entre los representantes que conforman los comités municipales, distritales y departamentales, que es justamente el que se está instalando."),
      ("sí integra el comité, porque la ley lo incluye entre los representantes que conforman ese comité permanente.",
       "Es correcta. La ley dice que los comités municipales, distritales y departamentales de convivencia escolar son de carácter permanente y están conformados por los representantes que enumera; el numeral 9 es el comandante de la Policía de Infancia y Adolescencia.")],
     "C",
     "El artículo 9 de la Ley 1620 de 2013 establece que los comités municipales, distritales y departamentales de convivencia escolar son de carácter permanente y enumera a sus integrantes: secretarios de gobierno, educación, salud y cultura, el ICBF, el comisario de familia, el personero, el defensor del pueblo regional, el comandante de la Policía de Infancia y Adolescencia y dos rectores. Que el comité sea del sector educativo no excluye a la policía especializada en infancia, que la ley incluye expresamente. Los distractores recortan la lista o cambian de instancia. En la CNSC, distinga los niveles del sistema (nacional, territorial y escolar) y quién integra cada uno.",
     U9, "Comité municipal de convivencia: incluye al comandante de la Policía de Infancia y Adolescencia (art. 9, num. 9).",
     [(L1620, T_POL, U9 + ", num. 9"), (L1620, T_CMCONF, U9)])

caso("C893", "La cátedra de educación emocional",
     "En una jornada pedagógica, los docentes de una institución de Yopal discuten cuál instancia del Sistema Nacional de Convivencia Escolar debe emitir conceptos técnicos sobre el desarrollo y el impacto de la cátedra de educación emocional en las instituciones educativas del país. Unos dicen que el comité escolar de convivencia; otros, que el comité municipal.")
item("caso", "Q1022", "C893", "NOR-SIST", 3, "Ubicar una función en la instancia correcta del Sistema Nacional de Convivencia",
     "Según la Ley 1620 de 2013, con sus adiciones, esa función le corresponde a",
     [("el Comité Nacional de Convivencia Escolar, que debe emitir esos conceptos técnicos cada semestre.",
       "Es correcta. La Ley 2503 de 2025 adicionó al artículo 8, que fija las funciones del Comité Nacional de Convivencia Escolar, el numeral 17: emitir conceptos técnicos semestrales sobre el desarrollo e impacto de la cátedra de educación emocional en el país."),
      ("el comité municipal de convivencia escolar, que debe emitir esos conceptos técnicos cada semestre.",
       "Es incorrecta. Acierta en la periodicidad, pero cambia la instancia. La función está en el artículo 8, que corresponde al Comité Nacional. Además, el alcance es el de todas las instituciones del país, lo que supera el nivel municipal."),
      ("el comité escolar de convivencia, que debe emitir esos conceptos técnicos al cierre de cada año.",
       "Es incorrecta. Cambia la instancia y la periodicidad. El comité escolar actúa en su establecimiento; la norma asigna estos conceptos al Comité Nacional, con periodicidad semestral y sobre las instituciones educativas de todo el país.")],
     "A",
     "La Ley 1620 de 2013 organiza el Sistema Nacional de Convivencia Escolar en tres niveles: nacional, territorial y escolar. El artículo 8 enumera las funciones del Comité Nacional de Convivencia Escolar, y la Ley 2503 de 2025 le adicionó el numeral 17: emitir conceptos técnicos semestrales sobre el desarrollo e impacto de la cátedra de educación emocional en las instituciones educativas del país. Dos pistas del caso apuntan al nivel nacional: el alcance es todo el país y se trata de conceptos técnicos sobre una política. Los distractores conservan la función, pero la ubican en otra instancia o cambian su periodicidad. En la CNSC, fíjese en el alcance territorial de la función para ubicar la instancia.",
     U8, "Conceptos semestrales sobre la cátedra de educación emocional: Comité Nacional (art. 8, num. 17).",
     [(L1620, T_N17, U8), (L1620, T_ART8, "Ley 1620 de 2013, art. 8")])

caso("C894", "Colegios privados en Yopal",
     "En una reunión de padres, un acudiente afirma que solo el Estado puede prestar el servicio educativo y que, por eso, los colegios privados de Yopal funcionan por fuera de la ley. La docente de Tecnología, que conoce la Ley 115 de 1994, aclara la situación.")
item("caso", "Q1023", "C894", "NOR-SERV", 1, "Reconocer quién presta el servicio educativo",
     "Según la Ley 115 de 1994, lo correcto es que el servicio educativo",
     [("lo prestan solo las instituciones del Estado, y los particulares ofrecen únicamente educación informal.",
       "Es incorrecta. Coincide con el error del acudiente. La ley dice que los particulares podrán fundar establecimientos educativos, sin limitarlos a la educación informal, siempre que cumplan las normas y la reglamentación del Gobierno Nacional."),
      ("lo prestan las instituciones del Estado, y los particulares pueden fundar establecimientos según las normas.",
       "Es correcta. El artículo 3 dice que el servicio educativo será prestado en las instituciones educativas del Estado e igualmente que los particulares podrán fundar establecimientos en las condiciones que establezcan las normas y la reglamentación del Gobierno Nacional."),
      ("lo prestan los particulares en igualdad de condiciones con el Estado, sin requisitos distintos a los del mercado.",
       "Es incorrecta. Va al extremo opuesto. La ley sí permite que los particulares funden establecimientos, pero en las condiciones que para su creación y gestión establezcan las normas pertinentes y la reglamentación del Gobierno Nacional.")],
     "B",
     "El artículo 3 de la Ley 115 de 1994 regula la prestación del servicio educativo con dos ideas. Primera: el servicio educativo será prestado en las instituciones educativas del Estado. Segunda: igualmente, los particulares podrán fundar establecimientos educativos en las condiciones que para su creación y gestión establezcan las normas pertinentes y la reglamentación del Gobierno Nacional. Por eso los colegios privados son legales si cumplen esas condiciones. Un distractor repite el error del acudiente y el otro elimina las condiciones que fija la norma. En la CNSC, desconfíe de las opciones que excluyen a un actor que la ley admite o que eliminan los requisitos que la ley impone.",
     "Ley 115 de 1994, art. 3", "Art. 3 Ley 115: presta el Estado; los particulares pueden fundar establecimientos según las normas.",
     [(L115, T_ART3, "Ley 115 de 1994, art. 3")])

# ======================= LC / RC =======================
caso("C895", "Un fragmento de las Orientaciones Curriculares",
     "Lea este fragmento de las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022): «En suma, saber y conocimiento tecnológico nos permiten ejercer la práctica tecnológica, como actividad humana, como forma de conocimiento o como modo de ser y estar en el mundo. La tecnología, como forma de conocimiento, invita a repensar el hecho tecnológico y su naturaleza, para renovarlo y reinventarlo con el fin de mejorar, usar, manipular, estudiar, y generar nuevas creaciones tecnológicas; todo esto, orientado a la solución de las necesidades del ser humano y el mejoramiento de sus condiciones de vida en armonía con la sociedad, naturaleza y la responsabilidad de la protección y conservación del planeta.»")
item("caso", "Q1024", "C895", "LC-INF", 2, "Identificar el referente de una expresión que retoma ideas",
     "En el fragmento, la expresión «todo esto» se refiere a",
     [("las necesidades del ser humano y el mejoramiento de sus condiciones de vida en sociedad.",
       "Es incorrecta. Esas necesidades y ese mejoramiento aparecen después de «todo esto», como aquello hacia lo cual se orienta. Confunde el referente de la expresión con la finalidad que el texto le atribuye a ese referente."),
      ("las tres formas de ejercer la práctica tecnológica que nombra: actividad, conocimiento y modo de ser.",
       "Es incorrecta. Esas tres formas están en la primera oración, y la segunda oración empieza con otra idea: la tecnología como forma de conocimiento. «Todo esto» retoma lo que se enumera justo antes, no lo dicho en la oración anterior."),
      ("las acciones de mejorar, usar, manipular, estudiar y generar nuevas creaciones tecnológicas.",
       "Es correcta. «Todo esto» aparece justo después de la enumeración «mejorar, usar, manipular, estudiar, y generar nuevas creaciones tecnológicas» y la retoma para decir hacia dónde se orienta: la solución de las necesidades humanas.")],
     "C",
     "La pregunta evalúa cómo se articulan las partes del texto mediante una expresión que retoma ideas anteriores. En la segunda oración, el fragmento enumera las acciones a las que invita la tecnología como forma de conocimiento: mejorar, usar, manipular, estudiar y generar nuevas creaciones tecnológicas. Luego escribe «todo esto, orientado a la solución de las necesidades del ser humano». La expresión recoge la enumeración inmediata y le asigna una finalidad. Un distractor toma la finalidad como si fuera el referente y el otro va a una oración anterior. En la CNSC, para hallar el referente de un pronombre o una expresión resumen, busque primero lo que está justo antes y compruebe que encaje.",
     "Lectura crítica: articulación de las partes del texto (Orientaciones Curriculares T&I, 2.1.1)",
     "«Todo esto» retoma la enumeración inmediatamente anterior; lo que sigue es su finalidad.",
     [(OC, T_SUMA, OCU + ", 2.1.1")])

caso("C896", "Internet en casa",
     "La docente de Tecnología encuestó a los 160 estudiantes de grado noveno sobre su acceso a internet en casa. Resultados: 48 tienen computador con internet; 32 tienen computador sin internet; 56 no tienen computador, pero sí celular con internet; 24 no tienen ningún dispositivo. El celular con internet cuenta como acceso a internet en casa. Quiere planear una tarea en línea para un grupo de 40 estudiantes que tiene la misma distribución porcentual.")
item("caso", "Q1025", "C896", "RC-INT", 3, "Interpretar datos de una encuesta y proyectarlos a un grupo",
     "¿Cuántos estudiantes de ese grupo de 40 no tendrían internet en casa?",
     [("14 estudiantes, porque quienes no tienen internet son el 35 % del total encuestado.",
       "Es correcta. No tienen internet quienes tienen computador sin conexión (32) y quienes no tienen ningún dispositivo (24): 56 de 160, es decir, el 35 %. El 35 % de 40 es 14. Se suman las dos categorías sin internet."),
      ("6 estudiantes, porque quienes no tienen ningún dispositivo son el 15 % del total encuestado.",
       "Es incorrecta. El cálculo es correcto (24 de 160 es el 15 % y el 15 % de 40 es 6), pero deja por fuera a los 32 estudiantes que tienen computador sin internet. Tener un equipo no significa tener conexión en casa."),
      ("8 estudiantes, porque quienes tienen computador sin internet son el 20 % del total encuestado.",
       "Es incorrecta. El cálculo es correcto (32 de 160 es el 20 % y el 20 % de 40 es 8), pero olvida a los 24 estudiantes sin ningún dispositivo, que tampoco tienen internet. Solo cuenta una de las dos categorías relevantes.")],
     "A",
     "El problema exige dos pasos. Primero, identificar qué categorías no tienen internet en casa: los que tienen computador sin conexión (32) y los que no tienen ningún dispositivo (24). Los 56 que solo tienen celular sí tienen internet. Son 56 de 160, es decir, 56 ÷ 160 = 0,35, el 35 %. Segundo, aplicar ese porcentaje al grupo de 40: 0,35 × 40 = 14 estudiantes. Los distractores hacen bien la operación, pero toman una sola de las dos categorías sin internet. En la CNSC, antes de calcular, defina con precisión qué casos cumplen la condición que pide la pregunta y verifique la suma: 48 + 32 + 56 + 24 = 160.",
     "Razonamiento cuantitativo: interpretación de datos y porcentajes",
     "Defina primero qué categorías cumplen la condición; luego calcule el porcentaje y proyéctelo.",
     [])

# ======================= CB / PSI =======================
caso("C897", "La huerta con sensores",
     "La institución aprueba un proyecto transversal para grado décimo: una huerta escolar con sensores de humedad. Participan los docentes de Tecnología, Ciencias Naturales y Matemáticas. En la primera reunión, cada docente propone trabajar el proyecto por su cuenta en sus clases y reunirse solo al final del año para presentar los resultados.")
item("caso", "Q1026", "C897", "CB-EQUIPO", 2, "Promover el trabajo en equipo en un proyecto transversal",
     "La actuación de la docente de Tecnología que mejor demuestra la competencia de trabajo en equipo es",
     [("aceptar que cada docente trabaje por su cuenta y encargarse ella sola de toda la parte de los sensores.",
       "Es incorrecta. Evita el conflicto, pero deja el proyecto fragmentado: cada área avanza sin coordinarse y los estudiantes no ven la integración. Asumir sola una parte no es trabajar en equipo, sino repartir el proyecto en piezas aisladas."),
      ("proponer una planeación conjunta, con tareas repartidas según cada área y encuentros de seguimiento.",
       "Es correcta. Integra los aportes de las tres áreas, distribuye responsabilidades según el saber de cada docente y crea momentos para revisar el avance juntos. Eso es trabajo en equipo: metas comunes, roles claros y seguimiento compartido."),
      ("asumir la coordinación del proyecto y asignar a cada colega las actividades que debe cumplir en clase.",
       "Es incorrecta. Toma la iniciativa, pero decide por los demás sin construir acuerdos. Asignar tareas de forma unilateral se acerca más a imponer que a trabajar en equipo, y puede generar resistencia entre colegas del mismo nivel.")],
     "B",
     "La Resolución 3842 de 2022 incluye el trabajo en equipo entre las competencias comportamentales del docente. En la CNSC, esta competencia se reconoce en la opción que construye metas comunes, reparte responsabilidades según los aportes de cada integrante y crea espacios para revisar el avance de manera conjunta. En el caso, un proyecto transversal solo tiene sentido si las tres áreas se articulan desde la planeación. Los distractores muestran dos errores típicos: aceptar la fragmentación para evitar roces y asumir el mando para decidir por los demás. Recuerde: en un equipo de pares, la mejor actuación propone acuerdos y seguimiento compartido, no órdenes ni trabajo aislado.",
     "Resolución 3842 de 2022, competencias comportamentales",
     "Trabajo en equipo: planeación conjunta, roles según aportes y seguimiento compartido.",
     [(R3842, T_COMP, "Resolución 3842 de 2022, competencias comportamentales")])

caso("C898", "La prueba diagnóstica de octavo",
     "Al iniciar el año, la prueba diagnóstica de Tecnología muestra que el 60 % de los estudiantes de grado octavo no logra representar un algoritmo sencillo en un diagrama de flujo. La docente tiene el primer periodo para mejorar ese resultado antes de avanzar a la programación por bloques.")
item("caso", "Q1027", "C898", "PSI-LOGRO", 2, "Orientar la práctica a resultados medibles",
     "La actuación que mejor demuestra la competencia de orientación al logro es",
     [("fijar una meta medible para el periodo, ajustar las actividades y revisar el avance con pruebas cortas.",
       "Es correcta. Define un resultado concreto, organiza el trabajo para alcanzarlo y verifica el progreso durante el periodo para corregir a tiempo. Eso es orientarse al logro: metas claras, acciones ajustadas y seguimiento de resultados."),
      ("repetir el tema completo desde el inicio, con las mismas actividades del año anterior, hasta terminarlo.",
       "Es incorrecta. Muestra esfuerzo, pero no se orienta al resultado: repite una estrategia que ya no funcionó y no establece cómo medir la mejora. Cumplir con dictar el tema no garantiza que los estudiantes logren el desempeño."),
      ("informar el resultado a coordinación y esperar a que la institución defina un plan de mejoramiento.",
       "Es incorrecta. Informar es adecuado, pero esperar a que otros definan el plan traslada la responsabilidad y retrasa la acción. La docente tiene en sus manos el periodo y puede actuar desde su aula para mejorar el resultado.")],
     "A",
     "La Resolución 3842 de 2022 incluye la orientación al logro entre las competencias comportamentales del docente. En la CNSC, esta competencia se reconoce en la opción que fija metas claras y medibles, ajusta las acciones para alcanzarlas y hace seguimiento a los resultados a lo largo del proceso. En el caso, el diagnóstico da un punto de partida preciso (60 % no logra el desempeño) y un plazo (el primer periodo). La mejor actuación convierte ese dato en una meta y verifica el avance. Los distractores confunden el esfuerzo con el logro (repetir lo mismo) o delegan la respuesta (esperar el plan institucional). Recuerde: orientarse al logro es actuar con metas, acciones y evidencias.",
     "Resolución 3842 de 2022, competencias comportamentales",
     "Orientación al logro: meta medible + acciones ajustadas + seguimiento del avance.",
     [(R3842, T_COMP, "Resolución 3842 de 2022, competencias comportamentales")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
MOTIVO = ""
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F77" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F77" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
