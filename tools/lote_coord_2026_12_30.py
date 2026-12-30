# -*- coding: utf-8 -*-
"""Vigésimo lote de coordinación (2026-12-30). Cubre la lectura K036 (Guía 34, primera etapa: autoevaluación
institucional, paso 1, revisión de la identidad institucional y actividades 1 y 2) con cinco ítems (GDI-MEJORA y
GDI-PEI). Rota GDI-ROL (Ley 715, num. 10.12, y Decreto 1278, art. 6), GDI-COMPET (competencias comportamentales),
GAC-SEGUIM (Guía 34, apoyo pedagógico para estudiantes con dificultades de aprendizaje), GAF-FONDOS (flujo de caja),
GCO-CONV (Decreto 1965, art. 42, seguimiento de situaciones tipo I), GCO-INCL (Decreto 1421, responsabilidades de la
secretaría, lectura K039) y PSI-INIC.
Formatos de concursos pasados:
- Ingreso 2022 (Universidad Libre): caso + enunciado + 3 opciones, una correcta.
- Ascenso 2024 (Universidad de Antioquia): cada opción es un nivel de desempeño; la correcta es la de nivel avanzado.
Genera data/lotes/coord-2026-12-30.json. Las citas son texto literal de fuentes/."""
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


G34, L715, D1075, D1278 = "guia34_mineducacion_2008", "ley_715_2001", "decreto_1075_2015", "decreto_1278_2002"
D1965, D1421, GCNSC = "decreto_1965_2013", "decreto_1421_2017", "guia_orientacion_cnsc_2022"

# ------------------------------------------------------------ K036 · Guía 34, revisión de la identidad institucional
caso("CK213", "«Basta con verificar el documento»",
     "La institución inicia su autoevaluación anual y el equipo de gestión llega al primer paso: la revisión de la identidad "
     "institucional. Una docente del equipo propone resolverlo en una sola reunión: verificar que el PEI tenga escritas la misión, "
     "la visión y los principios, y que conste el acta del consejo directivo que los adoptó. El rector le pide a usted, como "
     "coordinador, precisar qué se busca con ese paso.")
item("CO252", "CK213", "GDI-MEJORA", 2,
     "Según la Guía 34, el propósito de la revisión de la identidad institucional es establecer",
     [("qué tan explícitos, conocidos y consensuados son sus principios y qué tanto responden a las necesidades de la comunidad.",
       "Es correcta. Es el «¿Para qué?» del paso 1 en la Guía 34: establecer qué tan explícitos, conocidos y consensuados son los rasgos de la identidad y qué tanto responden a la comunidad y al entorno."),
      ("si el PEI contiene la misión, la visión y los principios exigidos y si el consejo directivo los adoptó en debida forma, con su acta.",
       "Es incorrecta. Reduce el paso a una verificación formal del documento. La Guía 34 advierte que la identidad puede estar implícita y que lo que interesa es si la comunidad la conoce, la comparte y si responde a sus necesidades."),
      ("qué procesos de la gestión tienen las valoraciones más bajas, para priorizarlos en el plan de mejoramiento del año siguiente.",
       "Es incorrecta. Priorizar procesos según sus valoraciones es una tarea posterior de la ruta del mejoramiento. El primer paso de la autoevaluación se ocupa de la identidad, no de comparar los resultados de los procesos.")],
     "A",
     "En la primera etapa de la ruta de la Guía 34, el paso 1 es la revisión de la identidad institucional. Su propósito es «establecer qué tan explícitos, conocidos y consensuados son los principios, creencias, imaginarios y conceptos que caracterizan la identidad del establecimiento; y qué tanto éstos responden a las necesidades de la comunidad». La propuesta de la docente confunde ese propósito con una verificación documental: un PEI puede tener la misión escrita y adoptada sin que la comunidad la conozca ni la comparta. Recuerde la lógica de la CNSC: en la Guía 34 la identidad se revisa en la vida institucional, no solo en el papel.",
     "Guía 34 (2008), primera etapa, paso 1: revisión de la identidad institucional, ¿Para qué?",
     "Paso 1 de la autoevaluación: la identidad se revisa por lo explícita, conocida, consensuada y pertinente que es, no por estar escrita.",
     [(G34, "Para establecer qué tan explícitos, conocidos y consensuados son los principios, creencias, imaginarios y conceptos que caracterizan la identidad del establecimiento; y qué tanto éstos responden a las necesidades de la comunidad y a los nuevos requerimientos del entorno.", "Guía 34, primera etapa, paso 1, ¿Para qué?")],
     "Ruta del mejoramiento institucional")

caso("CK214", "Un PEI impecable en el papel",
     "El PEI de la institución se actualizó el año pasado: tiene misión, visión y horizonte institucional, y fue adoptado en debida "
     "forma. En sus visitas a las aulas, usted ha notado que varios docentes no recuerdan la misión y que los estudiantes no saben "
     "cuáles son los valores institucionales. Durante la autoevaluación, el rector propone omitir la actividad de comparar los "
     "planteamientos del PEI con el funcionamiento del establecimiento, «porque el PEI está al día».")
