"""Lote 2026-12-02 (lecturas L102, L106, L107, L108, L109, L110, L111; ficha F45)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D1278 = "decreto_1278_2002"; D1421 = "decreto_1421_2017"; L1620 = "ley_1620_2013"; OC = "orientaciones_tecnologia_2022"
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


# ---------------- L107 · Decreto 1278 arts. 14 a 19 ----------------
caso("C323", "La coordinación mientras dura la licencia",
     "La coordinadora de una institución oficial de Yopal, inscrita en carrera, obtiene una licencia de seis meses. El rector propone que, mientras tanto, asuma la coordinación la docente provisional de Tecnología e Informática, porque es quien mejor conoce la plataforma de matrícula. Un docente inscrito en carrera dice que él puede asumirla, pero que el encargo debería durar hasta que se haga un nuevo concurso de directivos docentes.")
item("caso", "Q449", "C323", "NOR-ESTATUTO", 3, "Provisión por encargo de cargos directivos docentes",
     "Según el artículo 14 del Decreto 1278 de 2002, la forma de proveer la coordinación en este caso es",
     [("A", "por encargo a la docente provisional de Tecnología, mientras dure la licencia de la coordinadora titular.",
       "Es incorrecta. Acierta en la duración, pero no en la persona: el decreto permite proveer por encargo los cargos directivos vacantes de manera temporal solo con personal inscrito en carrera, y una docente provisional no lo está, aunque conozca bien la institución."),
      ("B", "por encargo a un docente inscrito en carrera, mientras dure la licencia de la coordinadora titular.",
       "Es correcta. La licencia genera una vacante temporal, y para ese caso el artículo 14 dice que el cargo directivo puede proveerse por encargo con personal inscrito en carrera, mientras dure la situación administrativa del titular."),
      ("C", "por encargo a un docente inscrito en carrera, hasta que se provea el cargo con un nuevo concurso.",
       "Es incorrecta. Acierta en la persona, pero confunde la duración: encargar mientras se surte el proceso de selección es la regla para la vacante definitiva. Aquí la titular sigue vinculada y vuelve al terminar su licencia, así que la vacante es temporal.")],
     "B",
     "El caso tiene dos condiciones y hay que revisar ambas. La licencia de la coordinadora produce una vacante temporal: la titular regresa. El artículo 14 del Decreto 1278 dice que los cargos directivos docentes vacantes de manera temporal podrán ser provistos por encargo con personal inscrito en carrera, mientras dure la situación administrativa del titular. Por eso la docente provisional no puede ser encargada y el encargo no se extiende hasta un concurso; esa segunda regla aplica solo cuando la vacante es definitiva. En la CNSC, primero identifique el tipo de vacante (temporal o definitiva) y luego quién puede ocuparla.",
     "Decreto 1278 de 2002, art. 14", "Vacante temporal de directivo → encargo a personal de carrera mientras dure la situación del titular; vacante definitiva → encargo mientras se surte el concurso.",
     [(D1278, "Los cargos directivos docentes vacantes de manera temporal, podrán ser provistos por encargo con personal inscrito en carrera, mientras dure la situación administrativa del titular.", "Decreto 1278 de 2002, art. 14"),
      (D1278, "Y en caso de vacante definitiva, podrá suplirse por encargo mientras se surte el proceso de selección y se provee de manera definitiva.", "Decreto 1278 de 2002, art. 14")])

caso("C324", "¿Ante quién reclamo por la carrera?",
     "Un docente de Tecnología e Informática nombrado en propiedad en Yopal considera que la entidad aplicó mal una norma de la carrera docente en su caso y quiere presentar una reclamación. Un compañero le aconseja acudir directamente a la Comisión Nacional del Servicio Civil «porque es la que manda en la carrera»; otro le dice que el primer paso es escribir al Ministerio de Educación Nacional.")
item("caso", "Q450", "C324", "NOR-ESTATUTO", 2, "Administración y vigilancia de la carrera docente",
     "De acuerdo con el artículo 17 del Decreto 1278 de 2002, la reclamación sobre la aplicación de la carrera se tramita",
     [("A", "en primera instancia ante la Comisión Nacional del Servicio Civil, y en segunda ante el Ministerio de Educación.",
       "Es incorrecta. Invierte el orden y agrega una instancia que el artículo no menciona. La Comisión Nacional del Servicio Civil sí interviene, pero como segunda instancia, y el Ministerio de Educación no aparece en este artículo como instancia de reclamación."),
      ("B", "en primera instancia ante el Ministerio de Educación Nacional, y en segunda ante la Comisión del Servicio Civil.",
       "Es incorrecta. Acierta en que la Comisión Nacional del Servicio Civil es la segunda instancia, pero el artículo 17 asigna la primera a las entidades territoriales certificadas, que son las que administran y vigilan la carrera, no al Ministerio."),
      ("C", "en primera instancia ante la entidad territorial certificada, y en segunda ante la Comisión del Servicio Civil.",
       "Es correcta. El artículo 17 dice que la carrera es administrada y vigilada por las entidades territoriales certificadas, que conocen en primera instancia de las reclamaciones, y que la segunda instancia corresponde a la Comisión Nacional del Servicio Civil.")],
     "C",
     "La palabra clave es «reclamación sobre la aplicación de la carrera». El artículo 17 del Decreto 1278 dice que la carrera docente será administrada y vigilada por las entidades territoriales certificadas, las cuales conocerán en primera instancia de las reclamaciones, y que la segunda instancia corresponderá a la Comisión Nacional del Servicio Civil. Yopal es una entidad territorial certificada, de modo que el docente empieza ante ella. Saltarse la primera instancia, o poner al Ministerio en el camino, desconoce el debido proceso. En la CNSC, recuerde el orden: primero quien administra la carrera (la entidad territorial), después la Comisión.",
     "Decreto 1278 de 2002, art. 17", "Reclamaciones de carrera: 1.ª instancia la entidad territorial certificada; 2.ª instancia la CNSC.",
     [(D1278, "Será administrada y vigilada por las entidades territoriales certificadas, las cuales, a su vez, conocerán en primera instancia de las reclamaciones que se presenten en relación con la aplicación de la carrera. La segunda instancia corresponderá a la Comisión Nacional del Servicio Civil.", "Decreto 1278 de 2002, art. 17")])

caso("C325", "¿Desde cuándo soy de carrera?",
     "Una ingeniera de sistemas que figuraba en la lista de elegibles para Tecnología e Informática en Yopal es nombrada en período de prueba. En la inducción, otro docente nombrado el mismo día le asegura que ambos ya gozan de todos los derechos de la carrera docente desde que firmaron el acta de posesión, porque ganaron el concurso.")
item("caso", "Q451", "C325", "NOR-ESTATUTO", 2, "Ingreso a la carrera docente",
     "Según el artículo 18 del Decreto 1278 de 2002, gozarán de los derechos y garantías de la carrera docente los educadores que",
     [("A", "sean seleccionados por concurso, superen satisfactoriamente el período de prueba y sean inscritos en el Escalafón.",
       "Es correcta. El artículo 18 exige tres condiciones que se cumplen en orden: haber sido seleccionado mediante concurso, superar satisfactoriamente el período de prueba y ser inscrito en el Escalafón Docente. Ganar el concurso es solo la primera."),
      ("B", "sean seleccionados por concurso, tomen posesión del cargo en período de prueba y firmen el acta de su nombramiento.",
       "Es incorrecta. Repite el error del compañero: la posesión en período de prueba es el inicio de ese período, no su superación. Mientras no lo superen y no sean inscritos en el Escalafón, aún no gozan de los derechos de la carrera."),
      ("C", "sean seleccionados por concurso, completen un año de servicio en el cargo y reciban su primera evaluación anual.",
       "Es incorrecta. El artículo 18 no habla de completar un año de servicio ni de la evaluación anual, sino de superar satisfactoriamente el período de prueba y de la inscripción en el Escalafón Docente, que son las condiciones que faltan en este caso.")],
     "A",
     "El compañero confunde la posesión con el ingreso a la carrera. El artículo 18 del Decreto 1278 dice que gozarán de los derechos y garantías de la carrera docente los educadores estatales que sean seleccionados mediante concurso, superen satisfactoriamente el período de prueba y sean inscritos en el Escalafón Docente. Las tres condiciones son acumulativas: ganar el concurso abre la puerta, pero la carrera se adquiere solo después de superar el período de prueba y quedar inscrito. En la CNSC, desconfíe de las opciones que anticipan los derechos de carrera al nombramiento o a la posesión; el período de prueba todavía es una etapa de evaluación.",
     "Decreto 1278 de 2002, art. 18", "Carrera docente = concurso + período de prueba superado + inscripción en el Escalafón.",
     [(D1278, "Gozarán de los derechos y garantías de la carrera docente los educadores estatales que sean seleccionados mediante concurso, superen satisfactoriamente el período de prueba, y sean inscritos en el Escalafón Docente.", "Decreto 1278 de 2002, art. 18")])

caso("C326", "El ascenso por antigüedad",
     "En una reunión de docentes de una institución oficial de Yopal, un profesor afirma que el Escalafón Docente del Decreto 1278 clasifica a los educadores por los años que llevan en el servicio, de modo que el ascenso debería llegar de manera automática con la antigüedad. La docente de Tecnología e Informática revisa los artículos 16 y 19 del decreto antes de responder.")
item("caso", "Q452", "C326", "NOR-ESTATUTO", 3, "Carrera docente, mérito y Escalafón",
     "De acuerdo con los artículos 16 y 19 del Decreto 1278 de 2002, la afirmación del profesor es",
     [("A", "acertada, porque el escalafón clasifica según la experiencia, y la experiencia se mide en años de servicio.",
       "Es incorrecta. Es una verdad a medias: la experiencia sí es uno de los criterios del Escalafón, pero no el único. El artículo 19 suma formación académica, responsabilidad, desempeño y competencias, y el artículo 16 pone el mérito como fundamento del ascenso."),
      ("B", "inexacta, porque clasifica por formación, experiencia, responsabilidad, desempeño y competencias, con base en el mérito.",
       "Es correcta. El artículo 19 define el Escalafón como un sistema de clasificación según formación académica, experiencia, responsabilidad, desempeño y competencias, y el artículo 16 dice que la carrera considera el mérito como fundamento principal del ascenso."),
      ("C", "inexacta, porque el escalafón clasifica solo por los títulos de posgrado, y la experiencia no cuenta para el ascenso.",
       "Es incorrecta. Corrige al profesor con otro error: la formación académica es un criterio, pero el artículo 19 también incluye expresamente la experiencia, junto con la responsabilidad, el desempeño y las competencias. Ningún criterio aislado define el Escalafón.")],
     "B",
     "Las opciones A y C toman un solo criterio y lo vuelven absoluto; la clave está en ver que son varios. El artículo 19 del Decreto 1278 define el Escalafón como el sistema de clasificación de los docentes de acuerdo con su formación académica, experiencia, responsabilidad, desempeño y competencias. Además, el artículo 16 dice que la carrera considera el mérito como fundamento principal para el ingreso, la permanencia, la promoción y el ascenso. Por eso el ascenso no es automático por antigüedad. En la CNSC, el Decreto 1278 se reconoce por el mérito y la evaluación de competencias, no por el tiempo de servicio.",
     "Decreto 1278 de 2002, arts. 16 y 19", "Escalafón (1278): formación, experiencia, responsabilidad, desempeño y competencias; el mérito es el fundamento del ascenso.",
     [(D1278, "el sistema de clasificación de los docentes y directivos docentes estatales de acuerdo con su formación académica, experiencia, responsabilidad, desempeño y competencias", "Decreto 1278 de 2002, art. 19"),
      (D1278, "considera el mérito como fundamento principal para el ingreso, la permanencia, la promoción en el servicio y el ascenso en el Escalafón.", "Decreto 1278 de 2002, art. 16")])

# ---------------- L108 · Orientaciones 2022, qué se evalúa ----------------
caso("C327", "La nota del dron",
     "Estudiantes de 10.° desarrollan durante el periodo un proyecto tecnológico: un dron sencillo para medir la contaminación del aire cerca de una vía de Yopal. Al final, un docente propone calificar solo si el dron vuela el día de la muestra. La docente de Tecnología e Informática, que acompaña el proyecto, sugiere revisar qué plantean las Orientaciones Curriculares para evaluar los proyectos tecnológicos.")
item("caso", "Q453", "C327", "DIS-DISENO", 3, "Evaluación de proyectos tecnológicos",
     "Según las Orientaciones Curriculares (2022), además del funcionamiento del dron, en la evaluación de este proyecto se debe valorar",
     [("A", "la presentación estética del dron y la puntualidad en su entrega, porque ambas muestran la calidad del producto final.",
       "Es incorrecta. Sigue centrando la evaluación en el producto terminado, ahora en su apariencia y en la entrega. Las Orientaciones piden valorar el proceso del proyecto: cómo se problematizó la situación y cómo se dominaron los procesos que hicieron posible la solución."),
      ("B", "la exposición oral de cada estudiante sobre la historia de los drones, porque muestra su dominio de los conceptos del área.",
       "Es incorrecta. Evaluar conceptos es válido en otros momentos, pero la historia de los drones no es lo que el documento señala para un proyecto. Para los proyectos se valoran los lenguajes, la problematización, la ideación, la fabricación y el dominio técnico instrumental."),
      ("C", "la problematización de la situación y el dominio técnico de los procesos, herramientas e insumos usados en la solución.",
       "Es correcta. Para los proyectos tecnológicos, las Orientaciones mencionan, entre otros aspectos, la problematización de situaciones que pueden resolverse con soluciones tecnológicas y el dominio técnico instrumental de procesos, herramientas e insumos.")],
     "C",
     "El documento usa como ejemplo justamente un drone para medir la contaminación, y explica que en los proyectos tecnológicos se evalúan varios aspectos: el dominio de los lenguajes de la tecnología, la problematización y conceptualización de la situación, la ideación y materialización del producto, su planeación y fabricación, y el dominio técnico instrumental de procesos, herramientas y propiedades de los insumos. Calificar solo si vuela reduce todo a un momento final. La opción B es atractiva porque habla de conceptos, pero no corresponde a lo que pide el proyecto. En la CNSC, en Tecnología se evalúa el proceso que lleva del problema a la solución, no solo el resultado.",
     f"{OCN}, cap. 5", "Proyecto tecnológico: se evalúan lenguajes, problematización, ideación, fabricación y dominio técnico instrumental.",
     [(OC, "La problematización y conceptualización de situaciones susceptibles de comprenderse, resolverse y expresarse mediante soluciones tecnológicas.", f"{OCN}, cap. 5"),
      (OC, "El dominio técnico instrumental de procesos, herramientas y propiedades de los insumos, que hacen posible la materialización de dicha solución", f"{OCN}, cap. 5")])

caso("C328", "La aplicación para seguir a los hijos",
     "En 9.°, un equipo diseña una aplicación para que los padres sigan en tiempo real la ubicación y los mensajes de sus hijos. La docente de Tecnología e Informática no quiere evaluar solo si la aplicación funciona: le interesa saber si los estudiantes comprenden los impactos de su solución en la vida cotidiana y los límites que no debería sobrepasar.")
item("caso", "Q454", "C328", "DIS-CTS", 2, "Evaluación de la comprensión ético-política de la tecnología",
     "Según las Orientaciones Curriculares (2022), una forma pertinente de evaluar este aspecto es",
     [("A", "una evaluación centrada en las interacciones Ciencia, Tecnología y Sociedad sobre los impactos y límites de la aplicación.",
       "Es correcta. Para la comprensión ético-política de los impactos de una solución, el documento dice que una evaluación centrada en las interacciones Ciencia, Tecnología y Sociedad puede dar cuenta de este aspecto, incluidos los límites frente a la vigilancia y el control."),
      ("B", "una prueba de desempeño en la que el equipo demuestre que la aplicación funciona sin errores en varios modelos de celular.",
       "Es incorrecta. Una prueba de desempeño sirve para evaluar las prácticas, es decir, el saber hacer técnico. Pero la docente quiere evaluar otra cosa: la comprensión de los impactos y de los límites éticos de la solución, que no se ve en si la aplicación funciona."),
      ("C", "una lista de cotejo que verifique que la aplicación cumple todos los requisitos de diseño definidos al iniciar el proyecto.",
       "Es incorrecta. La lista de cotejo verifica especificaciones del producto, útil para evaluar el diseño y las prácticas. No permite valorar la postura crítica del equipo frente a la vigilancia que su aplicación podría imponer, que es lo que interesa a la docente.")],
     "A",
     "La palabra clave es «impactos y límites». Las Orientaciones Curriculares describen como cuarto aspecto la comprensión ético-política de los impactos que la solución tiene sobre la cotidianidad humana, estableciendo límites que no superen las libertades ni impongan modos de vigilancia y control. Y agregan que una evaluación centrada en las interacciones Ciencia, Tecnología y Sociedad puede dar cuenta de este aspecto. Una aplicación que rastrea mensajes y ubicación es un ejemplo claro. En la CNSC, empareje el instrumento con lo que se quiere evaluar: funcionamiento con pruebas de desempeño; impactos y ética con CTS, debates o estudio de caso.",
     f"{OCN}, cap. 5", "Impactos y límites éticos de una solución → evaluación centrada en Ciencia, Tecnología y Sociedad.",
     [(OC, "Una evaluación centrada en las interacciones Ciencia, Tecnología y Sociedad puede dar cuenta de este aspecto", f"{OCN}, cap. 5"),
      (OC, "estableciendo límites que no superen las libertades humanas, ni individuales, ni sociales, ni impongan modos de vigilancia y control biopolítico", f"{OCN}, cap. 5")])

caso("C329", "Las competencias que nadie volvió a mirar",
     "Al iniciar una Actividad Tecnológica Escolar sobre máquinas simples en 7.°, un docente escribió en su planeador las competencias y los propósitos de formación que quería favorecer. Al terminar, califica con un cuestionario que tomó de internet sobre otros temas, sin volver a lo que había planeado. Su compañera de área le pregunta cómo sabrá si sus estudiantes avanzaron en lo que se propuso.")
item("caso", "Q455", "C329", "PED-EVAL", 2, "Evaluar a partir de los componentes del área",
     "Según las Orientaciones Curriculares (2022), evaluar a partir de los componentes implica",
     [("A", "aplicar al final de la ATE una prueba escrita común a todos los grados, para comparar los resultados entre los grupos.",
       "Es incorrecta. Una prueba común sirve para comparar grupos, pero no muestra si cada estudiante logró las competencias que se propusieron para esta ATE. El documento pide contrastar lo propuesto con lo logrado, con observación y seguimiento."),
      ("B", "contrastar lo propuesto con lo logrado, mediante observación objetiva, reflexión y seguimiento de las competencias elegidas.",
       "Es correcta. Las Orientaciones dicen que evaluar a partir de los componentes implica contrastar lo que se propuso versus lo que se logró, mediante observación objetiva, reflexión y seguimiento frente a los propósitos de formación y las competencias seleccionadas."),
      ("C", "valorar la impresión general que deja cada estudiante durante la ATE, para no reducir la nota a un solo instrumento.",
       "Es incorrecta. Usar varios instrumentos es una buena idea, pero la impresión general no es una observación objetiva ni está ligada a las competencias seleccionadas. Sin ese referente, el docente sigue sin saber si se logró lo que planeó.")],
     "B",
     "El error del docente es que la evaluación no vuelve a lo planeado. Las Orientaciones Curriculares dicen que evaluar a partir de los componentes implica contrastar lo que se propuso versus lo que se logró, a través de un proceso de observación objetiva, reflexión y seguimiento frente a los propósitos de formación y a las competencias seleccionadas. Es decir, el punto de partida de la evaluación son las competencias que el docente eligió al diseñar la ATE. En la CNSC, la evaluación coherente es la que se alinea con lo planeado; desconfíe de las opciones que usan instrumentos ajenos a los propósitos o que se basan en impresiones subjetivas.",
     f"{OCN}, cap. 5", "Evaluar desde los componentes = contrastar lo propuesto con lo logrado (observación objetiva, reflexión y seguimiento).",
     [(OC, "evaluar a partir de los componentes implica contrastar lo que se propuso versus lo que se logró", f"{OCN}, cap. 5"),
      (OC, "a través de un proceso de observación objetiva, reflexión, y seguimiento frente a los propósitos de formación y a las competencias seleccionadas.", f"{OCN}, cap. 5")])

ficha = {
    "id": "F45", "familia": "DIS-COMP",
    "titulo": "Qué se evalúa en Tecnología e Informática (Orientaciones 2022, cap. 5)",
    "lectura": "El capítulo 5 de las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) explica cómo evaluar el aprendizaje del área. Evaluar a partir de los componentes implica contrastar lo que se propuso con lo que se logró, mediante observación objetiva, reflexión y seguimiento frente a los propósitos de formación y las competencias seleccionadas. Las evidencias de aprendizaje se infieren de manifestaciones tangibles e intangibles de lo aprendido, generalmente a través de productos tecnológicos (aplicaciones robóticas, electrónicas, mecánicas, de diseño, entre otras). El documento distingue varios aspectos para evaluar. En los proyectos tecnológicos se valoran el dominio de los lenguajes del área, la problematización de la situación, la ideación y materialización del producto, su planeación y fabricación, y el dominio técnico instrumental de procesos, herramientas e insumos. En la vivencia de la tecnología, las ATE deben permitir comparar el avance progresivo y permanente del estudiante, por ejemplo en la construcción de conocimiento tecnológico. Y en la comprensión ético-política se valoran los impactos de la solución y sus límites, por ejemplo con una evaluación centrada en Ciencia, Tecnología y Sociedad. En la prueba, recuerde que en el área se evalúa el proceso y el progreso, no solo el producto final.",
    "puntos": [
        "Evaluar desde los componentes: contrastar lo propuesto con lo logrado.",
        "Las evidencias se infieren generalmente a través de productos tecnológicos.",
        "Proyectos: lenguajes, problematización, ideación, fabricación y dominio técnico instrumental.",
        "Vivencia: las ATE permiten comparar el avance progresivo y permanente del estudiante.",
        "Ético-política: impactos y límites de la solución; sirve una evaluación CTS.",
    ],
    "citas": [
        {"doc": OC, "texto": "generalmente a través de productos tecnológicos como aplicaciones robóticas, electrónicas, mecánicas, computacionales agrarias, de diseño, entre otras", "ubicacion": f"{OCN}, cap. 5"},
        {"doc": OC, "texto": "se desarrollen Actividades Tecnológicas Escolares que permitan comparar el avance progresivo y permanente del estudiante en:", "ubicacion": f"{OCN}, cap. 5"},
        {"doc": OC, "texto": "La comprensión ético-política de los impactos que la solución tiene sobre la cotidianidad humana, el medio ambiente y las otras especies.", "ubicacion": f"{OCN}, cap. 5"},
    ],
}

item("conocimiento", "K089", "F45", "DIS-COMP", 1, "Evidencias de aprendizaje en Tecnología e Informática",
     "Según las Orientaciones Curriculares (2022), las evidencias de aprendizaje del área se infieren generalmente a través de",
     [("A", "las respuestas a cuestionarios de selección múltiple sobre las definiciones básicas del área.",
       "Es incorrecta. Los cuestionarios pueden servir para valorar algunos conceptos, pero el documento no dice que sean la vía general. Señala que las evidencias se infieren de manifestaciones tangibles e intangibles, generalmente a través de productos tecnológicos."),
      ("B", "la asistencia puntual y la participación de los estudiantes en las clases y salidas del área.",
       "Es incorrecta. La asistencia y la participación son condiciones del proceso, pero no son evidencias de aprendizaje de las competencias del área. El documento ubica esas evidencias en la materialización de lo aprendido, generalmente en productos tecnológicos."),
      ("C", "productos tecnológicos como aplicaciones robóticas, electrónicas, mecánicas o de diseño.",
       "Es correcta. El documento dice que las evidencias de aprendizaje se infieren de la materialización de lo aprendido, generalmente a través de productos tecnológicos como aplicaciones robóticas, electrónicas, mecánicas, computacionales agrarias o de diseño.")],
     "C",
     "Las Orientaciones Curriculares explican que las evidencias de aprendizaje se infieren de la materialización y de las manifestaciones tangibles e intangibles de lo aprendido (habilidades, conocimientos y actitudes), generalmente a través de productos tecnológicos como aplicaciones robóticas, electrónicas, mecánicas, computacionales agrarias o de diseño. Esto es coherente con un área que aprende haciendo: el producto muestra lo que el estudiante sabe y sabe hacer. Los cuestionarios o la asistencia pueden acompañar la evaluación, pero no son la vía principal. En la CNSC, en Tecnología e Informática el producto tecnológico es evidencia central del aprendizaje.",
     f"{OCN}, cap. 5", "Evidencias en T&I → generalmente a través de productos tecnológicos.",
     [(OC, "generalmente a través de productos tecnológicos como aplicaciones robóticas, electrónicas, mecánicas, computacionales agrarias, de diseño, entre otras", f"{OCN}, cap. 5")])

item("conocimiento", "K090", "F45", "DIS-COMP", 2, "Evaluación de la vivencia de la tecnología",
     "Según las Orientaciones Curriculares (2022), para evaluar la vivencia de la tecnología, las ATE que se desarrollan en los proyectos deben permitir",
     [("A", "comparar el avance progresivo y permanente del estudiante en la construcción de conocimiento tecnológico.",
       "Es correcta. El documento dice que, al interior de los proyectos, se desarrollen ATE que permitan comparar el avance progresivo y permanente del estudiante en aspectos como la construcción de conocimiento tecnológico e informático."),
      ("B", "clasificar a los estudiantes según el producto que obtengan, para asignar los roles del siguiente proyecto.",
       "Es incorrecta. El documento no plantea las ATE para clasificar estudiantes ni para repartir roles. Las plantea para comparar el avance de cada estudiante a lo largo del tiempo, que es lo que caracteriza una evaluación de proceso."),
      ("C", "verificar al terminar el año que cada estudiante haya entregado todos los productos tecnológicos propuestos.",
       "Es incorrecta. Verificar entregas al final del año es un control puntual, no una comparación del avance. El documento habla de un avance progresivo y permanente, es decir, de seguir al estudiante durante el proceso y no solo al cierre.")],
     "A",
     "El tercer aspecto que señalan las Orientaciones Curriculares es la vivencia de la tecnología y la informática como actividad humana y forma de construir conocimiento. Para evaluarlo, el documento propone que, al interior de los proyectos tecnológicos, se desarrollen Actividades Tecnológicas Escolares que permitan comparar el avance progresivo y permanente del estudiante en la construcción de conocimiento, en el uso y adaptación de productos y en su modo de participar en la cultura. Las palabras clave son progresivo y permanente: se compara al estudiante consigo mismo en el tiempo. En la CNSC, esto se asocia con evaluación formativa y de proceso.",
     f"{OCN}, cap. 5", "Vivencia de la tecnología → ATE que comparan el avance progresivo y permanente del estudiante.",
     [(OC, "se desarrollen Actividades Tecnológicas Escolares que permitan comparar el avance progresivo y permanente del estudiante en:", f"{OCN}, cap. 5"),
      (OC, "a. La construcción de conocimiento tecnológico e informático", f"{OCN}, cap. 5")])

# ---------------- L109 · Decreto 1421: plan progresivo, rendición de cuentas, exámenes de Estado ----------------
caso("C330", "La rendición de cuentas sin ese tema",
     "En la jornada de rendición de cuentas de una institución oficial de Yopal, el rector presenta los resultados académicos y las obras de la sede. Cuando una madre pregunta qué se hizo con los recursos asignados para atender a los estudiantes con discapacidad, el rector responde que ese tema no hace parte de la rendición de cuentas. La docente de Tecnología e Informática, que proyecta la presentación, conoce el Decreto 1421 de 2017.")
item("caso", "Q456", "C330", "PED-INCL", 2, "Rendición de cuentas sobre la atención a estudiantes con discapacidad",
     "Según el artículo 2.3.3.5.2.3.14 del Decreto 1075 de 2015 (Decreto 1421 de 2017), la respuesta del rector",
     [("A", "es adecuada, porque la gestión de esos recursos solo se informa a la secretaría de educación que los asigna.",
       "Es incorrecta. La secretaría también recibe información, pero el artículo obliga a todas las instancias que intervienen en la implementación a informar y explicar a la comunidad educativa la gestión de los recursos para la atención de esta población."),
      ("B", "es adecuada, porque esa información se entrega a cada familia en las reuniones de seguimiento del PIAR.",
       "Es incorrecta. En el seguimiento del PIAR se revisan los ajustes de cada estudiante, no la gestión institucional de los recursos. La norma ubica ese tema en las actividades programadas de rendición de cuentas ante toda la comunidad educativa."),
      ("C", "no es adecuada, porque debe informar a la comunidad sobre la gestión de los recursos asignados a esa población.",
       "Es correcta. El artículo dice que todas las instancias que intervienen deben informar y explicar a la comunidad educativa, en las actividades de rendición de cuentas, la gestión de los recursos asignados para la atención a la población con discapacidad.")],
     "C",
     "El artículo 2.3.3.5.2.3.14 busca promover la transparencia y la participación democrática. Por eso dice que todas las instancias que intervienen en la implementación deberán informar y explicar a la comunidad educativa, en las actividades programadas de rendición de cuentas, las decisiones y acciones adelantadas, la gestión de los recursos (humanos, físicos, financieros y tecnológicos) asignados para la atención a la población con discapacidad, los resultados y el contexto. La pregunta de la madre es justamente sobre ese tema. En la CNSC, la inclusión no es solo un asunto del aula: también exige transparencia institucional y rendir cuentas a la comunidad.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.14 (Decreto 1421 de 2017)", "Rendición de cuentas: informar a la comunidad educativa sobre decisiones, recursos y resultados en la atención a estudiantes con discapacidad.",
     [(D1421, "deberán informar y explicar a la comunidad educativa, en las actividades programadas de rendición de cuentas, acerca de las decisiones y acciones adelantadas, la gestión de los recursos (humanos, físicos, financieros y tecnológicos) asignados para la atención a la población con discapacidad", "Decreto 1075 de 2015, art. 2.3.3.5.2.3.14")])

caso("C331", "¿Cada colegio hace su plan progresivo?",
     "En una reunión de docentes de una institución de Yopal, el coordinador anuncia que cada colegio debe diseñar su propio Plan Progresivo de Implementación para la educación inclusiva, con acciones a seis meses, a un año y a tres años. La docente de Tecnología e Informática duda tanto de quién debe diseñarlo como de los plazos, y revisa el Decreto 1421 de 2017.")
item("caso", "Q457", "C331", "PED-INCL", 3, "Plan Progresivo de Implementación de la educación inclusiva",
     "Según el artículo 2.3.3.5.2.3.13 del Decreto 1075 de 2015 (Decreto 1421 de 2017), sobre el Plan Progresivo de Implementación es correcto afirmar que",
     [("A", "lo diseña la entidad territorial certificada, con acciones en el inmediato (1 año), corto (3 años) y largo plazo (5 años).",
       "Es correcta. El artículo dice que cada entidad territorial certificada diseñará el Plan Progresivo de Implementación y que en él se definirán las acciones y estrategias en el inmediato (1 año), corto (3 años) y largo plazo (5 años)."),
      ("B", "lo diseña cada establecimiento educativo, con acciones en el inmediato (1 año), corto (3 años) y largo plazo (5 años).",
       "Es incorrecta. Acierta en los plazos, pero no en el responsable. El decreto asigna el plan a cada entidad territorial certificada, como parte de su estrategia de atención educativa territorial; el colegio participa en su ejecución, pero no lo diseña."),
      ("C", "lo diseña la entidad territorial certificada, con acciones a seis meses, a un año y a tres años desde su adopción.",
       "Es incorrecta. Acierta en el responsable, pero cambia los plazos. Los seis meses son el plazo para remitir el plan al Ministerio de Educación, no un horizonte de acciones; el plan se organiza a 1, 3 y 5 años.")],
     "A",
     "El caso exige revisar dos datos a la vez: quién diseña el plan y con qué horizontes. El artículo 2.3.3.5.2.3.13 dice que cada entidad territorial certificada definirá la estrategia de atención educativa territorial y diseñará un Plan Progresivo de Implementación, y que en él se definirán las acciones en el inmediato (1 año), corto (3 años) y largo plazo (5 años). Los seis meses que menciona el coordinador corresponden al plazo para remitir el plan al Ministerio, no a sus acciones. En la CNSC, cuando dos opciones comparten un dato correcto, la diferencia está en el otro dato; léalas completas.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.13 (Decreto 1421 de 2017)", "Plan Progresivo de Implementación: lo diseña la entidad territorial certificada; acciones a 1, 3 y 5 años.",
     [(D1421, "Cada entidad territorial certificada definirá la estrategia de atención educativa territorial para estudiantes con discapacidad y diseñará un Plan Progresivo de Implementación", "Decreto 1075 de 2015, art. 2.3.3.5.2.3.13"),
      (D1421, "En dicho Plan se definirá en el inmediato (1 año), corto (3 años) y largo plazo (5 años) las acciones y estrategias para garantizar la educación inclusiva a personas con discapacidad.", "Decreto 1075 de 2015, art. 2.3.3.5.2.3.13")])

caso("C332", "El intérprete del día del examen",
     "Valentina, estudiante sorda de 11.° de una institución oficial de Yopal, se comunica en lengua de señas colombiana y presentará el examen de Estado. Su director de grupo le sugiere que no mencione su discapacidad al inscribirse «para evitar trámites» y que, el día del examen, le pida al jefe de salón que deje entrar a su hermano para interpretarle. La docente de Tecnología e Informática, que la ayuda con la inscripción en línea, consulta el Decreto 1421 de 2017.")
item("caso", "Q458", "C332", "PED-INCL", 3, "Ajustes razonables en los exámenes de Estado",
     "Según el artículo 2.3.3.3.3.1 del Decreto 1075 de 2015 (modificado por el Decreto 1421 de 2017), la orientación adecuada para Valentina es que",
     [("A", "pida el apoyo el día del examen, porque los ajustes razonables se acuerdan con el jefe de salón según la necesidad.",
       "Es incorrecta. Los ajustes razonables sí existen para el examen, pero el decreto dice que deben responder al tipo de discapacidad reportada al momento de la inscripción y no interferir con los protocolos de seguridad; no se improvisan el día de la prueba."),
      ("B", "reporte su discapacidad al inscribirse, porque los ajustes deben responder a lo reportado y ser verificables.",
       "Es correcta. El decreto dice que los ajustes razonables para la inscripción y presentación de los exámenes deben responder al tipo de discapacidad reportada al inscribirse, ser verificables y no interferir con la seguridad; entre los apoyos están los intérpretes de lengua de señas."),
      ("C", "presente una prueba diseñada por el colegio, porque el ICFES no adapta los exámenes de Estado a la discapacidad.",
       "Es incorrecta. Es al revés: el decreto ordena al ICFES realizar una adaptación equiparable de la prueba para los estudiantes con discapacidad y garantizar ajustes razonables. El colegio no reemplaza el examen de Estado con una prueba propia.")],
     "B",
     "La recomendación del director de grupo parece práctica, pero deja a Valentina sin garantías. El artículo 2.3.3.3.3.1 dice que el ICFES debe garantizar los ajustes razonables para la inscripción y la presentación de los exámenes de Estado, los cuales deberán responder al tipo de discapacidad reportada por el usuario al momento de la inscripción, ser verificables y no interferir con los protocolos de seguridad. Entre los apoyos menciona a los intérpretes de la lengua de señas colombiana - español. Por eso el paso clave es reportar en la inscripción. En la CNSC, los ajustes razonables siguen un procedimiento formal: se solicitan, se verifican y se garantizan.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.1 (Decreto 1421 de 2017, art. 2)", "Exámenes de Estado: los ajustes responden a la discapacidad reportada al inscribirse, son verificables y respetan la seguridad.",
     [(D1421, "los cuales deberán responder al tipo de discapacidad reportada por el usuario al momento de la inscripción, ser verificables y no interferir con los protocolos de seguridad de la evaluación.", "Decreto 1075 de 2015, art. 2.3.3.3.3.1"),
      (D1421, "también el que brindan personas como lectores, guías intérpretes e intérpretes de la lengua de señas colombiana - español", "Decreto 1075 de 2015, art. 2.3.3.3.3.1")])

caso("C333", "La asociación que pide información",
     "Una asociación de personas con discapacidad de Yopal solicita a una institución educativa oficial información sobre cómo está cumpliendo lo ordenado por el Decreto 1421 de 2017 para sus estudiantes con discapacidad. El secretario de la institución responde por escrito que solo la secretaría de educación y los organismos de control pueden revisar ese cumplimiento, y que la asociación no tiene ningún papel en el tema.")
item("caso", "Q459", "C333", "PED-INCL", 2, "Veeduría ciudadana sobre la educación inclusiva",
     "Según el artículo 2.3.3.5.2.3.14 del Decreto 1075 de 2015 (Decreto 1421 de 2017), la respuesta del secretario",
     [("A", "no es adecuada, porque las organizaciones de personas con discapacidad y las familias también ejercen esa veeduría.",
       "Es correcta. El artículo dice expresamente que las organizaciones de la sociedad civil, las de personas con discapacidad y las familias ejercerán funciones de veeduría al cumplimiento de lo ordenado en la sección para las diferentes entidades."),
      ("B", "es adecuada, porque la veeduría del cumplimiento del decreto corresponde solo a los organismos de control del Estado.",
       "Es incorrecta. Los organismos de control tienen sus propias funciones, pero el decreto no les da la exclusividad. Reconoce la veeduría de las organizaciones de la sociedad civil, de las de personas con discapacidad y de las familias."),
      ("C", "es adecuada, porque las asociaciones solo pueden pedir información a la secretaría y no al establecimiento educativo.",
       "Es incorrecta. El decreto no limita la veeduría a la secretaría: dice que se ejerce frente a las diferentes entidades, y además obliga a todas las instancias que intervienen en la implementación, incluido el establecimiento, a informar a la comunidad.")],
     "A",
     "El secretario niega un papel que la norma reconoce de manera expresa. El artículo 2.3.3.5.2.3.14 del Decreto 1075 de 2015 dice que las organizaciones de la sociedad civil, las de personas con discapacidad y las familias ejercerán sus funciones de veeduría al cumplimiento de lo ordenado para las diferentes entidades. El mismo artículo obliga a todas las instancias que intervienen a informar y explicar a la comunidad sus decisiones, recursos y resultados. Por eso la institución debe atender la solicitud. En la CNSC, la educación inclusiva se basa en la participación: la sociedad civil y las familias vigilan su cumplimiento, no son simples espectadores.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.14 (Decreto 1421 de 2017)", "Veeduría de la educación inclusiva: organizaciones de la sociedad civil, de personas con discapacidad y familias.",
     [(D1421, "Las organizaciones de la sociedad civil, las de personas con discapacidad y las familias ejercerán sus funciones de veeduría al cumplimiento de lo ordenado en la presente sección para las diferentes entidades", "Decreto 1075 de 2015, art. 2.3.3.5.2.3.14")])

# ---------------- L111 · Ley 1620 arts. 20 y 21 ----------------
caso("C334", "El proyecto que no tiene tiempo",
     "En una institución de Yopal, el proyecto pedagógico de educación para el ejercicio de los derechos humanos está escrito en el PEI, pero lo formuló solo el docente de ética, que lo desarrolla dentro de su asignatura, y el plan de estudios no le asigna tiempo en las demás áreas. La docente de Tecnología e Informática propone al consejo académico ajustarlo y consulta la Ley 1620 de 2013.")
item("caso", "Q460", "C334", "NOR-FORMAR", 3, "Proyectos pedagógicos de la Ley 1620",
     "De acuerdo con el artículo 20 de la Ley 1620 de 2013, el ajuste que corresponde es que el proyecto",
     [("A", "siga en la asignatura de ética, que es su espacio propio, y que el plan de estudios le dé más horas en esa área.",
       "Es incorrecta. La ley dice que estos proyectos se desarrollan sin una asignatura específica y que los formulan y gestionan los docentes de todas las áreas y grados. Darle más horas a ética mantiene el error de fondo."),
      ("B", "sea formulado por docentes de todas las áreas, y que cada uno defina por su cuenta el tiempo que le dedica en clase.",
       "Es incorrecta. Acierta en que lo formulan docentes de todas las áreas, pero deja el tiempo a criterio de cada uno. La ley exige que el establecimiento haga explícito en el currículo el tiempo y las condiciones destinadas a los proyectos."),
      ("C", "sea formulado por docentes de todas las áreas, sin asignatura específica, y que el currículo haga explícito su tiempo.",
       "Es correcta. El artículo 20 dice que los proyectos son formulados y gestionados por los docentes de todas las áreas y grados, sin una asignatura específica, y que en el currículo se debe hacer explícito el tiempo y las condiciones destinadas a ellos.")],
     "C",
     "El caso tiene dos fallas y la respuesta correcta debe corregir ambas. Según el artículo 20 de la Ley 1620, los proyectos pedagógicos deben ser formulados y gestionados por los docentes de todas las áreas y grados, construidos colectivamente con la comunidad y sin una asignatura específica. Además, en el currículo el establecimiento educativo deberá hacer explícito el tiempo y las condiciones destinadas a los proyectos. La opción B corrige solo la primera falla. En la CNSC, los proyectos transversales no pertenecen a un área ni se dejan a la buena voluntad de cada docente: se planean colectivamente y tienen tiempo asignado en el currículo.",
     "Ley 1620 de 2013, art. 20", "Proyectos pedagógicos (Ley 1620): todas las áreas, sin asignatura específica y con tiempo explícito en el currículo.",
     [(L1620, "formulados y gestionados por los docentes de todas las áreas y grados, construidos colectivamente con otros actores de la comunidad educativa, que sin una asignatura específica", "Ley 1620 de 2013, art. 20"),
      (L1620, "En el currículo, el establecimiento educativo deberá hacer explícito el tiempo y condiciones destinadas a los proyectos", "Ley 1620 de 2013, art. 20")])

caso("C335", "«Yo solo dicto mi clase»",
     "En la revisión del manual de convivencia de una institución de Yopal, un docente propone que el capítulo sobre el papel de los profesores diga que ellos solo deben informar a coordinación lo que ocurra y no intervenir en las situaciones que afecten la convivencia. Otro docente propone, al contrario, que cada profesor imponga directamente la sanción de lo que pase en su clase.")
item("caso", "Q461", "C335", "NOR-SIST", 2, "Rol del educador en el manual de convivencia",
     "Según el artículo 21 de la Ley 1620 de 2013, el manual de convivencia debe conceder al educador",
     [("A", "el rol de autoridad que impone las sanciones de las situaciones ocurridas en su clase, sin remitirlas al comité.",
       "Es incorrecta. Recoge la segunda propuesta, que tampoco se ajusta a la ley. El manual da al educador un rol de orientador y mediador, y el manejo de las situaciones sigue la ruta de atención integral y los protocolos, no la decisión aislada de cada docente."),
      ("B", "el rol de orientador y mediador en esas situaciones, y funciones en la detección temprana de las mismas.",
       "Es correcta. El artículo 21 dice que el manual concederá al educador el rol de orientador y mediador en situaciones que atenten contra la convivencia y los derechos, así como funciones en la detección temprana de esas mismas situaciones."),
      ("C", "el rol de informante que reporta a coordinación las situaciones, sin intervenir en su orientación ni mediación.",
       "Es incorrecta. Recoge la primera propuesta. Informar es parte de la detección temprana, pero la ley no reduce al educador a reportar: le concede un rol activo de orientador y mediador frente a las situaciones que afectan la convivencia.")],
     "B",
     "Las dos propuestas del caso fallan en sentidos opuestos: una deja al docente al margen y la otra lo vuelve juez. El artículo 21 de la Ley 1620 dice que el manual concederá al educador el rol de orientador y mediador en situaciones que atenten contra la convivencia escolar y el ejercicio de los derechos humanos, sexuales y reproductivos, así como funciones en la detección temprana de esas mismas situaciones. Todo ello ocurre en el marco de la ruta de atención integral. En la CNSC, el docente de aula orienta, media y detecta a tiempo; no se desentiende ni sanciona por fuera del debido proceso.",
     "Ley 1620 de 2013, art. 21", "Manual de convivencia: el educador es orientador y mediador, con funciones de detección temprana.",
     [(L1620, "El manual concederá al educador el rol de orientador y mediador en situaciones que atenten contra la convivencia escolar y el ejercicio de los derechos humanos, sexuales y reproductivos, así como funciones en la detección temprana de estas mismas situaciones", "Ley 1620 de 2013, art. 21")])

caso("C336", "El tribunal estudiantil",
     "Al revisar el manual de convivencia, el personero estudiantil de una institución de Yopal pide que los estudiantes participen en el manejo de las situaciones de convivencia. Un docente propone crear un «tribunal estudiantil» que imponga las sanciones a los compañeros; otro opina que basta con que los estudiantes conozcan el manual al iniciar el año y firmen un compromiso de cumplirlo.")
item("caso", "Q462", "C336", "NOR-SIST", 3, "Rol de los estudiantes en el manual de convivencia",
     "Según el artículo 21 de la Ley 1620 de 2013, el manual de convivencia debe conceder a los estudiantes",
     [("A", "un rol activo para participar en la definición de acciones para el manejo de las situaciones, en el marco de la ruta.",
       "Es correcta. El artículo 21 dice que el manual concederá a los estudiantes un rol activo para participar en la definición de acciones para el manejo de las situaciones que afectan la convivencia, en el marco de la ruta de atención integral."),
      ("B", "un rol de jueces que deciden las sanciones de sus compañeros, mediante un tribunal estudiantil creado en el manual.",
       "Es incorrecta. Parece dar participación, pero la ley habla de participar en la definición de acciones dentro de la ruta de atención integral, no de que los estudiantes impongan sanciones a sus pares por fuera de las instancias y protocolos previstos."),
      ("C", "un rol informativo, que consiste en conocer el manual al iniciar el año y firmar el compromiso de cumplirlo.",
       "Es incorrecta. Conocer el manual es necesario, pero la ley pide un rol activo, no solo informativo. Además, el mismo artículo dice que el manual se construye, evalúa y ajusta con la participación activa de los estudiantes.")],
     "A",
     "Las dos propuestas del caso son extremos: una entrega a los estudiantes un poder sancionatorio y la otra los deja como simples receptores. El artículo 21 de la Ley 1620 dice que el manual les concederá a los estudiantes un rol activo para participar en la definición de acciones para el manejo de estas situaciones, en el marco de la ruta de atención integral. Es decir, participan en construir las respuestas, pero dentro de la ruta y sus protocolos. En la CNSC, la participación estudiantil es real y activa, pero no reemplaza el debido proceso ni las instancias del sistema de convivencia.",
     "Ley 1620 de 2013, art. 21", "Manual de convivencia: los estudiantes tienen un rol activo en la definición de acciones, dentro de la ruta de atención integral.",
     [(L1620, "a los estudiantes, el manual les concederá un rol activo para participar en la definición de acciones para el manejo de estas situaciones, en el marco de la ruta de atención integral.", "Ley 1620 de 2013, art. 21")])

caso("C337", "Un manual de prohibiciones",
     "La comisión que actualiza el manual de convivencia de una institución de Yopal propone que el capítulo de convivencia sea solo una lista de faltas y sanciones, incluidas las del uso de celulares y redes sociales, «para que todo quede claro». La docente de Tecnología e Informática, que integra la comisión, revisa qué exige la Ley 1620 de 2013 a los manuales.")
item("caso", "Q463", "C337", "NOR-SIST", 2, "Contenido del manual de convivencia según la Ley 1620",
     "Según el artículo 21 de la Ley 1620 de 2013, además de lo que establece el artículo 87 de la Ley 115, el manual de convivencia debe",
     [("A", "limitarse a las faltas que define la ley, porque el manual no puede regular el uso de redes sociales de los estudiantes.",
       "Es incorrecta. La ley no limita el manual a una lista de faltas. Le pide identificar formas de fortalecer la convivencia y considerar las situaciones y conductas que atenten contra los derechos, que también pueden darse a través de redes sociales."),
      ("B", "remitir los casos de celulares y redes sociales al reglamento de la sala de informática, que es un documento aparte.",
       "Es incorrecta. Un reglamento de sala puede regular el uso de los equipos, pero no reemplaza el manual de convivencia, que debe incluir la ruta de atención integral y sus protocolos para todas las situaciones que afectan la convivencia."),
      ("C", "identificar formas de fortalecer la convivencia que permitan aprender del error y dirimir los conflictos pacíficamente.",
       "Es correcta. El artículo 21 dice que los manuales deben identificar nuevas formas y alternativas para incentivar y fortalecer la convivencia, que permitan aprender del error, respetar la diversidad y dirimir los conflictos de manera pacífica.")],
     "C",
     "La propuesta de la comisión reduce el manual a castigar. El artículo 21 de la Ley 1620 dice que, además de lo establecido en el artículo 87 de la Ley 115, los manuales de convivencia deben identificar nuevas formas y alternativas para incentivar y fortalecer la convivencia escolar y el ejercicio de los derechos, que permitan aprender del error, respetar la diversidad y dirimir los conflictos de manera pacífica. Las faltas y el debido proceso siguen existiendo, pero el enfoque es formativo. En la CNSC, desconfíe de las opciones que convierten el manual en un reglamento sancionatorio o que trasladan los temas digitales a otros documentos.",
     "Ley 1620 de 2013, art. 21", "Manual (Ley 1620): formas de fortalecer la convivencia, aprender del error, respetar la diversidad y resolver conflictos en paz.",
     [(L1620, "los manuales de convivencia deben identificar nuevas formas y alternativas para incentivar y fortalecer la convivencia escolar", "Ley 1620 de 2013, art. 21"),
      (L1620, "que permitan aprender del error, respetar la diversidad y dirimir los conflictos de manera pacífica", "Ley 1620 de 2013, art. 21")])

# ---------------- L102 · aula invertida ----------------
caso("C338", "La clase invertida que repite",
     "Una docente de 8.° decide usar el aula invertida: envía a casa un video corto sobre programación por bloques. En la clase siguiente vuelve a explicar el mismo contenido durante toda la hora con diapositivas y deja los ejercicios de aplicación como tarea para la casa. Al final del periodo nota que los estudiantes ya no ven los videos, porque «igual ella explica todo en clase».")
item("caso", "Q464", "C338", "DIS-DIDAC", 2, "Momentos del aula invertida",
     "Según las Orientaciones Curriculares (2022), durante la enseñanza directa en clase la docente debería",
     [("A", "repetir la explicación del video con otros ejemplos, para asegurar que todos los estudiantes partan del mismo punto.",
       "Es incorrecta. Es justo lo que hace la docente y lo que desmotiva a ver el video. En el aula invertida, el tiempo de clase no se usa para repetir la exposición, sino para resolver dudas, asegurar conceptos y hacer actividades colaborativas."),
      ("B", "dar un tiempo para resolver dudas, revisar y asegurar conceptos y complementar con actividades colaborativas.",
       "Es correcta. El documento dice que durante la enseñanza directa, en clase, se establece un tiempo para resolver dudas, se revisan y aseguran conceptos y se complementan actividades colaborativas, entre otras cosas."),
      ("C", "aplicar una evaluación escrita sobre el video, para verificar quiénes lo vieron antes de continuar con el tema.",
       "Es incorrecta. Verificar el trabajo previo puede ser útil, pero convertir la clase en un control escrito no es lo que describe la estrategia. La clase se usa para resolver dudas, asegurar conceptos y trabajar de forma colaborativa.")],
     "B",
     "El aula invertida intercambia los espacios: la enseñanza directa pasa a espacios individuales y la aplicación pasa a espacios colectivos. Las Orientaciones Curriculares describen tres momentos; durante la enseñanza directa, en clase, se establece un tiempo para resolver dudas, se revisan y aseguran conceptos y se complementan actividades colaborativas. La docente hace lo contrario: repite la exposición en clase y manda la aplicación a casa, así que la estrategia pierde sentido. En la CNSC, reconozca la estrategia por el uso del tiempo de clase: si el aula se dedica a exponer lo mismo del video, no hay inversión.",
     f"{OCN}, 4.4.4", "Aula invertida: en clase se resuelven dudas, se aseguran conceptos y se hacen actividades colaborativas.",
     [(OC, "2) durante la enseñanza directa, en clase, se establece un tiempo para resolver dudas, se revisan y aseguran conceptos, se complementan actividades colaborativas, entre otras cosas", f"{OCN}, 4.4.4")])

# ---------------- L106 · coherencia vertical y horizontal ----------------
caso("C339", "El riego que une los componentes",
     "En 10.°, los estudiantes desarrollan un sistema de riego automatizado para la huerta de una finca de Yopal. Al cerrar el periodo, la docente de Tecnología e Informática no se limita a valorar cada componente del área por separado: compara cómo el avance de las competencias en un componente se relaciona con el avance en los otros tres. Un colega le dice que con valorar cada componente aparte es suficiente.")
item("caso", "Q465", "C339", "DIS-COMP", 3, "Coherencia vertical y horizontal en la evaluación del área",
     "Según las Orientaciones Curriculares (2022), lo que hace la docente corresponde a valorar la coherencia",
     [("A", "vertical, porque valora el avance de las competencias durante un periodo académico dentro de un componente.",
       "Es incorrecta. Describe bien la coherencia vertical, pero no lo que hace la docente. Ella no se queda dentro de un componente: compara el avance de las competencias entre los cuatro componentes, y eso el documento lo llama coherencia horizontal."),
      ("B", "vertical, porque compara el avance de las competencias del grado con el que lograron los grados anteriores.",
       "Es incorrecta. El documento no define la coherencia vertical como una comparación entre grados. La define como valorar el avance durante una ATE o un periodo al interior de un componente; y la docente compara entre componentes, no entre grados."),
      ("C", "horizontal, porque compara el avance de las competencias según las interacciones entre los cuatro componentes.",
       "Es correcta. Las Orientaciones llaman coherencia horizontal a comparar el avance de las competencias en función de las interacciones que emergen entre los cuatro componentes, que es lo que hace la docente con el proyecto de riego.")],
     "C",
     "Los distractores son cercanos porque A describe correctamente la coherencia vertical. Las Orientaciones Curriculares distinguen dos miradas: hay coherencia vertical cuando se valora el avance de las competencias durante una ATE o un periodo académico al interior de un componente, y coherencia horizontal cuando se compara el avance de las competencias en función de las interacciones que emergen entre los cuatro componentes. La docente relaciona el avance de un componente con los otros tres, así que valora la coherencia horizontal. En la CNSC, la palabra clave es dentro de un componente (vertical) o entre componentes (horizontal).",
     f"{OCN}, 5.2", "Coherencia vertical = dentro de un componente; coherencia horizontal = entre los cuatro componentes.",
     [(OC, "Así, cuando se valora el avance de las competencias durante la realización de una Actividad Tecnológica Escolar o un periodo académico al interior de un componente de formación (coherencia vertical)", f"{OCN}, 5.2"),
      (OC, "o cuando comparan el avance de las competencias en función de las interacciones que emergen entre los cuatro componentes (coherencia horizontal)", f"{OCN}, 5.2")])

# ---------------- L110 · modelo holístico ----------------
caso("C340", "Los resultados bajos de séptimo",
     "Tras evaluar un proyecto de programación con tarjetas y bloques en 7.°, la docente de Tecnología e Informática encuentra que la mayoría de los estudiantes no alcanzó las competencias previstas. Decide registrar las notas y pasar al siguiente tema, porque considera que la evaluación sirve para medir lo que aprendieron los estudiantes y que el resultado depende de su esfuerzo.")
item("caso", "Q466", "C340", "PED-EVAL", 3, "Evaluación holística y mejoramiento de la enseñanza",
     "Según el modelo holístico de evaluación de las Orientaciones Curriculares (2022), la evaluación también debería servirle a la docente para",
     [("A", "identificar el impacto de su estrategia didáctica en esos resultados y mejorar sus propias prácticas pedagógicas.",
       "Es correcta. El documento dice que la evaluación por competencias debe identificar los impactos de la estrategia didáctica y la enseñanza en los resultados, y que incide en el mejoramiento de las prácticas pedagógicas realizadas por los docentes."),
      ("B", "diseñar actividades de nivelación solo para los estudiantes, porque el resultado depende de su esfuerzo individual.",
       "Es incorrecta. Las actividades de apoyo son útiles, pero esta opción deja por fuera la otra mitad del modelo: revisar la enseñanza. Cuando la mayoría no logra las competencias, la evaluación debe preguntar también por el impacto de la estrategia usada."),
      ("C", "repetir la misma prueba al final del periodo, para comprobar si los estudiantes estudiaron más por su cuenta.",
       "Es incorrecta. Repetir la prueba sin cambiar nada vuelve a medir lo mismo y no mejora el proceso. El modelo holístico busca identificar qué influyó en los resultados y consolidar alternativas tanto para la enseñanza como para el aprendizaje.")],
     "A",
     "El dato clave es que la mayoría del grupo no logró las competencias, lo que obliga a mirar también la enseñanza. Las Orientaciones Curriculares dicen que la evaluación por competencias reclama un modelo holístico en el que se identifiquen los impactos de la estrategia didáctica y la enseñanza en los resultados, y que la evaluación incide en el mejoramiento de los procesos de aprendizaje y de las prácticas pedagógicas de los docentes. La opción B es atractiva porque la nivelación es válida, pero atribuye todo al estudiante. En la CNSC, la evaluación también retroalimenta al docente sobre su propia práctica.",
     f"{OCN}, 5.2", "Modelo holístico: la evaluación revisa también el impacto de la estrategia didáctica y mejora la práctica docente.",
     [(OC, "se identifiquen los impactos de la estrategia didáctica y la enseñanza en dichos resultados", f"{OCN}, 5.2"),
      (OC, "De esta manera, la evaluación incide en el mejoramiento de los procesos de aprendizaje de los estudiantes y de las prácticas pedagógicas realizadas por los docentes.", f"{OCN}, 5.2")])

lote = {"id": "2026-12-02", "fecha": "2026-12-02", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-02.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
