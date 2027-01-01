# -*- coding: utf-8 -*-
"""Vigesimoprimer lote de coordinación (2027-01-01). Cubre la lectura K038 (Guía 34, primera etapa, paso 1:
actividades 3 y 4 de la revisión de la identidad institucional y herramientas sugeridas) con cinco ítems
(GDI-PEI y GDI-MEJORA). Rota GDI-GOB (Decreto 1075, criterios de asignación de cupos), GAC-SEGUIM (Guía 34, uso
pedagógico de las evaluaciones externas), GAF-TALENTO (Decreto 1075, evidencias de la evaluación de desempeño y plan
anual de actualización académica), GCO-CONV y GCO-COMUN (Guía 49, componente de prevención) y PSI-COMRI.
Formatos de concursos pasados:
- Ingreso 2022 (Universidad Libre): caso + enunciado + 3 opciones, una correcta.
- Ascenso 2024 (Universidad de Antioquia): cada opción es un nivel de desempeño; la correcta es la de nivel avanzado.
Genera data/lotes/coord-2027-01-01.json. Las citas son texto literal de fuentes/."""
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


G34, D1075, G49, GCNSC = "guia34_mineducacion_2008", "decreto_1075_2015", "guia49_mineducacion_2013", "guia_orientacion_cnsc_2022"

# ------------------------------------------------------------ K038 · Guía 34, paso 1, actividades 3 y 4 y herramientas
caso("CK225", "Tres sedes, tres misiones",
     "Su institución resultó de integrar hace cinco años un colegio urbano y dos escuelas rurales. Existe un PEI único, pero en "
     "las carteleras de cada sede sigue publicada la misión de la antigua escuela y cada sede organiza sus propias celebraciones. "
     "En la autoevaluación, el equipo de gestión llega al análisis de la pertinencia del PEI con respecto al proceso de "
     "integración institucional y le pide a usted, como coordinador, proponer las preguntas que orientarán la discusión.")
item("CO264", "CK225", "GDI-PEI", 3,
     "Según la Guía 34, las preguntas que orientan este análisis se centran en establecer",
     [("si el PEI logró unificar las visiones y misiones de las sedes y qué se requiere para que todas lo apropien como carta de navegación.",
       "Es correcta. Son las dos preguntas que la Guía 34 sugiere al equipo de gestión en la actividad 3: si el PEI logró unificar visiones, misiones y horizontes de las sedes integradas, y qué se requiere para que lo apropien todas las sedes."),
      ("si cada sede mantiene su misión y su manual propios, y qué se requiere para que el PEI reconozca oficialmente esa diversidad de sedes.",
       "Es incorrecta. Va en sentido contrario a la guía: la integración generó la necesidad de articular los proyectos en un único PEI que refleje la identidad de la nueva institución, no de conservar misiones separadas por sede."),
      ("si la integración asegura la continuidad del preescolar a la media y qué se requiere para ampliar los cupos en la sede con más demanda.",
       "Es incorrecta. Es una verdad a medias: la continuidad del preescolar a la media fue el propósito de la integración, pero las preguntas de esta actividad se ocupan de la identidad y de la apropiación del PEI, no de la cobertura.")],
     "A",
     "La actividad 3 del paso 1 de la Guía 34 recuerda que la integración buscó la continuidad del preescolar a la media y «generó la necesidad de articular los proyectos de cada uno de los establecimientos educativos en un único PEI». Por eso es esencial «lograr que el PEI responda a esta nueva identidad y se convierta en la carta de navegación del establecimiento integrado», y la guía propone dos preguntas: si el PEI logró unificar visiones, misiones y horizontes, y qué se requiere para que lo apropien todas las sedes. El distractor de la cobertura mezcla el propósito de la integración con el objeto del análisis. La CNSC suele poner esa clase de verdad a medias.",
     "Guía 34 (2008), primera etapa, paso 1, actividad 3: análisis de la pertinencia del PEI con respecto al proceso de integración institucional.",
     "Integración: un solo PEI que unifique visiones y misiones y que todas las sedes apropien como «carta de navegación».",
     [(G34, "Este proceso no ha sido fácil y es esencial seguir trabajando en él para lograr que el PEI responda a esta nueva identidad y se convierta en la “carta de navegación” del establecimiento integrado.", "Guía 34, primera etapa, paso 1, actividad 3"),
      (G34, "¿Nuestro PEI logró unificar las visiones, misiones y horizontes institucionales de los centros o sedes que se integraron?", "Guía 34, primera etapa, paso 1, actividad 3"),
      (G34, "¿Qué se requiere para que nuestro PEI sea apropiado por los integrantes de todas las sedes y se convierta en la “carta de navegación” del establecimiento educativo?", "Guía 34, primera etapa, paso 1, actividad 3")],
     "PEI y horizonte institucional")

caso("CK226", "La misión que se escribe en vacaciones",
     "El equipo de gestión terminó las tres primeras actividades de la revisión de la identidad institucional: comparó el PEI con "
     "el funcionamiento del colegio, analizó su pertinencia frente al contexto y frente a la integración de sedes. Para ahorrar "
     "tiempo, el rector propone redactar él mismo, durante las vacaciones, la nueva visión, la misión y los principios, y "
     "presentarlos a los docentes en la primera semana de enero. Usted debe orientar el siguiente paso.")