item("CO253", "CK214", "GDI-PEI", 3,
     "Según la Guía 34, frente a la propuesta del rector, usted sostiene que la comparación",
     [("puede omitirse este año, siempre que la misión y la visión se socialicen de nuevo en la jornada pedagógica de inicio del año.",
       "Es incorrecta. Socializar la misión es una acción útil, pero no reemplaza la comparación: sin ella no se determina qué tanto los integrantes conocen y ponen en práctica los principios, que es lo que pide la Guía 34."),
      ("es necesaria solo en las sedes integradas, porque allí la identidad institucional todavía está en proceso de consolidación.",
       "Es incorrecta. Es cierto que en las sedes integradas la identidad está en consolidación, pero la Guía 34 propone la comparación para todo el establecimiento: un PEI escrito no asegura que sus principios estén presentes en ninguna sede."),
      ("es necesaria, porque tener la misión y la visión consignadas en el PEI no asegura que estén presentes en la vida cotidiana.",
       "Es correcta. La Guía 34 advierte que tener un PEI con la misión, la visión y el horizonte institucional no asegura que estén presentes en la vida cotidiana, y que es muy importante determinar qué tanto se conocen y se practican.")],
     "C",
     "La primera actividad del paso 1 de la Guía 34 es la comparación entre los planteamientos del PEI y el funcionamiento del establecimiento. La guía la justifica así: «Tener un PEI en el que se consignan la misión, la visión y el horizonte institucional no asegura que estos elementos estén presentes en la vida cotidiana del establecimiento educativo», por lo cual es importante «determinar qué tanto sus integrantes y la comunidad educativa conocen y ponen en práctica estos principios». Lo que usted observó en las aulas es la evidencia de esa brecha. Los distractores ofrecen soluciones parciales: socializar no mide y limitar la revisión a las sedes integradas deja por fuera el resto de la institución.",
     "Guía 34 (2008), primera etapa, paso 1, actividad 1: comparación entre los planteamientos del PEI y el funcionamiento del establecimiento.",
     "Un PEI al día no prueba que la identidad se viva: hay que comparar lo escrito con lo que la comunidad conoce y practica.",
     [(G34, "Tener un PEI en el que se consignan la misión, la visión y el horizonte institucional no asegura que estos elementos estén presentes en la vida cotidiana del establecimiento educativo.", "Guía 34, primera etapa, paso 1, actividad 1"),
      (G34, "Por lo tanto, es muy importante determinar qué tanto sus integrantes y la comunidad educativa conocen y ponen en práctica estos principios.", "Guía 34, primera etapa, paso 1, actividad 1")],
     "PEI y horizonte institucional")

caso("CK215", "Dos subgrupos, dos énfasis",
     "En la autoevaluación, el equipo de gestión se divide para analizar la pertinencia del PEI con relación al contexto. Un subgrupo "
     "quiere revisar solo cómo han cambiado las características sociales, económicas y culturales de los estudiantes y sus familias. "
     "El otro quiere revisar solo si el PEI incorpora los estándares básicos de competencias y los resultados de las pruebas SABER. "
     "Le piden a usted que defina el alcance del análisis.")
item("CO254", "CK215", "GDI-PEI", 3,
     "De acuerdo con la Guía 34, la orientación que usted da es",
     [("concentrarse en las características de estudiantes y familias, porque los referentes nacionales se revisan en el plan de estudios.",
       "Es incorrecta. Conocer a los estudiantes y sus familias sí hace parte del análisis, pero la Guía 34 pide actualizar y articular al PEI los nuevos referentes educativos; no los deja solo para el plan de estudios."),
      ("revisar los cambios en estudiantes y familias, y articular al PEI referentes como los estándares y los resultados SABER.",
       "Es correcta. La actividad 2 del paso 1 pide las dos cosas: conocer muy bien las características y necesidades de estudiantes y familias, y actualizar y articular al PEI los nuevos referentes educativos."),
      ("concentrarse en los estándares y en los resultados SABER, porque el contexto de las familias ya quedó descrito al formular el PEI.",
       "Es incorrecta. Los referentes sí deben articularse, pero la Guía 34 señala que el contexto se transforma continuamente; por eso la caracterización inicial del PEI no basta y hay que volver a conocer a estudiantes y familias.")],
     "B",
     "La actividad 2 del paso 1 de la Guía 34, el análisis de la pertinencia del PEI con relación al contexto, tiene dos frentes. Primero, el establecimiento «se enmarca en un contexto que se transforma continuamente», por lo que «es necesario conocer muy bien las características de los estudiantes y sus familias, así como sus necesidades». Segundo, «es esencial actualizar y articular al PEI los nuevos referentes educativos», como los estándares básicos de competencias y los resultados de las pruebas SABER. Cada subgrupo propone la mitad del análisis. En las preguntas de la CNSC con dos posturas parciales, suele ser correcta la que integra lo que la norma pide en conjunto.",
     "Guía 34 (2008), primera etapa, paso 1, actividad 2: análisis de la pertinencia del PEI con relación al contexto.",
     "Pertinencia del PEI: contexto que cambia (estudiantes y familias) + nuevos referentes (estándares, SABER, TIC, idioma extranjero).",
     [(G34, "El establecimiento educativo no está aislado, sino que se enmarca en un contexto que se transforma continuamente. Por ello es necesario conocer muy bien las características de los estudiantes y sus familias, así como sus necesidades.", "Guía 34, primera etapa, paso 1, actividad 2"),
      (G34, "También es esencial actualizar y articular al PEI los nuevos referentes educativos: los estándares básicos de competencias, los resultados de las pruebas SABER y del examen de Estado", "Guía 34, primera etapa, paso 1, actividad 2")],
     "PEI y horizonte institucional")

