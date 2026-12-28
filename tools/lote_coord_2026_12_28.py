# -*- coding: utf-8 -*-
"""Decimonoveno lote de coordinación (2026-12-28). Cubre la lectura K035 (Decreto 1965 de 2013, arts. 14 a 16:
presidente y secretaría técnica de los comités territoriales de convivencia escolar y designación de los rectores
representantes) con cuatro ítems (NOR-SIST). Rota GDI-COMPET, GDI-AUTON (Ley 715, num. 7.5), GDI-GOB (consejo de
estudiantes), GAC-SIEE (responsabilidades del establecimiento, Decreto 1290), GAF-TALENTO (Decreto 1278, art. 32),
GCO-COMUN (Ley 1620, art. 22), GAC-ACOMP (Guía 34, planeación de clases) y PSI-LID (Decreto 1075, art. 2.4.6.3.6).
Formatos de concursos pasados:
- Ingreso 2022 (Universidad Libre): caso + enunciado + 3 opciones, una correcta.
- Ascenso 2024 (Universidad de Antioquia): cada opción es un nivel de desempeño; la correcta es la de nivel avanzado.
Genera data/lotes/coord-2026-12-28.json. Las citas son texto literal de fuentes/."""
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


G34, L715, D1075, R3842 = "guia34_mineducacion_2008", "ley_715_2001", "decreto_1075_2015", "resolucion_3842_2022_ocr"
L1620, D1965, D1278 = "ley_1620_2013", "decreto_1965_2013", "decreto_1278_2002"

# ------------------------------------------------------------ K035 · Decreto 1965, arts. 14 a 16 (NOR-SIST)
caso("CK203", "El rector va al comité municipal",
     "En la sesión de noviembre del comité escolar de convivencia, el rector cuenta que, según los resultados consolidados de las "
     "pruebas Saber 11 del año en curso, el colegio obtuvo el puntaje más alto entre los establecimientos oficiales del municipio. "
     "Espera ser designado como integrante del comité municipal de convivencia escolar y le pide a usted, como coordinador, revisar "
     "en el Decreto 1965 cómo y cuándo se hace esa designación.")
item("CO240", "CK203", "NOR-SIST", 2,
     "Sobre la duración de esa representación, usted le informa al rector que, si es designado, su período",
     [("empezaría el día en que reciba la comunicación de la designación y duraría doce meses contados desde esa fecha.",
       "Es incorrecta. El período no se cuenta desde la comunicación: el decreto lo fija en un año calendario, del 1 de enero al 31 de diciembre, y la designación es para la anualidad siguiente, no para el resto del año en curso."),
      ("empezaría el 1 de enero siguiente y duraría mientras su colegio conserve los más altos puntajes del municipio.",
       "Es incorrecta. Acierta en la fecha de inicio, pero el período no depende de conservar los puntajes: el decreto lo fija en un año, del 1 de enero al 31 de diciembre. Cada año se repite el procedimiento con los nuevos resultados."),
      ("iría del 1 de enero al 31 de diciembre siguientes, porque la designación es para la anualidad siguiente.",
       "Es correcta. El numeral 2 del artículo 16 dice que la designación es «para la anualidad siguiente», y el numeral 3 fija el período en un año contado del 1 de enero al 31 de diciembre.")],
     "C",
     "El artículo 16 del Decreto 1965 regula la designación de los rectores ante los comités municipales, distritales y departamentales de convivencia escolar. La secretaría técnica comunica al rector «su designación como integrante del Comité municipal, distrital o departamental de Convivencia para la anualidad siguiente», y el período de los representantes «será de un año contado a partir del primero (1) de enero al treinta y uno (31) de diciembre». Por eso la designación conocida en noviembre no produce efectos inmediatos ni se prolonga por conservar los puntajes. La palabra clave del enunciado es «período»: un año calendario, el siguiente.",
     "Decreto 1965 de 2013, art. 16, numerales 2 y 3.",
     "Rector representante ante el comité territorial: designado para la anualidad siguiente; período del 1 de enero al 31 de diciembre.",
     [(D1965, "sobre su designación como integrante del Comité municipal, distrital o departamental de Convivencia para la anualidad siguiente.", "Decreto 1965, art. 16, num. 2"),
      (D1965, "3. El período de los representantes, de que trata el presente artículo, será de un año contado a partir del primero (1) de enero al treinta y uno (31) de diciembre.", "Decreto 1965, art. 16, num. 3")],
     "Sistema Nacional de Convivencia Escolar")
