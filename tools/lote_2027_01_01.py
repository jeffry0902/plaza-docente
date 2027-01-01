"""Lote 2027-01-01 (ficha F76 sobre pensamiento computacional y sistémico; DIS, PED, NOR, LC, RC, PSI).

Plan de lectura: la aspirante va en L038; sus próximas lecturas (L039-L043) ya tienen 4 o más ítems. Hoy se refuerzan
L039, L040, L041, L042 y L043 con pasajes que aún no tenían preguntas.
Prioridad por fallos de la aspirante (últimos 7 días): PED-INCL, DIS-DIDAC, NOR-SIST, NOR-ESTATUTO, LC-LIT;
familias con pocos ítems: RC-ARG, PSI-NEGM.
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OC = "orientaciones_tecnologia_2022"; D1421 = "decreto_1421_2017"; D1075 = "decreto_1075_2015"
L1620 = "ley_1620_2013"; G30 = "guia30_mineducacion_2008"; D1278 = "decreto_1278_2002"; R3842 = "resolucion_3842_2022_ocr"
FECHA = "2027-01-01"
OCU = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"
DECB = "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, lit. b (Decreto 1421 de 2017)"
DECA = "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, lit. a (Decreto 1421 de 2017)"
DECC = "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, lit. c (Decreto 1421 de 2017)"
SIEE = "Decreto 1075 de 2015, art. 2.3.3.3.3.4 (Decreto 1290 de 2009, art. 4)"
PROM = "Decreto 1075 de 2015, art. 2.3.3.3.3.6 (Decreto 1290 de 2009, art. 6)"
G30U = "Guía 30 MEN (2008), Pistas para maestros exploradores e innovadores"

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
# Ficha F76 (OC 3.2.1)
T_PC = "Sucesión de pasos mentales que, combinados con mecanismos de toma de decisión y procesos repetitivos mejoran la creatividad humana a la hora de resolver problemas mediante sistemas informáticos y computacionales"
T_PCTEC = "la descomposición del problema en subproblemas de forma que se pueda usar un ordenador y otras herramientas para ayudar a resolverlos"
T_PCPROD = "Los productos del Pensamiento Computacional pueden ser completamente computacionales informáticos como los sistemas de Inteligencia Artificial o pueden combinar medios análogos con digitales como el caso de un robot recolector de muestras en la luna."
T_SIST = "Conjunto de actos mentales conducentes a reconocer, comprender y analizar las partes de un todo, sus relaciones, interacciones, variables, de manera organizada y ordenada"
T_BICI = "el pensamiento sistémico analiza la realidad tecnológica como un sistema de entradas (los pedales), procesos de transformación (la cadena y los piñones) y salidas (el desplazamiento del ciclista y la cicla)"
T_INAPL = "Educar en el Área de T&I sobre estas y otras formas de pensar la tecnología y la informática debe ser propósito inaplazable para los diversos grados de la educación básica y la media."
# L039 (Decreto 1421)
T_FORM = "Incluir en el plan territorial de formación docente, la formación en aspectos básicos para la atención educativa a estudiantes con discapacidad, de conformidad con lo previsto en la presente sección y, fortalecer este tema en los procesos de inducción y reinducción de los docentes y directivos docentes."
T_INT = "Adelantar procesos de formación docente internos con enfoque de educación inclusiva."
T_APPS = "Diseñar, adaptar y desarrollar, en coordinación con el Ministerio de las Tecnologías de la Información y las Comunicaciones, el INCI y el Insor, aplicaciones y contenidos digitales accesibles que faciliten la eliminación de barreras que dificultan los procesos de acceso al conocimiento y a la información a las personas con discapacidad"
T_DOT = "Considerar en la dotación a los establecimientos educativos oficiales, los materiales pedagógicos, didácticos, técnicos y tecnológicos accesibles"
T_SALUD = "Articular con la secretaría de salud de cada jurisdicción, o quien haga sus veces, los procesos de diagnóstico, informes del sector salud, valoración y atención de los estudiantes con discapacidad."
T_AJD = "Los ajustes razonables pueden ser materiales e inmateriales y su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que se puedan presentar e impedir un pleno goce del derecho a la educación."
T_SIMAT = "En caso de que el estudiante no cuente con dicho requisito, se deberá proceder con la matrícula y con el registro de las variables para la identificación de los estudiantes con discapacidad en el Simat, con base en la información de la familia"
# L040 (OC)
T_REG = "El desarrollo regional acorde con sus necesidades y posibilidades tecnológicas determinadas por sus características sociodemográficas, históricas y temporales."
T_POLIT = "Políticas nacionales que fundamentan y fomentan el uso, adopción, adaptación y generación crítica y ética de los productos tecnológicos e informáticos, así como su valoración, administración y evaluación"
# L041 (OC)
T_ABST = "Promueve el desarrollo de diversos modos de pensar y formas de abstracción que son usadas en y para la predicción, diseño y modelamiento de experiencias que permiten intervenir el mundo."
T_SISINT = "la tecnología como conocimiento escolar encaminado hacia la enseñabilidad y aprendibilidad del conocimiento tecnológico en la escuela, es un sistema integrado en el que se fomenta el desarrollo de las dimensiones individual, social e histórico contextual de la tecnología y la informática"
# L042 (Ley 1620, arts. 8-9)
T_DSR = "En cuanto a las políticas relacionadas con la promoción, ejercicio y garantía de los derechos sexuales y reproductivos, el Comité Nacional de Convivencia Escolar coordinará lo pertinente con la Comisión Nacional Intersectorial para la Promoción de los Derechos Sexuales y Reproductivos"
T_ICBF = "El Director Regional del Instituto Colombiano de Bienestar Familiar en los departamentos o el Coordinador del Centro Zonal del ICBF en los municipios."
T_MUN = "Los comités municipales, distritales y departamentales de convivencia escolar son de carácter permanente y están conformados por los representantes de:"
# L043 (SIEE y promoción)
T_APOYO = "Las estrategias de apoyo necesarias para resolver situaciones pedagógicas pendientes de los estudiantes."
T_SEGUI = "Las acciones de seguimiento para el mejoramiento de los desempeños de los estudiantes durante el año escolar."
T_INFOR = "La estructura de los informes de los estudiantes, para que sean claros, comprensibles y den información integral del avance en la formación."
T_PERIO = "La periodicidad de entrega de informes a los padres de familia."
T_ASIS = "Así mismo, el establecimiento educativo definirá el porcentaje de asistencia que incida en la promoción del estudiante."
T_CRIT = "Cada establecimiento educativo determinará los criterios de promoción escolar de acuerdo con el sistema institucional de evaluación de los estudiantes."
# Guía 30
T_SIT = "Las situaciones del entorno relacionadas con la tecnología, son fuentes de reflexión y aprendizaje muy valiosas para identificar sus efectos en el"
T_FERIA = "En estos espacios de encuentro y divulgación de proyectos escolares, los estudiantes pueden sentirse interesados por un aspecto de la tecnología como objeto de estudio. Las ferias pueden ser el primer escenario para estimular y compartir la creatividad de nuestras nuevas generaciones."
T_RETO = "las instituciones educativas y los docentes se enfrentan al doble reto de formar para el presente y, en especial, para el futuro."
T_INCERT = "El manejo creativo de la incertidumbre y la posibilidad de formular muchas respuestas a una pregunta, propician la innovación y la invención."
# Decreto 1278
T_F38 = "La formación, capacitación, actualización y perfeccionamiento de los educadores en servicio debe contribuir de manera sustancial al mejoramiento de la calidad de la educación y a su desarrollo y crecimiento profesional"
T_F38B = "estará dirigida especialmente a su profesionalización y especialización para lograr un mejor desempeño"
# Resolución 3842
T_COMP = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."

# ======================= Ficha F76 · DIS-ALGO =======================
ficha = {"id": "F76", "familia": "DIS-ALGO",
         "titulo": "Pensamiento computacional y pensamiento sistémico (Orientaciones Curriculares, 3.2.1)",
         "lectura": "En la dimensión individual, las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) proponen cinco formas de pensar en el área: tecnológico, de diseño, computacional, crítico y sistémico. El pensamiento computacional es una sucesión de pasos mentales que, combinados con toma de decisiones y procesos repetitivos, mejoran la creatividad para resolver problemas mediante sistemas informáticos. Para diseñar algoritmos usa tres técnicas: descomponer el problema en subproblemas, abstraer (organizar los datos para representarlos en modelos y simulaciones) y razonar lógicamente para automatizar y generalizar esos modelos. Sus productos pueden ser totalmente informáticos, como la inteligencia artificial, o combinar medios análogos y digitales, como un robot recolector de muestras en la luna. El pensamiento sistémico, por su parte, reconoce las partes de un todo y sus relaciones: analiza la realidad tecnológica como entradas, procesos de transformación y salidas, con el ejemplo de la bicicleta. Educar en estas formas de pensar es un propósito inaplazable en todos los grados.",
         "puntos": ["Cinco formas de pensar en T&I: tecnológico, de diseño, computacional, crítico y sistémico.",
                    "Pensamiento computacional: pasos mentales, decisiones y repeticiones para resolver problemas con sistemas informáticos.",
                    "Técnicas: descomposición, abstracción y razonamiento lógico.",
                    "Sus productos pueden ser solo informáticos o combinar medios análogos y digitales.",
                    "Pensamiento sistémico: partes, relaciones, entradas, procesos de transformación y salidas."],
         "citas": [{"doc": OC, "texto": T_PC, "ubicacion": f"{OCU}, 3.2.1"},
                   {"doc": OC, "texto": T_PCTEC, "ubicacion": f"{OCU}, 3.2.1"},
                   {"doc": OC, "texto": T_PCPROD, "ubicacion": f"{OCU}, 3.2.1"},
                   {"doc": OC, "texto": T_SIST, "ubicacion": f"{OCU}, 3.2.1"},
                   {"doc": OC, "texto": T_BICI, "ubicacion": f"{OCU}, 3.2.1"},
                   {"doc": OC, "texto": T_INAPL, "ubicacion": f"{OCU}, 3.2.1"}]}

item("conocimiento", "K151", "F76", "DIS-ALGO", 2, "Reconocer los productos del pensamiento computacional",
     "En grado octavo, un estudiante afirma que el pensamiento computacional «solo sirve para hacer programas que funcionan dentro del computador». La docente quiere corregirlo con lo que dicen las Orientaciones Curriculares (MEN, 2022). Lo más fiel al documento es decirle que los productos del pensamiento computacional",
     [("pueden ser solo informáticos o combinar medios análogos y digitales, como un robot recolector.",
       "Es correcta. El documento dice que los productos del pensamiento computacional pueden ser completamente computacionales, como la inteligencia artificial, o combinar medios análogos con digitales, como un robot recolector de muestras en la luna."),
      ("son siempre programas de software, aunque luego puedan instalarse en máquinas y artefactos análogos.",
       "Es incorrecta. Es una verdad a medias: el software sí es un producto del pensamiento computacional, pero el documento no lo reduce a programas. Reconoce productos que combinan medios análogos y digitales como parte del mismo tipo de pensamiento."),
      ("son procesos mentales que se quedan en el algoritmo y no llegan a materializarse en ningún artefacto.",
       "Es incorrecta. Confunde el proceso con su producto. El pensamiento computacional parte de pasos mentales, pero el documento habla de productos concretos, como sistemas de inteligencia artificial o robots, que aumentan la cognición humana.")],
     "A",
     "Las Orientaciones Curriculares definen el pensamiento computacional como una sucesión de pasos mentales que, combinados con toma de decisiones y procesos repetitivos, mejoran la creatividad para resolver problemas mediante sistemas informáticos y computacionales. Sobre sus productos, aclaran que pueden ser completamente computacionales, como la inteligencia artificial, o combinar medios análogos con digitales, como un robot recolector de muestras en la luna. Por eso la idea del estudiante se queda corta. Un distractor reduce todo al software y el otro deja el pensamiento sin producto. En la CNSC, recuerde que el pensamiento computacional no se encierra en la pantalla: también produce sistemas que mezclan lo físico y lo digital.",
     f"{OCU}, 3.2.1. Dimensión individual",
     "Productos del pensamiento computacional: solo informáticos (IA) o mixtos análogo-digitales (robot recolector).",
     [(OC, T_PCPROD, f"{OCU}, 3.2.1"), (OC, T_PC, f"{OCU}, 3.2.1")])

item("conocimiento", "K152", "F76", "DIS-ALGO", 2, "Identificar el pensamiento sistémico en el análisis de un artefacto",
     "En grado noveno, una estudiante analiza un molino de viento que bombea agua en una finca. Identifica el viento como entrada, las aspas, el eje y la bomba como procesos de transformación y el agua que llega al tanque como salida, y explica cómo cada parte aporta al funcionamiento del conjunto. Según las Orientaciones Curriculares (MEN, 2022), la estudiante está usando principalmente el pensamiento",
     [("sistémico, porque reconoce las partes del todo, sus relaciones y el paso de entradas a salidas.",
       "Es correcta. El documento define el pensamiento sistémico como el conjunto de actos mentales para reconocer, comprender y analizar las partes de un todo y sus relaciones, y lo ilustra con entradas, procesos de transformación y salidas."),
      ("computacional, porque descompone el artefacto en partes para luego programar una solución automática.",
       "Es incorrecta. La descomposición es una técnica del pensamiento computacional, pero su fin es resolver problemas mediante sistemas informáticos. La estudiante no diseña un algoritmo ni programa nada: analiza cómo funciona un sistema como un todo."),
      ("de diseño, porque se pone en el lugar del usuario de la finca para idear mejoras al molino de viento.",
       "Es incorrecta. El pensamiento de diseño empieza por empatizar con el usuario y proyectar soluciones. En el caso, la estudiante no propone mejoras ni piensa en el usuario: describe entradas, procesos y salidas del artefacto existente.")],
     "B",
     "Las Orientaciones Curriculares proponen cinco formas de pensar en el área. El pensamiento sistémico es el conjunto de actos mentales que permiten reconocer, comprender y analizar las partes de un todo, sus relaciones e interacciones. El documento lo ilustra con la bicicleta: entradas (los pedales), procesos de transformación (la cadena y los piñones) y salidas (el desplazamiento). La estudiante hace exactamente eso con el molino: viento como entrada, aspas y bomba como transformación, agua como salida, y la relación de cada parte con el conjunto. En la CNSC, si el caso habla de entradas, procesos, salidas y relación parte-todo, piense en el pensamiento sistémico.",
     f"{OCU}, 3.2.1. Dimensión individual",
     "Pensamiento sistémico: partes del todo + relaciones + entradas → procesos de transformación → salidas.",
     [(OC, T_BICI, f"{OCU}, 3.2.1"), (OC, T_SIST, f"{OCU}, 3.2.1")])

# ======================= L039 · PED-INCL =======================
caso("C863", "Formación para atender la discapacidad",
     "En una institución oficial de Yopal, varios docentes, entre ellos la de Tecnología, manifiestan que no han recibido formación básica para atender a estudiantes con discapacidad. El rector ya organizó dos talleres internos con la docente de apoyo, pero los docentes piden que el tema se incluya de manera permanente en la formación que se ofrece a los docentes del municipio y en la inducción de los nuevos nombrados.")
item("caso", "Q992", "C863", "PED-INCL", 3, "Distinguir responsabilidades de formación docente en educación inclusiva",
     "Según el Decreto 1421 de 2017, la petición de los docentes corresponde atenderla a",
     [("la Secretaría de Educación, que incluye esa formación en el plan territorial y en la inducción docente.",
       "Es correcta. El decreto asigna a la secretaría de educación incluir en el plan territorial de formación docente la formación básica para atender a estudiantes con discapacidad y fortalecerla en la inducción y reinducción de docentes y directivos."),
      ("el establecimiento educativo, que incluye esa formación en su plan de mejoramiento y en la inducción anual.",
       "Es incorrecta. Es una verdad a medias: el establecimiento sí debe adelantar procesos de formación docente internos con enfoque inclusivo, como los talleres del rector. Pero la petición apunta a la formación del municipio y a la inducción, que es tarea territorial."),
      ("el Ministerio de Educación, que define esa formación para cada municipio y dirige la inducción de nombrados.",
       "Es incorrecta. El Ministerio orienta la política nacional, pero el decreto no le asigna definir la formación de cada municipio ni dirigir la inducción. Esa responsabilidad está en la lista de la secretaría de la entidad territorial certificada.")],
     "A",
     "El caso distingue dos niveles de formación. El Decreto 1421 de 2017 pide al establecimiento educativo adelantar procesos de formación docente internos con enfoque de educación inclusiva, y eso ya lo hizo el rector. Pero los docentes piden algo distinto: que el tema entre de forma permanente en la formación del municipio y en la inducción de los nuevos. Esa tarea es de la secretaría de educación, que debe incluir en el plan territorial de formación docente la formación básica para atender a estudiantes con discapacidad y fortalecerla en los procesos de inducción y reinducción. En la CNSC, fíjese en la palabra «territorial»: remite a la secretaría de la entidad certificada.",
     f"{DECB}, num. 8; lit. c, num. 12",
     "Plan territorial de formación e inducción = secretaría; formación interna = establecimiento.",
     [(D1421, T_FORM, f"{DECB}, num. 8"), (D1421, T_INT, f"{DECC}, num. 12")])

caso("C864", "Contenidos digitales para un estudiante ciego",
     "La docente de Tecnología de grado séptimo tiene un estudiante ciego y busca aplicaciones y contenidos digitales accesibles para sus clases. En la reunión de área, un colega le comenta que, según el Decreto 1421 de 2017, existe una entidad encargada de diseñar, adaptar y desarrollar esas aplicaciones en coordinación con el Ministerio TIC, el INCI y el Insor.")
item("caso", "Q993", "C864", "PED-INCL", 1, "Reconocer la responsabilidad del MEN en contenidos digitales accesibles",
     "Según el Decreto 1421 de 2017, la entidad a la que se refiere el colega es",
     [("la Secretaría de Educación, porque debe considerar los materiales tecnológicos accesibles en la dotación.",
       "Es incorrecta. La secretaría sí debe considerar en la dotación de los establecimientos oficiales materiales tecnológicos accesibles, pero eso es dotar, no diseñar ni desarrollar aplicaciones con el Ministerio TIC, el INCI y el Insor."),
      ("el Ministerio de Educación Nacional, porque la norma le asigna esa tarea junto con esas entidades.",
       "Es correcta. Entre las responsabilidades del Ministerio de Educación, el decreto incluye diseñar, adaptar y desarrollar, en coordinación con el Ministerio TIC, el INCI y el Insor, aplicaciones y contenidos digitales accesibles que eliminen barreras."),
      ("el establecimiento educativo, porque debe elaborar los ajustes razonables que requiere cada estudiante.",
       "Es incorrecta. El establecimiento sí define ajustes razonables en el PIAR de cada estudiante, pero el decreto no le encarga desarrollar aplicaciones digitales accesibles en coordinación con entidades nacionales como el INCI y el Insor.")],
     "B",
     "El Decreto 1421 de 2017 reparte responsabilidades entre el Ministerio, las secretarías y los establecimientos. Al Ministerio de Educación Nacional le corresponde diseñar, adaptar y desarrollar, en coordinación con el Ministerio TIC, el INCI y el Insor, aplicaciones y contenidos digitales accesibles que faciliten la eliminación de barreras de acceso al conocimiento y a la información. La secretaría, en cambio, debe considerar los materiales tecnológicos accesibles en la dotación de los establecimientos oficiales. La pista del enunciado está en la coordinación con entidades del orden nacional. En la CNSC, asocie el desarrollo de contenidos digitales accesibles con el Ministerio y la dotación con la secretaría.",
     f"{DECA}, num. 11; lit. b, num. 10",
     "Contenidos digitales accesibles con MinTIC, INCI e Insor = MEN; dotación accesible = secretaría.",
     [(D1421, T_APPS, f"{DECA}, num. 11"), (D1421, T_DOT, f"{DECB}, num. 10")])

caso("C865", "Sin diagnóstico todavía",
     "En marzo llega a grado sexto un estudiante que, según su madre, tiene dificultades para ver el tablero y para leer textos pequeños, pero aún no tiene diagnóstico ni concepto médico. La docente de Tecnología propone esperar a que la familia traiga el diagnóstico antes de hacer cualquier ajuste en sus clases, porque «la secretaría es la que se encarga de eso con el sector salud».")
item("caso", "Q994", "C865", "PED-INCL", 3, "Ajustes razonables sin diagnóstico médico",
     "Según el Decreto 1421 de 2017, la afirmación correcta frente a la propuesta de la docente es que",
     [("los ajustes pueden empezar por las barreras observadas, porque no dependen de un diagnóstico médico.",
       "Es correcta. El decreto dice que la realización de los ajustes razonables no depende de un diagnóstico médico de deficiencia, sino de las barreras que impiden el pleno goce del derecho a la educación. La docente puede actuar ya sobre las barreras visibles."),
      ("los ajustes deben esperar el diagnóstico, porque la secretaría lo gestiona junto con el sector salud.",
       "Es incorrecta. Mezcla un dato cierto con una conclusión falsa: la secretaría sí articula con salud los procesos de diagnóstico, pero el decreto aclara que los ajustes razonables no dependen de ese diagnóstico. Esperar deja al estudiante con las barreras."),
      ("los ajustes solo proceden con certificación, porque el registro en el Simat exige ese documento médico.",
       "Es incorrecta. Cuando el estudiante no tiene diagnóstico, el decreto ordena matricularlo y registrarlo en el Simat con base en la información de la familia. El registro no exige certificación previa, y los ajustes tampoco dependen de ella.")],
     "A",
     "El caso mezcla dos reglas del Decreto 1421 de 2017. Es cierto que la secretaría de educación articula con la secretaría de salud los procesos de diagnóstico, y que un estudiante sin diagnóstico se registra en el Simat con la información de la familia. Pero la definición de ajustes razonables es clara: su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que impiden el pleno goce del derecho a la educación. Por eso la docente no debe esperar: puede ajustar tamaño de letra, ubicación y materiales desde ya. En la CNSC, la respuesta correcta nunca condiciona los ajustes a un diagnóstico.",
     f"{DECB}, num. 7; art. 2.3.3.5.1.4, num. 4; art. 2.3.3.5.2.3.3",
     "Ajustes razonables: dependen de las barreras, no del diagnóstico. El diagnóstico lo gestiona la secretaría con salud.",
     [(D1421, T_SALUD, f"{DECB}, num. 7"), (D1421, T_AJD, "Decreto 1075 de 2015, art. 2.3.3.5.1.4, num. 4 (Decreto 1421 de 2017)"),
      (D1421, T_SIMAT, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.3, num. 1 (Decreto 1421 de 2017)")])

# ======================= L040 · DIS-CTS / PED-CURR =======================
caso("C866", "El área como curso de manejo de aparatos",
     "En la revisión del plan de área, un colega propone que Tecnología e Informática se dedique solo a enseñar a manejar el computador, el celular y los programas de oficina, porque «para eso están las políticas del Gobierno sobre tecnología». La docente de Tecnología revisa lo que dicen las Orientaciones Curriculares sobre las políticas nacionales en que se apoya el área.")
item("caso", "Q995", "C866", "DIS-CTS", 2, "Sentido de las políticas nacionales que fundamentan el área",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), la respuesta más fiel al documento es que esas políticas",
     [("fomentan el uso eficiente de los dispositivos digitales para que los estudiantes sean buenos usuarios.",
       "Es incorrecta. Se queda con la primera palabra de la lista. El documento habla de uso, pero también de adopción, adaptación y generación crítica y ética, y de valoración y evaluación de los productos; reducirlo al uso eficiente repite la propuesta del colega."),
      ("fomentan la adopción de tecnologías importadas mientras el país crea su propia industria de software.",
       "Es incorrecta. El documento no plantea una etapa de dependencia tecnológica. Al contrario, espera que la generación de productos contribuya a la transformación de la cultura y al fortalecimiento de la identidad local, regional y nacional."),
      ("fomentan el uso, la adaptación y la generación crítica y ética de productos tecnológicos e informáticos.",
       "Es correcta. Las Orientaciones dicen que las políticas nacionales fundamentan y fomentan el uso, adopción, adaptación y generación crítica y ética de los productos tecnológicos e informáticos, así como su valoración, administración y evaluación.")],
     "C",
     "Las Orientaciones Curriculares citan varias políticas nacionales, como Tecnologías para aprender, Confianza y Seguridad Digital y la Política de Ciencia, Tecnología e Innovación. Según el documento, estas políticas fundamentan y fomentan el uso, la adopción, la adaptación y la generación crítica y ética de los productos tecnológicos e informáticos, así como su valoración, administración y evaluación. La palabra clave es «generación crítica y ética»: el área no forma solo usuarios de aparatos. La propuesta del colega se queda en el uso instrumental, que el documento supera. En la CNSC, desconfíe de las opciones que reducen el área al manejo de dispositivos o programas.",
     f"{OCU}, 1.3. Contexto de la actualización",
     "Políticas nacionales: uso, adopción, adaptación y generación crítica y ética; no solo manejo de aparatos.",
     [(OC, T_POLIT, f"{OCU}, 1.3")])

caso("C867", "Un plan de área para Casanare",
     "Una institución de Yopal va a actualizar su plan de área de Tecnología e Informática. Un directivo propone copiar sin cambios el plan de un colegio de Bogotá que obtuvo buenos resultados. La docente de Tecnología quiere argumentar, con las Orientaciones Curriculares, qué debe tener en cuenta el plan para aportar al desarrollo de la región.")
item("caso", "Q996", "C867", "PED-CURR", 3, "Contextualizar el currículo del área según el desarrollo regional",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), el argumento más fiel al documento es que el plan debe",
     [("atender el desarrollo regional según las necesidades y posibilidades tecnológicas propias de Casanare.",
       "Es correcta. El documento pide una educación en tecnología que aporte al desarrollo regional acorde con sus necesidades y posibilidades tecnológicas, determinadas por sus características sociodemográficas, históricas y temporales. Copiar otro plan ignora ese contexto."),
      ("seguir el plan de Bogotá y reforzar allí los contenidos de inteligencia artificial y analítica de datos.",
       "Es incorrecta. El documento sí destaca la inteligencia artificial y la analítica, pero dentro de un desarrollo regional acorde con sus necesidades. Adoptar sin cambios un plan de otra ciudad deja de lado las características propias de Casanare."),
      ("reducir la informática a lo básico y concentrarse solo en las tecnologías agropecuarias y petroleras.",
       "Es incorrecta. Contextualizar no es cerrar el área a lo local. El documento pide competencias digitales y tecnologías avanzadas para todo el país, y a la vez reducir las brechas entre campo y ciudad, no renunciar a la informática.")],
     "A",
     "Las Orientaciones Curriculares dicen que el área renueva sus propósitos para aportar, entre otros, al desarrollo regional acorde con sus necesidades y posibilidades tecnológicas, determinadas por sus características sociodemográficas, históricas y temporales. Por eso el plan de área no se copia: se construye con el contexto. Los dos distractores fallan por extremos opuestos. Uno adopta un plan ajeno, aunque agregue tecnologías avanzadas; el otro cierra el área a lo local y renuncia a las competencias digitales, contra el propósito de reducir brechas entre campo y ciudad. En la CNSC, la respuesta correcta suele combinar lo global con las necesidades y posibilidades de la región.",
     f"{OCU}, 1.3. Contexto de la actualización",
     "Plan de área: responde al desarrollo regional según necesidades y posibilidades tecnológicas del territorio.",
     [(OC, T_REG, f"{OCU}, 1.3")])

# ======================= L041 · DIS =======================
caso("C868", "Simular antes de construir",
     "En grado décimo, la docente propone que los estudiantes usen una hoja de cálculo para modelar cuánta agua recogería un sistema de captación de lluvia en el colegio según el área del techo y los meses del año, y predecir si alcanza para regar la huerta. Un acudiente pregunta en la reunión qué aporta esa actividad al estudio de la informática.")
item("caso", "Q997", "C868", "DIS-ALGO", 2, "Aporte de la informática a la predicción y el modelamiento",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), la respuesta más fiel al documento es que la actividad",
     [("entrena a los estudiantes en el uso de fórmulas de la hoja de cálculo que luego usarán en la oficina.",
       "Es incorrecta. Se queda en el manejo instrumental del programa. La hoja de cálculo es solo el medio; lo que el documento valora es el modo de pensar y la abstracción que permiten predecir y modelar una situación real."),
      ("promueve formas de abstracción usadas para la predicción y el modelamiento de experiencias reales.",
       "Es correcta. El documento dice que el estudio de la informática promueve diversos modos de pensar y formas de abstracción usadas en y para la predicción, diseño y modelamiento de experiencias que permiten intervenir el mundo."),
      ("sirve sobre todo para practicar matemáticas, porque el cálculo del agua pertenece a esa otra área.",
       "Es incorrecta. La actividad sí integra matemáticas, pero el documento explica su valor desde la informática: modelar y predecir para intervenir el mundo. Negar su aporte al área desconoce ese propósito formativo propio.")],
     "B",
     "Las Orientaciones Curriculares explican que el estudio de la informática en la escuela contribuye al pensamiento computacional, algorítmico y sistémico, y que promueve diversos modos de pensar y formas de abstracción usadas en y para la predicción, diseño y modelamiento de experiencias que permiten intervenir el mundo. La actividad de la docente hace exactamente eso: modela la captación de lluvia para predecir si el agua alcanza para la huerta. El valor no está en las fórmulas, sino en la abstracción que permite anticipar y decidir. En la CNSC, cuando una actividad modela o simula para predecir, asóciela con este aporte de la informática.",
     f"{OCU}, 2.1. ¿Qué es el área de Tecnología e Informática?",
     "Informática escolar: abstracción para predecir, diseñar y modelar experiencias que intervienen el mundo.",
     [(OC, T_ABST, f"{OCU}, 2.1")])

caso("C869", "Una unidad sobre el teléfono celular",
     "En grado octavo, tres docentes de Tecnología de la misma institución presentan su propuesta para una unidad sobre el teléfono celular. La primera propone que los estudiantes analicen cómo funciona por dentro y diseñen una funda que mejore su uso. La segunda, que debatan cómo el celular ha cambiado la comunicación en sus familias. La tercera propone combinar el análisis de su funcionamiento, el debate sobre sus efectos en la comunidad y la historia de cómo pasó del teléfono fijo al inteligente.")
item("caso", "Q998", "C869", "DIS-DIDAC", 3, "Tecnología escolar como sistema integrado de dimensiones",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), la propuesta que mejor corresponde a la tecnología como conocimiento escolar es la",
     [("primera, porque el análisis del funcionamiento y el diseño desarrollan el pensamiento tecnológico.",
       "Es incorrecta. La propuesta sí trabaja la dimensión individual, es decir, las formas de pensar y hacer. Pero deja por fuera las dimensiones social e histórico contextual, que el documento pide fomentar de manera integrada."),
      ("segunda, porque el debate sobre los efectos familiares forma ciudadanos críticos frente al celular.",
       "Es incorrecta. Trabaja bien la dimensión social y la postura crítica, pero solo una de las tres. Sin analizar el artefacto ni su evolución, la unidad no corresponde al sistema integrado que describe el documento."),
      ("tercera, porque integra las dimensiones individual, social e histórico contextual del mismo artefacto.",
       "Es correcta. El documento define la tecnología como conocimiento escolar como un sistema integrado que fomenta las dimensiones individual, social e histórico contextual. La tercera propuesta trabaja las tres sobre el mismo artefacto.")],
     "C",
     "Las Orientaciones Curriculares dicen que la tecnología como conocimiento escolar es un sistema integrado en el que se fomenta el desarrollo de las dimensiones individual, social e histórico contextual de la tecnología y la informática. Las tres propuestas son razonables, pero solo una integra las tres dimensiones: la tercera analiza el funcionamiento (individual), debate los efectos en la comunidad (social) y estudia la evolución del teléfono (histórico contextual). Las otras dos trabajan una sola dimensión cada una. En la CNSC, cuando varias opciones son pedagógicamente válidas, gana la que responde con más exactitud a lo que pide el documento, aquí la palabra «integrado».",
     f"{OCU}, 2.1. ¿Qué es el área de Tecnología e Informática?",
     "Tecnología escolar = sistema integrado: dimensiones individual + social + histórico contextual.",
     [(OC, T_SISINT, f"{OCU}, 2.1")])

# ======================= L042 · NOR-SIST =======================
caso("C870", "Educación sexual y convivencia",
     "En una reunión de docentes, la orientadora explica que la Ley 1620 de 2013 articula la convivencia escolar con la promoción de los derechos sexuales y reproductivos. Un docente pregunta cuál instancia del Sistema Nacional de Convivencia Escolar coordina las políticas de derechos sexuales y reproductivos con la Comisión Nacional Intersectorial creada para ese fin.")
item("caso", "Q999", "C870", "NOR-SIST", 3, "Instancia que coordina con la Comisión Nacional Intersectorial de DSR",
     "Según la Ley 1620 de 2013, la respuesta correcta a la pregunta del docente es",
     [("el comité municipal de convivencia escolar, que coordina las políticas con esa comisión en su territorio.",
       "Es incorrecta. Los comités municipales coordinan las funciones y acciones del Sistema en su jurisdicción, pero el parágrafo que menciona a la Comisión Nacional Intersectorial se refiere a otra instancia, la del nivel nacional."),
      ("el Comité Nacional de Convivencia Escolar, que coordina lo pertinente con esa comisión nacional.",
       "Es correcta. El parágrafo del artículo 8 dice que, en las políticas sobre derechos sexuales y reproductivos, el Comité Nacional de Convivencia Escolar coordinará lo pertinente con la Comisión Nacional Intersectorial para la Promoción de esos derechos."),
      ("el comité escolar de convivencia, que coordina directamente con esa comisión los casos del colegio.",
       "Es incorrecta. El comité escolar atiende la convivencia en la institución y activa la ruta, pero la ley no le asigna coordinar políticas con la Comisión Nacional Intersectorial. La coordinación de políticas es del nivel nacional.")],
     "B",
     "La Ley 1620 de 2013 organiza el Sistema en tres niveles: nacional, territorial y escolar. El parágrafo del artículo 8 dice que, en cuanto a las políticas de promoción, ejercicio y garantía de los derechos sexuales y reproductivos, el Comité Nacional de Convivencia Escolar coordinará lo pertinente con la Comisión Nacional Intersectorial para la Promoción de los Derechos Sexuales y Reproductivos. Los distractores usan instancias reales del Sistema, pero de otro nivel: el comité municipal coordina en su territorio y el escolar atiende los casos del colegio. En la CNSC, empareje el nivel: una comisión nacional se coordina con el comité nacional.",
     "Ley 1620 de 2013, art. 8, parágrafo",
     "Políticas de derechos sexuales y reproductivos: Comité Nacional ↔ Comisión Nacional Intersectorial.",
     [(L1620, T_DSR, "Ley 1620 de 2013, art. 8, parágrafo")])

caso("C871", "¿Quién representa al ICBF?",
     "La docente de Tecnología integra el comité escolar de convivencia de un colegio oficial de Yopal y asiste como invitada a una sesión del comité municipal de convivencia escolar. Al revisar la lista de asistentes, encuentra que por el Instituto Colombiano de Bienestar Familiar asiste un funcionario del municipio y un compañero le pregunta si no debería venir el director regional.")
item("caso", "Q1000", "C871", "NOR-SIST", 2, "Conformación del comité municipal de convivencia escolar",
     "Según la Ley 1620 de 2013, en el comité municipal de Yopal al ICBF lo representa",
     [("el Director Regional del ICBF, porque es el único representante que la ley prevé para esa entidad.",
       "Es incorrecta. La ley prevé al Director Regional, pero solo para los comités departamentales. Para los municipios prevé otra figura, el Coordinador del Centro Zonal del ICBF, así que no es el único representante posible."),
      ("el Defensor de Familia del ICBF, porque es el funcionario que atiende los casos de restablecimiento.",
       "Es incorrecta. El Defensor de Familia sí actúa en el restablecimiento de derechos, pero la ley no lo nombra como integrante del comité municipal. La representación del ICBF en los municipios corresponde al Coordinador del Centro Zonal."),
      ("el Coordinador del Centro Zonal del ICBF, porque es la figura que la ley prevé en los municipios.",
       "Es correcta. El artículo 9 dice que integra los comités el Director Regional del ICBF en los departamentos o el Coordinador del Centro Zonal del ICBF en los municipios. En el comité municipal de Yopal corresponde el coordinador zonal.")],
     "C",
     "La Ley 1620 de 2013 establece que los comités municipales, distritales y departamentales de convivencia escolar son de carácter permanente y enumera sus integrantes. Sobre el ICBF, el artículo 9 distingue dos niveles: el Director Regional en los departamentos o el Coordinador del Centro Zonal en los municipios. Como el caso ocurre en el comité municipal de Yopal, quien representa al ICBF es el Coordinador del Centro Zonal. La trampa está en el Director Regional: es una figura real de la misma lista, pero del nivel departamental. En la CNSC, lea con cuidado las normas que separan integrantes según el nivel territorial.",
     "Ley 1620 de 2013, art. 9, num. 5",
     "ICBF en comités de convivencia: Director Regional (departamento) o Coordinador del Centro Zonal (municipio).",
     [(L1620, T_ICBF, "Ley 1620 de 2013, art. 9, num. 5"), (L1620, T_MUN, "Ley 1620 de 2013, art. 9")])

# ======================= L043 · PED-EVAL-NORM =======================
caso("C872", "La regla del 20 %",
     "En la primera reunión de padres del año, una madre afirma que «por ley nacional» un estudiante pierde el año si falta a más del 20 % de las clases, y pide que la docente de Tecnología lo aplique desde ya. La docente no encuentra ese porcentaje en el Decreto 1075 de 2015 y revisa qué dice la norma sobre la asistencia y la promoción.")
item("caso", "Q1001", "C872", "PED-EVAL-NORM", 2, "Quién define el porcentaje de asistencia para la promoción",
     "Según el Decreto 1075 de 2015, la respuesta correcta para la madre es que el porcentaje de asistencia que incide en la promoción",
     [("lo fija la ley nacional para todos los colegios, y cada docente lo aplica en su área durante el año.",
       "Es incorrecta. Repite la idea de la madre. El decreto no fija un porcentaje nacional de asistencia: dice expresamente que cada establecimiento educativo lo define. La docente tampoco puede aplicar una regla que no esté en el sistema institucional."),
      ("lo define cada establecimiento educativo, de acuerdo con los criterios de su sistema de evaluación.",
       "Es correcta. El decreto dice que cada establecimiento determinará los criterios de promoción de acuerdo con su sistema institucional de evaluación y que definirá el porcentaje de asistencia que incida en la promoción del estudiante."),
      ("lo decide cada docente de área, según la intensidad horaria y la importancia de sus propias clases.",
       "Es incorrecta. Los docentes participan en la construcción del sistema de evaluación, pero el decreto asigna la definición al establecimiento educativo. Un porcentaje distinto por docente rompería la unidad de los criterios de promoción.")],
     "B",
     "El Decreto 1075 de 2015, que recoge el Decreto 1290 de 2009, dice que cada establecimiento educativo determinará los criterios de promoción escolar de acuerdo con su sistema institucional de evaluación y que el mismo establecimiento definirá el porcentaje de asistencia que incida en la promoción del estudiante. No hay un porcentaje nacional único ni uno distinto por docente. Por eso la docente debe remitir a la madre al sistema institucional de evaluación de su colegio, donde está la regla vigente. En la CNSC, desconfíe de las opciones que atribuyen a la ley nacional un porcentaje o un número que la norma deja en manos de la institución.",
     f"{PROM}",
     "Porcentaje de asistencia para la promoción: lo define cada establecimiento en su SIEE, no la ley nacional.",
     [(D1075, T_ASIS, PROM), (D1075, T_CRIT, PROM)])

caso("C873", "Informes que nadie entiende",
     "En una institución oficial, los informes de periodo solo muestran una columna de notas numéricas por área. Varios acudientes se quejan en el consejo de padres de que no entienden qué aprendieron sus hijos ni en qué deben mejorar. El consejo académico revisa qué elemento del sistema institucional de evaluación debe ajustarse para atender esta queja.")
item("caso", "Q1002", "C873", "PED-EVAL-NORM", 3, "Estructura de los informes en el SIEE",
     "Según el Decreto 1075 de 2015, el elemento del sistema institucional de evaluación que debe ajustarse es",
     [("la periodicidad de entrega de informes, para que los acudientes reciban noticias de sus hijos más seguido.",
       "Es incorrecta. La periodicidad también es un elemento del sistema de evaluación, pero la queja no es por la frecuencia. Los acudientes sí reciben los informes; lo que no entienden es su contenido. Entregar más seguido el mismo informe no resuelve el problema."),
      ("la escala de valoración institucional, para que las notas numéricas se cambien por desempeños nacionales.",
       "Es incorrecta. Cada institución define su escala y expresa su equivalencia con la nacional, pero cambiar números por palabras como «alto» o «básico» no dice qué aprendió el estudiante ni en qué debe mejorar, que es lo que piden los acudientes."),
      ("la estructura de los informes, para que sean claros, comprensibles y den información integral del avance.",
       "Es correcta. El sistema de evaluación debe contener la estructura de los informes de los estudiantes, para que sean claros, comprensibles y den información integral del avance en la formación. Eso responde a la queja de los acudientes.")],
     "C",
     "El Decreto 1075 de 2015 enumera lo que debe contener el sistema institucional de evaluación. Entre esos elementos están la periodicidad de entrega de informes y la estructura de los informes, para que sean claros, comprensibles y den información integral del avance en la formación. La queja de los acudientes no es sobre cuándo llegan los informes, sino sobre qué dicen: una columna de notas no explica avances ni dificultades. Por eso el elemento que debe ajustarse es la estructura. Los distractores nombran elementos reales del sistema, pero que no responden a la queja. En la CNSC, empareje el problema del caso con el elemento exacto de la norma.",
     f"{SIEE}, nums. 8 y 9",
     "Informes claros, comprensibles e integrales = estructura de los informes (SIEE). Frecuencia = periodicidad.",
     [(D1075, T_INFOR, f"{SIEE}, num. 9"), (D1075, T_PERIO, f"{SIEE}, num. 8")])

caso("C874", "Logros pendientes al cierre",
     "Al terminar el año, tres estudiantes de grado noveno quedaron con logros sin alcanzar en Tecnología e Informática. La docente había hecho seguimiento durante los cuatro periodos, con planes de mejoramiento en cada uno. Ahora el rector le pide revisar qué elemento del sistema institucional de evaluación define lo que la institución debe ofrecer a estos estudiantes para resolver esos logros que quedaron sin alcanzar.")
item("caso", "Q1003", "C874", "PED-EVAL-NORM", 3, "Estrategias de apoyo frente a situaciones pedagógicas pendientes",
     "Según el Decreto 1075 de 2015, el elemento del sistema institucional de evaluación que debe revisar la docente es",
     [("las estrategias de apoyo necesarias para resolver situaciones pedagógicas pendientes de los estudiantes.",
       "Es correcta. El sistema de evaluación debe contener las estrategias de apoyo necesarias para resolver situaciones pedagógicas pendientes. Es el elemento que corresponde a lo que la institución ofrece cuando, al cierre, quedan logros sin alcanzar."),
      ("las acciones de seguimiento para el mejoramiento de los desempeños de los estudiantes durante el año.",
       "Es incorrecta. Es el elemento más cercano, pero el decreto lo ubica durante el año escolar, y la docente ya lo aplicó en los cuatro periodos. El caso pregunta por lo que se ofrece cuando ya quedaron situaciones pendientes al cierre."),
      ("los criterios de evaluación y promoción, para decidir si los estudiantes repiten el grado por esos logros.",
       "Es incorrecta. Los criterios de promoción son parte del sistema, pero deciden si el estudiante es promovido, no qué se le ofrece para superar lo pendiente. El rector pregunta por el apoyo que la institución debe brindar.")],
     "A",
     "El Decreto 1075 de 2015 distingue dos elementos del sistema institucional de evaluación que suelen confundirse. Las acciones de seguimiento para el mejoramiento de los desempeños ocurren durante el año escolar, y la docente ya las aplicó con planes de mejoramiento en cada periodo. Las estrategias de apoyo necesarias para resolver situaciones pedagógicas pendientes son las que se activan cuando, como en el caso, quedan logros sin alcanzar. Los criterios de promoción, por su parte, deciden si el estudiante pasa o no, pero no definen el apoyo. En la CNSC, fíjese en el momento: durante el año es seguimiento; frente a lo pendiente son estrategias de apoyo.",
     f"{SIEE}, nums. 4 y 6",
     "Durante el año: acciones de seguimiento. Logros pendientes: estrategias de apoyo (SIEE).",
     [(D1075, T_APOYO, f"{SIEE}, num. 6"), (D1075, T_SEGUI, f"{SIEE}, num. 4")])

# ======================= DIS-DIDAC · Guía 30 =======================
caso("C875", "El humo de las quemas",
     "En la temporada seca, el humo de las quemas de potreros cercanos llega a las aulas de un colegio de Yopal y varios estudiantes faltan por problemas respiratorios. La docente de Tecnología de grado séptimo quiere aprovechar la situación para iniciar una unidad y revisa las pistas que la Guía 30 ofrece a los maestros para empezar a trabajar la formación en tecnología.")
item("caso", "Q1004", "C875", "DIS-DIDAC", 2, "Análisis de situaciones del entorno como estrategia del área",
     "La estrategia que mejor corresponde a la pista de la Guía 30 sobre el análisis de situaciones sociales y naturales es",
     [("proyectar un documental sobre el cambio climático global y pedir un resumen escrito de sus ideas principales.",
       "Es incorrecta. El tema es pertinente, pero la pista de la Guía 30 parte de las situaciones del entorno y de la tecnología relacionada con ellas. Un documental global con resumen no analiza la situación que viven los estudiantes ni sus efectos en su comunidad."),
      ("analizar con los estudiantes las técnicas de quema y sus alternativas, y sus efectos en la vida del barrio.",
       "Es correcta. La Guía 30 dice que las situaciones del entorno relacionadas con la tecnología son fuentes de reflexión y aprendizaje muy valiosas para identificar sus efectos en el mejoramiento o el deterioro de la calidad de vida de la comunidad."),
      ("construir con los estudiantes un purificador de aire siguiendo paso a paso un instructivo de internet.",
       "Es incorrecta. Construir es una acción propia del área, pero seguir un instructivo sin analizar la situación deja de lado la reflexión sobre cómo una práctica técnica afecta la calidad de vida, que es el centro de esta pista de la Guía 30.")],
     "B",
     "Entre las pistas para maestros exploradores e innovadores, la Guía 30 incluye el análisis de situaciones sociales y naturales: las situaciones del entorno relacionadas con la tecnología son fuentes de reflexión y aprendizaje muy valiosas para identificar sus efectos en el mejoramiento o el deterioro de la calidad de vida de la comunidad local, del país y del mundo. La quema de potreros es una práctica técnica con alternativas y con efectos visibles en los estudiantes. Analizarla con ellos sigue la pista al pie de la letra. Las otras opciones son actividades válidas, pero no parten del entorno ni analizan sus efectos. En la CNSC, prefiera la estrategia que parte de la realidad local.",
     f"{G30U}",
     "Pista Guía 30: situaciones del entorno + tecnología → reflexionar sobre efectos en la calidad de vida.",
     [(G30, T_SIT, G30U)])

caso("C876", "La feria de la ciencia y la tecnología",
     "La institución organiza su primera feria de la ciencia y la tecnología. En la reunión de área, un colega propone que solo participen los cinco mejores proyectos de cada grado, elegidos por nota, para «dar buena imagen» ante los visitantes de la Secretaría. La docente de Tecnología revisa lo que dice la Guía 30 sobre el sentido de estas ferias.")
item("caso", "Q1005", "C876", "DIS-DIDAC", 2, "Sentido formativo de las ferias de ciencia y tecnología",
     "Según la Guía 30, la feria debe entenderse principalmente como",
     [("un concurso para seleccionar a los mejores estudiantes y representar al colegio en eventos externos.",
       "Es incorrecta. Repite la lógica del colega: convierte la feria en un filtro de los mejores. La Guía 30 la presenta como un espacio de encuentro y divulgación donde los estudiantes se interesan por la tecnología y comparten su creatividad."),
      ("un instrumento para calificar el proyecto final del periodo con la participación de jurados externos.",
       "Es incorrecta. La feria puede mostrar productos evaluados en clase, pero la Guía 30 no la plantea como un mecanismo de calificación. Su sentido es despertar interés por la tecnología y estimular y compartir la creatividad."),
      ("un espacio para divulgar proyectos escolares donde los estudiantes se interesan por la tecnología.",
       "Es correcta. La Guía 30 dice que en estos espacios de encuentro y divulgación de proyectos escolares los estudiantes pueden interesarse por un aspecto de la tecnología y que las ferias pueden ser el primer escenario para estimular y compartir su creatividad.")],
     "C",
     "La Guía 30 incluye las ferias de la ciencia y la tecnología entre sus pistas para maestros. Las describe como espacios de encuentro y divulgación de proyectos escolares en los que los estudiantes pueden sentirse interesados por un aspecto de la tecnología como objeto de estudio, y agrega que pueden ser el primer escenario para estimular y compartir la creatividad de las nuevas generaciones. Limitar la participación a los mejores por nota contradice ese sentido, porque deja por fuera a quienes más necesitan ese primer escenario. En la CNSC, en las preguntas de didáctica, prefiera las opciones que amplían la participación y el interés sobre las que solo seleccionan o califican.",
     f"{G30U}",
     "Feria de ciencia y tecnología (Guía 30): encuentro, divulgación, interés por la tecnología y creatividad.",
     [(G30, T_FERIA, G30U)])

# ======================= NOR-ESTATUTO · Decreto 1278 =======================
caso("C877", "¿Para qué la formación en servicio?",
     "Una docente nombrada en propiedad bajo el Decreto 1278 de 2002 duda si inscribirse en un diplomado de la secretaría sobre nuevas herramientas para enseñar programación. Un colega le dice que la formación en servicio «solo sirve para sumar puntos y subir en el escalafón». Ella revisa qué dice el estatuto sobre la formación y capacitación docente.")
item("caso", "Q1006", "C877", "NOR-ESTATUTO", 2, "Finalidad de la formación y capacitación docente",
     "Según el Decreto 1278 de 2002, la formación de los educadores en servicio debe",
     [("servir principalmente para acumular requisitos de ascenso y mejorar la asignación salarial del docente.",
       "Es incorrecta. Repite la idea del colega. El artículo 38 no menciona el ascenso ni el salario como finalidad: habla de mejorar la calidad de la educación y del desarrollo profesional del docente para lograr un mejor desempeño."),
      ("contribuir al mejoramiento de la calidad de la educación y al desarrollo y crecimiento profesional del docente.",
       "Es correcta. El artículo 38 dice que la formación, capacitación, actualización y perfeccionamiento de los educadores en servicio debe contribuir de manera sustancial al mejoramiento de la calidad de la educación y a su desarrollo y crecimiento profesional."),
      ("depender solo de la iniciativa de cada docente, sin relación con la calidad del servicio educativo.",
       "Es incorrecta. El decreto vincula de forma expresa la formación en servicio con la calidad de la educación y con un mejor cumplimiento de las funciones. Además, dice que el Gobierno Nacional reglamentará sus mecanismos, formas y alcances.")],
     "B",
     "El artículo 38 del Decreto 1278 de 2002 dice que la formación, capacitación, actualización y perfeccionamiento de los educadores en servicio debe contribuir de manera sustancial al mejoramiento de la calidad de la educación y a su desarrollo y crecimiento profesional, y que estará dirigida especialmente a su profesionalización y especialización para lograr un mejor desempeño. El diplomado sobre herramientas para enseñar programación encaja en esa finalidad: actualiza conocimientos y técnicas para cumplir mejor sus funciones. Los distractores reducen la formación al ascenso o la desligan de la calidad. En la CNSC, la formación docente se justifica siempre por la calidad y el desempeño.",
     "Decreto 1278 de 2002, art. 38",
     "Formación en servicio (art. 38): calidad de la educación + desarrollo profesional + mejor desempeño.",
     [(D1278, T_F38, "Decreto 1278 de 2002, art. 38"), (D1278, T_F38B, "Decreto 1278 de 2002, art. 38")])

# ======================= LC-LIT =======================
caso("C878", "Un fragmento de la Guía 30",
     "Lea este fragmento de la Guía 30 del MEN: «Aunque sabemos que cada entorno plantea retos diversos y que cada institución educativa ajustará estas orientaciones de acuerdo con sus necesidades específicas y con las de su comunidad, proponemos algunas reflexiones para comenzar a trabajar la formación en tecnología: El manejo creativo de la incertidumbre y la posibilidad de formular muchas respuestas a una pregunta, propician la innovación y la invención. En un mundo globalizado y caracterizado por constantes cambios, las instituciones educativas y los docentes se enfrentan al doble reto de formar para el presente y, en especial, para el futuro.»")
item("caso", "Q1007", "C878", "LC-LIT", 2, "Identificar información explícita en un texto orientador",
     "Según el fragmento, lo que propicia la innovación y la invención es",
     [("el manejo creativo de la incertidumbre y la posibilidad de formular muchas respuestas a una pregunta.",
       "Es correcta. El texto lo dice de forma explícita: el manejo creativo de la incertidumbre y la posibilidad de formular muchas respuestas a una pregunta propician la innovación y la invención. Es información literal que solo hay que localizar."),
      ("el doble reto de formar para el presente y, en especial, para el futuro en un mundo globalizado.",
       "Es incorrecta. El doble reto aparece en el fragmento, pero como algo que enfrentan las instituciones y los docentes, no como aquello que propicia la innovación. Confunde dos ideas cercanas que el texto presenta por separado."),
      ("el ajuste de las orientaciones que cada institución hace según las necesidades de su comunidad.",
       "Es incorrecta. El texto menciona ese ajuste al inicio, como reconocimiento de que cada entorno es diverso, pero no lo relaciona con la innovación y la invención. Es otra idea del fragmento puesta en el lugar equivocado.")],
     "A",
     "La pregunta evalúa comprensión literal: localizar qué dice el texto sobre la innovación y la invención. El fragmento presenta tres ideas distintas. Primero, que cada institución ajustará las orientaciones según su comunidad. Segundo, que el manejo creativo de la incertidumbre y la posibilidad de formular muchas respuestas a una pregunta propician la innovación y la invención. Tercero, que las instituciones y los docentes enfrentan el doble reto de formar para el presente y para el futuro. Los distractores toman ideas reales del fragmento, pero las conectan con la innovación sin que el texto lo haga. En la CNSC, vuelva al texto y verifique qué se dice exactamente de qué.",
     "Lectura crítica: comprensión literal (Guía 30 MEN, 2008)",
     "Literal: ubique la frase exacta; los distractores usan otras ideas del mismo texto.",
     [(G30, T_INCERT, G30U), (G30, T_RETO, G30U)])

# ======================= RC-ARG =======================
caso("C879", "¿Todos mejoraron?",
     "La docente de Tecnología registró las notas de cinco estudiantes de un grupo de refuerzo en dos periodos. Primer periodo: Ana 3,0; Beto 3,2; Carla 3,4; Diego 3,6; Elena 3,8. Segundo periodo: Ana 4,0; Beto 3,0; Carla 3,6; Diego 3,4; Elena 4,0. En la comisión de evaluación, un colega afirma: «El promedio del grupo subió de 3,4 a 3,6; por lo tanto, todos los estudiantes mejoraron».")
item("caso", "Q1008", "C879", "RC-ARG", 3, "Refutar una generalización a partir de un promedio",
     "El argumento que refuta correctamente la afirmación del colega es que",
     [("el promedio sí subió, pero Beto y Diego bajaron su nota, así que no todos los estudiantes mejoraron.",
       "Es correcta. El promedio pasó de 3,4 (17,0 entre 5) a 3,6 (18,0 entre 5), pero Beto bajó de 3,2 a 3,0 y Diego de 3,6 a 3,4. Basta un contraejemplo para refutar una afirmación sobre «todos»."),
      ("el promedio no subió, porque la suma de las notas del segundo periodo es igual a la del primero.",
       "Es incorrecta. Refuta con un dato falso. La suma del primer periodo es 17,0 y la del segundo es 18,0; el promedio sí subió de 3,4 a 3,6. El error del colega no está en el promedio, sino en lo que concluye de él."),
      ("la mediana del grupo bajó en el segundo periodo, así que el desempeño general realmente empeoró.",
       "Es incorrecta. La mediana pasó de 3,4 a 3,6 (notas ordenadas: 3,0; 3,4; 3,6; 4,0; 4,0), así que también subió. Además, aunque hubiera bajado, eso no diría nada sobre si cada estudiante mejoró.")],
     "A",
     "La afirmación del colega pasa de un dato del grupo (el promedio) a una conclusión sobre cada estudiante (todos mejoraron). El promedio sí subió: 17,0 entre 5 es 3,4 y 18,0 entre 5 es 3,6. Pero un promedio puede subir aunque algunos bajen, si otros suben más. Aquí Ana subió un punto y Elena dos décimas, mientras Beto y Diego bajaron dos décimas cada uno. Esos dos casos bastan para refutar el «todos». Los distractores usan cálculos falsos: la suma y la mediana también subieron. En la CNSC, para refutar una afirmación universal busque un contraejemplo en los datos y verifique cada cálculo.",
     "Razonamiento cuantitativo: argumentación con datos",
     "Un promedio que sube no prueba que todos mejoraron: busque el contraejemplo.",
     [])

# ======================= PSI-NEGM =======================
caso("C880", "Dos grupos, una sola sala",
     "Al inicio del año, la docente de Tecnología y el docente de Matemáticas quedan con la sala de informática asignada a la misma hora los martes. Ambos insisten en que la necesitan: él para una unidad de estadística con hoja de cálculo y ella para sus clases de programación. La discusión se vuelve tensa en la sala de profesores y la coordinadora les pide que lo resuelvan.")
item("caso", "Q1009", "C880", "PSI-NEGM", 2, "Negociar un conflicto de recursos con un colega",
     "La actuación que mejor demuestra la competencia de negociación y mediación es",
     [("reunirse con el colega, revisar las necesidades de ambos y proponer a coordinación un horario alterno.",
       "Es correcta. Busca un acuerdo en el que ambos ganen: escucha los intereses del colega, explora alternativas como alternar semanas o compartir la hora y lleva la propuesta a coordinación para formalizarla. Eso es negociar por intereses."),
      ("cederle la sala al colega para evitar el conflicto y dictar sus clases de programación sin los equipos.",
       "Es incorrecta. Evita la tensión, pero a costa del aprendizaje de sus estudiantes, que pierden las clases prácticas. Ceder sin explorar alternativas no es negociar: es renunciar a un interés legítimo sin buscar una solución común."),
      ("pedir a la coordinadora que asigne la sala al docente con más antigüedad en la institución y acatarlo.",
       "Es incorrecta. Traslada la decisión a un criterio ajeno a las necesidades pedagógicas y evita el diálogo con el colega. La coordinadora les pidió resolverlo, y la negociación implica que las partes construyan el acuerdo.")],
     "A",
     "La Resolución 3842 de 2022 incluye la negociación y mediación entre las competencias comportamentales del docente. En la CNSC, esta competencia se reconoce en la opción que aborda el conflicto dialogando, identifica los intereses de las partes y construye una alternativa aceptable para ambas, canalizándola por la instancia correspondiente. En el caso, reunirse con el colega y proponer un horario alterno a coordinación cumple esas condiciones. Los distractores muestran dos salidas típicas que no son negociación: ceder para evitar el conflicto, aunque se afecte a los estudiantes, e imponer un criterio externo como la antigüedad. Recuerde: negociar es buscar un acuerdo en el que ambos ganen.",
     "Resolución 3842 de 2022, competencias comportamentales",
     "Negociación: dialogar, identificar intereses de ambos y construir una alternativa común por el canal institucional.",
     [(R3842, T_COMP, "Resolución 3842 de 2022, competencias comportamentales")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
MOTIVO = ""
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F76" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F76" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