caso("CK216", "La identidad que escribió el equipo directivo",
     "Hace tres años, su institución se integró con una escuela rural cercana. El texto de identidad institucional que hoy aparece "
     "en el PEI lo redactaron el rector y los dos coordinadores en una jornada de planeación. En la autoevaluación, los docentes y "
     "algunas familias de la sede rural dicen que ese texto no los representa y que en la sede siguen trabajando «como la escuela "
     "de antes». Usted está a cargo de la sede.")
item("CO255", "CK216", "GDI-MEJORA", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("socializar en la sede rural el texto de identidad y recoger observaciones, para que el equipo directivo decida si conviene ajustarlo.",
       "Es incorrecta (nivel satisfactorio). Abre un espacio de escucha, lo cual es valioso, pero la definición sigue en manos del equipo directivo; la Guía 34 pide que todos los integrantes se involucren en definir la identidad."),
      ("mantener el texto de identidad que ya está en el PEI y pedir a los docentes de la sede rural que lo apliquen, porque ya fue adoptado.",
       "Es incorrecta (nivel inferior). Desconoce que, tras la integración, la institución debe definir una nueva identidad que dé cuenta de su nueva realidad, e impone un texto que la comunidad de la sede no reconoce como propio."),
      ("proponer que docentes, estudiantes y familias de todas las sedes revisen juntos la identidad y construyan consensos.",
       "Es correcta (nivel avanzado). Involucra a todos los integrantes en la definición de la identidad, como pide la Guía 34, y reconoce que la integración exige una identidad nueva que represente a todas las sedes.")],
     "C",
     "La Guía 34 señala que la identidad a veces está «presente solamente en la mente del rector o director y algunos miembros de su equipo», y que «es necesario que todos los integrantes del establecimiento se involucren en su definición, pues ello permitirá generar consensos alrededor de sus fines y propósitos». Además, la integración institucional ha llevado a las sedes fusionadas «a definir una nueva identidad que dé cuenta de su nueva realidad». El nivel avanzado convoca a todos los estamentos de todas las sedes. El satisfactorio consulta, pero deja la decisión en el equipo directivo. El inferior impone el texto vigente. En el formato de ascenso, el avanzado construye con la comunidad.",
     "Guía 34 (2008), primera etapa, paso 1: revisión de la identidad institucional, ¿Por qué?",
     "Identidad institucional: la definen todos los integrantes; tras una integración de sedes, hay que construir una identidad nueva.",
     [(G34, "es necesario que todos los integrantes del establecimiento se involucren en su definición, pues ello permitirá generar consensos alrededor de sus fines y propósitos.", "Guía 34, primera etapa, paso 1, ¿Por qué?"),
      (G34, "La integración institucional ha llevado a los establecimientos, centros o sedes que se fusionaron a definir una nueva identidad que dé cuenta de su nueva realidad.", "Guía 34, primera etapa, paso 1, ¿Por qué?")],
     "Ruta del mejoramiento institucional", "ascenso 2024")

caso("CK217", "¿Qué entra en la identidad?",
     "Para preparar la revisión de la identidad institucional, el equipo de gestión arma una lista de los elementos que va a "
     "examinar con la comunidad. Hay tres propuestas distintas y el rector le pide a usted escoger la que corresponde a lo que la "
     "Guía 34 entiende por identidad del establecimiento.")