item("CO241", "CK203", "NOR-SIST", 3,
     "El rector pregunta quién debe comunicarle la designación y en qué plazo. Según el artículo 16 del Decreto 1965, usted le explica que",
     [("la secretaría técnica del comité municipal se la comunicará dentro de los cinco días hábiles siguientes al recibo del reporte del Comité Nacional.",
       "Es correcta. El Comité Nacional, por medio de su secretaría técnica, informa a las secretarías técnicas territoriales los establecimientos con los más altos puntajes; la del comité municipal comunica al rector dentro de los cinco días hábiles siguientes a ese reporte."),
      ("la secretaría técnica del Comité Nacional se la comunicará directamente dentro de los cinco días hábiles siguientes a la publicación de los resultados.",
       "Es incorrecta. Confunde los dos pasos del procedimiento: la secretaría técnica del Comité Nacional informa a las secretarías técnicas territoriales, y es la del comité municipal la que comunica al rector, contando el plazo desde el recibo del reporte."),
      ("el comité municipal se la comunicará después de elegirlo en votación entre los rectores de los colegios con los mejores puntajes del municipio.",
       "Es incorrecta. El decreto no prevé una votación entre rectores: el representante es el rector del establecimiento con los más altos puntajes consolidados, y su designación la comunica la secretaría técnica del comité municipal en un plazo fijo.")],
     "A",
     "El procedimiento del artículo 16 del Decreto 1965 tiene dos pasos. Primero, la Secretaría Técnica del Comité Nacional informa anualmente a las secretarías técnicas territoriales el nombre de los establecimientos oficial y no oficial con los más altos puntajes de Saber 11 del año en curso. Segundo, la secretaría técnica del comité municipal comunica a esos rectores su designación «dentro de los cinco (5) días hábiles siguientes al recibo del reporte». El distractor más cercano conserva el plazo de cinco días, pero cambia quién comunica y desde cuándo se cuenta. Recuerde: el Nacional informa a los territoriales; el territorial comunica al rector.",
     "Decreto 1965 de 2013, art. 16, numerales 1 y 2.",
     "Designación del rector: el Comité Nacional informa a la secretaría técnica territorial, y esta comunica al rector en 5 días hábiles.",
     [(D1965, "1. La Secretaría Técnica del Comité Nacional de Convivencia Escolar informará anualmente a las Secretarías Técnicas de los Comités municipales, distritales y departamentales de Convivencia Escolar el nombre de los establecimientos educativos oficial y no oficial", "Decreto 1965, art. 16, num. 1"),
      (D1965, "2. La Secretaría Técnica del Comité municipal, distrital y departamental de Convivencia Escolar comunicará a los rectores de dichos establecimientos educativos, dentro de los cinco (5) días hábiles siguientes al recibo del reporte de los resultados", "Decreto 1965, art. 16, num. 2")],
     "Sistema Nacional de Convivencia Escolar")

caso("CK204", "La primera sesión del comité municipal",
     "En enero, ya instalado el comité municipal de convivencia escolar, el rector, ahora integrante del comité, le pide a usted apoyo "
     "para preparar la primera sesión. Le cuenta que algunos integrantes no tienen claro qué tareas le corresponden a la secretaría "
     "técnica del comité y quién hará el seguimiento de las recomendaciones que se aprueben durante el año.")
item("CO242", "CK204", "NOR-SIST", 3,
     "Según el artículo 15 del Decreto 1965, el grupo de tareas que corresponde a la secretaría técnica del comité municipal es",
     [("convocar las sesiones extraordinarias, fijar la agenda de cada sesión y elegir al presidente del comité al iniciar cada año.",
       "Es incorrecta. Fijar y comunicar la agenda sí es función de la secretaría técnica, pero las sesiones las convoca el presidente y la secretaría solo cita a los integrantes; el presidente se elige según el acto de conformación del comité."),
      ("citar a las sesiones que convoque el presidente, fijar y comunicar la agenda, y elaborar y suscribir las actas.",
       "Es correcta. Los numerales 2, 3 y 4 del artículo 15 asignan a la secretaría técnica citar a las sesiones convocadas por el presidente, fijar y comunicar la agenda y elaborar y suscribir las actas del comité."),
      ("pedir cada año al ICFES los puntajes de Saber 11, designar a los rectores representantes y archivar las actas.",
       "Es incorrecta. Archivar las actas sí le corresponde, pero la información de puntajes se solicita a la Secretaría Técnica del Comité Nacional, no al ICFES, y la secretaría no designa: comunica la designación que resulta de los puntajes consolidados.")],
     "B",
     "El artículo 15 del Decreto 1965 enumera las funciones de la secretaría técnica de los comités territoriales de convivencia escolar. Entre ellas: «Citar a los integrantes del Comité a las sesiones ordinarias y extraordinarias convocadas por el Presidente», «Fijar y comunicar la agenda» y «Elaborar y suscribir las actas». Los distractores mezclan una función real con otra que no le corresponde: convocar es del presidente, el presidente se elige según el acto de conformación (art. 14) y los puntajes se piden a la Secretaría Técnica del Comité Nacional. En este tipo de preguntas, revise cada tarea del grupo: basta una ajena para descartar la opción.",
     "Decreto 1965 de 2013, arts. 14 y 15.",
     "Secretaría técnica del comité territorial: cita (no convoca), fija y comunica la agenda, elabora y suscribe actas, archiva y hace seguimiento.",
     [(D1965, "2. Citar a los integrantes del Comité a las sesiones ordinarias y extraordinarias convocadas por el Presidente del Comité municipal, distrital o departamental de Convivencia Escolar.", "Decreto 1965, art. 15, num. 2"),
      (D1965, "3. Fijar y comunicar la agenda de las sesiones programadas", "Decreto 1965, art. 15, num. 3"),
      (D1965, "4. Elaborar y suscribir las actas de las sesiones del Comité municipal, distrital o departamental de Convivencia Escolar.", "Decreto 1965, art. 15, num. 4"),
      (D1965, "será elegido en los términos fijados en el acto de conformación de los respectivos comités.", "Decreto 1965, art. 14")],
     "Sistema Nacional de Convivencia Escolar")