item("CO265", "CK226", "GDI-MEJORA", 2,
     "Según la Guía 34, la definición de acuerdos sobre la visión, la misión y los principios le corresponde a",
     [("el rector, que redacta los textos nuevos y los da a conocer a la comunidad al iniciar el año, como director del PEI.",
       "Es incorrecta. Es cierto que el rector dirige la preparación del PEI, pero la Guía 34 asigna la explicitación de los acuerdos al equipo directivo y docente, con base en las actividades previas y no en una redacción individual."),
      ("el equipo directivo y docente, que explicita los acuerdos a partir de las actividades previas y en un horizonte compartido.",
       "Es correcta. La actividad 4 de la Guía 34 dice que el equipo directivo y docente deberá explicitar los nuevos acuerdos a partir de las actividades anteriores, en un horizonte conocido y compartido por todos sus integrantes."),
      ("el consejo directivo, que adopta los textos nuevos sin pasar por los docentes, por ser la máxima instancia del gobierno escolar.",
       "Es incorrecta. El consejo directivo participa en la planeación y evaluación del PEI, pero la Guía 34 no salta al equipo docente: los acuerdos los explicita el equipo directivo y docente para que el horizonte sea compartido.")],
     "B",
     "La actividad 4 del paso 1 de la Guía 34 cierra la revisión de la identidad institucional: «A partir de las actividades descritas anteriormente, el equipo directivo y docente deberá explicitar los nuevos acuerdos frente a la visión, la misión, los principios y valores», y agrega que esto se hace «en el marco de un horizonte conocido y compartido por todos sus integrantes». La propuesta del rector ahorra tiempo, pero rompe dos condiciones: los acuerdos deben salir de lo encontrado en las actividades previas y deben construirse con el equipo docente. La palabra clave del enunciado es «acuerdos»: no se decretan, se construyen entre directivos y docentes.",
     "Guía 34 (2008), primera etapa, paso 1, actividad 4: definición de acuerdos sobre la visión, la misión y los principios.",
     "Actividad 4 del paso 1: el equipo directivo y docente explicita los acuerdos, con base en las actividades previas y en un horizonte compartido.",
     [(G34, "A partir de las actividades descritas anteriormente, el equipo directivo y docente deberá explicitar los nuevos acuerdos frente a la visión, la misión, los principios y valores que regirán el desarrollo institucional en el marco de un horizonte conocido y compartido por todos sus integrantes.", "Guía 34, primera etapa, paso 1, actividad 4")],
     "Ruta del mejoramiento institucional")

caso("CK227", "Actas, planillas o encuestas",
     "Para la actividad de comparar los planteamientos del PEI con el funcionamiento del establecimiento, el equipo de gestión "
     "discute qué herramienta usar. Una docente propone revisar solo las actas y las planillas del último año. Otro docente propone "
     "aplicar una encuesta a todos los integrantes, pero sin procesar las respuestas «porque no hay tiempo». El rector le pide a "
     "usted definir la herramienta.")
item("CO266", "CK227", "GDI-MEJORA", 2,
     "De acuerdo con las herramientas que sugiere la Guía 34 para esta comparación, lo adecuado es",
     [("revisar las actas y planillas del último año, porque son los registros oficiales que muestran cómo funciona el colegio.",
       "Es incorrecta. Las actas y planillas son registros útiles, pero no muestran cómo hacen su trabajo los integrantes; la Guía 34 sugiere encuestas, entrevistas o lluvia de ideas para recoger esas perspectivas."),
      ("aplicar la encuesta a los integrantes y archivar las respuestas sin procesar, para revisarlas cuando se formule el plan.",
       "Es incorrecta. Acierta en la herramienta, pero falla en el uso: la Guía 34 dice que las encuestas o entrevistas deberán sistematizarse en cuadros o gráficos para facilitar el análisis y la presentación de resultados."),
      ("aplicar encuestas o entrevistas sobre cómo trabajan los integrantes y sistematizar los resultados en cuadros o gráficos.",
       "Es correcta. Es la primera herramienta que sugiere la Guía 34 para esta comparación: encuestas o entrevistas sobre cómo hacen su trabajo los integrantes, sistematizadas en cuadros o gráficos para el análisis.")],
     "C",
     "Para comparar los planteamientos del PEI con el funcionamiento del establecimiento, la Guía 34 sugiere «Encuestas o entrevistas para establecer cómo hacen su trabajo los integrantes de la institución educativa» y precisa que «deberán sistematizarse en cuadros o gráficos para facilitar el análisis y la presentación de los resultados». También propone una reunión de lluvia de ideas cuyos resultados se consignan en una tabla con los puntos de vista de cada integrante. Revisar solo actas deja por fuera la voz de la comunidad, y encuestar sin procesar impide el análisis. En la CNSC, la herramienta adecuada recoge información de los integrantes y la organiza para analizarla.",
     "Guía 34 (2008), primera etapa, paso 1, herramientas para comparar los planteamientos del PEI y el funcionamiento del establecimiento educativo.",
     "Comparar PEI y funcionamiento: encuestas o entrevistas sistematizadas en cuadros o gráficos, o lluvia de ideas consignada en una tabla.",
     [(G34, "Encuestas o entrevistas para establecer cómo hacen su trabajo los integrantes de la institución educativa. Éstas deberán sistematizarse en cuadros o gráficos para facilitar el análisis y la presentación de los resultados.", "Guía 34, primera etapa, paso 1, herramientas, numeral 1"),
      (G34, "Los resultados pueden consignarse en una tabla en la que se presenten los puntos de vista de cada integrante con respecto a los aspectos que fueron objeto de indagación.", "Guía 34, primera etapa, paso 1, herramientas, numeral 1")],
     "Ruta del mejoramiento institucional")