item("CO256", "CK217", "GDI-PEI", 2,
     "Según la Guía 34, la lista que corresponde a la identidad institucional es",
     [("la misión, la visión, el escudo, el himno y el uniforme, que son los símbolos que distinguen al colegio de los demás del municipio.",
       "Es incorrecta. Los símbolos distinguen al colegio, pero la Guía 34 define la identidad por los principios, creencias, imaginarios y fundamentos conceptuales y metodológicos del trabajo cotidiano, no por sus emblemas."),
      ("los principios, las creencias, los imaginarios y los fundamentos conceptuales y metodológicos del trabajo cotidiano.",
       "Es correcta. Es la enumeración de la Guía 34: de la identidad hacen parte los principios, las creencias, los imaginarios y los fundamentos conceptuales y metodológicos del trabajo cotidiano, que conforman la cultura institucional."),
      ("los resultados en las pruebas SABER, las jornadas ofrecidas y los énfasis de la media, que son los rasgos que buscan las familias.",
       "Es incorrecta. Resultados, jornadas y énfasis describen la oferta y el desempeño del colegio, que se analizan en otros momentos de la autoevaluación; no son los rasgos de la cultura institucional que la guía llama identidad.")],
     "B",
     "La Guía 34 define la identidad como «el conjunto de rasgos propios que caracterizan a un establecimiento educativo y que lo diferencian de los demás». Precisa luego qué la compone: «los principios, las creencias, los imaginarios, así como los fundamentos conceptuales y metodológicos a partir de los cuales se realiza el trabajo cotidiano», y agrega que eso «conforma la cultura institucional». Los distractores toman rasgos que también diferencian al colegio, como sus símbolos o su oferta, pero no son los que la guía incluye. La palabra clave es «trabajo cotidiano»: la identidad está en cómo se piensa y se hace el trabajo, no en los emblemas ni en los resultados.",
     "Guía 34 (2008), primera etapa, paso 1: revisión de la identidad institucional.",
     "Identidad = principios, creencias, imaginarios y fundamentos conceptuales y metodológicos del trabajo cotidiano (cultura institucional).",
     [(G34, "La identidad es el conjunto de rasgos propios que caracterizan a un establecimiento educativo y que lo diferencian de los demás. De ésta hacen parte los principios, las creencias, los imaginarios, así como los fundamentos conceptuales y metodológicos a partir de los cuales se realiza el trabajo cotidiano.", "Guía 34, primera etapa, paso 1")],
     "PEI y horizonte institucional")

# ------------------------------------------------------------ GDI-ROL · capacitación de docentes (Ley 715, num. 10.12)
caso("CK218", "Cupos para el diplomado",
     "La secretaría de educación abrió un diplomado en educación inclusiva con cupos limitados y pidió a cada institución que "
     "propusiera a los docentes que serán apoyados para cursarlo. Tres docentes de la jornada que usted coordina le piden que los "
     "incluya directamente en la lista, porque usted es quien conoce su trabajo en el aula. El rector está en la institución y no "
     "le ha asignado esa tarea.")
item("CO257", "CK218", "GDI-ROL", 3,
     "Según la Ley 715 de 2001 y el Decreto 1278 de 2002, lo que corresponde es que usted",
     [("elabore la lista y la envíe a la secretaría, porque es quien acompaña el trabajo de aula de los docentes de la jornada.",
       "Es incorrecta. Acompañar a los docentes no le traslada al coordinador una función que la Ley 715 asigna al rector: proponer a los docentes que serán apoyados para recibir capacitación. Sería correcta solo si el rector se la asignara."),
      ("le aporte al rector la información del acompañamiento a los docentes, para que él proponga quiénes serán apoyados.",
       "Es correcta. Proponer a los docentes que serán apoyados para capacitación es función del rector, y el coordinador auxilia y colabora con él en las labores de su cargo, por ejemplo con la información del acompañamiento."),
      ("les indique que se inscriban por su cuenta ante la secretaría, porque la capacitación no es un asunto que decida la institución.",
       "Es incorrecta. La Ley 715 sí le da a la institución un papel: el rector propone a los docentes que serán apoyados. Remitirlos a inscribirse por su cuenta desconoce el procedimiento que pidió la secretaría.")],
     "B",
     "El caso combina dos normas. La Ley 715 de 2001, en el artículo 10, asigna al rector la función de «Proponer a los docentes que serán apoyados para recibir capacitación». El Decreto 1278, en el artículo 6, señala que «El coordinador auxilia y colabora con el rector en las labores propias de su cargo». Por eso el coordinador no arma la lista por su cuenta, pero tampoco se desentiende: aporta lo que sabe del trabajo de aula para que el rector decida. El distractor más cercano parece razonable porque el coordinador conoce a los docentes; la clave está en quién tiene la función. Recuerde: el coordinador colabora, no sustituye al rector.",
     "Ley 715 de 2001, art. 10, num. 10.12; Decreto 1278 de 2002, art. 6.",
     "Capacitación de docentes: la propone el rector (Ley 715, 10.12); el coordinador colabora con información, no decide.",
     [(L715, "10.12. Proponer a los docentes que serán apoyados para recibir capacitación.", "Ley 715, art. 10, num. 10.12"),
      (D1278, "El coordinador auxilia y colabora con el rector en las labores propias de su cargo", "Decreto 1278, art. 6")],
     "Funciones del coordinador")

# ------------------------------------------------------------ GDI-COMPET · competencias comportamentales
caso("CK219", "«Eso es para los docentes»",
     "Durante la evaluación anual de desempeño, el rector le comenta a usted que en el protocolo de los directivos docentes también "
     "aparecen competencias como el liderazgo, la iniciativa y la negociación y mediación. Un coordinador de otra sede que está "
     "presente opina que esas competencias solo se evalúan a los docentes, porque a los directivos se les evalúan las funcionales.")