item("CO243", "CK204", "NOR-SIST", 2,
     "Un integrante propone que cada entidad haga por su cuenta el seguimiento de las recomendaciones aprobadas. Según el Decreto 1965, el rector puede aclarar que ese seguimiento",
     [("le corresponde al presidente del comité, que debe informar en cada sesión ordinaria el avance de las recomendaciones aprobadas.",
       "Es incorrecta. El artículo 15 no asigna el seguimiento al presidente, cuya tarea es convocar las sesiones. La norma deja el seguimiento continuo de las decisiones en cabeza de la secretaría técnica del comité."),
      ("le corresponde al Comité Nacional de Convivencia Escolar, a partir de los informes que le envíe cada entidad del comité municipal.",
       "Es incorrecta. Confunde los niveles del sistema: el seguimiento de las decisiones del comité municipal es una función de su propia secretaría técnica, no del Comité Nacional, que actúa en el nivel nacional."),
      ("le corresponde a la secretaría técnica del comité, que además debe comunicar a todos los miembros las decisiones adoptadas.",
       "Es correcta. Los numerales 6 y 9 del artículo 15 asignan a la secretaría técnica realizar seguimiento continuo a la implementación de las decisiones y recomendaciones y comunicar a todos los miembros las decisiones adoptadas.")],
     "C",
     "Según el artículo 15 del Decreto 1965, la secretaría técnica de los comités municipales, distritales y departamentales debe «Realizar seguimiento continuo a la implementación de las decisiones y recomendaciones del Comité» y «Comunicar a todos los miembros del Comité las decisiones adoptadas». La propuesta de que cada entidad haga su propio seguimiento dispersa esa función, y los distractores la trasladan al presidente o al Comité Nacional. La lógica que se evalúa es reconocer qué instancia del Sistema Nacional de Convivencia Escolar hace cada tarea: el seguimiento de lo que decide un comité territorial queda en su propia secretaría técnica.",
     "Decreto 1965 de 2013, art. 15, numerales 6 y 9.",
     "Seguimiento a las decisiones de un comité territorial de convivencia: su secretaría técnica, que también las comunica a todos los miembros.",
     [(D1965, "6. Realizar seguimiento continuo a la implementación de las decisiones y recomendaciones del Comité.", "Decreto 1965, art. 15, num. 6"),
      (D1965, "9. Comunicar a todos los miembros del Comité las decisiones adoptadas.", "Decreto 1965, art. 15, num. 9")],
     "Sistema Nacional de Convivencia Escolar")

# ------------------------------------------------------------ GDI-COMPET · áreas de las competencias funcionales
caso("CK205", "Dos evidencias para el portafolio",
     "Al cierre del año, usted prepara su portafolio para la evaluación anual de desempeño como coordinador. Tiene dos evidencias por "
     "ubicar: 1) condujo con los estamentos una jornada para socializar las metas institucionales del PEI y acordó con cada uno sus "
     "aportes para alcanzarlas; 2) organizó, según el plan operativo, la distribución entre las sedes de los computadores portátiles "
     "recibidos y de los recursos para su mantenimiento.")