caso("CK228", "El cuestionario de caracterización",
     "La sede rural que usted coordina recibe cada año familias que llegan de otras regiones, y tiene estudiantes de una comunidad "
     "indígena cercana. Para analizar la pertinencia del PEI con relación al contexto, un docente preparó un cuestionario de "
     "caracterización de estudiantes y familias con estas preguntas: edad, género, promedio de notas, repitencia y asistencia. "
     "Le pide a usted revisarlo antes de aplicarlo.")
item("CO267", "CK228", "GDI-PEI", 2,
     "Según las variables que sugiere la Guía 34 para este tipo de cuestionario, a la lista conviene agregar",
     [("los resultados en pruebas SABER, las áreas con más pérdida, el número de recuperaciones y el docente de cada asignatura.",
       "Es incorrecta. Son datos académicos valiosos, pero se analizan con otras herramientas; el cuestionario de caracterización busca las condiciones sociales, económicas y culturales de los estudiantes y sus familias."),
      ("la situación de desplazamiento, la pertenencia étnica, las necesidades educativas especiales y la distancia al colegio.",
       "Es correcta. Son variables que la Guía 34 sugiere expresamente para caracterizar a estudiantes y familias: situación de desplazamiento, pertenencia a algún grupo étnico, necesidades educativas especiales y distancia al establecimiento."),
      ("las asignaturas preferidas, las actividades extracurriculares, las metas del año y el tiempo que dedican a las tareas en casa.",
       "Es incorrecta. Son datos de interés pedagógico, pero no corresponden a las características sociales, económicas y culturales que la Guía 34 pide recoger para analizar la pertinencia del PEI frente al contexto.")],
     "B",
     "Para analizar la pertinencia del PEI con relación al contexto, la Guía 34 sugiere «Formularios o cuestionarios para recolectar información sobre las características sociales, económicas y culturales de los estudiantes, sus familias y demás miembros de la comunidad educativa». Entre las variables propone la escolaridad y ocupación de los padres y también la «situación de desplazamiento; pertenencia a algún grupo étnico; existencia de niños y jóvenes con necesidades educativas especiales; distancia entre el hogar y el establecimiento educativo». En el caso, esas variables son las que revelan la realidad de la sede rural. El cuestionario del docente solo mide desempeño académico, que no es lo que busca esta herramienta.",
     "Guía 34 (2008), primera etapa, paso 1, herramientas para analizar la pertinencia del PEI con relación al contexto.",
     "Caracterización del contexto: variables sociales, económicas y culturales (desplazamiento, etnia, NEE, distancia), no solo notas.",
     [(G34, "Formularios o cuestionarios para recolectar información sobre las características sociales, económicas y culturales de los estudiantes, sus familias y demás miembros de la comunidad educativa.", "Guía 34, primera etapa, paso 1, herramientas, numeral 2"),
      (G34, "situación de desplazamiento; pertenencia a algún grupo étnico; existencia de niños y jóvenes con necesidades educativas especiales; distancia entre el hogar y el establecimiento educativo", "Guía 34, primera etapa, paso 1, herramientas, numeral 2")],
     "PEI y horizonte institucional")

caso("CK229", "¿Qué fue de la promoción pasada?",
     "En el análisis de la pertinencia del PEI, el equipo de gestión se plantea si los estudiantes que egresan de la institución "
     "tienen buenas oportunidades laborales o de continuar estudios superiores. Nadie tiene datos: un docente dice que «casi "
     "todos se quedan trabajando en las fincas» y otro que «varios entraron a la universidad en Yopal». Usted, como coordinador, "
     "debe proponer cómo responder esa pregunta.")