item("CO258", "CK219", "GDI-COMPET", 1,
     "Según el Decreto 1075 de 2015, usted aclara que las competencias comportamentales",
     [("se refieren a los conocimientos propios de cada cargo, por lo que se definen de forma distinta para docentes y directivos.",
       "Es incorrecta. Los conocimientos y el desempeño propios de cada cargo corresponden a las competencias funcionales. Las comportamentales tratan de actitudes, valores, intereses y motivaciones, y el decreto dice que son comunes."),
      ("se refieren a las actitudes y valores con que el docente trabaja en el aula, por lo que no se evalúan a los directivos.",
       "Es incorrecta. Acierta en que tratan de actitudes y valores, pero el decreto dice expresamente que son comunes a docentes y directivos docentes; por eso también aparecen en el protocolo de los directivos."),
      ("se refieren a las actitudes, valores, intereses y motivaciones del educador, y son comunes a docentes y directivos.",
       "Es correcta. El artículo 2.4.1.5.2.5 define las competencias comportamentales por las actitudes, los valores, los intereses y las motivaciones con que los educadores cumplen sus funciones, y dice que son comunes a docentes y directivos docentes.")],
     "C",
     "El artículo 2.4.1.5.2.5 del Decreto 1075 dice que «Las competencias comportamentales se refiere a las actitudes, los valores, los intereses y las motivaciones con que los educadores cumplen sus funciones. Son comunes a docentes y directivos docentes». Luego enumera las que se evalúan: liderazgo, comunicación y relaciones interpersonales, trabajo en equipo, negociación y mediación, compromiso social e institucional, iniciativa y orientación al logro. El error del colega es pensar que los directivos solo responden por las funcionales. Para la prueba, separe las dos clases: funcionales según el cargo y comportamentales comunes a todos los educadores.",
     "Decreto 1075 de 2015, art. 2.4.1.5.2.5.",
     "Comportamentales: actitudes, valores, intereses y motivaciones; comunes a docentes y directivos. Funcionales: propias del cargo.",
     [(D1075, "Las competencias comportamentales se refiere a las actitudes, los valores, los intereses y las motivaciones con que los educadores cumplen sus funciones. Son comunes a docentes y directivos docentes.", "Decreto 1075, art. 2.4.1.5.2.5")],
     "Competencias del directivo docente")

# ------------------------------------------------------------ GAC-SEGUIM · apoyo pedagógico (ascenso 2024)
caso("CK220", "Cinco reportes sin seguimiento",
     "La institución tiene un procedimiento para abordar los casos de bajo rendimiento: los docentes los reportan a la coordinación "
     "con un formato. En la autoevaluación, el componente de apoyo pedagógico quedó en pertinencia porque nadie sabe qué pasó con los "
     "casos reportados el año anterior y nunca se ha buscado apoyo externo. Esta semana, una docente de quinto reportó a cinco "
     "estudiantes con posibles problemas de aprendizaje.")
item("CO259", "CK220", "GAC-SEGUIM", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a cada docente que atienda por su cuenta a los estudiantes de su área con talleres de refuerzo en horas adicionales.",
       "Es incorrecta (nivel inferior). Devuelve el problema a la iniciativa individual de cada docente, que es lo que la Guía 34 describe en el nivel de existencia, y no crea ningún mecanismo institucional de seguimiento."),
      ("organizar con los docentes un programa de apoyo con seguimiento a cada caso y gestionar soporte de entidades externas.",
       "Es correcta (nivel avanzado). Lleva el componente a apropiación: un programa de apoyo pedagógico con mecanismos de seguimiento, actividades institucionales y soporte interinstitucional para los casos reportados."),
      ("recordar a los docentes el procedimiento para reportar estos casos y verificar que los cinco estudiantes queden registrados.",
       "Es incorrecta (nivel satisfactorio). Aplica el mecanismo que ya existe, pero se queda en pertinencia: registrar los casos no garantiza que se les haga seguimiento ni que se acuda a recursos externos.")],
     "B",
     "En el Anexo 1 de la Guía 34, el componente «Apoyo pedagógico para estudiantes con dificultades de aprendizaje» está en pertinencia cuando la institución tiene políticas y mecanismos para estos casos, «pero no se hace seguimiento a los mismos, ni se acude a recursos externos». Es la situación descrita. El nivel siguiente, apropiación, exige «programas de apoyo pedagógico a los casos de bajo rendimiento académico, así como con mecanismos de seguimiento, actividades institucionales y soporte interinstitucional». El nivel avanzado da ese paso. El satisfactorio repite el registro sin seguimiento y el inferior vuelve a la iniciativa individual de cada docente.",
     "Guía 34 (2008), Anexo 1, gestión académica, proceso seguimiento académico, componente apoyo pedagógico para estudiantes con dificultades de aprendizaje.",
     "Apoyo pedagógico: de reportar casos (pertinencia) a programa con seguimiento y soporte interinstitucional (apropiación).",
     [(G34, "Por iniciativa individual, algunos docentes se ocupan de los casos de bajo rendimiento y problemas de aprendizaje de los estudiantes.", "Guía 34, Anexo 1, apoyo pedagógico, existencia"),
      (G34, "La institución cuenta con políticas y mecanismos para abordar los casos de bajo rendimiento y problemas de aprendizaje, pero no se hace seguimiento a los mismos, ni se acude a recursos externos.", "Guía 34, Anexo 1, apoyo pedagógico, pertinencia"),
      (G34, "La institución cuenta con programas de apoyo pedagógico a los casos de bajo rendimiento académico, así como con mecanismos de seguimiento, actividades institucionales y soporte interinstitucional.", "Guía 34, Anexo 1, apoyo pedagógico, apropiación")],
     "Seguimiento académico", "ascenso 2024")