item("CO244", "CK205", "GDI-COMPET", 2,
     "Según la Resolución 3842, las evidencias 1 y 2 corresponden, respectivamente, a las áreas de gestión",
     [("comunitaria y administrativa, porque la primera evidencia fomenta el compromiso colectivo de los estamentos con la institución.",
       "Es incorrecta. Acierta con la segunda evidencia, pero la primera no busca el clima institucional ni las redes con el entorno: guía a la comunidad educativa hacia las metas del PEI, que es lo que define la gestión directiva."),
      ("directiva y administrativa, porque la primera evidencia guía a la comunidad hacia las metas y la segunda distribuye recursos.",
       "Es correcta. La gestión directiva involucra la capacidad para guiar a la comunidad educativa hacia el logro de las metas institucionales; la administrativa, la obtención, distribución y articulación de recursos físicos y financieros."),
      ("directiva y académica, porque la segunda evidencia dota a las sedes de recursos para el aprendizaje en el aula.",
       "Es incorrecta. Acierta con la primera evidencia, pero distribuir equipos y recursos de mantenimiento según el plan operativo es gestión administrativa; la académica se ocupa de diseñar, implementar y evaluar el currículo.")],
     "B",
     "La Resolución 3842 agrupa las competencias funcionales del directivo en cuatro áreas de gestión. La directiva «involucra la capacidad para guiar a la comunidad educativa hacia el logro de las metas institucionales»; la administrativa involucra «la obtención, distribución y articulación de recursos humanos, físicos y financieros». La primera evidencia orienta a los estamentos hacia las metas del PEI y la segunda distribuye equipos y recursos según el plan operativo. Los distractores se apoyan en efectos secundarios (compromiso colectivo, uso en el aula); clasifique por el propósito central de la acción, que es lo que describe cada área.",
     "Resolución 3842 de 2022, numeral 1.1.2, competencias funcionales.",
     "Clasifique por el propósito central: guiar hacia las metas = directiva; obtener y distribuir recursos = administrativa.",
     [(R3842, "Involucra la capacidad para guiar a la comunidad educativa hacia el logro de las metas institucionales.", "Resolución 3842, num. 1.1.2, Gestión Directiva"),
      (R3842, "Involucra la capacidad de implementar acciones para la obtención, distribución y articulación de recursos humanos, físicos y financieros", "Resolución 3842, num. 1.1.2, Gestión Administrativa")],
     "Áreas de las competencias funcionales")

# ------------------------------------------------------------ GDI-AUTON · recursos propios del municipio certificado
caso("CK206", "La oferta de la alcaldía",
     "La alcaldía del municipio certificado en el que usted trabaja ofrece a la institución dos apoyos con recursos propios: "
     "cofinanciar la dotación del laboratorio de ciencias de la media y vincular tres docentes de inglés, cuyo pago, a partir del "
     "segundo año, pasaría a cubrirse con la participación para educación del Sistema General de Participaciones. "
     "El rector le pide a usted un concepto antes de la reunión del consejo directivo.")
item("CO245", "CK206", "GDI-AUTON", 3,
     "Según el artículo 7 de la Ley 715 de 2001, el concepto que usted da es que",
     [("ninguno de los dos apoyos es viable, porque la financiación de la educación oficial se hace solo con la participación del Sistema General de Participaciones.",
       "Es incorrecta. La Ley 715 permite a los municipios certificados participar con recursos propios en la financiación de los servicios educativos y en las inversiones de dotación, de modo que la cofinanciación del laboratorio sí es posible."),
      ("los dos apoyos son viables, porque el municipio certificado administra y distribuye la participación del Sistema General como lo considere necesario.",
       "Es incorrecta. Aunque el municipio certificado administra esos recursos, debe hacerlo según los criterios de la ley, y los costos que cubre con recursos propios no pueden generar gastos permanentes a cargo del Sistema General de Participaciones."),
      ("la dotación es viable, pero no la vinculación, porque esos costos no pueden generar gastos permanentes a cargo del Sistema General de Participaciones.",
       "Es correcta. El numeral 7.5 permite cofinanciar con recursos propios inversiones de dotación, pero prohíbe que los costos amparados con esos recursos generen gastos permanentes a cargo del Sistema General de Participaciones, como el pago de los docentes.")],
     "C",
     "El numeral 7.5 de la Ley 715 dice que los distritos y municipios certificados «Podrán participar con recursos propios en la financiación de los servicios educativos a cargo del Estado y en la cofinanciación de programas y proyectos educativos y en las inversiones de infraestructura, calidad y dotación», con una condición: «Los costos amparados con estos recursos no podrán generar gastos permanentes a cargo al Sistema General de Participaciones». La dotación cabe en la primera parte; la vinculación que después se paga con el SGP viola la condición. El caso exige separar las dos propuestas y aplicar la regla a cada una, que es el razonamiento en dos pasos que busca la CNSC.",
     "Ley 715 de 2001, art. 7, numerales 7.2 y 7.5.",
     "Recursos propios del municipio certificado: sí para cofinanciar y dotar; nunca para crear gastos permanentes a cargo del SGP.",
     [(L715, "7.5. Podrán participar con recursos propios en la \ufb01nanciación de los servicios educativos a cargo del Estado y en la co\ufb01nanciación de programas y proyectos educativos y en las inversiones de infraestructura, calidad y dotación.", "Ley 715, art. 7, num. 7.5"),
      (L715, "Los costos amparados con estos recursos no podrán generar gastos permanentes a cargo al Sistema General de Participaciones.", "Ley 715, art. 7, num. 7.5")],
     "Autonomía y competencias de la entidad territorial")

# ------------------------------------------------------------ GDI-GOB · consejo de estudiantes (ascenso 2024)
caso("CK207", "La propuesta que no entra al consejo",
     "Un grupo de estudiantes de séptimo, que no son voceros, preparó una propuesta para organizar juegos en los descansos y pidió "
     "presentarla al consejo de estudiantes. El consejo respondió que en sus reuniones solo pueden participar los voceros de grado. "
     "Además, dos docentes le sugieren a usted que redacte un reglamento interno para el consejo, «porque se organiza muy mal».")