item("CO268", "CK229", "GDI-MEJORA", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("consultar a los docentes que conocen a algunos egresados y consignar sus impresiones como insumo para el análisis de pertinencia.",
       "Es incorrecta (nivel satisfactorio). Reconoce que la pregunta importa y busca información, pero se queda en impresiones de terceros; la Guía 34 sugiere entrevistar a los propios egresados sobre lo que hacen actualmente."),
      ("entrevistar a egresados sobre si estudian o trabajan y convocarlos con docentes y familias a opinar sobre la pertinencia del PEI.",
       "Es correcta (nivel avanzado). Usa las dos herramientas de la Guía 34: entrevistas a los egresados sobre sus actividades actuales y reuniones con docentes, estudiantes, egresados y padres sobre la pertinencia del PEI."),
      ("dejar de lado la pregunta sobre egresados, porque lo que hagan después del grado ya no depende de la gestión de la institución.",
       "Es incorrecta (nivel inferior). Descarta una de las preguntas que la Guía 34 propone para analizar la pertinencia del PEI, y pierde información clave sobre si la formación responde al contexto de los estudiantes.")],
     "B",
     "Entre las preguntas para analizar la pertinencia del PEI con relación al contexto, la Guía 34 incluye: «¿Los estudiantes que egresan de nuestra institución tienen buenas oportunidades laborales o de continuar sus estudios superiores?». Para responderla sugiere «Entrevistas a los egresados de la institución para conocer las actividades que desarrollan actualmente» y «Reuniones con docentes, estudiantes, egresados y padres de familia para conocer sus puntos de vista acerca de la pertinencia del PEI». El nivel avanzado recoge datos de los egresados y los pone en diálogo con la comunidad. El satisfactorio se basa en impresiones de terceros. El inferior descarta la pregunta. En el formato de ascenso, el avanzado decide con evidencia y participación.",
     "Guía 34 (2008), primera etapa, paso 1, actividad 2 y herramientas para analizar la pertinencia del PEI con relación al contexto.",
     "Pertinencia del PEI: la pregunta por los egresados se responde con entrevistas a ellos y con reuniones con la comunidad, no con impresiones.",
     [(G34, "¿Los estudiantes que egresan de nuestra institución tienen buenas oportunidades laborales o de continuar sus estudios superiores?", "Guía 34, primera etapa, paso 1, actividad 2"),
      (G34, "Entrevistas a los egresados de la institución para conocer las actividades que desarrollan actualmente: si estudian y qué carrera cursan", "Guía 34, primera etapa, paso 1, herramientas, numeral 2"),
      (G34, "Reuniones con docentes, estudiantes, egresados y padres de familia para conocer sus puntos de vista acerca de la pertinencia del PEI.", "Guía 34, primera etapa, paso 1, herramientas, numeral 2")],
     "Ruta del mejoramiento institucional", "ascenso 2024")

# ------------------------------------------------------------ GDI-GOB · criterios de asignación de cupos
caso("CK230", "Más aspirantes que cupos para sexto",
     "Para el próximo año hay más solicitudes de ingreso a sexto grado que cupos disponibles en la jornada que usted coordina. "
     "En la última sesión, el consejo académico propuso asignar los cupos según el promedio de notas de quinto, y el rector "
     "comentó que quizá lo más ágil sería fijar los criterios él mismo mediante una resolución. El rector le pide a usted preparar "
     "una propuesta de criterios y aclarar quién debe fijarlos.")
item("CO269", "CK230", "GDI-GOB", 3,
     "Según el Decreto 1075 de 2015, la instancia que fija los criterios para asignar los cupos disponibles es",
     [("el consejo académico, porque la admisión de estudiantes nuevos depende del análisis de su desempeño académico previo.",
       "Es incorrecta. El consejo académico es la instancia pedagógica del gobierno escolar; el Decreto 1075 asigna al consejo directivo, no al académico, la función de fijar los criterios para la asignación de cupos disponibles."),
      ("el rector, porque la matrícula es un trámite administrativo que él resuelve mediante una resolución rectoral cada año.",
       "Es incorrecta. El rector convoca y preside el consejo directivo, pero la función de fijar los criterios para asignar los cupos está expresamente en la lista de funciones del consejo directivo del Decreto 1075."),
      ("el consejo directivo, y usted puede aportar la propuesta de criterios para que esa instancia la estudie y decida.",
       "Es correcta. El Decreto 1075 incluye entre las funciones del consejo directivo fijar los criterios para la asignación de cupos disponibles; el coordinador colabora preparando la propuesta que esa instancia decide.")],
     "C",
     "El artículo 2.3.3.1.5.6 del Decreto 1075 de 2015, que recoge las funciones del consejo directivo, dice en su literal d): «Fijar los criterios para la asignación de cupos disponibles para la admisión de nuevos alumnos». La misma función aparece en el artículo 144 de la Ley 115. Por eso, ni el consejo académico, aunque sea la instancia pedagógica, ni el rector por resolución pueden fijarlos. El coordinador sí puede elaborar la propuesta que le pidió el rector, pero quien decide es el consejo directivo. La CNSC suele poner como distractores las instancias vecinas del gobierno escolar: hay que memorizar qué función pertenece a cada consejo.",
     "Decreto 1075 de 2015, art. 2.3.3.1.5.6, literal d; Ley 115 de 1994, art. 144, literal d.",
     "Criterios para asignar cupos disponibles: los fija el consejo directivo (no el académico ni el rector por resolución).",
     [(D1075, "Funciones del Consejo Directivo. Las funciones del Consejo Directivo de los establecimientos educativos serán las siguientes:", "Decreto 1075, art. 2.3.3.1.5.6"),
      (D1075, "d) Fijar los criterios para la asignación de cupos disponibles para la admisión de nuevos alumnos;", "Decreto 1075, art. 2.3.3.1.5.6, lit. d"),
      ("ley_115_1994", "d) Fijar los criterios para la asignación de cupos disponibles;", "Ley 115, art. 144, lit. d")],
     "Gobierno escolar")

# ------------------------------------------------------------ GAC-SEGUIM · uso pedagógico de las evaluaciones externas
caso("CK231", "Lectura crítica en noveno",
     "Llegaron los resultados de la prueba SABER de noveno grado y muestran que la mayoría de los estudiantes de la institución "
     "quedó en los niveles más bajos de lectura crítica. El rector le encarga a usted liderar, con el consejo académico, lo que "
     "la institución hará con esos resultados. Los docentes de lenguaje dicen que «siempre salimos igual» y los de otras áreas "
     "creen que el tema no les corresponde.")