# ------------------------------------------------------------ GAF-FONDOS · flujo de caja
caso("CK221", "¿En qué mes se puede pagar?",
     "En la sesión del consejo directivo, el representante de los padres de familia pregunta cómo sabrán en qué meses llegarán los "
     "recursos del Fondo de Servicios Educativos y cuándo se podrá pagar el mantenimiento de las baterías sanitarias que está en el "
     "plan operativo. El rector le pide a usted, que asiste como invitado, explicar qué instrumento responde a esa pregunta.")
item("CO260", "CK221", "GAF-FONDOS", 2,
     "Según el Decreto 1075 de 2015, el instrumento que responde a la pregunta del representante es",
     [("el presupuesto anual, porque en él se programan los ingresos y los gastos de la vigencia, desagregados por rubros y proyectos.",
       "Es incorrecta. El presupuesto anual programa los ingresos y los gastos de toda la vigencia fiscal, desagregados por grupos, rubros y proyectos, pero no define mes a mes cuándo se recauda ni cuándo se puede pagar."),
      ("el presupuesto de gastos, porque contiene la totalidad de las erogaciones que requiere el establecimiento para funcionar.",
       "Es incorrecta. El presupuesto de gastos dice cuánto se puede gastar en el año y en qué, como autorización máxima, pero no indica en qué mes hay recursos disponibles para pagar cada gasto."),
      ("el flujo de caja, porque en él se definen mes a mes los recaudos y los gastos que se pueden pagar según el presupuesto.",
       "Es correcta. El Decreto 1075 define el flujo de caja como el instrumento que define mes a mes los recaudos y los gastos que se pueden pagar, clasificados según el presupuesto y los requerimientos del plan operativo.")],
     "C",
     "El Decreto 1075 distingue los instrumentos financieros del Fondo de Servicios Educativos. El presupuesto anual es el instrumento «mediante el cual en cada vigencia fiscal se programa el presupuesto de ingresos y de gastos». El flujo de caja, en cambio, «es el instrumento mediante el cual se define mes a mes los recaudos y los gastos que se pueden pagar, clasificados de acuerdo con el presupuesto y con los requerimientos del plan operativo». La pregunta del representante tiene una palabra clave, «en qué meses», que solo responde el flujo de caja. Los distractores son instrumentos reales, pero responden a cuánto y en qué se gasta durante el año.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.7 y 2.3.1.6.3.14.",
     "Presupuesto: cuánto y en qué durante la vigencia. Flujo de caja: mes a mes, qué se recauda y qué se puede pagar.",
     [(D1075, "Flujo de caja. Es el instrumento mediante el cual se define mes a mes los recaudos y los gastos que se pueden pagar, clasificados de acuerdo con el presupuesto y con los requerimientos del plan operativo.", "Decreto 1075, art. 2.3.1.6.3.14"),
      (D1075, "Presupuesto anual. Es el instrumento de planeación financiera mediante el cual en cada vigencia fiscal se programa el presupuesto de ingresos y de gastos.", "Decreto 1075, art. 2.3.1.6.3.7")],
     "Fondo de Servicios Educativos")

# ------------------------------------------------------------ GCO-CONV · seguimiento de situación tipo I (ascenso 2024)
caso("CK222", "El acuerdo de hace dos semanas",
     "Hace dos semanas, una docente atendió una situación tipo I entre dos estudiantes de octavo que discutían en clase por un "
     "trabajo en grupo. Reunió a las partes, medió y los dos firmaron unos compromisos; ella dejó constancia y considera el caso "
     "cerrado. Hoy, otro docente le comenta a usted que los dos estudiantes siguen sin hablarse y que ayer volvieron a discutir. "
     "Nadie ha revisado si los compromisos se están cumpliendo.")