item("CO246", "CK207", "GDI-GOB", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("orientar al consejo para que invite a sus deliberaciones a los estudiantes y acompañarlo, respetando que él se da su propia organización.",
       "Es correcta (nivel avanzado). Usa la función del consejo de invitar a estudiantes con iniciativas sobre la vida estudiantil y lo acompaña sin reemplazarlo, porque al consejo le corresponde darse su propia organización interna."),
      ("recibir usted la propuesta de los estudiantes y llevarla al consejo directivo, para que la iniciativa no se pierda mientras el consejo se organiza.",
       "Es incorrecta (nivel mínimo). Evita que la propuesta se pierda, pero salta el órgano de participación estudiantil que puede invitar a esos estudiantes y no fortalece al consejo, que sigue sin saber cuáles son sus funciones."),
      ("redactar el reglamento interno que piden los docentes y establecer en él que a las reuniones del consejo solo asistan los voceros elegidos.",
       "Es incorrecta (nivel inferior). Reemplaza al consejo en una decisión que le corresponde, porque él se da su propia organización interna, y además cierra la puerta a los estudiantes con iniciativas que la norma permite invitar.")],
     "A",
     "El artículo 2.3.3.1.5.12 del Decreto 1075 define el consejo de estudiantes como «el máximo órgano colegiado que asegura y garantiza el continuo ejercicio de la participación por parte de los educandos». Le corresponde «Darse su propia organización interna» e «Invitar a sus deliberaciones a aquellos estudiantes que presenten iniciativas sobre el desarrollo de la vida estudiantil». El nivel avanzado activa esa función y acompaña al consejo sin sustituirlo. El nivel mínimo rescata la propuesta, pero por fuera del órgano estudiantil; el inferior le impone un reglamento y restringe la participación. En el formato de ascenso, el avanzado fortalece la instancia en lugar de reemplazarla.",
     "Decreto 1075 de 2015, art. 2.3.3.1.5.12, literales a y c.",
     "Consejo de estudiantes: se da su propia organización y puede invitar a estudiantes con iniciativas; el coordinador acompaña, no reemplaza.",
     [(D1075, "el Consejo de Estudiantes es el máximo órgano colegiado que asegura y garantiza el continuo ejercicio de la participación por parte de los educandos.", "Decreto 1075, art. 2.3.3.1.5.12"),
      (D1075, "a) Darse su propia organización interna;", "Decreto 1075, art. 2.3.3.1.5.12, lit. a"),
      (D1075, "c) Invitar a sus deliberaciones a aquellos estudiantes que presenten iniciativas sobre el desarrollo de la vida estudiantil", "Decreto 1075, art. 2.3.3.1.5.12, lit. c")],
     "Gobierno escolar y participación", "ascenso 2024")

# ------------------------------------------------------------ GAC-SIEE · análisis de informes y apoyo (ascenso 2024)
caso("CK208", "El 38 % de séptimo en bajo",
     "Al cerrar el segundo periodo, el informe muestra que el 38 % de los estudiantes de séptimo tiene desempeño bajo en matemáticas, "
     "en los tres grupos y con dos docentes distintos. En la reunión de área, los docentes proponen como única medida aplicar más "
     "evaluaciones de recuperación al final del periodo. Usted coordina la gestión académica de la jornada.")
item("CO247", "CK208", "GAC-SIEE", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a los docentes que apliquen una nueva evaluación escrita a los estudiantes con desempeño bajo y que registren la nota que obtengan.",
       "Es incorrecta (nivel inferior). Reduce el problema a cambiar una nota y no analiza por qué un porcentaje tan alto de estudiantes no alcanza los desempeños, ni diseña apoyos para superar sus debilidades."),
      ("reunir a docentes y directivos para analizar los informes, identificar prácticas que afecten el desempeño y diseñar estrategias de apoyo.",
       "Es correcta (nivel avanzado). Cumple las responsabilidades del establecimiento: reunir a docentes y directivos para diseñar estrategias de apoyo y analizar los informes para identificar prácticas escolares que afecten el desempeño e introducir cambios."),
      ("organizar con los docentes de matemáticas un plan de actividades de apoyo para los estudiantes con desempeño bajo y presentarlo a sus familias.",
       "Es incorrecta (nivel satisfactorio). Diseña apoyos y vincula a las familias, lo cual es valioso, pero no revisa las prácticas escolares que pueden explicar que el bajo desempeño aparezca en los tres grupos.")],
     "B",
     "El artículo 2.3.3.3.3.11 del Decreto 1075 (Decreto 1290) establece que el establecimiento debe «Realizar reuniones de docentes y directivos docentes para analizar, diseñar e implementar estrategias permanentes de evaluación y de apoyo» y «Analizar periódicamente los informes de evaluación con el fin de identificar prácticas escolares que puedan estar afectando el desempeño de los estudiantes». Cuando el bajo desempeño se repite en los tres grupos y con dos docentes, la causa puede estar en la práctica, no solo en los estudiantes. El nivel avanzado analiza y transforma; el satisfactorio apoya a los estudiantes sin revisar prácticas; el inferior solo repite evaluaciones.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.11, numerales 3 y 8.",
     "Bajo desempeño generalizado: analizar los informes para revisar prácticas escolares y diseñar con docentes estrategias de apoyo.",
     [(D1075, "3. Realizar reuniones de docentes y directivos docentes para analizar, diseñar e implementar estrategias permanentes de evaluación y de apoyo para la superación de debilidades de los estudiantes", "Decreto 1075, art. 2.3.3.3.3.11, num. 3"),
      (D1075, "8. Analizar periódicamente los informes de evaluación con el fin de identificar prácticas escolares que puedan estar afectando el desempeño de los estudiantes, e introducir las modificaciones que sean necesarias para mejorar.", "Decreto 1075, art. 2.3.3.3.3.11, num. 8")],
     "Uso de resultados de evaluación", "ascenso 2024")