item("CO270", "CK231", "GAC-SEGUIM", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("presentar los resultados a todos los docentes en la jornada pedagógica, para que cada uno los conozca y los tenga en cuenta en su área.",
       "Es incorrecta (nivel mínimo). Que los docentes conozcan los resultados es el punto de partida, pero la Guía 34 ubica en el nivel más bajo conocerlos sin usarlos para diseñar e implementar acciones de mejoramiento."),
      ("analizar los resultados con los docentes de las áreas y definir actividades de refuerzo en lectura para los estudiantes de noveno.",
       "Es incorrecta (nivel satisfactorio). El análisis ya origina acciones para fortalecer los aprendizajes, lo cual es valioso, pero se queda en el grado evaluado y no lleva las conclusiones a las prácticas de aula ni al plan de mejoramiento."),
      ("analizar los resultados con los docentes, llevar las conclusiones al plan de mejoramiento y seguir su efecto en las prácticas de aula.",
       "Es correcta (nivel avanzado). Las conclusiones del análisis se vuelven fuente para mejorar las prácticas de aula en el marco del plan de mejoramiento, y se hace seguimiento a su incidencia con acciones correctivas, como describe la Guía 34.")],
     "C",
     "El anexo 1 de la Guía 34 describe el componente «Uso pedagógico de las evaluaciones externas» en niveles. En la existencia, los resultados «son conocidos por los docentes, pero éstos no se utilizan para diseñar e implementar acciones de mejoramiento». En la pertinencia, el análisis «origina acciones para fortalecer los aprendizajes». En la apropiación, las conclusiones «son fuente para el mejoramiento de las prácticas de aula, en el marco del Plan de Mejoramiento Institucional», y en el mejoramiento continuo la institución hace seguimiento a su incidencia. Por eso, el nivel avanzado integra análisis, plan de mejoramiento y seguimiento en el aula. Socializar o reforzar un grado son niveles inferiores.",
     "Guía 34 (2008), anexo 1, gestión académica, proceso seguimiento académico, componente uso pedagógico de las evaluaciones externas.",
     "Evaluaciones externas: conocerlas (existencia) → generar acciones (pertinencia) → mejorar prácticas de aula en el PMI y hacer seguimiento.",
     [(G34, "Los resultados de las evaluaciones externas (pruebas SABER y exámenes de Estado) son conocidos por los docentes, pero éstos no se utilizan para diseñar e implementar acciones de mejoramiento.", "Guía 34, anexo 1, uso pedagógico de las evaluaciones externas, existencia"),
      (G34, "El análisis de los resultados de los estudiantes en las evaluaciones externas (pruebas SABER y exámenes de Estado) origina acciones para fortalecer los aprendizajes de los estudiantes.", "Guía 34, anexo 1, uso pedagógico de las evaluaciones externas, pertinencia"),
      (G34, "Las conclusiones de los análisis de los resultados de los estudiantes en las evaluaciones externas (pruebas SABER y exámenes de Estado) son fuente para el mejoramiento de las prácticas de aula, en el marco del Plan de Mejoramiento Institucional.", "Guía 34, anexo 1, uso pedagógico de las evaluaciones externas, apropiación"),
      (G34, "La institución hace seguimiento a la incidencia de los resultados de las evaluaciones externas en las prácticas de aula y realiza acciones correctivas para su ajuste, las cuales son establecidas en el plan de mejoramiento.", "Guía 34, anexo 1, uso pedagógico de las evaluaciones externas, mejoramiento continuo")],
     "Seguimiento académico", "ascenso 2024")

# ------------------------------------------------------------ GAF-TALENTO · evidencias de la evaluación de desempeño
caso("CK232", "Las evidencias de agosto",
     "En agosto, una docente que será evaluada este año en su desempeño le lleva a usted los resultados de una encuesta que aplicó "
     "a las familias de su grupo y el registro de su proyecto de aula, para que queden en su carpeta de evaluación. Un colega le "
     "dice a ella que «eso no se puede todavía: las evidencias solo las recoge el evaluador y se entregan al final del período».")