item("CO261", "CK222", "GCO-CONV", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("hacer con la docente el seguimiento de los compromisos para verificar si la solución fue efectiva o si se debe activar otro protocolo.",
       "Es correcta (nivel avanzado). Cumple el tercer paso del protocolo de las situaciones tipo I: realizar seguimiento del caso y de los compromisos para verificar si la solución fue efectiva o si se requiere acudir a los protocolos de los artículos 43 y 44."),
      ("dejar constancia del nuevo comentario y pedir a la docente que le informe si los dos estudiantes vuelven a tener un conflicto.",
       "Es incorrecta (nivel mínimo). Registra la información, pero espera a que ocurra un nuevo conflicto en lugar de verificar ya si los compromisos se cumplen; el protocolo no termina con el acuerdo firmado."),
      ("remitir el caso al comité escolar de convivencia para que defina las sanciones, porque el acuerdo de la mediación no se cumplió.",
       "Es incorrecta (nivel inferior). Salta el seguimiento: todavía no se ha verificado si la solución fue efectiva ni si la situación cambió de tipo, y enfoca la respuesta en sancionar en lugar de reparar y reconciliar.")],
     "A",
     "El artículo 42 del Decreto 1965 fija el protocolo para las situaciones tipo I en tres pasos: reunir a las partes y mediar, fijar la forma de solución dejando constancia y, por último, «Realizar seguimiento del caso y de los compromisos a fin de verificar si la solución fue efectiva o si se requiere acudir a los protocolos consagrados en los artículos 43 y 44». La docente cumplió los dos primeros, pero dio el caso por cerrado sin el tercero. El nivel avanzado completa el protocolo con ella. El mínimo solo registra y espera. El inferior salta a la sanción sin verificar. Recuerde: el acuerdo firmado no cierra el caso; lo cierra el seguimiento.",
     "Decreto 1965 de 2013, art. 42, numerales 2 y 3.",
     "Situación tipo I: mediar, fijar la solución con constancia y hacer seguimiento a los compromisos; el acuerdo no cierra el caso.",
     [(D1965, "2. Fijar la forma de solución de manera imparcial, equitativa y justa", "Decreto 1965, art. 42, num. 2"),
      (D1965, "3. Realizar seguimiento del caso y de los compromisos a fin de verificar si la solución fue efectiva o si se requiere acudir a los protocolos consagrados en los artículos 43 y 44 del presente Decreto.", "Decreto 1965, art. 42, num. 3")],
     "Comité escolar de convivencia y protocolos", "ascenso 2024")

# ------------------------------------------------------------ GCO-INCL · asesoría a familias (Decreto 1421, lectura K039)
caso("CK223", "¿Oferta general o bilingüe?",
     "Una madre llega a matricular a su hijo de siete años, que es sordo y se comunica en lengua de señas. Le cuenta a usted que en "
     "otro municipio del departamento hay una institución con modalidad bilingüe bicultural y que no sabe si matricularlo allí o en "
     "la oferta general de su colegio. Le pregunta quién puede asesorarla para tomar esa decisión.")