# ------------------------------------------------------------ GAF-TALENTO · evaluación anual de desempeño
caso("CK209", "¿A quién se evalúa este año?",
     "Se acerca el cierre del año escolar y el rector le pide a usted organizar la evaluación anual de desempeño de los docentes de la "
     "jornada. Entre ellos están una docente de sociales, que trabajó en la institución todo el año, y un docente de química que "
     "llegó trasladado desde otro colegio siete semanas antes del cierre. El rector le propone, además, que usted quede como "
     "responsable de la evaluación «porque es quien acompaña a los docentes».")
item("CO248", "CK209", "GAF-TALENTO", 3,
     "Según el artículo 32 del Decreto 1278, lo que corresponde es",
     [("evaluar solo a la docente de sociales y que el rector siga siendo el responsable de la evaluación, con el apoyo de usted.",
       "Es correcta. Solo se evalúa a quien sirvió en el establecimiento más de tres meses en el año académico, y el responsable de la evaluación de los docentes es el rector; el coordinador puede apoyar el proceso."),
      ("evaluar a los dos docentes, porque ambos están en la planta al cierre del año, y que el rector sea el responsable de la evaluación.",
       "Es incorrecta. Acierta en el responsable, pero el docente de química no sirvió en el establecimiento por un término superior a tres meses durante ese año académico, de modo que no se le aplica la evaluación anual allí."),
      ("evaluar solo a la docente de sociales y que usted firme como responsable, porque coordina y acompaña el trabajo de los docentes.",
       "Es incorrecta. Acierta en quién se evalúa, pero el artículo 32 señala como responsable al rector o director de la institución; acompañar a los docentes no traslada esa responsabilidad al coordinador.")],
     "A",
     "El artículo 32 del Decreto 1278 define la evaluación de desempeño como la ponderación del cumplimiento de las funciones y del logro de resultados, y fija dos reglas que el caso combina: se realiza al terminar cada año escolar a quienes «hayan servido en el establecimiento por un término superior a tres (3) meses durante el respectivo año académico», y «El responsable es el rector o director de la institución». Siete semanas no superan tres meses, y la cercanía del coordinador con los docentes no cambia al responsable. Cada distractor acierta en una de las dos condiciones: el ítem se resuelve verificando ambas.",
     "Decreto 1278 de 2002, art. 32.",
     "Evaluación anual de desempeño: a quienes sirvieron más de 3 meses en el establecimiento ese año; responsable, el rector.",
     [(D1278, "Será realizada al terminar cada año escolar a los docentes o directivos que hayan servido en el establecimiento por un término superior a tres (3) meses durante el respectivo año académico.", "Decreto 1278, art. 32"),
      (D1278, "El responsable es el rector o director de la institución y el superior jerárquico para el caso de los rectores o directores.", "Decreto 1278, art. 32")],
     "Evaluación de desempeño y formación")

# ------------------------------------------------------------ GCO-COMUN · familias y tiempo libre (ascenso 2024)
caso("CK210", "Las tardes en el parque",
     "En los últimos meses, varios estudiantes de sexto y séptimo pasan las tardes solos en un parque cercano y se han presentado "
     "riñas y daños. En la reunión de padres, varias familias dicen que «lo que pasa por la tarde le toca al colegio». La escuela de "
     "padres de la institución se limita a algunas charlas sin una programación clara.")