item("CO271", "CK232", "GAF-TALENTO", 2,
     "Según el Decreto 1075 de 2015, frente a las evidencias de la evaluación de desempeño, lo correcto es que",
     [("se recogen durante todo el período y pueden ser aportadas y consultadas por el evaluado y el evaluador en cualquier tiempo.",
       "Es correcta. El Decreto 1075 dice que las evidencias podrán ser aportadas y consultadas por el evaluado y el evaluador en cualquier tiempo y que se recogerán durante todo el período, por lo que la docente sí puede aportarlas en agosto."),
      ("las recoge solo el evaluador, y el evaluado puede consultarlas al final del período, cuando se le notifique su calificación.",
       "Es incorrecta. Es lo que afirma el colega, pero el Decreto 1075 reconoce al evaluado la posibilidad de aportar y consultar las evidencias, y no limita ese derecho al momento en que se notifica la calificación."),
      ("se entregan en un único momento al cierre del período, para que las de todo el grupo de docentes se valoren en igualdad.",
       "Es incorrecta. Suena a un criterio de equidad, pero contradice la norma: las evidencias se recogen a lo largo de todo el período de evaluación, como producto del seguimiento al desempeño, y no en una sola entrega final.")],
     "A",
     "El artículo 2.4.1.5.2.7 del Decreto 1075 de 2015 define las evidencias como «el conjunto de pruebas objetivas y pertinentes recolectadas a lo largo del período de evaluación», que «podrán ser aportadas y consultadas por el evaluado y el evaluador en cualquier tiempo». Agrega que «se recogerán durante todo el período», con instrumentos como encuestas a estudiantes y padres de familia, y que se compilan en una carpeta. Por eso la docente puede aportar en agosto la encuesta a las familias. El colega confunde la evaluación con un acto único al final. En la CNSC, la evaluación de desempeño es un seguimiento continuo con participación del evaluado.",
     "Decreto 1075 de 2015, art. 2.4.1.5.2.7 (Decreto 3782 de 2007, art. 19): evidencias.",
     "Evidencias de la evaluación de desempeño: se recogen todo el período y las aportan y consultan evaluado y evaluador en cualquier tiempo.",
     [(D1075, "Es el conjunto de pruebas objetivas y pertinentes recolectadas a lo largo del período de evaluación, como producto del seguimiento al desempeño laboral, que podrán ser aportadas y consultadas por el evaluado y el evaluador en cualquier tiempo.", "Decreto 1075, art. 2.4.1.5.2.7"),
      (D1075, "Las evidencias que dan cuenta del desempeño laboral del evaluado se recogerán durante todo el período, haciendo uso de diferentes instrumentos como encuestas a estudiantes y padres de familia, pautas de observación en clase, formatos de entrevista, entre otros.", "Decreto 1075, art. 2.4.1.5.2.7")],
     "Evaluación de desempeño")

# ------------------------------------------------------------ GCO-CONV · componente de prevención (Guía 49)
caso("CK233", "Después del partido intercursos",
     "Al terminar la final del torneo intercursos, estudiantes de décimo A y décimo B se insultaron en la cancha, sin llegar a "
     "agredirse físicamente. La situación ya se atendió con los estudiantes involucrados. Días después, en los pasillos y en las "
     "redes sociales siguen las burlas entre los dos cursos y algunos estudiantes de noveno empiezan a tomar partido. El comité "
     "escolar de convivencia le pide a usted proponer acciones de prevención.")
item("CO272", "CK233", "GCO-CONV", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("organizar una charla sobre juego limpio para todos los grados de la jornada, antes de que empiece el próximo torneo intercursos.",
       "Es incorrecta (nivel satisfactorio). Es una acción formativa útil, pero es general y no se dirige a los factores concretos que pueden provocar un nuevo enfrentamiento o su escalamiento, que es lo que pide la prevención en la Guía 49."),
      ("indagar con los cursos los factores que podrían llevar a un nuevo choque o a agresiones, y atenderlos con el apoyo de las familias.",
       "Es correcta (nivel avanzado). Identifica e interviene los factores que pueden facilitar la repetición o el escalamiento del suceso y que otros se sumen, e involucra a las familias, como pide la Guía 49 para el componente de prevención."),
      ("suspender los torneos intercursos por el resto del año escolar, porque son la causa de los enfrentamientos entre los cursos.",
       "Es incorrecta (nivel inferior). Elimina la actividad sin comprender las condiciones que generan el conflicto y priva a los estudiantes de un espacio de convivencia; la Guía 49 pide transformar esas condiciones, no suprimir el espacio.")],
     "B",
     "La Guía 49 explica que la prevención busca «intervenir oportunamente en dinámicas y comportamientos» que podrían afectar la convivencia, y que se adelanta «identificando e interviniendo sobre factores que motivan la ocurrencia de sucesos o que pueden facilitar su repetición». En un ejemplo parecido, propone indagar y atender los factores de un segundo enfrentamiento, de su paso a la agresión física y de que otros estudiantes se sumen. Además, las estrategias «necesariamente deberán involucrar a las familias». El nivel avanzado hace eso. La charla general es satisfactoria pero no focalizada, y suspender los torneos es inferior. En la CNSC, prevenir es actuar sobre los factores.",
     "Guía 49 MEN (2013), componente de prevención: ¿Qué es prevención? y actividades de prevención.",
     "Prevención (Guía 49): identificar e intervenir los factores que pueden repetir o escalar un suceso, con participación de las familias.",
     [(G49, "usted adelantará acciones de prevención identificando e interviniendo sobre factores que motivan la ocurrencia de sucesos o que pueden facilitar su repetición.", "Guía 49, componente de prevención, ¿Qué es prevención?"),
      (G49, "a) indagar y atender factores que puedan generar un segundo enfrentamiento entre el mismo grupo de estudiantes; b) indagar y prevenir factores que hagan que el segundo enfrentamiento avance hacia la agresión física, y c) indagar y atender factores que podrían provocar a otras y otros estudiantes hacer parte del mismo tipo de enfrentamientos agresivos.", "Guía 49, componente de prevención, ejemplo"),
      (G49, "Estas acciones necesariamente deberán involucrar a las familias y aprovechar las oportunidades de trabajo intersectorial.", "Guía 49, actividades de prevención, numeral 2")],
     "Convivencia escolar", "ascenso 2024")