item("CO262", "CK223", "GCO-INCL", 2,
     "Según el Decreto 1421 de 2017, la asesoría a la familia sobre esa elección le corresponde a",
     [("la secretaría de educación, que debe asesorar a las familias sobre la oferta disponible y la elección entre la oferta general y la bilingüe.",
       "Es correcta. El Decreto 1421 asigna a la secretaría de educación de la entidad territorial certificada asesorar a las familias de estudiantes con discapacidad auditiva sobre la elección entre la oferta general y la modalidad bilingüe bicultural."),
      ("la docente de apoyo pedagógico de la institución, que debe valorar al estudiante y decidir con la familia la oferta en que se matricula.",
       "Es incorrecta. La docente de apoyo acompaña la atención del estudiante en la institución, pero el decreto asigna a la secretaría de educación la asesoría a las familias sobre la oferta disponible y la elección de modalidad."),
      ("el Instituto Nacional para Sordos, al que la institución debe remitir a la familia para que defina si el niño requiere la modalidad bilingüe.",
       "Es incorrecta. El Insor aparece en el decreto como aliado del Ministerio para desarrollar contenidos digitales accesibles, no como la instancia que asesora a cada familia; esa asesoría es responsabilidad de la secretaría de educación.")],
     "A",
     "El artículo 2.3.3.5.2.3.1 del Decreto 1075 (Decreto 1421 de 2017) asigna a la secretaría de educación, «como gestora y ejecutora de la política de educación inclusiva en la entidad territorial certificada», la tarea de «Asesorar a las familias de los niños, niñas y adolescentes con discapacidad sobre la oferta educativa disponible en el territorio», y a las familias de estudiantes con discapacidad auditiva «sobre la elección entre la oferta general y la modalidad bilingüe bicultural». El coordinador orienta a la madre hacia esa asesoría sin negar el cupo. Los distractores atribuyen la tarea a actores reales del sistema, pero con otras funciones. La palabra clave es «elección»: la asesora la secretaría.",
     "Decreto 1421 de 2017 (Decreto 1075, art. 2.3.3.5.2.3.1, literal b, numeral 4).",
     "Familia de estudiante sordo que debe elegir entre oferta general y bilingüe bicultural: la asesora la secretaría de educación.",
     [(D1421, "La Secretaría de Educación o entidad que haga sus veces, como gestora y ejecutora de la política de educación inclusiva en la entidad territorial certificada, deberá:", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. b"),
      (D1421, "4. Asesorar a las familias de los niños, niñas y adolescentes con discapacidad sobre la oferta educativa disponible en el territorio y sus implicaciones frente a los apoyos, así como a las familias de estudiantes con discapacidad auditiva sobre la elección entre la oferta general y la modalidad bilingüe bicultural.", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. b, num. 4")],
     "Inclusión y atención a la diversidad")

# ------------------------------------------------------------ PSI-INIC · iniciativa
caso("CK224", "La ruta escolar de febrero",
     "En noviembre, el conductor de la ruta escolar le comenta a usted que el contrato de transporte de la alcaldía para los "
     "estudiantes de la vereda termina en diciembre y que el nuevo proceso suele demorarse. El año pasado, por esa demora, catorce "
     "estudiantes de la vereda perdieron las tres primeras semanas de clase. Nadie en la institución ha tratado el tema todavía.")
item("CO263", "CK224", "PSI-INIC", 2,
     "La actuación que mejor demuestra la competencia de iniciativa del directivo es",
     [("esperar la comunicación oficial de la alcaldía sobre el nuevo contrato y, si se retrasa, avisar a tiempo a las familias de la vereda.",
       "Es incorrecta. Mantiene informadas a las familias, pero reacciona cuando el problema ya ocurrió; la iniciativa consiste en anticiparse proponiendo alternativas antes de que los estudiantes pierdan clases."),
      ("proponer desde ahora al rector un plan alterno con la alcaldía y las familias, para que los estudiantes no pierdan las primeras semanas.",
       "Es correcta. Se anticipa a un problema previsible con la experiencia del año anterior y propone alternativas de solución, trabajando de forma proactiva dentro de su rol y con el rector."),
      ("enviar a la alcaldía un oficio que le pida agilizar el nuevo contrato y dejar en sus manos la solución del transporte de la vereda.",
       "Es incorrecta. Alerta a tiempo a la autoridad, lo cual es útil, pero no propone ninguna alternativa propia y deja toda la solución a otros; se queda corta frente a lo que pide la competencia de iniciativa.")],
     "B",
     "La guía de orientación al aspirante de la CNSC define la iniciativa como «Anticiparse a los problemas proponiendo alternativas de solución» y como la «Habilidad para trabajar proactivamente y con autonomía frente a las responsabilidades». En el caso, el problema es previsible: el contrato termina, el proceso suele demorarse y el año anterior hubo estudiantes sin clases. La opción correcta actúa antes y propone alternativas con el rector, la alcaldía y las familias. Las otras dos tienen algo valioso, informar o alertar, pero esperan o delegan la solución. En estas preguntas, la iniciativa se reconoce por anticiparse y proponer.",
     "Guía de orientación al aspirante CNSC 2022, competencia Iniciativa; Decreto 1075 de 2015, art. 2.4.1.5.2.5.",
     "Iniciativa: anticiparse a un problema previsible y proponer alternativas; informar o pedir a otros no basta.",
     [(GCNSC, "Anticiparse a los problemas proponiendo alternativas de solución.", "Guía de orientación CNSC 2022, competencia Iniciativa"),
      (GCNSC, "Habilidad para trabajar proactivamente y con autonomía frente a las responsabilidades", "Guía de orientación CNSC 2022, competencia Iniciativa")],
     "Iniciativa")

orden = [f"CO{n}" for n in range(252, 264)]
items.sort(key=lambda it: orden.index(it["id"]))

# Verificación ciega: se completa después de revisar los ítems (ver CUARENTENA).
CUARENTENA = set()
q_items = [it for it in items if it["id"] in CUARENTENA]
q_casos = [c for c in casos if c["id"] in {it["caso"] for it in q_items}]
items = [it for it in items if it["id"] not in CUARENTENA]
casos = [c for c in casos if c not in q_casos]
if q_items:
    json.dump({"id": "coord-2026-12-30", "fecha": "2026-12-30", "cargo": "coordinador",
               "motivo": "Verificación ciega 2026-12-30.",
               "casos": q_casos, "fichas": [], "items": q_items},
              open(os.path.join(RAIZ, "data", "cuarentena", "coord-2026-12-30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
lote = {"id": "coord-2026-12-30", "fecha": "2026-12-30", "cargo": "coordinador",
        "nota": "Lectura K036 (Guía 34, primera etapa: revisión de la identidad institucional y actividades 1 y 2) con cinco ítems (GDI-MEJORA y GDI-PEI). Rota GDI-ROL, GDI-COMPET, GAC-SEGUIM, GAF-FONDOS, GCO-CONV, GCO-INCL (lectura K039) y PSI-INIC. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