item("CO249", "CK210", "GCO-COMUN", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("enviar una circular que recuerde a las familias sus obligaciones legales y advierta que responderán por lo que hagan sus hijos por la tarde.",
       "Es incorrecta (nivel inferior). Se limita a advertir y trasladar la culpa, sin abrir espacios de participación ni construir con las familias una respuesta para el tiempo libre de los estudiantes."),
      ("organizar desde la institución actividades deportivas por la tarde con docentes voluntarios e informar a las familias los horarios y las normas.",
       "Es incorrecta (nivel satisfactorio). Ofrece una alternativa útil a los estudiantes, pero la institución asume sola lo que la ley también le pide a la familia, que queda como simple receptora de la información."),
      ("convocar a las familias, por las instancias del PEI, a formular estrategias para el tiempo libre y a asumir responsabilidades en ellas.",
       "Es correcta (nivel avanzado). La Ley 1620 le pide a la familia participar en la formulación de estrategias de convivencia y asumir responsabilidades en actividades para el aprovechamiento del tiempo libre de sus hijos.")],
     "C",
     "El artículo 22 de la Ley 1620 dice que la familia, como parte de la comunidad educativa, debe «Participar en la formulación, planeación y desarrollo de estrategias que promuevan la convivencia escolar» y «Asumir responsabilidades en actividades para el aprovechamiento del tiempo libre de sus hijos para el desarrollo de competencias ciudadanas». Frente al «eso le toca al colegio», el nivel avanzado convoca a las familias a construir y asumir con la institución la respuesta. El satisfactorio resuelve desde la escuela sin corresponsabilidad, y el inferior solo advierte. La lógica de la CNSC: corresponsabilidad con participación real, no traslado de culpas.",
     "Ley 1620 de 2013, art. 22, numerales 2 y 5.",
     "Familia y tiempo libre: convocarla a formular estrategias y a asumir responsabilidades concretas, no solo informarla ni advertirla.",
     [(L1620, "2. Participar en la formulación, planeación y desarrollo de estrategias que promuevan la convivencia escolar", "Ley 1620, art. 22, num. 2"),
      (L1620, "5. Asumir responsabilidades en actividades para el aprovechamiento del tiempo libre de sus hijos para el desarrollo de competencias ciudadanas.", "Ley 1620, art. 22, num. 5")],
     "Participación de las familias", "ascenso 2024")

# ------------------------------------------------------------ PSI-LID · liderazgo democrático
caso("CK211", "El descanso por turnos",
     "Usted quiere reorganizar el descanso de la jornada de la mañana porque el patio es pequeño y se presentan choques y caídas. "
     "Tiene una propuesta de descansos por turnos, pero sabe que afecta a docentes, estudiantes y a las familias que venden en la tienda escolar. "
     "El PEI tiene como objetivo formar en participación y cuidado mutuo.")