# ------------------------------------------------------------ GCO-COMUN · comunicación y manejo de la información (Guía 49)
caso("CK234", "Cinco versiones del mismo video",
     "Un video de una pelea entre estudiantes a la salida del colegio circula en redes sociales. Cinco docentes ya respondieron en "
     "los grupos de WhatsApp de padres de sus cursos, cada uno con una versión distinta de lo ocurrido, y una emisora local llamó a "
     "la institución para pedir declaraciones. El rector le pide a usted proponer al comité escolar de convivencia qué definir "
     "frente al manejo de la información.")
item("CO273", "CK234", "GCO-COMUN", 2,
     "Según la Guía 49, lo que corresponde proponer al comité es",
     [("definir estrategias y pautas de comunicación que den un direccionamiento claro a todas las manifestaciones oficiales.",
       "Es correcta. Es la actividad de comunicación y manejo de la información que la Guía 49 propone en el componente de prevención: pautas que den un direccionamiento claro a las manifestaciones oficiales sobre la convivencia."),
      ("pedir a cada docente que aclare lo ocurrido en el grupo de familias de su curso, para que la información llegue rápido a todos.",
       "Es incorrecta. Multiplica las voces sin un direccionamiento común, que es justamente lo que generó las versiones distintas; la Guía 49 pide pautas claras para todas las manifestaciones oficiales sobre la convivencia."),
      ("evitar cualquier comunicación sobre el caso hasta el final del año escolar, para proteger a los estudiantes involucrados.",
       "Es incorrecta. Proteger a los involucrados es un deber, pero el silencio total no lo logra; la Guía 49 propone definir pautas de comunicación para que toda la comunidad se integre a las acciones de mitigación.")],
     "A",
     "En el componente de prevención, la Guía 49 incluye la actividad «Comunicación y manejo de la información» y dice que «es muy importante definir estrategias y pautas de comunicación que establezcan un direccionamiento claro para todas las manifestaciones oficiales sobre la convivencia». El propósito es que «toda la comunidad educativa se integre a las acciones que se ponen en marcha» para mitigar los factores que afectan la convivencia. En el caso, las cinco versiones muestran la falta de ese direccionamiento. Pedir a cada docente que aclare multiplica el problema, y callar por completo deja a la comunidad por fuera. La palabra clave es «direccionamiento claro».",
     "Guía 49 MEN (2013), actividades de prevención, numeral 3: comunicación y manejo de la información.",
     "Comunicación en convivencia: pautas que den un direccionamiento claro a las manifestaciones oficiales, para integrar a la comunidad.",
     [(G49, "es muy importante definir estrategias y pautas de comunicación que establezcan un direccionamiento claro para todas las manifestaciones oficiales sobre la convivencia.", "Guía 49, actividades de prevención, numeral 3"),
      (G49, "Lo anterior, con el ánimo de que toda la comunidad educativa se integre a las acciones que se ponen en marcha para la mitigación de los factores que afectan la convivencia escolar", "Guía 49, actividades de prevención, numeral 3")],
     "Relación con la comunidad")

# ------------------------------------------------------------ GAF-TALENTO · plan anual de actualización académica
caso("CK235", "El plan de actualización",
     "El rector preparó el plan anual de actualización académica del personal docente para el próximo año, con talleres sobre "
     "diseño universal para el aprendizaje y evaluación formativa. Le pide a usted, como coordinador, que organice el trámite "
     "para que el plan quede aprobado antes de la semana de desarrollo institucional de enero.")
item("CO274", "CK235", "GAF-TALENTO", 1,
     "Según el Decreto 1075 de 2015, el plan anual de actualización académica del personal docente lo aprueba",
     [("el consejo directivo, al cual el rector le presenta el plan anual de actualización académica del personal docente.",
       "Es correcta. El Decreto 1075, al enumerar las funciones del consejo directivo, incluye aprobar el plan anual de actualización académica del personal docente presentado por el rector; el trámite es llevarlo a esa instancia."),
      ("el consejo académico, porque la actualización de los docentes es un asunto pedagógico que le corresponde definir.",
       "Es incorrecta. El consejo académico orienta lo pedagógico y puede aportar al contenido del plan, pero la norma asigna la aprobación del plan anual de actualización académica al consejo directivo, no al académico."),
      ("la secretaría de educación, porque es la entidad territorial que financia la formación de los docentes del municipio.",
       "Es incorrecta. La secretaría tiene responsabilidades en la formación docente, pero el plan anual de actualización académica de la institución lo aprueba el consejo directivo, a propuesta del rector, según el Decreto 1075.")],
     "A",
     "El artículo 2.3.3.1.5.6 del Decreto 1075 de 2015 enumera las funciones del consejo directivo y, en su literal f), señala: «Aprobar el plan anual de actualización académica del personal docente presentado por el Rector». La Ley 115, en su artículo 144, recoge una función equivalente. Así, el rector elabora y presenta el plan, y el consejo directivo lo aprueba. El consejo académico puede aportar ideas pedagógicas, pero no aprueba el plan, y la secretaría no es la instancia institucional de aprobación. La CNSC suele cambiar la instancia: recuerde que el consejo directivo concentra funciones de aprobación como esta.",
     "Decreto 1075 de 2015, art. 2.3.3.1.5.6, literal f; Ley 115 de 1994, art. 144, literal f.",
     "Plan anual de actualización académica del personal docente: lo presenta el rector y lo aprueba el consejo directivo.",
     [(D1075, "Funciones del Consejo Directivo. Las funciones del Consejo Directivo de los establecimientos educativos serán las siguientes:", "Decreto 1075, art. 2.3.3.1.5.6"),
      (D1075, "f) Aprobar el plan anual de actualización académica del personal docente presentado por el Rector.", "Decreto 1075, art. 2.3.3.1.5.6, lit. f"),
      ("ley_115_1994", "f) Aprobar el plan anual de actualización del personal de la institución presentado por el rector,", "Ley 115, art. 144, lit. f")],
     "Talento humano")

