"""Lote 2026-12-16 (lecturas L171, L172, L173, L174; ficha F59 sobre L174; NOR-CONV-TIPO, DIS-SEG, DIS-DIDAC, DIS-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"
G30 = "guia30_mineducacion_2008"; D1965 = "decreto_1965_2013"; OC = "orientaciones_tecnologia_2022"; D1421 = "decreto_1421_2017"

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


# ---------------- L171 · Ley 1098 de 2006, arts. 44 y 45 ----------------
U44 = "Ley 1098 de 2006, art. 44"; U45 = "Ley 1098 de 2006, art. 45"
T44_2 = "Establecer la detección oportuna y el apoyo y la orientación en casos de malnutrición, maltrato, abandono, abuso sexual, violencia intrafamiliar, y explotación económica y laboral, las formas contemporáneas de servidumbre y esclavitud, incluidas las peores formas de trabajo infantil."
T44_9 = "Reportar a las autoridades competentes, las situaciones de abuso, maltrato o peores formas de trabajo infantil detectadas en niños, niñas y adolescentes."
T44_6 = "Establecer en sus reglamentos los mecanismos adecuados de carácter disuasivo, correctivo y reeducativo para impedir la agresión física o psicológica, los comportamientos de burla, desprecio y humillación hacia los niños, niñas y adolescentes, con dificultades de aprendizaje, en el lenguaje o hacia niños o adolescentes con capacidades sobresalientes o especiales."
T44_7 = "Prevenir el tráfico y consumo de todo tipo de sustancias psicoactivas que producen dependencia dentro de las instalaciones educativas y solicitar a las autoridades competentes acciones efectivas contra el tráfico, venta y consumo alrededor de las instalaciones educativas."
T44_6b = "hacia los niños, niñas y adolescentes, con dificultades de aprendizaje, en el lenguaje o hacia niños o adolescentes con capacidades sobresalientes o especiales."
T45 = "no podrán imponer sanciones que conlleven maltrato físico o psicológico de los estudiantes a su cargo, o adoptar medidas que de alguna manera afecten su dignidad. Así mismo, queda prohibida su inclusión bajo cualquier modalidad, en los manuales de convivencia escolar."

caso("C575", "Dormido en la clase de las siete",
     "Kevin, de 12 años, cursa 6.° en una institución oficial de Yopal. Desde hace un mes llega con las manos manchadas de grasa y se duerme en la clase de Tecnología de las siete de la mañana. Le cuenta a la docente que trabaja todas las noches, hasta la madrugada, lavando piezas en un taller de motos para ayudar con los gastos de la casa.")
item("caso", "Q701", "C575", "NOR-DERECHOS", 2, "Detectar, apoyar y reportar situaciones de trabajo infantil",
     "Según el artículo 44 de la Ley 1098 de 2006, lo que corresponde a la institución frente a la situación de Kevin es",
     [("A", "brindarle apoyo y orientación y reportar la situación de trabajo infantil a las autoridades competentes.",
       "Es correcta. El artículo 44 pide establecer la detección oportuna, el apoyo y la orientación en casos de explotación laboral y peores formas de trabajo infantil, y reportar esas situaciones a las autoridades competentes. La opción integra los dos deberes."),
      ("B", "dialogar con la familia sobre los horarios de Kevin y mantener la situación dentro de la institución.",
       "Es incorrecta. Dialogar con la familia es razonable como parte del apoyo, pero dejar la situación dentro de la institución desconoce el numeral 9 del artículo 44, que ordena reportar a las autoridades competentes el trabajo infantil detectado."),
      ("C", "ajustarle las actividades de la primera hora para que pueda descansar mientras se normaliza su situación.",
       "Es incorrecta. Flexibilizar las actividades atiende un síntoma, pero no la causa. La norma no pide adaptar la clase al trabajo nocturno del niño, sino detectar, apoyar, orientar y reportar la situación a las autoridades competentes para proteger sus derechos.")],
     "A",
     "El artículo 44 de la Ley 1098 de 2006 enumera obligaciones complementarias de las instituciones educativas. El numeral 2 pide establecer la detección oportuna y el apoyo y la orientación en casos de explotación económica y laboral, incluidas las peores formas de trabajo infantil. El numeral 9 ordena reportar a las autoridades competentes las situaciones de abuso, maltrato o peores formas de trabajo infantil detectadas. Kevin trabaja de noche hasta la madrugada: la institución ya detectó la situación, así que le corresponde apoyarlo, orientarlo y reportar. En la CNSC, cuando un caso describe trabajo infantil, la respuesta completa incluye el apoyo pedagógico y el reporte; quedarse solo en lo interno es el distractor típico.",
     U44, "Trabajo infantil detectado: apoyo y orientación al estudiante más reporte a las autoridades competentes.",
     [(L1098, T44_2, U44), (L1098, T44_9, U44)])

caso("C576", "El cartel del computador roto",
     "En la revisión del manual de convivencia de una institución oficial de Yopal, un docente propone esta medida: el estudiante que dañe un computador de la sala de informática deberá permanecer durante el descanso en el patio con un cartel que diga «Yo dañé un computador», para que sirva de ejemplo a los demás. Algunos padres apoyan la idea porque los equipos son costosos.")
item("caso", "Q702", "C576", "NOR-DERECHOS", 2, "Prohibición de sanciones que afecten la dignidad del estudiante",
     "De acuerdo con el artículo 45 de la Ley 1098 de 2006, la medida propuesta",
     [("A", "puede incluirse en el manual si la aprueba el consejo directivo y la conocen las familias al matricular.",
       "Es incorrecta. La aprobación del consejo directivo y la publicidad del manual no vuelven legítima una sanción humillante. El artículo 45 prohíbe incluir este tipo de medidas en los manuales de convivencia bajo cualquier modalidad."),
      ("B", "puede aplicarse solo cuando se compruebe que el daño fue intencional y no producto de un accidente.",
       "Es incorrecta. Comprobar la intención es una garantía del debido proceso, pero no cambia la naturaleza de la sanción. Exponer al estudiante con un cartel afecta su dignidad, y el artículo 45 prohíbe esa medida aunque el daño sea intencional."),
      ("C", "no puede incluirse en el manual, porque es una sanción que afecta la dignidad del estudiante sancionado.",
       "Es correcta. El artículo 45 prohíbe a directivos y docentes imponer sanciones que conlleven maltrato psicológico o adoptar medidas que afecten la dignidad de los estudiantes, y prohíbe su inclusión, bajo cualquier modalidad, en los manuales de convivencia.")],
     "C",
     "El artículo 45 de la Ley 1098 de 2006 prohíbe a los directores y educadores imponer sanciones que conlleven maltrato físico o psicológico o adoptar medidas que de alguna manera afecten la dignidad de los estudiantes, y agrega que queda prohibida su inclusión, bajo cualquier modalidad, en los manuales de convivencia. Exhibir al estudiante con un cartel en el patio busca avergonzarlo frente a los demás: es una medida humillante. Ni la aprobación del consejo directivo ni la intención del daño la vuelven válida. El daño a los equipos se atiende con medidas pedagógicas y reparadoras. En la CNSC, las sanciones ejemplarizantes que exponen al estudiante siempre son incorrectas.",
     U45, "Nada de sanciones humillantes, ni siquiera escritas en el manual de convivencia.",
     [(L1098, T45, U45)])

caso("C577", "El que siempre sabe la respuesta",
     "Samuel, de 9.°, tiene capacidades sobresalientes en programación y suele terminar primero los retos de la clase de Tecnología. Desde hace semanas, un grupo de compañeros lo llama con apodos, le esconde el portátil y se burla cada vez que participa. El comité de convivencia revisa el reglamento y descubre que no contempla nada para esta clase de comportamientos. Un docente opina que la norma de infancia solo protege a quienes tienen dificultades de aprendizaje.")
item("caso", "Q703", "C577", "NOR-DERECHOS", 3, "Mecanismos del reglamento contra la burla hacia estudiantes con dificultades o capacidades sobresalientes",
     "Según el numeral 6 del artículo 44 de la Ley 1098 de 2006, lo que corresponde a la institución es",
     [("A", "incluir en el reglamento solo sanciones severas para los agresores, porque el caso ya es reiterado.",
       "Es incorrecta. Reconoce que la institución debe actuar, pero reduce la respuesta a lo sancionatorio. El numeral 6 pide mecanismos de carácter disuasivo, correctivo y reeducativo, no solo castigos para quienes agreden."),
      ("B", "incluir en el reglamento mecanismos disuasivos, correctivos y reeducativos que también protejan a Samuel.",
       "Es correcta. El numeral 6 obliga a establecer en los reglamentos mecanismos disuasivos, correctivos y reeducativos para impedir la burla y la humillación hacia estudiantes con dificultades de aprendizaje y también hacia quienes tienen capacidades sobresalientes."),
      ("C", "dejar el reglamento como está, porque esa protección cubre a estudiantes con dificultades de aprendizaje.",
       "Es incorrecta. Es el error del docente del caso. El numeral 6 menciona expresamente a los niños o adolescentes con capacidades sobresalientes o especiales, así que Samuel está protegido y el reglamento debe prever los mecanismos.")],
     "B",
     "El numeral 6 del artículo 44 de la Ley 1098 de 2006 obliga a las instituciones a establecer en sus reglamentos los mecanismos adecuados de carácter disuasivo, correctivo y reeducativo para impedir la agresión, la burla, el desprecio y la humillación hacia estudiantes con dificultades de aprendizaje, en el lenguaje, o hacia niños o adolescentes con capacidades sobresalientes o especiales. El caso tiene dos trampas: creer que la norma solo cubre dificultades de aprendizaje y creer que basta con sanciones severas. La norma incluye a Samuel y exige tres tipos de mecanismos, incluido el reeducativo. En la CNSC, lea completa la lista de sujetos protegidos y la de mecanismos antes de elegir.",
     U44, "Reglamento: mecanismos disuasivos, correctivos y reeducativos; protege también a quienes tienen capacidades sobresalientes.",
     [(L1098, T44_6b, U44), (L1098, T44_6, U44)])

caso("C578", "Ventas en la esquina",
     "Varios docentes de una institución oficial de Yopal han visto que, a la salida de la jornada, un adulto vende sustancias psicoactivas a estudiantes en la esquina del colegio. Además, el docente de Tecnología encontró en la sala de informática un empaque de esas sustancias. En la reunión de profesores se discute qué le corresponde hacer a la institución.")
item("caso", "Q704", "C578", "NOR-DERECHOS", 2, "Prevenir el consumo en la institución y pedir acción a las autoridades en el entorno",
     "Con base en el numeral 7 del artículo 44 de la Ley 1098 de 2006, a la institución le corresponde",
     [("A", "organizar rondas de docentes en la esquina para retirar al vendedor y requisar a los estudiantes que salen.",
       "Es incorrecta. La intención es proteger, pero asigna a los docentes funciones de policía. El numeral 7 indica que, frente al tráfico alrededor de la institución, lo que corresponde es solicitar a las autoridades competentes acciones efectivas."),
      ("B", "concentrarse en lo que pasa dentro del colegio, porque lo que sucede en la esquina no es de su competencia.",
       "Es incorrecta. Es una verdad a medias. La institución sí debe prevenir el consumo dentro de sus instalaciones, pero el numeral 7 también le ordena solicitar a las autoridades acciones contra el tráfico y la venta alrededor del colegio."),
      ("C", "prevenir el consumo dentro de la institución y solicitar a las autoridades acciones contra la venta en la esquina.",
       "Es correcta. El numeral 7 combina dos deberes: prevenir el tráfico y consumo de sustancias psicoactivas dentro de las instalaciones y solicitar a las autoridades competentes acciones efectivas contra el tráfico, venta y consumo alrededor de ellas.")],
     "C",
     "El numeral 7 del artículo 44 de la Ley 1098 de 2006 asigna a la comunidad educativa dos tareas distintas según el lugar. Dentro de las instalaciones, debe prevenir el tráfico y consumo de todo tipo de sustancias psicoactivas que producen dependencia. Alrededor de las instalaciones, debe solicitar a las autoridades competentes acciones efectivas contra el tráfico, la venta y el consumo. Por eso no basta con mirar solo hacia adentro, y tampoco corresponde a los docentes requisar o retirar al vendedor, que es tarea de las autoridades. En la CNSC, distinga entre lo que la escuela hace directamente y lo que debe pedir a la autoridad competente.",
     U44, "Dentro del colegio: prevenir. Alrededor del colegio: solicitar acción a las autoridades competentes.",
     [(L1098, T44_7, U44)])

# ---------------- L172 · Ley 115 de 1994, arts. 79 a 82 ----------------
U79 = "Ley 115 de 1994, art. 79"; U80 = "Ley 115 de 1994, art. 80"; U81 = "Ley 115 de 1994, art. 81"; U82 = "Ley 115 de 1994, art. 82"
T79 = "En la educación formal, dicho plan debe establecer los objetivos por niveles, grados y áreas, la metodología, la distribución del tiempo y los criterios de evaluación y administración, de acuerdo con el Proyecto Educativo Institucional y con las disposiciones legales vigentes."
T80 = "Las instituciones que presenten resultados deficientes deben recibir apoyo para mejorar los procesos y la prestación del servicio. Aquéllas cuyas deficiencias se deriven de factores internos que impliquen negligencias y/o responsabilidad darán lugar a sanciones por parte de la autoridad administrativa competente."
T81 = "El educador que no obtenga el puntaje requerido en el examen, tendrá la oportunidad de presentar un nuevo examen. Si presentado este segundo examen en el tiempo máximo de un año no obtiene el puntaje exigido, el educador incurrirá en causal de ineficiencia profesional y será sancionado de conformidad con el estatuto docente."
T82a = "se le dará un año para que presente y aplique un proyecto que tienda a solucionar los problemas encontrados; al final de este período, será sometido a nueva evaluación."
T82b = "Si realizada la nueva evaluación el resultado sigue siendo negativo, el directivo docente retornará al ejercicio de la docencia en el grado y con la asignación salarial que le corresponda en el escalafón."

caso("C579", "Un plan de área hecho de temas",
     "Al revisar los planes de área de una institución oficial de Yopal, la coordinadora encuentra que el de Tecnología e Informática es una lista de temas por grado: «partes del computador», «procesador de texto», «circuitos», «Scratch». No indica qué se busca lograr en cada grado, cómo se trabajará, cuánto tiempo se dedicará a cada parte ni cómo se evaluará.")
item("caso", "Q705", "C579", "PED-CURR", 2, "Elementos que debe establecer el plan de estudios",
     "De acuerdo con el artículo 79 de la Ley 115 de 1994, para que el plan de área cumpla lo que la ley exige al plan de estudios, debe incorporar",
     [("A", "objetivos por niveles, grados y áreas, metodología, distribución del tiempo y criterios de evaluación.",
       "Es correcta. El artículo 79 establece que el plan de estudios debe fijar los objetivos por niveles, grados y áreas, la metodología, la distribución del tiempo y los criterios de evaluación y administración, de acuerdo con el Proyecto Educativo Institucional."),
      ("B", "la bibliografía, los recursos tecnológicos disponibles y la lista de proyectos que se realizarán en el año.",
       "Es incorrecta. Son elementos útiles para planear, pero no son los que exige la ley. El artículo 79 pide objetivos, metodología, distribución del tiempo y criterios de evaluación; la bibliografía y los recursos no resuelven los vacíos del plan."),
      ("C", "los temas desagregados por periodo académico, con las fechas exactas de cada evaluación y su porcentaje.",
       "Es incorrecta. Desagregar los temas mantiene el mismo problema del plan: sigue siendo una lista de contenidos. El artículo 79 exige objetivos por grados y áreas, metodología y criterios de evaluación, no un cronograma de evaluaciones y porcentajes.")],
     "A",
     "El artículo 79 de la Ley 115 de 1994 define el plan de estudios como el esquema estructurado de las áreas obligatorias y fundamentales y de las optativas, y precisa que en la educación formal debe establecer los objetivos por niveles, grados y áreas, la metodología, la distribución del tiempo y los criterios de evaluación y administración, de acuerdo con el PEI. El plan del caso solo enumera temas; le faltan justamente esos elementos. Agregar recursos o un cronograma de evaluaciones no corrige el vacío. En la CNSC, recuerde que un plan de estudios no es un listado de contenidos: articula propósitos, metodología, tiempos y evaluación con el PEI.",
     U79, "Plan de estudios = objetivos por niveles, grados y áreas + metodología + tiempo + criterios de evaluación, según el PEI.",
     [(L115, T79, U79)])

caso("C580", "Resultados bajos en la sede rural",
     "Una institución oficial con sede rural en Yopal obtiene resultados deficientes en la evaluación externa. El análisis de la secretaría muestra que la sede no tiene conectividad, que durante buena parte del año faltaron docentes por demoras en los nombramientos y que la vía estuvo cerrada varios meses por las lluvias. No se encontraron fallas de los directivos ni de los docentes en el cumplimiento de sus funciones.")
item("caso", "Q706", "C580", "NOR-SERV", 3, "Apoyo o sanción ante resultados deficientes según su origen",
     "Según el artículo 80 de la Ley 115 de 1994, lo que corresponde frente a esta institución es que",
     [("A", "la autoridad administrativa la sancione, porque los resultados deficientes muestran que no cumplió los fines de la educación.",
       "Es incorrecta. Aplica la consecuencia equivocada. El artículo 80 reserva las sanciones para las deficiencias que se derivan de factores internos que impliquen negligencias o responsabilidad, y el caso aclara que no hubo fallas de directivos ni docentes."),
      ("B", "reciba apoyo para mejorar sus procesos y el servicio, porque sus deficiencias no provienen de negligencia interna.",
       "Es correcta. El artículo 80 dice que las instituciones con resultados deficientes deben recibir apoyo para mejorar los procesos y la prestación del servicio. Solo cuando las deficiencias derivan de factores internos con negligencia o responsabilidad hay lugar a sanciones."),
      ("C", "se abra una investigación a sus docentes, porque el bajo desempeño de los estudiantes obedece a su labor en el aula.",
       "Es incorrecta. Presume una responsabilidad que el caso descarta. Los factores son externos: conectividad, demoras en los nombramientos y cierre de la vía. El artículo 80 dispone apoyo en esa situación, no investigaciones o sanciones a los docentes.")],
     "B",
     "El artículo 80 de la Ley 115 de 1994 crea el Sistema Nacional de Evaluación de la Educación y fija dos consecuencias distintas para los resultados deficientes. La regla general es que las instituciones que presenten resultados deficientes deben recibir apoyo para mejorar los procesos y la prestación del servicio. Solo aquellas cuyas deficiencias se deriven de factores internos que impliquen negligencias o responsabilidad dan lugar a sanciones de la autoridad administrativa competente. En el caso, las causas son externas y no hubo fallas de directivos ni docentes, así que corresponde apoyo. En la CNSC, ante resultados bajos, pregúntese primero por el origen de la deficiencia antes de elegir entre apoyo y sanción.",
     U80, "Resultados deficientes: apoyo por regla general; sanción solo si hay negligencia o responsabilidad interna.",
     [(L115, T80, U80)])

caso("C581", "El segundo examen",
     "En un ejercicio de estudio sobre la Ley 115 de 1994, un grupo de aspirantes analiza este supuesto: un educador presenta el examen periódico de idoneidad académica de que trata el artículo 81 y no obtiene el puntaje requerido. Presenta un segundo examen dentro del año siguiente y tampoco obtiene el puntaje exigido.")
item("caso", "Q707", "C581", "NOR-SERV", 2, "Consecuencias de no aprobar el examen periódico de idoneidad",
     "De acuerdo con el artículo 81 de la Ley 115 de 1994, la consecuencia de no aprobar el segundo examen es que el educador",
     [("A", "puede presentar un tercer examen dentro del año siguiente, porque la ley prioriza su actualización profesional.",
       "Es incorrecta. La norma no prevé un tercer intento. El artículo 81 da una sola oportunidad adicional; si en el segundo examen, dentro del tiempo máximo de un año, no obtiene el puntaje, incurre en causal de ineficiencia profesional."),
      ("B", "es trasladado a un cargo administrativo de la secretaría mientras completa un plan de actualización pedagógica.",
       "Es incorrecta. El traslado a un cargo administrativo no aparece en el artículo 81. La consecuencia que fija la ley es la causal de ineficiencia profesional, con la sanción que corresponda de conformidad con el estatuto docente."),
      ("C", "incurre en causal de ineficiencia profesional y es sancionado de conformidad con el estatuto docente.",
       "Es correcta. El artículo 81 establece que, si presentado el segundo examen en el tiempo máximo de un año no obtiene el puntaje exigido, el educador incurrirá en causal de ineficiencia profesional y será sancionado de conformidad con el estatuto docente.")],
     "C",
     "El artículo 81 de la Ley 115 de 1994 dispone que, además de la evaluación anual institucional, los educadores presentarán un examen de idoneidad académica y de actualización pedagógica y profesional según la reglamentación del Gobierno. Si el educador no obtiene el puntaje requerido, tiene la oportunidad de presentar un nuevo examen. Si en ese segundo examen, en el tiempo máximo de un año, tampoco obtiene el puntaje exigido, incurre en causal de ineficiencia profesional y es sancionado de conformidad con el estatuto docente. No hay tercer intento ni traslado administrativo. En la CNSC, identifique cuántas oportunidades da la norma y cuál es la consecuencia que nombra literalmente.",
     U81, "Examen periódico: una segunda oportunidad; si falla de nuevo en máximo un año, causal de ineficiencia profesional.",
     [(L115, T81, U81)])

caso("C582", "La evaluación del coordinador",
     "Un coordinador de una institución oficial de Yopal obtiene una evaluación negativa de la secretaría de educación en aspectos administrativos: retrasos en la organización de horarios y en el manejo de los registros. La evaluación aclara que no hay faltas de carácter ético ni causales de mala conducta. El coordinador pregunta qué sigue según la Ley 115 de 1994.")
item("caso", "Q708", "C582", "NOR-SERV", 2, "Evaluación negativa de directivos en aspectos administrativos",
     "Según el artículo 82 de la Ley 115 de 1994, lo que sigue para el coordinador es que",
     [("A", "regrese de inmediato a la docencia, con el grado y la asignación salarial que tenga en el escalafón.",
       "Es incorrecta. Adelanta una consecuencia que la norma reserva para después. El retorno a la docencia solo procede si, tras el año para el proyecto y una nueva evaluación, el resultado sigue siendo negativo."),
      ("B", "tenga un año para presentar y aplicar un proyecto que solucione los problemas y luego sea evaluado de nuevo.",
       "Es correcta. El artículo 82 dispone que, si el resultado es negativo en aspectos administrativos que no sean éticos ni causales de mala conducta, se le dará un año para presentar y aplicar un proyecto, y al final será sometido a nueva evaluación."),
      ("C", "sea sometido a un proceso disciplinario, porque una evaluación negativa evidencia incumplimiento de funciones.",
       "Es incorrecta. El caso aclara que no hay faltas éticas ni causales de mala conducta. Para los aspectos administrativos, el artículo 82 no prevé un proceso disciplinario inmediato, sino un año para presentar y aplicar un proyecto de mejora.")],
     "B",
     "El artículo 82 de la Ley 115 de 1994 regula la evaluación de los directivos docentes estatales por parte de las secretarías de educación. Si el resultado es negativo en aspectos administrativos que no sean de carácter ético ni constituyan causales de mala conducta, se le da al directivo un año para que presente y aplique un proyecto que tienda a solucionar los problemas encontrados; al final de ese periodo es sometido a nueva evaluación. Solo si la nueva evaluación sigue siendo negativa, retorna a la docencia con el grado y la asignación salarial que le correspondan en el escalafón. En la CNSC, ordene las consecuencias en el tiempo: primero la oportunidad de mejora, después la consecuencia.",
     U82, "Directivo con evaluación negativa administrativa: un año con proyecto de mejora, nueva evaluación y solo después retorno a la docencia.",
     [(L115, T82a, U82), (L115, T82b, U82)])

# ---------------- L173 · Decreto 1278 de 2002, arts. 54 a 57 ----------------
U54 = "Decreto 1278 de 2002, art. 54"; U55 = "Decreto 1278 de 2002, art. 55"; U56 = "Decreto 1278 de 2002, art. 56"; U57 = "Decreto 1278 de 2002, art. 57"
T54a = "que podrá ser hasta por treinta (30) días, prorrogables por razones del servicio y por una sola vez hasta por treinta (30) días más"
T54b = "No puede haber comisiones de servicio de carácter permanente y no es una forma de provisión de cargos vacantes."
T55 = "Las comisiones de estudio remuneradas sólo podrán concederse previa expedición del correspondiente certificado de disponibilidad presupuestal y no se tiene derecho a reclamar posteriormente vacaciones por dicho tiempo y debe laborar en la correspondiente entidad territorial por lo menos el doble del tiempo de la duración de la comisión."
T56a = "se les podrá conceder comisión hasta por tres (3) años para ocupar un cargo de libre nombramiento y remoción"
T56b = "Mientras se esté en esta comisión, el tiempo de servicio no se contabiliza para efectos de ascenso o de reubicación de nivel salarial en el correspondiente grado del Escalafón Docente."
T57a = "tienen derecho a permiso remunerado por causa justificada hasta por tres (3) días hábiles consecutivos en un mes. Corresponde al rector o director rural de la institución conceder o negar los permisos"
T57b = "El permiso deberá solicitarse y concederse siempre por escrito."
T57c = "Los permisos no generan vacante transitoria ni definitiva del empleo del cual es titular el respectivo beneficiario y en consecuencia, no habrá lugar a encargo ni a nombramiento provisional por el lapso de su duración."

caso("C583", "La comisión sin fecha de regreso",
     "En una sede rural de Yopal quedó vacante el cargo de docente de Tecnología y no ha llegado reemplazo. El rector propone a la secretaría que el docente de Tecnología de la sede urbana vaya a la sede rural «en comisión de servicios» todo el año, sin fecha de terminación, hasta que se provea la vacante por concurso.")
item("caso", "Q709", "C583", "NOR-ESTATUTO", 3, "Límites de la comisión de servicios",
     "De acuerdo con el artículo 54 del Decreto 1278 de 2002, la propuesta del rector",
     [("A", "es procedente, porque la comisión de servicios permite ejercer las funciones del cargo en un lugar distinto de la sede habitual.",
       "Es incorrecta. Es una verdad a medias: la comisión sí permite ejercer funciones fuera de la sede habitual, pero de forma temporal. El artículo 54 prohíbe las comisiones permanentes y aclara que no son una forma de proveer cargos vacantes."),
      ("B", "es procedente si la secretaría la prorroga cada treinta días, porque así se respeta la duración máxima de la comisión.",
       "Es incorrecta. La norma permite prorrogar por razones del servicio una sola vez, hasta por treinta días más. Prorrogarla cada mes durante el año desconoce ese límite y la convierte en una forma de provisión, lo cual está prohibido."),
      ("C", "no es procedente, porque la comisión de servicios no puede ser permanente ni usarse para proveer un cargo vacante.",
       "Es correcta. El artículo 54 dice que no puede haber comisiones de servicio de carácter permanente y que no es una forma de provisión de cargos vacantes. La propuesta busca cubrir una vacante todo el año, sin fecha de terminación.")],
     "C",
     "El artículo 54 del Decreto 1278 de 2002 permite conferir comisión de servicios para ejercer temporalmente las funciones del cargo en lugares distintos de la sede habitual o para atender actividades oficiales. El acto debe expresar su duración, que puede ser hasta por treinta días, prorrogables por razones del servicio y por una sola vez hasta por treinta días más, salvo que la naturaleza de la comisión exija más. Además, la norma es tajante: no puede haber comisiones de servicio de carácter permanente y no es una forma de provisión de cargos vacantes. La propuesta del rector incumple ambas reglas. En la CNSC, recuerde que las vacantes se proveen por los mecanismos de provisión, no con comisiones.",
     U54, "Comisión de servicios: temporal (30 días + una prórroga), nunca permanente ni para cubrir vacantes.",
     [(D1278, T54a, U54), (D1278, T54b, U54)])

caso("C584", "La maestría pagada",
     "La secretaría de educación de Yopal concedió a Diana, docente de Tecnología, una comisión de estudios remunerada de un año para cursar una maestría en educación. Al regresar, Diana recibe una oferta para trasladarse a otra entidad territorial certificada y pregunta si hay alguna condición derivada de su comisión.")
item("caso", "Q710", "C584", "NOR-ESTATUTO", 2, "Obligaciones posteriores a la comisión de estudios remunerada",
     "Según el artículo 55 del Decreto 1278 de 2002, la condición que debe tener en cuenta Diana es que",
     [("A", "debe laborar en la misma entidad territorial por lo menos el doble del tiempo que duró su comisión.",
       "Es correcta. El artículo 55 establece que quien recibe una comisión de estudios remunerada debe laborar en la correspondiente entidad territorial por lo menos el doble del tiempo de la duración de la comisión. Diana debe permanecer al menos dos años."),
      ("B", "puede trasladarse a otra entidad sin restricción, porque la comisión ya terminó y cumplió su objetivo.",
       "Es incorrecta. Terminar la comisión no extingue sus obligaciones. El artículo 55 fija una permanencia mínima en la entidad territorial que la concedió, de por lo menos el doble del tiempo que duró la comisión de estudios remunerada."),
      ("C", "tiene derecho a reclamar las vacaciones de ese año, porque durante la comisión no pudo disfrutar de ellas.",
       "Es incorrecta. El artículo 55 dice expresamente que en las comisiones de estudio remuneradas no se tiene derecho a reclamar posteriormente vacaciones por dicho tiempo. Además, la opción no responde a la condición sobre el traslado.")],
     "A",
     "El artículo 55 del Decreto 1278 de 2002 permite a las entidades territoriales regular las comisiones de estudio como estímulo. Para las remuneradas fija tres reglas: solo pueden concederse previa expedición del certificado de disponibilidad presupuestal; no dan derecho a reclamar después vacaciones por ese tiempo; y obligan al docente a laborar en la correspondiente entidad territorial por lo menos el doble del tiempo de la duración de la comisión. La comisión de Diana duró un año, así que debe trabajar al menos dos años en esa entidad antes de irse. En la CNSC, asocie la comisión de estudios remunerada con la contraprestación: el doble del tiempo en la misma entidad.",
     U55, "Comisión de estudios remunerada: CDP previo, sin vacaciones por ese tiempo y permanencia del doble del tiempo.",
     [(D1278, T55, U55)])

caso("C585", "Dos años en la secretaría",
     "Jorge, docente de Tecnología inscrito en el Escalafón Docente, fue designado en un cargo de libre nombramiento y remoción en la alcaldía de Yopal y la entidad le concedió comisión para ejercerlo. Después de dos años en la comisión, solicita que ese tiempo se le cuente para su próxima evaluación de ascenso en el escalafón.")
item("caso", "Q711", "C585", "NOR-ESTATUTO", 2, "Efecto de la comisión para cargo de libre nombramiento sobre el ascenso",
     "Con base en el artículo 56 del Decreto 1278 de 2002, la solicitud de Jorge",
     [("A", "procede, porque mientras dura la comisión conserva su vínculo y su tiempo de servicio continúa normalmente.",
       "Es incorrecta. Conservar el vínculo no significa que el tiempo cuente para todo. El artículo 56 dice expresamente que, mientras se está en esta comisión, el tiempo de servicio no se contabiliza para efectos de ascenso ni de reubicación salarial."),
      ("B", "no procede, porque el tiempo en esa comisión no se contabiliza para ascenso ni para reubicación salarial.",
       "Es correcta. El artículo 56 permite conceder comisión hasta por tres años para ocupar un cargo de libre nombramiento y remoción, y establece que mientras se esté en ella el tiempo de servicio no se contabiliza para ascenso o reubicación de nivel salarial."),
      ("C", "procede solo si el cargo que ocupó tenía funciones relacionadas con la educación o con la tecnología.",
       "Es incorrecta. La norma no distingue según la naturaleza del cargo. Para cualquier comisión para ocupar un cargo de libre nombramiento y remoción, el artículo 56 excluye ese tiempo del cómputo para ascenso o reubicación de nivel salarial.")],
     "B",
     "El artículo 56 del Decreto 1278 de 2002 permite conceder a los docentes y directivos inscritos en el Escalafón una comisión hasta por tres años para ocupar un cargo de libre nombramiento y remoción, en la misma entidad o en otra. A la vez fija una consecuencia que la CNSC suele preguntar: mientras se esté en esta comisión, el tiempo de servicio no se contabiliza para efectos de ascenso o de reubicación de nivel salarial en el grado del Escalafón Docente. Por eso los dos años de Jorge no cuentan para su ascenso, sin importar que el cargo se relacione con la educación. Recuerde: comisión para libre nombramiento, hasta tres años y sin sumar tiempo para el escalafón.",
     U56, "Comisión para libre nombramiento: hasta 3 años; ese tiempo no cuenta para ascenso ni reubicación.",
     [(D1278, T56a, U56), (D1278, T56b, U56)])

caso("C586", "Tres días por calamidad",
     "Mónica, docente de Tecnología de una institución oficial de Yopal, debe viajar por una calamidad familiar justificada y necesita ausentarse tres días hábiles consecutivos. Le comenta la situación de palabra a la coordinadora en el pasillo. Por su parte, el rector piensa pedir a la secretaría un nombramiento provisional para que alguien dicte sus clases durante esos días.")
item("caso", "Q712", "C586", "NOR-ESTATUTO", 3, "Trámite y efectos del permiso remunerado",
     "Según el artículo 57 del Decreto 1278 de 2002, el procedimiento correcto en este caso es que",
     [("A", "Mónica pida el permiso por escrito al rector, quien lo concede por escrito, sin nombramiento provisional.",
       "Es correcta. El artículo 57 dice que el permiso debe solicitarse y concederse siempre por escrito, que corresponde al rector concederlo o negarlo y que no genera vacante, por lo que no hay lugar a encargo ni a nombramiento provisional."),
      ("B", "la coordinadora conceda el permiso verbal y el rector solicite el provisional para que no se pierdan clases.",
       "Es incorrecta. Falla en dos puntos. El permiso no se concede de palabra ni lo otorga la coordinadora, sino el rector por escrito, y el artículo 57 dice que el permiso no genera vacante, así que no hay lugar a nombramiento provisional."),
      ("C", "Mónica pida el permiso por escrito al rector, quien lo concede y solicita un encargo para cubrir sus clases.",
       "Es incorrecta. Es el distractor más cercano: el trámite escrito ante el rector es correcto. Pero el artículo 57 aclara que el permiso no genera vacante transitoria ni definitiva, y por eso no hay lugar a encargo ni a nombramiento provisional.")],
     "A",
     "El artículo 57 del Decreto 1278 de 2002 reconoce a los docentes el derecho a permiso remunerado por causa justificada hasta por tres días hábiles consecutivos en un mes. Corresponde al rector o director rural concederlo o negarlo, y debe solicitarse y concederse siempre por escrito. El parágrafo agrega que los permisos no generan vacante transitoria ni definitiva del empleo, por lo que no hay lugar a encargo ni a nombramiento provisional durante su duración. El caso exige revisar tres detalles: forma escrita, autoridad competente y efecto sobre el cargo. En la CNSC, cuando dos opciones coinciden en el trámite, la diferencia suele estar en la consecuencia que niega el parágrafo.",
     U57, "Permiso: hasta 3 días hábiles al mes, por escrito, lo concede el rector y no genera vacante ni encargo.",
     [(D1278, T57a, U57), (D1278, T57b, U57), (D1278, T57c, U57)])

# ---------------- L174 · Ley 1098 de 2006, art. 47 (ficha F59) ----------------
U47 = "Ley 1098 de 2006, art. 47"
T47_enc = "Los medios de comunicación, en el ejercicio de su autonomía y demás derechos, deberán"
T47_4 = "Promover la divulgación de información que permita la localización de los padres o personas responsables de niños, niñas o adolescentes cuando por cualquier causa se encuentren separados de ellos, se hayan extraviado o sean solicitados por las autoridades competentes."
T47_7 = "Abstenerse de transmitir por televisión publicidad de cigarrillos y alcohol en horarios catalogados como franja infantil por el organismo competente."
T47_8 = "Abstenerse de entrevistar, dar el nombre, divulgar datos que identifiquen o que puedan conducir a la identificación de niños, niñas y adolescentes que hayan sido víctimas, autores o testigos de hechos delictivos"
T47_par = "Los medios de comunicación serán responsables por la violación de las disposiciones previstas en este artículo. El Instituto Colombiano de Bienestar Familiar podrá hacerse parte en los procesos que por tales violaciones se adelanten contra los medios."

ficha = {
    "id": "F59", "familia": "NOR-DERECHOS",
    "titulo": "Responsabilidades especiales de los medios de comunicación (Ley 1098, art. 47)",
    "lectura": "El artículo 47 del Código de la Infancia y la Adolescencia establece que los medios de comunicación, en el ejercicio de su autonomía y demás derechos, deben cumplir responsabilidades especiales frente a niños, niñas y adolescentes. Deben promover sus derechos, su bienestar y su salud física y mental; respetar su libertad de expresión y su derecho a la información; adoptar políticas de difusión que tengan presente el carácter prevalente de sus derechos, y promover la divulgación de información que permita localizar a los padres cuando un niño se encuentre separado de ellos, extraviado o solicitado por las autoridades. También deben abstenerse de transmitir mensajes discriminatorios contra la infancia, contenidos que atenten contra su integridad o inciten a la violencia, publicidad de cigarrillos y alcohol por televisión en franja infantil, y de entrevistar, nombrar o divulgar datos que identifiquen a niños víctimas, autores o testigos de hechos delictivos. Los medios responden por estas violaciones, y el ICBF puede hacerse parte en los procesos. En el aula de Tecnología, este artículo es útil para analizar críticamente noticias y publicaciones en redes.",
    "puntos": [
        "La autonomía de los medios no los exime: «en el ejercicio de su autonomía» deben cumplir estas responsabilidades.",
        "Promover: derechos y bienestar, y la información que permita localizar a los padres de un niño extraviado o separado de ellos.",
        "Abstenerse: discriminación, violencia, publicidad de cigarrillos y alcohol en franja infantil, e identificar a niños víctimas, autores o testigos de delitos.",
        "Responsabilidad: los medios responden por las violaciones y el ICBF puede hacerse parte en los procesos.",
    ],
    "citas": [
        {"doc": L1098, "texto": T47_enc, "ubicacion": U47},
        {"doc": L1098, "texto": T47_8, "ubicacion": U47},
    ],
}

item("conocimiento", "K117", "F59", "NOR-DERECHOS", 1, "Publicidad de cigarrillos y alcohol en franja infantil",
     "Según el numeral 7 del artículo 47 de la Ley 1098 de 2006, respecto de la publicidad de cigarrillos y alcohol, los medios de comunicación deben",
     [("A", "acompañarla siempre de un mensaje de advertencia sobre los efectos que esos productos tienen en la salud.",
       "Es incorrecta. Las advertencias sanitarias pueden existir por otras normas, pero no es lo que dice el numeral 7. Este numeral ordena abstenerse de transmitir esa publicidad por televisión en los horarios de franja infantil."),
      ("B", "abstenerse de transmitirla por televisión en los horarios catalogados como franja infantil.",
       "Es correcta. El numeral 7 del artículo 47 dispone que los medios deben abstenerse de transmitir por televisión publicidad de cigarrillos y alcohol en horarios catalogados como franja infantil por el organismo competente."),
      ("C", "transmitirla solo en canales regionales, siempre que el contenido no esté dirigido a menores de edad.",
       "Es incorrecta. La norma no distingue entre canales nacionales y regionales ni depende del público al que se dirija el anuncio. El criterio del numeral 7 es el horario: no transmitir esa publicidad por televisión en franja infantil.")],
     "B",
     "El artículo 47 de la Ley 1098 de 2006 enumera responsabilidades especiales de los medios de comunicación frente a niños, niñas y adolescentes. El numeral 7 les ordena abstenerse de transmitir por televisión publicidad de cigarrillos y alcohol en horarios catalogados como franja infantil por el organismo competente. El criterio es el horario, no el tipo de canal ni la presencia de advertencias. La disposición protege a la infancia de mensajes que promueven el consumo de sustancias nocivas en los momentos en que más probablemente ve televisión. En la CNSC, fíjese en el verbo de la norma: aquí no se trata de advertir, sino de abstenerse en un horario determinado.",
     U47, "Cigarrillos y alcohol: nada de publicidad por televisión en franja infantil.",
     [(L1098, T47_7, U47)])

item("conocimiento", "K118", "F59", "NOR-DERECHOS", 1, "Responsabilidad de los medios y papel del ICBF",
     "De acuerdo con el parágrafo del artículo 47 de la Ley 1098 de 2006, cuando un medio de comunicación viola las disposiciones de ese artículo",
     [("A", "el medio es responsable por la violación y el ICBF puede hacerse parte en los procesos que se adelanten.",
       "Es correcta. El parágrafo establece que los medios de comunicación serán responsables por la violación de las disposiciones del artículo 47 y que el Instituto Colombiano de Bienestar Familiar podrá hacerse parte en los procesos que se adelanten."),
      ("B", "solo responde el periodista autor de la nota, porque la autonomía del medio protege su línea editorial.",
       "Es incorrecta. El parágrafo atribuye la responsabilidad a los medios de comunicación. Además, el encabezado del artículo aclara que estas obligaciones se cumplen en el ejercicio de su autonomía, de modo que la autonomía no los exime."),
      ("C", "la institución educativa del niño afectado es la encargada de iniciar y adelantar el proceso contra el medio.",
       "Es incorrecta. La norma no asigna esa función a la institución educativa. El parágrafo señala que el ICBF podrá hacerse parte en los procesos que por tales violaciones se adelanten contra los medios de comunicación.")],
     "A",
     "El parágrafo del artículo 47 de la Ley 1098 de 2006 cierra la lista de responsabilidades de los medios con dos reglas: los medios de comunicación serán responsables por la violación de las disposiciones del artículo, y el Instituto Colombiano de Bienestar Familiar podrá hacerse parte en los procesos que por esas violaciones se adelanten contra ellos. El encabezado del artículo, además, aclara que los medios deben cumplir estas obligaciones en el ejercicio de su autonomía, por lo que la libertad editorial no los exime. La escuela puede formar a los estudiantes para identificar estas violaciones, pero no es la parte del proceso. En la CNSC, asocie al ICBF con la protección de los derechos de la infancia frente a terceros.",
     U47, "Si un medio viola el art. 47, el medio responde y el ICBF puede hacerse parte en el proceso.",
     [(L1098, T47_par, U47), (L1098, T47_enc, U47)])

caso("C587", "Dos publicaciones de la misma semana",
     "En 10.°, la docente de Tecnología trabaja lectura crítica de medios digitales con dos publicaciones de un portal de noticias de Yopal. En la primera, el portal difunde la foto de una niña de 6 años que se extravió en el parque principal, con un número de la Policía para ubicar a sus padres. En la segunda, publica el nombre, el colegio y la foto de un adolescente de 15 años que presenció un robo, junto con una entrevista que le hicieron sin autorización de sus padres.")
item("caso", "Q713", "C587", "NOR-DERECHOS", 3, "Distinguir la información que los medios deben promover y la que deben abstenerse de divulgar",
     "Según el artículo 47 de la Ley 1098 de 2006, la conclusión correcta del análisis es que",
     [("A", "las dos publicaciones vulneran la norma, porque ambas difunden la imagen de un menor de edad sin su consentimiento.",
       "Es incorrecta. Trata igual dos situaciones que la ley distingue. Para la niña extraviada, el numeral 4 ordena promover la información que permita localizar a sus padres; la restricción del numeral 8 se refiere a víctimas, autores o testigos de delitos."),
      ("B", "las dos publicaciones se ajustan a la norma, porque ambas informan sobre hechos de interés para la comunidad.",
       "Es incorrecta. El interés público no autoriza identificar al testigo de un delito. El numeral 8 obliga a abstenerse de entrevistar, dar el nombre o divulgar datos que identifiquen a niños y adolescentes testigos de hechos delictivos."),
      ("C", "la primera cumple un deber del medio y la segunda lo incumple, porque identifica al testigo de un delito.",
       "Es correcta. El numeral 4 obliga a promover la información que permita localizar a los padres de un niño extraviado, y el numeral 8 obliga a abstenerse de entrevistar o identificar a adolescentes testigos de hechos delictivos.")],
     "C",
     "El artículo 47 de la Ley 1098 de 2006 contiene deberes de hacer y de abstenerse. El numeral 4 ordena a los medios promover la divulgación de información que permita la localización de los padres de niños que se hayan extraviado o estén separados de ellos: la publicación sobre la niña perdida cumple ese deber. El numeral 8 ordena abstenerse de entrevistar, dar el nombre o divulgar datos que identifiquen a niños y adolescentes víctimas, autores o testigos de hechos delictivos: la segunda publicación lo incumple. El análisis exige dos pasos: identificar la situación de cada menor y aplicar el numeral correspondiente. En la CNSC, desconfíe de las opciones que tratan igual todas las publicaciones sobre menores.",
     U47, "Niño extraviado: el medio debe ayudar a ubicar a los padres. Niño víctima, autor o testigo de delito: no se identifica.",
     [(L1098, T47_4, U47), (L1098, T47_8, U47)])

caso("C588", "La noticia de la agresión",
     "Durante un proyecto de ciudadanía digital en 9.°, los estudiantes de Tecnología encuentran una noticia de un medio regional sobre un adolescente de 14 años que fue víctima de un atraco en Yopal. La nota incluye su nombre completo, el barrio donde vive y el nombre de su colegio. Un estudiante opina que el medio puede publicarlo porque tiene autonomía periodística.")
item("caso", "Q714", "C588", "NOR-DERECHOS", 2, "Prohibición de identificar a niños víctimas de hechos delictivos",
     "De acuerdo con el artículo 47 de la Ley 1098 de 2006, la valoración correcta de la noticia es que el medio",
     [("A", "actuó dentro de su autonomía, porque la libertad de prensa le permite informar con todos los datos del caso.",
       "Es incorrecta. Es el argumento del estudiante. El encabezado del artículo 47 dice que los medios, en el ejercicio de su autonomía, deben cumplir estas obligaciones; la autonomía no autoriza identificar a un niño víctima de un delito."),
      ("B", "incumplió su deber, porque divulgó datos que permiten identificar a un adolescente víctima de un delito.",
       "Es correcta. El numeral 8 del artículo 47 obliga a los medios a abstenerse de dar el nombre o divulgar datos que identifiquen o puedan conducir a la identificación de niños y adolescentes víctimas de hechos delictivos."),
      ("C", "actuó bien al publicar el nombre, pero debía omitir el barrio para proteger la seguridad de la familia.",
       "Es incorrecta. Es una solución a medias. La prohibición cubre el nombre y cualquier dato que identifique o pueda conducir a la identificación del adolescente víctima; omitir solo el barrio no corrige la vulneración del numeral 8.")],
     "B",
     "El numeral 8 del artículo 47 de la Ley 1098 de 2006 obliga a los medios de comunicación a abstenerse de entrevistar, dar el nombre o divulgar datos que identifiquen o que puedan conducir a la identificación de niños, niñas y adolescentes que hayan sido víctimas, autores o testigos de hechos delictivos. La noticia del caso publica el nombre, el barrio y el colegio de un adolescente víctima de un atraco: incumple la norma. El encabezado del artículo aclara que estas responsabilidades se cumplen en el ejercicio de la autonomía de los medios, así que la libertad de prensa no es excusa. En la CNSC, la prevalencia de los derechos del niño se impone sobre el interés informativo.",
     U47, "Víctima, autor o testigo de un delito menor de edad: ni nombre ni datos que lo identifiquen.",
     [(L1098, T47_8, U47), (L1098, T47_enc, U47)])

# ---------------- Casos priorizados por familias falladas y poco pobladas ----------------
U40 = "Decreto 1965 de 2013, art. 40"; U39 = "Decreto 1965 de 2013, art. 39"
T39_gest = "Agresión gestual. Es toda acción que busque con los gestos degradar, humillar, atemorizar o descalificar a otros."
T40_I = "Corresponden a este tipo los conflictos manejados inadecuadamente y aquellas situaciones esporádicas que inciden negativamente en el clima escolar, y que en ningún caso generan daños al cuerpo o a la salud."
T40_II = "que no revistan las características de la comisión de un delito y que cumplan con cualquiera de las siguientes características"
T40_IIa = "a. Que se presenten de manera repetida o sistemática."

caso("C589", "El gesto durante la exposición",
     "En 8.°, mientras Valeria expone su proyecto de Tecnología, un compañero le hace desde el fondo del salón un gesto obsceno para ridiculizarla, y varios se ríen. Valeria se siente humillada y no termina la exposición. La docente verifica que es la primera vez que ocurre algo así entre ellos, que no hay antecedentes y que no hubo ningún contacto físico.")
item("caso", "Q715", "C589", "NOR-CONV-TIPO", 3, "Clasificar una agresión gestual esporádica sin daño al cuerpo",
     "Según los artículos 39 y 40 del Decreto 1965 de 2013, la situación se clasifica como",
     [("A", "Tipo I, porque es una situación esporádica que afecta el clima escolar y no genera daños al cuerpo o a la salud.",
       "Es correcta. Hubo una agresión gestual, pero para ser Tipo II debe ser repetida o sistemática, o causar daños al cuerpo o a la salud. Es la primera vez y no hubo contacto físico: es una situación esporádica que afecta el clima escolar, es decir, Tipo I."),
      ("B", "Tipo II, porque toda agresión gestual que humilla a un estudiante corresponde a ese tipo de situación.",
       "Es incorrecta. Es el distractor más atractivo. La agresión gestual existe, pero el artículo 40 solo clasifica como Tipo II la agresión que cumpla alguna característica: ser repetida o sistemática, o causar daños al cuerpo o a la salud sin incapacidad."),
      ("C", "Tipo II, porque la humillación frente al grupo constituye un daño a la salud de la estudiante afectada.",
       "Es incorrecta. Convierte el malestar emocional del momento en el daño al cuerpo o a la salud que exige la norma, sin elementos en el caso. El hecho es aislado y sin contacto físico; sería Tipo II si se repitiera de forma sistemática.")],
     "A",
     "El artículo 39 del Decreto 1965 de 2013 define la agresión gestual como toda acción que busque con los gestos degradar, humillar, atemorizar o descalificar a otros: el gesto del compañero lo es. Pero clasificar exige un segundo paso. El artículo 40 ubica en el Tipo II la agresión escolar que cumpla cualquiera de estas características: presentarse de manera repetida o sistemática, o causar daños al cuerpo o a la salud sin incapacidad. Ninguna se cumple: es la primera vez y no hubo contacto físico. Queda en Tipo I, que incluye situaciones esporádicas que inciden negativamente en el clima escolar. En la CNSC, que exista agresión no basta para el Tipo II: verifique repetición o daño.",
     U40, "Agresión aislada y sin daño = Tipo I. Para Tipo II debe ser repetida o sistemática, o causar daño.",
     [(D1965, T39_gest, U39), (D1965, T40_I, U40), (D1965, T40_II, U40), (D1965, T40_IIa, U40)])

U_G30_45A = "Guía 30 MEN, desempeños de 4.° a 5.°, Apropiación y uso de la tecnología"
T_HERR45 = "Utilizo herramientas manuales para realizar de manera segura procesos de medición, trazado, corte, doblado y unión de materiales para construir modelos y maquetas."

caso("C590", "La maqueta de la vivienda llanera",
     "En 5.° de una institución oficial de Yopal, los estudiantes construirán en grupos una maqueta de una vivienda tradicional llanera con cartón, palitos de madera y pegante. Necesitarán regla, tijeras, bisturí escolar y segueta pequeña. La docente de Tecnología quiere que la actividad desarrolle el desempeño de la Guía 30 sobre el uso de herramientas manuales.")
item("caso", "Q716", "C590", "DIS-SEG", 2, "Uso seguro de herramientas manuales para construir modelos y maquetas",
     "La planeación más coherente con ese desempeño de la Guía 30 para 4.° y 5.° es que",
     [("A", "la docente corte y prepare todas las piezas antes de la clase y los estudiantes solo las peguen en el orden indicado.",
       "Es incorrecta. Elimina el riesgo, pero también el aprendizaje. Los estudiantes no miden, no trazan ni cortan, de modo que no desarrollan el uso seguro de las herramientas que pide el desempeño; solo ejecutan el último paso del proceso."),
      ("B", "cada grupo mida, trace y corte las piezas con las herramientas, después de practicar su uso seguro con la docente.",
       "Es correcta. El desempeño pide utilizar herramientas manuales para realizar de manera segura la medición, el trazado, el corte, el doblado y la unión de materiales al construir maquetas. La práctica previa con la docente garantiza que el uso sea seguro."),
      ("C", "los estudiantes vean un video sobre normas de seguridad con herramientas y luego dibujen la maqueta en el cuaderno.",
       "Es incorrecta. Conocer las normas es útil, pero dibujar la maqueta no implica usar herramientas. El desempeño exige realizar los procesos de medición, trazado, corte y unión de manera segura para construir el modelo, no solo conocer reglas.")],
     "B",
     "La Guía 30 incluye para 4.° y 5.°, en apropiación y uso de la tecnología, el desempeño «Utilizo herramientas manuales para realizar de manera segura procesos de medición, trazado, corte, doblado y unión de materiales para construir modelos y maquetas». La clave está en dos ideas: los estudiantes usan las herramientas y lo hacen de manera segura. Preparar todo de antemano evita el riesgo pero impide el desempeño; ver un video y dibujar se queda en lo conceptual. Planear una práctica guiada del uso seguro y luego dejar que cada grupo mida, trace y corte responde a ambos elementos. En la CNSC, la seguridad en Tecnología se enseña usando la herramienta con cuidado, no evitándola.",
     U_G30_45A, "Herramientas manuales: los niños miden, trazan y cortan ellos mismos, con prácticas de uso seguro.",
     [(G30, T_HERR45, U_G30_45A)])

U_OC_JUEGO = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.4.3"
T_GAM = "Esto implica que no se utilizan directamente juegos, sino sus elementos para incentivar a los estudiantes a generar estructuras narrativas, enriquecer y motivar la experiencia de aprendizaje y generar compromiso con las actividades de aula"
T_ABJ = "El aprendizaje basado en juegos (ABJ), propicia la construcción de conocimiento mediante la implementación de diferentes tipos de juegos que ya existen"
T_SERIO = "la estrategia didáctica de juegos serios requiere de la creación de juegos originales para desarrollar un conocimiento o habilidad específica"

caso("C591", "Puntos, niveles y misiones",
     "En 7.° de una institución oficial de Yopal, la docente de Tecnología organiza la unidad de algoritmos como una «misión espacial». Cada guía de trabajo es un nivel; los grupos ganan puntos e insignias al resolver los ejercicios, asumen roles de piloto, ingeniero y bitácora, y una tabla muestra su avance. No usan ningún juego ni videojuego: las actividades son guías y ejercicios de la clase.")
item("caso", "Q717", "C591", "DIS-DIDAC", 3, "Distinguir gamificación, aprendizaje basado en juegos y juegos serios",
     "Según las Orientaciones Curriculares de Tecnología e Informática, la estrategia que aplica la docente es",
     [("A", "el aprendizaje basado en juegos, porque los estudiantes aprenden los algoritmos mientras compiten y se divierten.",
       "Es incorrecta. Es el distractor más cercano. Las Orientaciones definen el aprendizaje basado en juegos como la implementación de diferentes tipos de juegos que ya existen, y en el caso no se usa ningún juego, solo sus elementos en las guías."),
      ("B", "los juegos serios, porque la docente diseñó una experiencia propia para desarrollar el conocimiento de los algoritmos.",
       "Es incorrecta. Los juegos serios requieren la creación de juegos originales para desarrollar una habilidad específica, con etapas de diseño y prototipo. La docente no creó un juego: añadió puntos, niveles y roles a las actividades de la clase."),
      ("C", "la gamificación, porque usa elementos del juego como puntos, niveles y roles en las actividades de la clase.",
       "Es correcta. Las Orientaciones explican que en la gamificación no se utilizan directamente juegos, sino sus elementos, como puntos, roles y niveles de reto, para motivar la experiencia de aprendizaje y generar compromiso con las actividades de aula.")],
     "C",
     "Las Orientaciones Curriculares (2022) describen tres estrategias basadas en el juego. El aprendizaje basado en juegos utiliza diferentes tipos de juegos que ya existen para aplicar los conceptos. Los juegos serios requieren crear juegos originales para desarrollar un conocimiento o habilidad específica. La gamificación, en cambio, no utiliza directamente juegos, sino sus elementos, como puntos, roles y niveles de reto, para motivar y generar compromiso con las actividades de aula. La docente no usa ni crea un juego: incorpora puntos, insignias, niveles y roles a las guías y ejercicios. Por eso es gamificación. En la CNSC, la pregunta clave para distinguirlas es si hay un juego real o solo elementos de juego.",
     U_OC_JUEGO, "Gamificación = elementos de juego en actividades de clase. ABJ = juegos existentes. Juegos serios = crear un juego original.",
     [(OC, T_GAM, U_OC_JUEGO), (OC, T_ABJ, U_OC_JUEGO), (OC, T_SERIO, U_OC_JUEGO)])

U_G30_89N = "Guía 30 MEN, desempeños de 8.° a 9.°, Naturaleza y evolución de la tecnología"
T_INTER89 = "Identifico y analizo interacciones entre diferentes sistemas tecnológicos ( como la alimentación y la salud, el transporte y la comunicación)."

caso("C592", "La vía cerrada",
     "Durante el invierno, un derrumbe cerró por varios días la vía que comunica a Yopal con el interior del país. En las noticias se reportó que algunos productos escasearon en los supermercados, que subieron los precios de alimentos y que una droguería no recibió a tiempo ciertos medicamentos. La docente de Tecnología de 9.° quiere aprovechar el hecho para trabajar un desempeño de la Guía 30.")
item("caso", "Q718", "C592", "DIS-SIST", 2, "Analizar interacciones entre diferentes sistemas tecnológicos",
     "La actividad más coherente con el desempeño de la Guía 30 sobre interacciones entre sistemas tecnológicos es que los estudiantes",
     [("A", "describan los componentes del sistema de transporte por carretera, como vías, vehículos, peajes y señalización.",
       "Es incorrecta. Describir los componentes de un sistema es un desempeño válido, pero aquí se analiza un solo sistema. El desempeño pedido exige identificar y analizar las interacciones entre diferentes sistemas, como transporte, alimentación y salud."),
      ("B", "diseñen un prototipo de vehículo que pueda transitar por vías en mal estado durante la temporada de lluvias.",
       "Es incorrecta. Es una actividad de diseño y solución de problemas, útil en otro momento. No responde al desempeño planteado, porque no lleva a los estudiantes a analizar cómo la falla de un sistema afecta a otros sistemas tecnológicos."),
      ("C", "expliquen cómo el cierre del transporte por carretera afectó el abastecimiento de alimentos y de medicamentos.",
       "Es correcta. El desempeño pide identificar y analizar interacciones entre diferentes sistemas tecnológicos, como la alimentación y la salud, el transporte y la comunicación. Relacionar la falla del transporte con el abastecimiento de alimentos y medicamentos hace exactamente eso.")],
     "C",
     "La Guía 30 incluye para 8.° y 9.° el desempeño «Identifico y analizo interacciones entre diferentes sistemas tecnológicos (como la alimentación y la salud, el transporte y la comunicación)». El hecho del caso es ideal porque muestra que los sistemas tecnológicos no funcionan aislados: cuando falla el transporte por carretera, se afectan el abastecimiento de alimentos, sus precios y la llegada de medicamentos. Describir solo las partes del transporte se queda en un sistema, y diseñar un vehículo cambia el propósito hacia la solución de problemas. En la CNSC, cuando el desempeño habla de interacciones, la actividad correcta relaciona al menos dos sistemas y explica cómo uno afecta al otro.",
     U_G30_89N, "Interacciones entre sistemas: explicar cómo la falla de un sistema (transporte) afecta a otros (alimentación, salud).",
     [(G30, T_INTER89, U_G30_89N)])

U_G30_89S = "Guía 30 MEN (2008), Octavo a Noveno, Solución de problemas con tecnología"
T_FALLA89 = "Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones."

caso("C593", "El videobeam sin imagen",
     "En 8.° de una institución oficial de Yopal, el videobeam del aula enciende, pero no proyecta la imagen del portátil. La docente de Tecnología propone convertir la situación en una actividad. Un estudiante dice que el videobeam «se dañó» y hay que comprar otro; otra estudiante sugiere cambiar varias cosas a la vez para ganar tiempo; un tercero propone verificar las posibles causas una por una.")
item("caso", "Q719", "C593", "DIS-FALLAS", 3, "Detectar fallas mediante prueba y descarte",
     "La forma de trabajo más coherente con el desempeño de la Guía 30 para 8.° y 9.° es que los estudiantes",
     [("A", "cambien al mismo tiempo el cable, el portátil y la entrada del videobeam, para encontrar la solución más rápido.",
       "Es incorrecta. Puede que la imagen aparezca, pero cambiar varias cosas a la vez impide saber cuál era la falla. El proceso de prueba y descarte exige probar una variable a la vez para identificar la causa antes de proponer la solución."),
      ("B", "formulen las causas posibles y las prueben una por una, descartando cada una, antes de proponer una solución.",
       "Es correcta. El desempeño pide detectar fallas en sistemas tecnológicos sencillos mediante un proceso de prueba y descarte y proponer soluciones. Probar las causas una por una, como la entrada, el cable o la salida del portátil, permite descartar y llegar a la falla."),
      ("C", "consulten el manual del videobeam y lo envíen a un técnico, porque el diagnóstico de equipos no corresponde a la clase.",
       "Es incorrecta. Consultar el manual es útil como fuente, pero enviar el equipo a un técnico renuncia al propósito pedagógico. La Guía 30 espera que los estudiantes de 8.° y 9.° detecten fallas en sistemas sencillos y propongan soluciones.")],
     "B",
     "La Guía 30 incluye para 8.° y 9.°, en solución de problemas con tecnología, el desempeño «Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones». Prueba y descarte significa formular causas posibles y verificarlas una por una, de modo que cada prueba descarte o confirme una hipótesis. Cambiar todo a la vez puede resolver el problema, pero no permite saber cuál era la falla; enviar el equipo a un técnico renuncia al aprendizaje. El orden es detectar primero la falla y luego proponer la solución. En la CNSC, la palabra clave «prueba y descarte» se reconoce por un procedimiento sistemático de una variable a la vez.",
     U_G30_89S, "Prueba y descarte: una causa a la vez, descartar y solo después proponer la solución.",
     [(G30, T_FALLA89, U_G30_89S)])

U_1421_DEF = "Decreto 1421 de 2017, art. 2.3.3.5.1.4, definiciones"
T_DUA_AYU = "El diseño universal no excluirá las ayudas técnicas para grupos particulares de personas con discapacidad, cuando se necesiten."
T_AJ = "basadas en necesidades específicas de cada estudiante, que persisten a pesar de que se incorpore el Diseño Universal de los Aprendizajes"
T_DIAG = "su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles"

caso("C594", "La lupa de pantalla",
     "La docente de Tecnología de 10.° de una institución oficial de Yopal planeó su clase con Diseño Universal del Aprendizaje: presenta la información en video con subtítulos, en audio y en texto, y permite entregar los productos en distintos formatos. Andrés, estudiante con baja visión, sigue sin poder leer la interfaz del programa de hojas de cálculo. La docente de apoyo sugiere instalarle un magnificador de pantalla, y el coordinador responde que eso no hace falta porque la clase ya aplica el DUA.")
item("caso", "Q720", "C594", "PED-INCL", 3, "El DUA no excluye ayudas técnicas ni ajustes razonables individuales",
     "Según el Decreto 1421 de 2017, la posición correcta frente a la respuesta del coordinador es que",
     [("A", "el coordinador tiene razón, porque si la clase aplica el DUA ya es accesible para todos los estudiantes del grupo.",
       "Es incorrecta. Es el error del caso. El decreto define el DUA como diseño para todos en la mayor medida posible, pero aclara que no excluye las ayudas técnicas para grupos particulares cuando se necesiten, como el magnificador para Andrés."),
      ("B", "la docente de apoyo tiene razón, porque el DUA no excluye las ayudas técnicas cuando un estudiante las necesita.",
       "Es correcta. El Decreto 1421 dice que el diseño universal no excluirá las ayudas técnicas para grupos particulares de personas con discapacidad cuando se necesiten. Andrés tiene una necesidad que persiste a pesar del DUA, y el magnificador responde a ella."),
      ("C", "el magnificador solo procede si la familia presenta un diagnóstico médico que certifique la baja visión de Andrés.",
       "Es incorrecta. Agrega un requisito que la norma descarta. El decreto señala que los ajustes razonables no dependen de un diagnóstico médico, sino de las barreras que impiden el goce del derecho a la educación, y la barrera de Andrés es visible.")],
     "B",
     "El Decreto 1421 de 2017 define el Diseño Universal del Aprendizaje como el diseño de entornos, programas y currículos accesibles para todos en la mayor medida posible, y agrega que el diseño universal no excluirá las ayudas técnicas para grupos particulares de personas con discapacidad, cuando se necesiten. También define los ajustes razonables como apoyos basados en necesidades específicas de cada estudiante que persisten a pesar de que se incorpore el DUA. Andrés sigue sin poder leer la interfaz aunque la clase aplica el DUA: esa necesidad persistente justifica la ayuda técnica. En la CNSC, recuerde que el DUA y los ajustes razonables se complementan; el primero no reemplaza al segundo.",
     U_1421_DEF, "El DUA no reemplaza las ayudas técnicas ni los ajustes razonables cuando persiste una necesidad.",
     [(D1421, T_DUA_AYU, U_1421_DEF), (D1421, T_AJ, U_1421_DEF), (D1421, T_DIAG, U_1421_DEF)])

# Q719 y Q720 se redactaron pero se dejan fuera para mantener 20 ítems nuevos (pasaron la verificación ciega).
FUERA = {"Q719", "Q720"}
items = [i for i in items if i["id"] not in FUERA]
usados = {i.get("caso") for i in items}
casos = [c for c in casos if c["id"] in usados]

lote = {"id": "2026-12-16", "fecha": "2026-12-16", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-16.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems")