item("CO250", "CK211", "PSI-LID", 2,
     "La actuación que mejor demuestra la competencia de liderazgo del directivo es",
     [("presentar su propuesta a docentes, estudiantes y familias, ajustarla con sus aportes y ponerla en marcha como una acción de todos ligada al PEI.",
       "Es correcta. Busca una acción colectiva y comunicativa que favorece la colaboración y la participación, y la conecta con los objetivos del PEI, sin renunciar a orientar la decisión con su propuesta."),
      ("definir los turnos con el rector, porque se trata de un asunto de seguridad, y comunicarlos por escrito a docentes, estudiantes y familias.",
       "Es incorrecta. Atiende el riesgo, pero decide sin la comunidad en un asunto que la afecta y que el PEI vincula con la participación; comunicar por escrito una decisión tomada no construye una acción colectiva."),
      ("delegar el tema en una comisión de docentes y aceptar lo que esta decida, para que la decisión no parezca impuesta por la coordinación.",
       "Es incorrecta. Abre un espacio de participación, pero solo para un estamento y renuncia a orientar el proceso hacia los objetivos del PEI; liderar no es desentenderse de la decisión.")],
     "A",
     "El Decreto 1075 (art. 2.4.6.3.6) describe la dimensión democrática del perfil directivo como «la habilidad del directivo docente para buscar acciones colectivas y comunicativas que favorezcan en la comunidad educativa la cultura de la colaboración, la participación y el desarrollo de los objetivos del Proyecto Educativo Institucional». La Resolución 3842 incluye el liderazgo entre las competencias comportamentales. La opción correcta propone, escucha, ajusta y vincula la decisión con el PEI. Decidir solo con el rector y delegar sin orientar son las dos trampas típicas: autoritarismo y ausencia de liderazgo.",
     "Decreto 1075 de 2015, art. 2.4.6.3.6, numeral 3; Resolución 3842 de 2022, numeral 1.1.3.",
     "Liderazgo directivo: propone, escucha y construye acciones colectivas ligadas al PEI; ni impone ni se desentiende.",
     [(D1075, "Es la habilidad del directivo docente para buscar acciones colectivas y comunicativas que favorezcan en la comunidad educativa la cultura de la colaboración, la participación y el desarrollo de los objetivos del Proyecto Educativo Institucional", "Decreto 1075, art. 2.4.6.3.6, num. 3"),
      (R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales;", "Resolución 3842, num. 1.1.3")],
     "Liderazgo")

# ------------------------------------------------------------ GAC-ACOMP · planeación de clases (Guía 34, gestión de aula)
caso("CK212", "Planes de clase solo en la sede principal",
     "En la autoevaluación institucional, el equipo de gestión académica revisa el componente «Planeación de clases». En la sede "
     "principal, los planes de clase desarrollan el plan de estudios y definen contenidos, logros, rol del docente y del estudiante, "
     "recursos didácticos, criterios de evaluación y estándares de referencia. En las dos sedes rurales, los docentes no los aplican. "
     "Usted debe proponer hacia dónde orientar el acompañamiento a los docentes durante el próximo año.")
item("CO251", "CK212", "GAC-ACOMP", 3,
     "Según la escala de la Guía 34, para que el componente avance al siguiente nivel, el acompañamiento debe lograr que",
     [("la institución revise y evalúe cada año su estrategia de planeación de clases y use esos resultados para introducir ajustes de mejora.",
       "Es incorrecta. Describe el nivel de mejoramiento continuo, que viene después de la apropiación; la institución todavía no ha logrado que la planeación sea una estrategia de todas las sedes, así que se saltaría un nivel."),
      ("la planeación sea estrategia institucional y los planes establezcan sistemas didácticos accesibles a todo el estudiantado.",
       "Es correcta. El componente está en pertinencia porque los planes no se aplican en todas las sedes; el nivel de apropiación exige que la planeación sea estrategia institucional y que los planes sean accesibles a todos y minimicen barreras."),
      ("los docentes de las sedes rurales cuenten con una herramienta de planeación que explicite los contenidos, los logros y los recursos.",
       "Es incorrecta. Describe el nivel de existencia, que la institución ya superó: en la sede principal los planes tienen todos los elementos de la pertinencia; el reto es extenderlos y hacerlos accesibles en toda la institución.")],
     "B",
     "En la escala de la Guía 34, el componente «Planeación de clases» está en pertinencia cuando los planes definen contenidos, logros, roles, recursos, evaluación y estándares, «Sin embargo, éstos no son aplicados en todas las sedes, niveles, áreas o grados». Es exactamente el caso. El siguiente nivel, apropiación, se alcanza cuando «La planeación de clases es reconocida como la estrategia institucional» y «Los planes de aula establecen sistemas didácticos accesibles a todo el estudiantado, que minimizan barreras al aprendizaje». Revisar y evaluar periódicamente la estrategia es mejoramiento continuo. La clave es ubicar primero el nivel actual y luego proponer solo el siguiente.",
     "Guía 34 (2008), Anexo 1, gestión académica, proceso gestión de aula, componente planeación de clases.",
     "Escala de la Guía 34: ubique el nivel actual y apunte al siguiente; no se salte niveles.",
     [(G34, "Sin embargo, éstos no son aplicados en todas las sedes, niveles, áreas o grados.", "Guía 34, Anexo 1, planeación de clases, pertinencia"),
      (G34, "La planeación de clases es reconocida como la estrategia institucional que posibilita establecer y aplicar el conjunto ordenado y articulado de actividades", "Guía 34, Anexo 1, planeación de clases, apropiación"),
      (G34, "Los planes de aula establecen sistemas didácticos accesibles a todo el estudiantado, que minimizan barreras al aprendizaje", "Guía 34, Anexo 1, planeación de clases, apropiación"),
      (G34, "La institución revisa y evalúa periódicamente su estrategia de planeación de clases", "Guía 34, Anexo 1, planeación de clases, mejoramiento continuo")],
     "Acompañamiento curricular")

orden = [f"CO{n}" for n in range(240, 252)]
items.sort(key=lambda it: orden.index(it["id"]))

# Verificación ciega: CO244 tuvo dos opciones defendibles (la evidencia 1 también se puede leer como gestión comunitaria).
CUARENTENA = {"CO244"}
q_items = [it for it in items if it["id"] in CUARENTENA]
q_casos = [c for c in casos if c["id"] in {it["caso"] for it in q_items}]
items = [it for it in items if it["id"] not in CUARENTENA]
casos = [c for c in casos if c not in q_casos]
json.dump({"id": "coord-2026-12-28", "fecha": "2026-12-28", "cargo": "coordinador",
           "motivo": "Verificación ciega 2026-12-28: CO244 (GDI-COMPET) tuvo dos opciones defendibles; la evidencia de socializar metas y acordar aportes con los estamentos también puede leerse como gestión comunitaria (compromiso colectivo).",
           "casos": q_casos, "fichas": [], "items": q_items},
          open(os.path.join(RAIZ, "data", "cuarentena", "coord-2026-12-28.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
lote = {"id": "coord-2026-12-28", "fecha": "2026-12-28", "cargo": "coordinador",
        "nota": "Lectura K035 (Decreto 1965, arts. 14 a 16: presidente y secretaría técnica de los comités territoriales y designación de los rectores representantes) con cuatro ítems (NOR-SIST). Rota GDI-AUTON, GDI-GOB, GAC-SIEE, GAC-ACOMP, GAF-TALENTO, GCO-COMUN y PSI-LID. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado). CO244 (GDI-COMPET) quedó en cuarentena tras la verificación ciega.",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-28.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