# ------------------------------------------------------------ PSI-COMRI · comunicación y relaciones interpersonales
caso("CK236", "La reunión de área que sube de tono",
     "Usted modera una reunión del área de matemáticas para definir el formato de evaluación del próximo periodo. Dos docentes "
     "defienden propuestas opuestas: uno quiere mantener las pruebas escritas y la otra propone incluir proyectos. La discusión "
     "sube de tono, uno de ellos levanta la voz y el resto del grupo guarda silencio.")
item("CO275", "CK236", "PSI-COMRI", 2,
     "La actuación que mejor demuestra la competencia de comunicación y relaciones interpersonales es",
     [("suspender la discusión y anunciar que usted definirá el formato, para evitar que el desacuerdo siga afectando el clima del área.",
       "Es incorrecta. Evita que el conflicto crezca, pero corta el intercambio de ideas y decide sin escuchar; la competencia pide intercambiar conceptos y criterios con efectividad y empatía, y comprender los puntos de vista."),
      ("respaldar de inmediato la propuesta que tenga más apoyo en la reunión, para cerrar el tema y no alargar la discusión del área.",
       "Es incorrecta. Resuelve rápido, pero no escucha ni aclara los argumentos y deja a una parte sin ser comprendida; la competencia se manifiesta escuchando con atención y mostrando tolerancia frente a opiniones distintas."),
      ("pedir a cada docente que exponga sus argumentos, escucharlos con atención y hacer preguntas que aclaren en qué difieren.",
       "Es correcta. Escucha con atención, muestra tolerancia frente a opiniones diferentes y formula preguntas que aclaran las ideas, que son manifestaciones de la competencia según la guía de orientación de la CNSC.")],
     "C",
     "La guía de orientación al aspirante de la CNSC describe la competencia como la «Habilidad para intercambiar con efectividad y empatía conceptos, criterios e ideas», favoreciendo relaciones «cordiales, asertivas y basadas en la confianza». Agrega que se manifiesta cuando el directivo «escucha con atención y comprende puntos de vista de los demás, demostrando tolerancia frente a diferentes opiniones» y «realiza preguntas claras, concretas y que permiten aclarar una idea o situación». La opción correcta hace exactamente eso. Suspender o respaldar al que tiene más apoyo cierran el tema sin comprender a las partes. En estas preguntas, la CNSC premia la escucha activa y el diálogo asertivo.",
     "Guía de orientación al aspirante CNSC 2022, competencia Comunicación y relaciones interpersonales.",
     "Comunicación y relaciones interpersonales: escuchar con atención, tolerar opiniones distintas y preguntar para aclarar, no imponer.",
     [(GCNSC, "Habilidad para intercambiar con efectividad y empatía conceptos, criterios e ideas, a través de diferentes estrategias y recursos, según las características del contexto y los participantes del proceso comunicativo, favoreciendo las relaciones interpersonales cordiales, asertivas y basadas en la confianza", "Guía de orientación CNSC 2022, comunicación y relaciones interpersonales"),
      (GCNSC, "escucha con atención y comprende puntos de vista de los demás, demostrando tolerancia frente a diferentes opiniones; realiza preguntas claras, concretas y que permiten aclarar una idea o situación", "Guía de orientación CNSC 2022, comunicación y relaciones interpersonales")],
     "Comunicación y relaciones interpersonales")

orden = [f"CO{n}" for n in range(264, 276)]
items.sort(key=lambda it: orden.index(it["id"]))

# Verificación ciega: se completa después de revisar los ítems (ver CUARENTENA).
CUARENTENA = set()
q_items = [it for it in items if it["id"] in CUARENTENA]
q_casos = [c for c in casos if c["id"] in {it["caso"] for it in q_items}]
items = [it for it in items if it["id"] not in CUARENTENA]
casos = [c for c in casos if c not in q_casos]
if q_items:
    json.dump({"id": "coord-2027-01-01", "fecha": "2027-01-01", "cargo": "coordinador",
               "motivo": "Verificación ciega 2027-01-01.",
               "casos": q_casos, "fichas": [], "items": q_items},
              open(os.path.join(RAIZ, "data", "cuarentena", "coord-2027-01-01.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
lote = {"id": "coord-2027-01-01", "fecha": "2027-01-01", "cargo": "coordinador",
        "nota": "Lectura K038 (Guía 34, paso 1: análisis frente a la integración, definición de acuerdos y herramientas) con cinco ítems (GDI-PEI y GDI-MEJORA). Rota GDI-GOB, GAC-SEGUIM, GAF-TALENTO, GCO-CONV y GCO-COMUN (Guía 49, prevención) y PSI-COMRI. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2027-01-01.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
