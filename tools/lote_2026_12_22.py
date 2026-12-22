"""Lote 2026-12-22 (lecturas L195, L196, L197, L198, L199; ficha F65 sobre L197; DIS-COMP, DIS-DIDAC, NOR-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; L1620 = "ley_1620_2013"
G30 = "guia30_mineducacion_2008"; OC = "orientaciones_tecnologia_2022"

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


# ---------------- L195 · Ley 115 de 1994, arts. 139 a 142 ----------------
U139 = "Ley 115 de 1994, art. 139"; U141 = "Ley 115 de 1994, art. 141"; U141p = "Ley 115 de 1994, art. 141, parágrafo"
U142 = "Ley 115 de 1994, art. 142"; U140 = "Ley 115 de 1994, art. 140"
T139 = "En cada establecimiento educativo se promoverá por parte del Consejo Directivo la organización de asociaciones de padres de familia y de estudiantes vinculados a la respectiva institución educativa que dinamicen el proceso educativo institucional."
T141 = "Los establecimientos educativos que ofrezcan el servicio por niveles y grados, contarán con una biblioteca, infraestructura para el desarrollo de actividades artísticas y deportivas y un órgano de difusión de carácter académico."
T141p = "En el caso de municipios con una población igual o menor de veinte mil (20.000) habitantes, la obligación de contar con biblioteca y la infraestructura de que trata el presente artículo, podrá ser cumplida a través de convenios con la biblioteca municipal o con una institución sin ánimo de lucro que posea instalaciones apropiadas para el uso escolar, siempre y cuando estén ubicadas en la vecindad del establecimiento educativo."
T142v = "Los voceros de los estamentos constitutivos de la comunidad educativa, podrán presentar sugerencias para la toma de decisiones de carácter financiero, administrativo y técnico-pedagógico."
T142i = "Tanto en las instituciones educativas públicas como privadas, la comunidad educativa debe ser informada para permitir una participación seria y responsable en la dirección de las mismas."

caso("C685", "El club de programadores",
     "Un grupo de estudiantes de 10.° y 11.° de una institución oficial de Yopal quiere crear una asociación de estudiantes para organizar maratones de programación y tutorías entre pares. La docente de Tecnología los apoya y, en una reunión de área, un colega afirma que esa iniciativa no tiene respaldo institucional porque «las asociaciones las crea la secretaría de educación». Otra docente cree que la tarea es solo del personero estudiantil. Consultan la Ley General de Educación.")
item("caso", "Q811", "C685", "NOR-ORG", 2, "Promoción de asociaciones de padres y de estudiantes",
     "Según el artículo 139 de la Ley 115 de 1994, la organización de asociaciones de estudiantes en la institución",
     [("A", "la promueve el personero estudiantil, porque es quien representa a los estudiantes ante las directivas.",
       "Es incorrecta. El personero promueve los derechos y deberes de los estudiantes, pero el artículo 139 no le asigna la promoción de asociaciones. Esa tarea la señala la ley expresamente en cabeza del Consejo Directivo de cada establecimiento."),
      ("B", "la promueve el Consejo Directivo, para que esas asociaciones dinamicen el proceso educativo institucional.",
       "Es correcta. El artículo 139 dispone que en cada establecimiento el Consejo Directivo promoverá la organización de asociaciones de padres de familia y de estudiantes vinculados a la institución, que dinamicen el proceso educativo institucional, como el club que proponen."),
      ("C", "la promueve la secretaría de educación, porque solo ella puede reconocer organizaciones dentro del colegio.",
       "Es incorrecta. Es la postura del colega. El artículo 139 ubica la promoción de estas asociaciones dentro del propio establecimiento y la asigna al Consejo Directivo; no exige que la secretaría de educación las cree o las reconozca para que existan.")],
     "B",
     "El artículo 139 de la Ley 115 de 1994 regula las organizaciones en la institución educativa: en cada establecimiento, el Consejo Directivo promoverá la organización de asociaciones de padres de familia y de estudiantes vinculados a la institución, con el fin de que dinamicen el proceso educativo institucional. El club de programación de los estudiantes encaja en esa idea y tiene respaldo legal; la instancia llamada a promoverlo es el Consejo Directivo, no el personero ni la secretaría de educación. Para la docente de Tecnología, esta norma permite canalizar iniciativas estudiantiles del área por la vía institucional. En la CNSC, asocie «promover asociaciones de padres y estudiantes» con el Consejo Directivo.",
     U139, "Asociaciones de padres y de estudiantes: las promueve el Consejo Directivo de cada establecimiento.",
     [(L115, T139, U139)])

caso("C686", "Biblioteca por convenio",
     "Una compañera de la docente de Tecnología trabaja en una institución oficial de un municipio de Casanare con menos de veinte mil habitantes. La sede no tiene biblioteca propia y la rectora propone un convenio con la biblioteca municipal, ubicada a dos cuadras, para que los estudiantes la usen en horario escolar y consulten allí los recursos digitales. Un docente se opone: dice que la ley obliga a que cada colegio tenga su propia biblioteca dentro de la sede, sin excepción.")
item("caso", "Q812", "C686", "NOR-SERV", 3, "Cumplimiento de la obligación de biblioteca en municipios pequeños",
     "Según el artículo 141 de la Ley 115 de 1994, frente a la propuesta de la rectora",
     [("A", "no procede, porque todo establecimiento que ofrezca niveles y grados debe contar con biblioteca en su sede.",
       "Es incorrecta. Es una verdad a medias: el artículo 141 sí exige biblioteca a los establecimientos que ofrecen niveles y grados, pero su parágrafo permite que en municipios de hasta veinte mil habitantes la obligación se cumpla mediante convenios."),
      ("B", "procede solo si el convenio es con una institución sin ánimo de lucro, porque la biblioteca municipal no aplica.",
       "Es incorrecta. Invierte la norma. El parágrafo del artículo 141 menciona expresamente los convenios con la biblioteca municipal, además de los convenios con instituciones sin ánimo de lucro que tengan instalaciones apropiadas para el uso escolar."),
      ("C", "procede, porque en municipios pequeños puede cumplirse con un convenio con la biblioteca municipal cercana.",
       "Es correcta. El parágrafo del artículo 141 permite que, en municipios con población igual o menor de veinte mil habitantes, la obligación de biblioteca se cumpla con convenios con la biblioteca municipal, siempre que esté en la vecindad del establecimiento, como en el caso.")],
     "C",
     "El artículo 141 de la Ley 115 de 1994 dispone que los establecimientos que ofrezcan el servicio por niveles y grados contarán con una biblioteca, infraestructura para actividades artísticas y deportivas y un órgano de difusión académico. Su parágrafo establece una alternativa: en municipios con una población igual o menor de veinte mil habitantes, la obligación de biblioteca e infraestructura puede cumplirse mediante convenios con la biblioteca municipal o con una institución sin ánimo de lucro con instalaciones apropiadas, siempre que estén en la vecindad del establecimiento. El caso reúne las dos condiciones: municipio pequeño y biblioteca cercana. En la CNSC, revise si la regla general tiene un parágrafo con excepciones.",
     U141p, "Municipios de hasta 20.000 habitantes: la biblioteca puede garantizarse por convenio con la biblioteca municipal vecina.",
     [(L115, T141p, U141p), (L115, T141, U141)])

caso("C687", "Las sugerencias del presupuesto",
     "En una institución oficial de Yopal, la vocera de los padres de familia y el vocero de los estudiantes quieren presentar al gobierno escolar una propuesta para destinar parte de los recursos a renovar los computadores de la sala de Tecnología. Un directivo les responde que los estamentos solo pueden opinar sobre actividades culturales y deportivas, y que las decisiones financieras «no se comparten». La docente de Tecnología revisa la Ley General de Educación.")
item("caso", "Q813", "C687", "NOR-ORG", 3, "Participación de los estamentos en las decisiones del gobierno escolar",
     "Según el artículo 142 de la Ley 115 de 1994, los voceros de los estamentos de la comunidad educativa",
     [("A", "pueden presentar sugerencias para decisiones financieras, administrativas y técnico-pedagógicas.",
       "Es correcta. El artículo 142 dispone que los voceros de los estamentos constitutivos de la comunidad educativa podrán presentar sugerencias para la toma de decisiones de carácter financiero, administrativo y técnico-pedagógico, de modo que la propuesta sí puede presentarse."),
      ("B", "pueden presentar iniciativas solo sobre actividades sociales, deportivas, culturales y comunitarias.",
       "Es incorrecta. Es lo que sostiene el directivo. El artículo 142 menciona esas actividades entre las iniciativas que considera el gobierno escolar, pero además permite que los voceros presenten sugerencias en decisiones financieras, administrativas y técnico-pedagógicas."),
      ("C", "pueden decidir sobre el presupuesto de la institución, porque forman parte del gobierno escolar.",
       "Es incorrecta. Va más allá de la norma. El artículo 142 reconoce a los voceros la posibilidad de presentar sugerencias para la toma de decisiones, no la de adoptarlas directamente; la decisión sigue en manos de los órganos del gobierno escolar.")],
     "A",
     "El artículo 142 de la Ley 115 de 1994 conforma el gobierno escolar de los establecimientos del Estado con el rector, el Consejo Directivo y el Consejo Académico, y dispone que en él se consideren las iniciativas de estudiantes, educadores, administradores y padres en aspectos como el reglamento y las actividades sociales, deportivas y culturales. Además, establece que los voceros de los estamentos podrán presentar sugerencias para la toma de decisiones de carácter financiero, administrativo y técnico-pedagógico, y que la comunidad educativa debe ser informada para una participación seria y responsable. Sugerir no es decidir. En la CNSC, distinga el verbo de la norma: los voceros sugieren; los órganos del gobierno escolar deciden.",
     U142, "Voceros de los estamentos: pueden sugerir en decisiones financieras, administrativas y técnico-pedagógicas.",
     [(L115, T142v, U142), (L115, T142i, U142)])

# ---------------- L196 · Ley 1098 de 2006, arts. 76 a 81 ----------------
U76 = "Ley 1098 de 2006, art. 76"; U77 = "Ley 1098 de 2006, art. 77"; U79 = "Ley 1098 de 2006, art. 79"; U80 = "Ley 1098 de 2006, art. 80"
T76a = "todo adoptado tiene derecho a conocer su origen y el carácter de su vínculo familiar."
T76b = "Los padres juzgarán el momento y las condiciones en que no resulte desfavorable para el niño, niña o adolescente conocer dicha información."
T77a = "Créase el sistema de información de restablecimiento de derechos a cargo del Instituto Colombiano de Bienestar Familiar que tiene como finalidad llevar el registro de los niños, las niñas y los adolescentes cuyos derechos se denuncian como amenazados o vulnerados."
T77b = "Dicho registro incluirá la medida de restablecimiento adoptada, el funcionario que adelantó la actuación y el término de duración del proceso."
T79a = "Son dependencias del Instituto Colombiano de Bienestar Familiar de naturaleza multidisciplinaria, encargadas de prevenir, garantizar y restablecer los derechos de los niños, niñas y adolescentes."
T79b = "Las Defensorías de Familia contarán con equipos técnicos interdisciplinarios integrados, por lo menos, por un psicólogo, un trabajador social y un nutricionista. Los conceptos emitidos por cualquiera de los integrantes del equipo técnico tendrán el carácter de dictamen pericial."
T80a = "Ser abogado en ejercicio y con tarjeta profesional vigente."
T80b = "No tener antecedentes penales ni disciplinarios."

caso("C688", "El árbol genealógico digital",
     "En 5.° de una institución oficial de Yopal, la docente de Tecnología propone construir un árbol genealógico con una herramienta digital. La madre de Valentina, adoptada cuando era bebé, se acerca preocupada: aún no le han contado a la niña que es adoptada y temen que la actividad la exponga. Una compañera de la docente opina que el colegio debería explicarle a Valentina su origen «porque es su derecho».")
item("caso", "Q814", "C688", "NOR-DERECHOS", 3, "Derecho del adoptado a conocer su origen",
     "Según el artículo 76 de la Ley 1098 de 2006, sobre el momento en que Valentina conozca que es adoptada",
     [("A", "lo decide la docente, porque el derecho de la niña a conocer su origen prevalece sobre la familia.",
       "Es incorrecta. Parte de una verdad, pues todo adoptado tiene derecho a conocer su origen, pero el artículo 76 no traslada esa decisión al colegio: dispone que son los padres quienes juzgarán el momento y las condiciones para que conozca la información."),
      ("B", "lo deciden sus padres, que juzgan el momento y las condiciones en que no le resulte desfavorable.",
       "Es correcta. El artículo 76 reconoce que todo adoptado tiene derecho a conocer su origen y el carácter de su vínculo familiar, y dispone que los padres juzgarán el momento y las condiciones en que no resulte desfavorable para la niña conocer esa información."),
      ("C", "lo decide el defensor de familia, que fija el momento en que la niña debe ser informada de su origen.",
       "Es incorrecta. El defensor de familia interviene en el proceso de adopción, pero el artículo 76 no le asigna la decisión sobre cuándo informar al adoptado. La norma deja ese juicio a los padres, atendiendo a que no resulte desfavorable para la niña.")],
     "B",
     "El artículo 76 de la Ley 1098 de 2006 dispone que todo adoptado tiene derecho a conocer su origen y el carácter de su vínculo familiar, y agrega que los padres juzgarán el momento y las condiciones en que no resulte desfavorable para el niño, niña o adolescente conocer esa información. Por eso, la docente no debe revelar nada; lo pertinente es respetar la decisión de la familia y ajustar la actividad, por ejemplo, permitiendo árboles de familia con las personas que cada estudiante elija. El derecho existe, pero la ley define quién valora el momento. En la CNSC, cuando un derecho del niño se combina con una regla sobre quién decide, aplique las dos partes de la norma.",
     U76, "Adoptado: tiene derecho a conocer su origen; los padres juzgan el momento y las condiciones.",
     [(L1098, T76b, U76), (L1098, T76a, U76)])

caso("C689", "La base de datos del registro",
     "En 11.°, la docente de Tecnología propone diseñar el modelo de una base de datos inspirado en el sistema de información de restablecimiento de derechos que crea el Código de la Infancia y la Adolescencia. Antes de definir las tablas, los estudiantes deben identificar qué entidad lo tiene a cargo y qué datos debe incluir el registro según la ley. Un equipo propone campos como el colegio y el promedio académico del niño.")
item("caso", "Q815", "C689", "NOR-DERECHOS", 2, "Sistema de información de restablecimiento de derechos",
     "Según el artículo 77 de la Ley 1098 de 2006, el registro del sistema, a cargo del ICBF, debe incluir",
     [("A", "la institución educativa del niño, su promedio académico y el nombre de quien hizo la denuncia.",
       "Es incorrecta. Es la propuesta del equipo. El artículo 77 no menciona la institución educativa, el promedio ni el denunciante; ordena registrar la medida de restablecimiento adoptada, el funcionario que adelantó la actuación y el término de duración del proceso."),
      ("B", "la medida de restablecimiento adoptada, el funcionario que actuó y el término de duración del proceso.",
       "Es correcta. El artículo 77 crea el sistema de información a cargo del ICBF y dispone que el registro incluirá la medida de restablecimiento adoptada, el funcionario que adelantó la actuación y el término de duración del proceso; esos son los campos exigidos."),
      ("C", "el tipo de vulneración denunciada, la dirección de la familia y la fecha de ingreso del niño al colegio.",
       "Es incorrecta. Aunque el sistema registra a niños cuyos derechos se denuncian como amenazados o vulnerados, el artículo 77 no exige la dirección de la familia ni la fecha de ingreso al colegio: exige medida adoptada, funcionario y término del proceso.")],
     "B",
     "El artículo 77 de la Ley 1098 de 2006 crea el sistema de información de restablecimiento de derechos a cargo del ICBF. Su finalidad es llevar el registro de los niños, niñas y adolescentes cuyos derechos se denuncian como amenazados o vulnerados, y el registro incluirá la medida de restablecimiento adoptada, el funcionario que adelantó la actuación y el término de duración del proceso. Además, el sistema tiene un registro especial para el programa de adopción. Para el diseño de la base de datos, esos tres datos son los campos que la ley exige. La actividad integra la norma con el modelado de datos. En la CNSC, memorice qué entidad administra el sistema y qué datos registra.",
     U77, "Sistema de restablecimiento de derechos (ICBF): registra medida adoptada, funcionario y término del proceso.",
     [(L1098, T77b, U77), (L1098, T77a, U77)])

caso("C690", "El concepto de la nutricionista",
     "La docente de Tecnología de Yopal participa en un comité donde se analiza el caso de un estudiante cuyos derechos se denunciaron como vulnerados. En la Defensoría de Familia, la nutricionista del equipo técnico emitió un concepto sobre el estado del niño. Un asistente afirma que ese concepto es solo una opinión informal, porque únicamente vale lo que diga el psicólogo; otro cree que la nutricionista ni siquiera forma parte de ese equipo.")
item("caso", "Q816", "C690", "NOR-DERECHOS", 3, "Equipo técnico interdisciplinario de las Defensorías de Familia",
     "Según el artículo 79 de la Ley 1098 de 2006, el concepto emitido por la nutricionista",
     [("A", "tiene carácter de dictamen pericial, porque lo emite una integrante del equipo técnico interdisciplinario.",
       "Es correcta. El artículo 79 dispone que las Defensorías cuentan con equipos integrados, por lo menos, por un psicólogo, un trabajador social y un nutricionista, y que los conceptos de cualquiera de sus integrantes tendrán el carácter de dictamen pericial."),
      ("B", "es una opinión informal, porque en el equipo técnico solo el concepto del psicólogo es dictamen pericial.",
       "Es incorrecta. Es la postura del primer asistente. El artículo 79 no privilegia al psicólogo: establece que los conceptos emitidos por cualquiera de los integrantes del equipo técnico tendrán el carácter de dictamen pericial, incluido el de la nutricionista."),
      ("C", "no es válido, porque el equipo técnico se integra únicamente por un psicólogo y un trabajador social.",
       "Es incorrecta. Omite a una integrante que la ley nombra. El artículo 79 dispone que los equipos técnicos interdisciplinarios se integran, por lo menos, por un psicólogo, un trabajador social y un nutricionista; por eso, el concepto de ella sí es válido.")],
     "A",
     "El artículo 79 de la Ley 1098 de 2006 define las Defensorías de Familia como dependencias del ICBF de naturaleza multidisciplinaria, encargadas de prevenir, garantizar y restablecer los derechos de los niños, niñas y adolescentes. Dispone que cuentan con equipos técnicos interdisciplinarios integrados, por lo menos, por un psicólogo, un trabajador social y un nutricionista, y que los conceptos emitidos por cualquiera de los integrantes del equipo tendrán el carácter de dictamen pericial. Por eso, el concepto de la nutricionista no es una opinión informal. El caso combina dos datos de la norma: la composición mínima del equipo y el valor de sus conceptos. En la CNSC, fíjese en expresiones como «cualquiera de los integrantes».",
     U79, "Defensorías de Familia: psicólogo, trabajador social y nutricionista; sus conceptos son dictamen pericial.",
     [(L1098, T79b, U79), (L1098, T79a, U79)])

caso("C691", "¿Puede ser defensora?",
     "En una charla de orientación profesional para 11.°, que la docente de Tecnología apoya con una herramienta de búsqueda de perfiles, una estudiante dice que quiere ser defensora de familia. Pregunta si le bastaría con estudiar Psicología y hacer una maestría en Familia, porque «lo importante es saber de niños». La docente consulta con el grupo las calidades que exige el Código de la Infancia y la Adolescencia.")
item("caso", "Q817", "C691", "NOR-DERECHOS", 2, "Calidades para ser defensor de familia",
     "Según el artículo 80 de la Ley 1098 de 2006, para ser defensor de familia se requiere, entre otras calidades,",
     [("A", "ser psicólogo o trabajador social con posgrado en Familia y experiencia en protección infantil.",
       "Es incorrecta. Es la idea de la estudiante. Psicólogos y trabajadores sociales integran los equipos técnicos de las Defensorías, pero el artículo 80 exige para el cargo de defensor ser abogado en ejercicio y con tarjeta profesional vigente."),
      ("B", "ser abogado en ejercicio, con tarjeta profesional vigente y sin antecedentes penales ni disciplinarios.",
       "Es correcta. El artículo 80 señala como calidades ser abogado en ejercicio y con tarjeta profesional vigente, no tener antecedentes penales ni disciplinarios y acreditar un título de posgrado en las áreas que la misma norma enumera."),
      ("C", "ser profesional de cualquier disciplina con posgrado en Derechos Humanos y sin antecedentes penales.",
       "Es incorrecta. Es una verdad a medias: el posgrado en Derechos Humanos y la ausencia de antecedentes figuran en el artículo 80, pero la norma no admite cualquier profesión, porque exige primero ser abogado en ejercicio y con tarjeta profesional vigente.")],
     "B",
     "El artículo 80 de la Ley 1098 de 2006 fija las calidades para ser defensor de familia: ser abogado en ejercicio y con tarjeta profesional vigente; no tener antecedentes penales ni disciplinarios; y acreditar título de posgrado en Derecho de Familia, Derecho Civil, Derecho Administrativo, Derecho Constitucional, Derecho Procesal, Derechos Humanos o en Ciencias Sociales, siempre que en este último caso el estudio de la familia sea un componente curricular. Por eso, una psicóloga con maestría no cumple el primer requisito. Los profesionales de psicología, trabajo social y nutrición integran el equipo técnico, no el cargo de defensor. En la CNSC, distinga el cargo del equipo que lo apoya.",
     U80, "Defensor de familia: abogado en ejercicio con tarjeta vigente, sin antecedentes y con posgrado en áreas afines.",
     [(L1098, T80a, U80), (L1098, T80b, U80)])

# ---------------- L197 · Ley 115 de 1994, arts. 143 y 144 ----------------
U143 = "Ley 115 de 1994, art. 143"; U144 = "Ley 115 de 1994, art. 144"
T143d = "Un representante de los estudiantes que debe estar cursando el último grado de educación que ofrezca la institución;"
T143a = "En cada establecimiento educativo del Estado existirá un Consejo Directivo integrado por:"
T143b = "Dos representantes de los docentes de la institución;"
T143e = "Un representante de los ex alumnos de la institución, y"
T143f = "Un representante de los sectores productivos del área de influencia del sector productivo."
T144l = "Establecer el procedimiento para el uso de las instalaciones en actividades educativas, culturales, recreativas, deportivas y sociales de la respectiva comunidad educativa;"
T144f = "Aprobar el plan anual de actualización del personal de la institución presentado por el rector,"
T144n = "Aprobar el presupuesto de ingresos y gastos de los recursos propios y la forma de recolectarlos"

caso("C692", "Elecciones al consejo directivo",
     "Una institución oficial de Yopal ofrece educación hasta el grado 11.°. En la jornada democrática, la docente de Tecnología organiza el voto electrónico. Para el cargo de representante de los estudiantes al Consejo Directivo se inscriben Mateo, de 9.°, muy reconocido por liderar el club de robótica, y Laura, de 11.°. Un docente sugiere aceptar a Mateo porque así el representante «alcanzaría a cumplir dos períodos antes de graduarse».")
item("caso", "Q818", "C692", "NOR-ORG", 2, "Requisito del representante de los estudiantes al Consejo Directivo",
     "Según el artículo 143 de la Ley 115 de 1994, sobre la candidatura de Mateo",
     [("A", "es válida, porque cualquier estudiante elegido por sus compañeros puede representarlos en el Consejo Directivo.",
       "Es incorrecta. La elección democrática es necesaria, pero el artículo 143 agrega un requisito para el representante de los estudiantes: debe estar cursando el último grado de educación que ofrezca la institución, que en este caso es 11.°."),
      ("B", "es válida, porque su liderazgo en robótica y el tiempo que le queda favorecen la continuidad del consejo.",
       "Es incorrecta. Recoge el argumento del docente. El liderazgo y la continuidad pueden ser deseables, pero el artículo 143 exige que el representante de los estudiantes esté cursando el último grado que ofrezca la institución, y Mateo cursa 9.°."),
      ("C", "no es válida, porque el representante debe estar cursando el último grado que ofrezca la institución.",
       "Es correcta. El artículo 143 dispone que el Consejo Directivo de los establecimientos del Estado incluye un representante de los estudiantes que debe estar cursando el último grado de educación que ofrezca la institución; aquí ese grado es 11.°, no 9.°.")],
     "C",
     "El artículo 143 de la Ley 115 de 1994 dispone que en cada establecimiento educativo del Estado existirá un Consejo Directivo integrado por el rector, dos representantes de los docentes, dos de los padres de familia, un representante de los estudiantes, uno de los ex alumnos y uno de los sectores productivos. Para el representante estudiantil fija un requisito: debe estar cursando el último grado de educación que ofrezca la institución. Como el colegio llega hasta 11.°, Mateo, de 9.°, no puede ocupar ese cargo, por más méritos que tenga. Laura sí cumple el requisito. En la CNSC, separe las cualidades deseables de un candidato de los requisitos que la norma exige.",
     U143, "Representante estudiantil al Consejo Directivo: debe cursar el último grado que ofrezca la institución.",
     [(L115, T143d, U143), (L115, T143a, U143)])

caso("C693", "La sala de sistemas los sábados",
     "La junta de acción comunal del barrio solicita a una institución oficial de Yopal usar la sala de sistemas los sábados para ofrecer cursos básicos de informática a adultos mayores. La docente de Tecnología, responsable de la sala, apoya la idea, pero no sabe qué instancia del gobierno escolar debe fijar las reglas generales para que la comunidad use las instalaciones. El coordinador opina que basta con un acuerdo verbal entre ella y la junta.")
item("caso", "Q819", "C693", "NOR-ORG", 3, "Procedimiento para el uso de las instalaciones por la comunidad",
     "Según el artículo 144 de la Ley 115 de 1994, establecer el procedimiento para el uso de las instalaciones le corresponde",
     [("A", "al Consejo Directivo, que fija el procedimiento de uso de las instalaciones en actividades de la comunidad.",
       "Es correcta. Entre las funciones del Consejo Directivo, el artículo 144 incluye establecer el procedimiento para el uso de las instalaciones en actividades educativas, culturales, recreativas, deportivas y sociales de la respectiva comunidad educativa, como los cursos propuestos."),
      ("B", "al Consejo Académico, porque los cursos de informática son una actividad pedagógica del área de Tecnología.",
       "Es incorrecta. El Consejo Académico participa en el currículo y el plan de estudios, pero el artículo 144 asigna al Consejo Directivo establecer el procedimiento para el uso de las instalaciones, incluso cuando la actividad tiene un propósito educativo."),
      ("C", "a la docente responsable de la sala, que puede pactar directamente con la junta las condiciones de uso.",
       "Es incorrecta. Es la idea del coordinador. La docente puede apoyar la iniciativa y cuidar los equipos, pero el artículo 144 asigna al Consejo Directivo establecer el procedimiento para el uso de las instalaciones; un acuerdo verbal no lo reemplaza.")],
     "A",
     "El artículo 144 de la Ley 115 de 1994 enumera las funciones del Consejo Directivo. Entre ellas está establecer el procedimiento para el uso de las instalaciones en actividades educativas, culturales, recreativas, deportivas y sociales de la respectiva comunidad educativa. Por eso, la solicitud de la junta de acción comunal debe enmarcarse en el procedimiento que fije ese órgano, y no en un acuerdo verbal con la docente. El Consejo Académico, en cambio, se ocupa del currículo, el plan de estudios y la evaluación institucional. El caso tiene un distractor atractivo porque la actividad es educativa. En la CNSC, identifique la función exacta: el uso de las instalaciones es asunto del Consejo Directivo.",
     U144, "Uso de las instalaciones por la comunidad: el procedimiento lo establece el Consejo Directivo.",
     [(L115, T144l, U144)])

ficha = {
    "id": "F65", "familia": "NOR-ORG",
    "titulo": "El Consejo Directivo: quiénes lo integran y qué aprueba (Ley 115, arts. 143 y 144)",
    "lectura": "El artículo 143 de la Ley General de Educación dispone que en cada establecimiento educativo del Estado existirá un Consejo Directivo. Lo integran el rector, quien lo convoca y preside; dos representantes de los docentes; dos representantes de los padres de familia; un representante de los estudiantes que debe estar cursando el último grado que ofrezca la institución; un representante de los ex alumnos, y un representante de los sectores productivos del área de influencia. El Gobierno Nacional reglamenta la elección y el período. El artículo 144 enumera sus funciones: tomar las decisiones que afecten el funcionamiento de la institución y que no sean competencia de otra autoridad, adoptar el reglamento, fijar criterios para asignar cupos, participar en la planeación y evaluación del PEI, establecer estímulos y sanciones para el desempeño del alumno, aprobar el plan anual de actualización del personal presentado por el rector y aprobar el presupuesto de ingresos y gastos de los recursos propios, entre otras.",
    "puntos": [
        "Integración: rector, 2 docentes, 2 padres, 1 estudiante del último grado, 1 ex alumno y 1 del sector productivo.",
        "El rector convoca y preside el Consejo Directivo.",
        "Aprueba el plan anual de actualización del personal que le presenta el rector.",
        "Aprueba el presupuesto de ingresos y gastos de los recursos propios y la forma de recolectarlos."
    ],
    "citas": [
        {"doc": L115, "texto": T143e, "ubicacion": U143},
        {"doc": L115, "texto": T143f, "ubicacion": U143},
        {"doc": L115, "texto": T144f, "ubicacion": U144},
        {"doc": L115, "texto": T144n, "ubicacion": U144}
    ]
}

item("conocimiento", "K129", "F65", "NOR-ORG", 1, "Integrantes externos del Consejo Directivo",
     "Según el artículo 143 de la Ley 115 de 1994, además de los representantes de docentes, padres y estudiantes, el Consejo Directivo incluye",
     [("A", "un representante del concejo municipal y uno de la secretaría de educación.",
       "Es incorrecta. El artículo 143 no incluye autoridades territoriales en el Consejo Directivo. Además del rector y de los representantes de docentes, padres y estudiantes, la norma nombra un representante de los ex alumnos y uno de los sectores productivos."),
      ("B", "un representante del personero estudiantil y uno de la asociación de padres.",
       "Es incorrecta. El artículo 143 no menciona al personero ni a la asociación de padres como integrantes del Consejo Directivo. Los integrantes adicionales que nombra son un representante de los ex alumnos y uno de los sectores productivos del área de influencia."),
      ("C", "un representante de los ex alumnos y uno de los sectores productivos.",
       "Es correcta. El artículo 143 dispone que el Consejo Directivo de los establecimientos del Estado incluye un representante de los ex alumnos de la institución y un representante de los sectores productivos del área de influencia, además de los demás estamentos.")],
     "C",
     "El artículo 143 de la Ley 115 de 1994 fija la integración del Consejo Directivo de los establecimientos educativos del Estado: el rector, quien lo convoca y preside; dos representantes de los docentes; dos representantes de los padres de familia; un representante de los estudiantes que curse el último grado ofrecido; un representante de los ex alumnos, y un representante de los sectores productivos del área de influencia. Estos dos últimos conectan a la institución con su historia y con su entorno económico, algo útil para proyectos del área de Tecnología con empresas locales. En la CNSC, recuerde los seis estamentos y cuántos representantes tiene cada uno.",
     U143, "Consejo Directivo: también lo integran un ex alumno y un representante de los sectores productivos.",
     [(L115, T143e, U143), (L115, T143f, U143)])

item("conocimiento", "K130", "F65", "NOR-ORG", 2, "Aprobación del plan anual de actualización del personal",
     "Según el artículo 144 de la Ley 115 de 1994, el plan anual de actualización del personal de la institución",
     [("A", "lo elabora el Consejo Académico y lo aprueba la secretaría de educación.",
       "Es incorrecta. El artículo 144 no asigna esta función al Consejo Académico ni a la secretaría de educación. Dispone que el Consejo Directivo aprueba el plan anual de actualización del personal que le presenta el rector de la institución."),
      ("B", "lo presenta el rector y lo aprueba el Consejo Directivo de la institución.",
       "Es correcta. El artículo 144 incluye entre las funciones del Consejo Directivo aprobar el plan anual de actualización del personal de la institución presentado por el rector; así quedan claros quién presenta y quién aprueba."),
      ("C", "lo presentan los docentes y lo aprueba el rector como presidente del consejo.",
       "Es incorrecta. Invierte los papeles. Según el artículo 144, el rector no aprueba el plan: lo presenta, y la aprobación corresponde al Consejo Directivo como órgano colegiado, aunque el rector lo convoque y lo presida.")],
     "B",
     "El artículo 144 de la Ley 115 de 1994 enumera las funciones del Consejo Directivo. Una de ellas es aprobar el plan anual de actualización del personal de la institución presentado por el rector. La norma distingue dos actuaciones: el rector presenta y el Consejo Directivo aprueba. Ese mismo artículo asigna al Consejo Directivo aprobar el presupuesto de ingresos y gastos de los recursos propios. Para una docente de Tecnología, este plan es la vía institucional para proponer formación del equipo en temas como programación o ciudadanía digital. En la CNSC, cuando la pregunta trate de una aprobación, verifique quién propone y quién decide según la norma.",
     U144, "Plan anual de actualización del personal: lo presenta el rector y lo aprueba el Consejo Directivo.",
     [(L115, T144f, U144)])

# ---------------- L198 · Ley 115 de 1994, art. 148 ----------------
U148 = "Ley 115 de 1994, art. 148, num. 1"; U148b = "Ley 115 de 1994, art. 148, num. 2"
T148a = "Diseñar los lineamientos generales de los procesos curriculares;"
T148b = "Fijar los criterios para evaluar el rendimiento escolar de los educandos y para su promoción a niveles superiores, y"
T148c = "Fomentar las innovaciones curriculares y pedagógicas;"

caso("C694", "¿Quién da los lineamientos?",
     "En una reunión del área de Tecnología de una institución oficial de Yopal se revisa el plan de área. Un docente afirma que la secretaría de educación municipal es la encargada de diseñar los lineamientos generales de los procesos curriculares para todo el país. Otra docente cree que cada consejo académico los diseña por su cuenta. La docente nueva propone revisar el artículo de la Ley General de Educación sobre las funciones del Ministerio de Educación Nacional.")
item("caso", "Q820", "C694", "NOR-SERV", 2, "Funciones de política y planeación del Ministerio de Educación Nacional",
     "Según el artículo 148 de la Ley 115 de 1994, diseñar los lineamientos generales de los procesos curriculares es función",
     [("A", "del Ministerio de Educación Nacional, dentro de sus funciones de política y planeación.",
       "Es correcta. El numeral 1 del artículo 148 asigna al Ministerio de Educación Nacional, entre sus funciones de política y planeación, diseñar los lineamientos generales de los procesos curriculares, que luego orientan los planes de área de las instituciones."),
      ("B", "de la secretaría de educación, dentro de sus funciones de inspección y vigilancia local.",
       "Es incorrecta. Es la postura del primer docente. Las secretarías coordinan la ejecución de planes en su territorio, pero el artículo 148 asigna el diseño de los lineamientos generales de los procesos curriculares al Ministerio de Educación Nacional."),
      ("C", "del consejo académico, dentro de sus funciones de estudio y ajuste del currículo.",
       "Es incorrecta. El consejo académico estudia y ajusta el currículo de su institución, según el artículo 145, pero los lineamientos generales de los procesos curriculares los diseña el Ministerio de Educación Nacional, según el artículo 148.")],
     "A",
     "El artículo 148 de la Ley 115 de 1994 organiza las funciones del Ministerio de Educación Nacional en cuatro grupos: de política y planeación, de inspección y vigilancia, de administración y normativas. Entre las de política y planeación están diseñar los lineamientos generales de los procesos curriculares y fomentar las innovaciones curriculares y pedagógicas. Entre las de inspección y vigilancia, fijar los criterios para evaluar el rendimiento escolar y la promoción. El consejo académico, por su parte, estudia y ajusta el currículo de la institución dentro de esos lineamientos. Las Orientaciones Curriculares de Tecnología son un ejemplo de este trabajo del Ministerio. En la CNSC, distinga el nivel nacional del institucional.",
     U148, "Lineamientos generales de los procesos curriculares: los diseña el Ministerio de Educación Nacional.",
     [(L115, T148a, U148), (L115, T148c, U148), (L115, T148b, U148b)])

# ---------------- L199 · Ley 1098 de 2006, art. 82 ----------------
U82 = "Ley 1098 de 2006, art. 82"
T82_7 = "Conceder permiso para salir del país a los niños, las niñas y los adolescentes, cuando no sea necesaria la intervención del juez."
T82_5 = "Dictar las medidas de restablecimiento de los derechos para los niños y las niñas menores de catorce (14) años que cometan delitos."
T82_6 = "Asumir la asistencia y protección del adolescente responsable de haber infringido la ley penal ante el juez penal para adolescentes."
T82_13 = "Fijar cuota provisional de alimentos, siempre que no se logre conciliación."
T82_8 = "Promover la conciliación extrajudicial en los asuntos relacionados con derechos y obligaciones entre cónyuges, compañeros permanentes, padres e hijos, miembros de la familia o personas responsables del cuidado del niño, niña o adolescente."
T82_16 = "Formular denuncia penal cuando advierta que el niño, niña o adolescente ha sido víctima de un delito."
T82_1 = "Adelantar de oficio, las actuaciones necesarias para prevenir, proteger, garantizar y restablecer los derechos de los niños, las niñas, los adolescentes y las adolescentes cuando tenga información sobre su vulneración o amenaza."

caso("C695", "La competencia de robótica",
     "Sofía, estudiante de 10.° de una institución oficial de Yopal, fue seleccionada para representar al país en una competencia internacional de robótica que acompaña la docente de Tecnología. Para viajar necesita un permiso de salida del país. Según la familia, no es un caso que requiera intervención del juez. El rector cree que él puede firmar el permiso porque el viaje es una actividad académica del colegio; un padre de familia dice que eso solo lo tramita la Registraduría.")
item("caso", "Q821", "C695", "NOR-DERECHOS", 2, "Permiso de salida del país de niños y adolescentes",
     "Según el artículo 82 de la Ley 1098 de 2006, cuando no sea necesaria la intervención del juez, el permiso de salida del país puede concederlo",
     [("A", "el rector de la institución, porque el viaje corresponde a una actividad académica del colegio.",
       "Es incorrecta. Es la postura del rector. El carácter académico del viaje no le da competencia: el artículo 82 asigna al defensor de familia conceder permiso para salir del país a los niños y adolescentes cuando no sea necesaria la intervención del juez."),
      ("B", "el registrador del estado civil, porque es quien expide los documentos de identidad del menor.",
       "Es incorrecta. Es la idea del padre de familia. El artículo 82 menciona la Dirección Nacional de Registro Civil para otras actuaciones, pero la función de conceder permiso para salir del país la asigna al defensor de familia."),
      ("C", "el defensor de familia, dentro de las funciones que le asigna el Código de la Infancia y la Adolescencia.",
       "Es correcta. El numeral 7 del artículo 82 dispone que corresponde al defensor de familia conceder permiso para salir del país a los niños, las niñas y los adolescentes, cuando no sea necesaria la intervención del juez, como en el caso de Sofía.")],
     "C",
     "El artículo 82 de la Ley 1098 de 2006 enumera las funciones del defensor de familia. Su numeral 7 le asigna conceder permiso para salir del país a los niños, las niñas y los adolescentes, cuando no sea necesaria la intervención del juez. En el caso de Sofía, la familia indica que no se requiere juez, por lo que el trámite corresponde al defensor de familia, no al rector ni a la Registraduría. La docente que acompaña el viaje debe orientar a la familia hacia la autoridad competente con tiempo suficiente. El detalle condicional es clave: si se necesita intervención judicial, decide el juez. En la CNSC, ubique cada trámite en la autoridad que la ley nombra.",
     U82, "Permiso para salir del país sin necesidad de juez: lo concede el defensor de familia.",
     [(L1098, T82_7, U82)])

caso("C696", "La tableta perdida",
     "En una institución oficial de Yopal desaparece una tableta de la sala de Tecnología. Tras activar la ruta institucional, se establece que la tomó Andrés, un estudiante de 6.° de 11 años, y el caso se conoce como un posible delito. En el comité, un docente afirma que Andrés debe ser remitido al juez penal para adolescentes para que lo juzgue; otro dice que, por su edad, ninguna autoridad puede actuar.")
item("caso", "Q822", "C696", "NOR-DERECHOS", 3, "Medidas para niños menores de 14 años que cometen delitos",
     "Según el artículo 82 de la Ley 1098 de 2006, frente a la situación de Andrés, al defensor de familia le corresponde",
     [("A", "asumir su asistencia y protección ante el juez penal para adolescentes que conocerá el proceso.",
       "Es incorrecta. Aplica la función correcta en el supuesto equivocado. El numeral 6 del artículo 82 se refiere al adolescente responsable de infringir la ley penal ante el juez penal para adolescentes; para menores de catorce años, el numeral 5 prevé medidas de restablecimiento."),
      ("B", "dictar medidas de restablecimiento de derechos, porque Andrés es un niño menor de catorce años.",
       "Es correcta. El numeral 5 del artículo 82 asigna al defensor de familia dictar las medidas de restablecimiento de los derechos para los niños y las niñas menores de catorce años que cometan delitos; Andrés tiene once años, de modo que esa es la actuación prevista."),
      ("C", "abstenerse de intervenir, porque la ley no prevé actuaciones frente a delitos de menores de catorce años.",
       "Es incorrecta. Es la postura del segundo docente. Que Andrés no sea juzgado como adolescente infractor no significa que nadie actúe: el numeral 5 del artículo 82 ordena al defensor de familia dictar medidas de restablecimiento de los derechos.")],
     "B",
     "El artículo 82 de la Ley 1098 de 2006 distingue dos situaciones. El numeral 5 asigna al defensor de familia dictar las medidas de restablecimiento de los derechos para los niños y las niñas menores de catorce años que cometan delitos. El numeral 6 le asigna asumir la asistencia y protección del adolescente responsable de haber infringido la ley penal ante el juez penal para adolescentes. Como Andrés tiene once años, no se aplica el proceso ante el juez penal, pero sí una actuación protectora del defensor de familia. Ninguna de las dos posturas del comité es correcta. En la CNSC, la edad del estudiante suele ser el dato que define qué numeral aplica.",
     U82, "Niño menor de 14 años que comete un delito: el defensor de familia dicta medidas de restablecimiento.",
     [(L1098, T82_5, U82), (L1098, T82_6, U82)])

caso("C697", "La cuota del papá",
     "La madre de un estudiante de 7.° de una institución oficial de Yopal le cuenta a la docente de Tecnología, directora de grupo, que el padre del niño dejó de aportar para su alimentación. Ella acudió a la Defensoría de Familia y quiere saber qué puede hacer el defensor. La docente, que orienta a la familia sobre sus derechos, revisa con ella las funciones que señala el Código de la Infancia y la Adolescencia.")
item("caso", "Q823", "C697", "NOR-DERECHOS", 3, "Cuota provisional de alimentos y conciliación",
     "Según el artículo 82 de la Ley 1098 de 2006, sobre la cuota de alimentos del niño, el defensor de familia",
     [("A", "puede fijar una cuota provisional de alimentos, siempre que no se logre la conciliación.",
       "Es correcta. El numeral 13 del artículo 82 asigna al defensor de familia fijar cuota provisional de alimentos, siempre que no se logre conciliación; antes, el numeral 8 le encarga promover la conciliación extrajudicial entre padres e hijos."),
      ("B", "debe fijar de inmediato una cuota provisional, sin promover antes la conciliación entre los padres.",
       "Es incorrecta. Omite la condición de la norma. El numeral 13 del artículo 82 permite fijar la cuota provisional siempre que no se logre conciliación, y el numeral 8 le asigna promover la conciliación extrajudicial entre padres e hijos."),
      ("C", "solo puede aprobar la conciliación, y si esta fracasa debe remitir el caso al juez sin fijar cuota.",
       "Es incorrecta. Es una verdad a medias: el numeral 9 le permite aprobar conciliaciones sobre la cuota alimentaria, pero el numeral 13 también le permite fijar una cuota provisional de alimentos cuando no se logre la conciliación.")],
     "A",
     "El artículo 82 de la Ley 1098 de 2006 asigna al defensor de familia varias funciones relacionadas con los alimentos. Debe promover la conciliación extrajudicial en asuntos de derechos y obligaciones entre padres e hijos, puede aprobar conciliaciones sobre la determinación de la cuota alimentaria y, según el numeral 13, puede fijar una cuota provisional de alimentos, siempre que no se logre conciliación. Por eso, la respuesta combina dos pasos: primero se intenta conciliar y, si no se logra, el defensor fija una cuota provisional. Las opciones incorrectas eliminan uno de esos pasos. En la CNSC, preste atención a las condiciones como «siempre que»: suelen separar la opción correcta de la casi correcta.",
     U82, "Cuota provisional de alimentos: el defensor la fija siempre que no se logre conciliación.",
     [(L1098, T82_13, U82), (L1098, T82_8, U82)])

caso("C698", "El defensor que se entera",
     "En una institución oficial de Yopal, la docente de Tecnología detecta en una actividad de ciudadanía digital indicios de que una estudiante de 8.° es víctima de un delito y activa la ruta institucional, que incluye el reporte a las autoridades. En la reunión de seguimiento, un docente opina que el defensor de familia solo puede actuar si la madre de la estudiante presenta una solicitud formal, y que la denuncia penal le corresponde únicamente a la familia.")
item("caso", "Q824", "C698", "NOR-DERECHOS", 3, "Actuación de oficio y denuncia penal del defensor de familia",
     "Según el artículo 82 de la Ley 1098 de 2006, cuando el defensor de familia tiene información de la vulneración, le corresponde",
     [("A", "esperar la solicitud formal de la madre, porque solo así puede iniciar actuaciones de restablecimiento.",
       "Es incorrecta. Es la postura del docente. El numeral 1 del artículo 82 dispone que el defensor de familia adelanta de oficio las actuaciones necesarias cuando tiene información sobre la vulneración o amenaza de los derechos, sin esperar una solicitud."),
      ("B", "adelantar de oficio las actuaciones y dejar la denuncia penal en manos exclusivas de la familia.",
       "Es incorrecta. Acierta en la actuación de oficio, pero no en la denuncia. El numeral 16 del artículo 82 asigna al propio defensor de familia formular denuncia penal cuando advierta que el niño, niña o adolescente ha sido víctima de un delito."),
      ("C", "adelantar de oficio las actuaciones y formular denuncia penal si advierte que fue víctima de un delito.",
       "Es correcta. El artículo 82 asigna al defensor de familia adelantar de oficio las actuaciones necesarias cuando tenga información sobre la vulneración o amenaza (numeral 1) y formular denuncia penal cuando advierta que la adolescente ha sido víctima de un delito (numeral 16).")],
     "C",
     "El artículo 82 de la Ley 1098 de 2006 asigna al defensor de familia, entre otras funciones, adelantar de oficio las actuaciones necesarias para prevenir, proteger, garantizar y restablecer los derechos de los niños, niñas y adolescentes cuando tenga información sobre su vulneración o amenaza (numeral 1), y formular denuncia penal cuando advierta que el niño, niña o adolescente ha sido víctima de un delito (numeral 16). Por eso, no depende de una solicitud formal de la familia ni le traslada la denuncia. El ítem exige combinar dos numerales: el distractor más cercano acierta en uno y falla en el otro. En la CNSC, «de oficio» significa que la autoridad actúa por iniciativa propia.",
     U82, "Defensor de familia: actúa de oficio ante la vulneración y formula denuncia penal si hay delito.",
     [(L1098, T82_1, U82), (L1098, T82_16, U82)])

# ---------------- Familias priorizadas: DIS-COMP, DIS-DIDAC, NOR-SIST ----------------
U_G30_45N = "Guía 30 MEN (2008), Cuarto a Quinto, Naturaleza y evolución de la tecnología"
U_G30_45A = "Guía 30 MEN (2008), Cuarto a Quinto, Apropiación y uso de la tecnología"
U_G30_89A = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología"
U_G30_1011A = "Guía 30 MEN (2008), Décimo a Undécimo, Apropiación y uso de la tecnología"
T_G30_45en = "Identifico fuentes y tipos de energía y explico cómo se transforman."
T_G30_89en = "Utilizo responsable y eficientemente fuentes de energía y recursos naturales."
T_G30_1011en = "Selecciono fuentes y tipos de energía teniendo en cuenta, entre otros, los aspectos ambientales."

caso("C699", "Energía para la sede rural",
     "En 11.° de una institución oficial de Yopal, los estudiantes de Tecnología deben recomendar cómo dar energía a los computadores de una sede rural sin conexión a la red. Comparan un generador diésel con paneles solares y sustentan su elección con criterios como las emisiones, el ruido y la disposición de las baterías al final de su vida útil. La docente quiere ubicar el desempeño en el plan de área según la Guía 30.")
item("caso", "Q825", "C699", "DIS-COMP", 3, "Ubicar el desempeño de selección de fuentes de energía",
     "Según la Guía 30, la actividad corresponde al desempeño que consiste en",
     [("A", "identificar fuentes y tipos de energía y explicar cómo se transforman, previsto para 4.° y 5.°",
       "Es incorrecta. Ese desempeño existe en la Guía 30 para 4.° y 5.°, en Naturaleza y evolución de la tecnología, pero se queda en identificar y explicar transformaciones. Los estudiantes de 11.° van más allá: eligen entre fuentes con criterios ambientales."),
      ("B", "usar responsable y eficientemente fuentes de energía y recursos naturales, previsto para 8.° y 9.°",
       "Es incorrecta. Es un desempeño cercano de Apropiación y uso para 8.° y 9.°, centrado en el uso responsable y eficiente. La actividad no trata de cómo usan la energía, sino de seleccionar una fuente comparando sus aspectos ambientales."),
      ("C", "seleccionar fuentes y tipos de energía con base en los aspectos ambientales, previsto para 10.° y 11.°",
       "Es correcta. Para 10.° y 11.°, la Guía 30 incluye en Apropiación y uso el desempeño «Selecciono fuentes y tipos de energía teniendo en cuenta, entre otros, los aspectos ambientales», que es lo que hacen al comparar el generador y los paneles.")],
     "C",
     "La Guía 30 gradúa los desempeños relacionados con la energía. En 4.° y 5.°, en Naturaleza y evolución de la tecnología, aparece «Identifico fuentes y tipos de energía y explico cómo se transforman». En 8.° y 9.°, en Apropiación y uso, «Utilizo responsable y eficientemente fuentes de energía y recursos naturales». En 10.° y 11.°, también en Apropiación y uso, «Selecciono fuentes y tipos de energía teniendo en cuenta, entre otros, los aspectos ambientales». La actividad pide comparar dos fuentes y elegir con criterios como emisiones, ruido y disposición de baterías, es decir, seleccionar con argumentos ambientales. En la CNSC, el verbo del desempeño y el grado del caso deciden la respuesta.",
     U_G30_1011A, "Seleccionar fuentes de energía con criterios ambientales: Apropiación y uso, 10.° y 11.°",
     [(G30, T_G30_1011en, U_G30_1011A), (G30, T_G30_89en, U_G30_89A), (G30, T_G30_45en, U_G30_45N)])

T_G30_89ens = "Ensamblo sistemas siguiendo instrucciones y esquemas."
T_G30_45man = "Sigo las instrucciones de los manuales de utilización de productos tecnológicos."
T_G30_1011man = "Utilizo e interpreto manuales, instrucciones, diagramas y esquemas, para el montaje de algunos artefactos, dispositivos y sistemas tecnológicos."

caso("C700", "El kit del semáforo",
     "En 9.° de una institución oficial de Yopal, la docente de Tecnología entrega a cada equipo un kit con una placa, resistencias, tres LED y cables, junto con un esquema y una hoja de instrucciones paso a paso. La tarea es armar el circuito de un semáforo tal como indica el esquema y comprobar que encienda en el orden correcto. No se pide modificar el diseño ni interpretar manuales de otros dispositivos. Para el plan de área, la docente debe ubicar el desempeño que evalúa.")
item("caso", "Q826", "C700", "DIS-COMP", 3, "Ubicar el desempeño de ensamblar sistemas siguiendo esquemas",
     "Según la Guía 30, el desempeño de Apropiación y uso que corresponde a la actividad, en el grupo de grados del caso, es",
     [("A", "ensamblar sistemas siguiendo instrucciones y esquemas, previsto para 8.° y 9.°",
       "Es correcta. Para 8.° y 9.°, la Guía 30 incluye en Apropiación y uso el desempeño «Ensamblo sistemas siguiendo instrucciones y esquemas», que corresponde a armar el circuito del semáforo con el esquema y las instrucciones entregadas a 9.°"),
      ("B", "seguir las instrucciones de los manuales de utilización de productos, previsto para 4.° y 5.°",
       "Es incorrecta. Es un desempeño de Apropiación y uso para 4.° y 5.°, centrado en seguir manuales para utilizar productos tecnológicos. La actividad de 9.° no consiste en usar un producto, sino en ensamblar un sistema a partir de un esquema."),
      ("C", "usar e interpretar manuales y esquemas para el montaje de sistemas, previsto para 10.° y 11.°",
       "Es incorrecta. Es un desempeño cercano, pero la Guía 30 lo prevé para 10.° y 11.°, con mayor exigencia de interpretación. El caso ocurre en 9.° y aclara que no se piden interpretar manuales de otros dispositivos, sino ensamblar siguiendo el esquema.")],
     "A",
     "La Guía 30 muestra una progresión en Apropiación y uso de la tecnología relacionada con instrucciones y esquemas. En 4.° y 5.° aparece «Sigo las instrucciones de los manuales de utilización de productos tecnológicos». En 8.° y 9.°, «Ensamblo sistemas siguiendo instrucciones y esquemas». En 10.° y 11.°, «Utilizo e interpreto manuales, instrucciones, diagramas y esquemas, para el montaje de algunos artefactos, dispositivos y sistemas tecnológicos». La actividad ocurre en 9.° y consiste en armar un circuito siguiendo un esquema y una hoja de instrucciones, sin interpretar manuales de otros dispositivos. En la CNSC, use el grado del caso y el verbo central para elegir el desempeño exacto.",
     U_G30_89A, "Ensamblar sistemas siguiendo instrucciones y esquemas: Apropiación y uso, 8.° y 9.°",
     [(G30, T_G30_89ens, U_G30_89A), (G30, T_G30_45man, U_G30_45A), (G30, T_G30_1011man, U_G30_1011A)])

U_OC_JUE = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.4.3 Aprendizaje basado en juegos, gamificación y juegos serios"
T_OC_js1 = "En contraste, la estrategia didáctica de juegos serios requiere de la creación de juegos originales para desarrollar un conocimiento o habilidad específica"
T_OC_js2 = "El diseño de juego o videojuegos pasa por etapas como: 1) análisis de usuarios, 2) definición del juego y su estructura, 3) diseño de contenidos y requerimientos, 4) diseño técnico y de interacción, 5) diseño del prototipo, y 6) evaluación."

caso("C701", "Un videojuego para los de 3.°",
     "En 10.° de una institución oficial de Yopal, la docente de Tecnología propone que los estudiantes creen un videojuego original para enseñar a los niños de 3.° a separar los residuos en la fuente. Los equipos están entusiasmados y quieren empezar de inmediato a programar los niveles y a dibujar los personajes. La docente aplica la estrategia de juegos serios tal como la describen las Orientaciones Curriculares y define con qué etapa deben comenzar.")
item("caso", "Q827", "C701", "DIS-DIDAC", 2, "Etapas del diseño de juegos serios",
     "Según las Orientaciones Curriculares de Tecnología e Informática, la primera etapa del diseño del videojuego es",
     [("A", "el diseño del prototipo, para que los niños de 3.° prueben pronto una versión jugable.",
       "Es incorrecta. Probar una versión jugable es valioso, pero el diseño del prototipo es la quinta de las seis etapas que señalan las Orientaciones. Antes deben analizarse los usuarios, definir el juego, diseñar contenidos y resolver el diseño técnico."),
      ("B", "el análisis de usuarios, para conocer a los niños de 3.° que van a jugar el videojuego.",
       "Es correcta. Las Orientaciones indican que el diseño de juegos o videojuegos pasa por etapas que empiezan con el análisis de usuarios; aquí, conocer a los niños de 3.° para quienes se crea el juego antes de programar o dibujar personajes."),
      ("C", "la definición del juego y su estructura, para fijar las reglas y los niveles que tendrá.",
       "Es incorrecta. Es una etapa del proceso, pero las Orientaciones la ubican en segundo lugar. Antes de definir el juego, sus reglas y su estructura, la estrategia de juegos serios pide hacer el análisis de los usuarios a quienes va dirigido.")],
     "B",
     "Las Orientaciones Curriculares de Tecnología e Informática (2022) distinguen tres estrategias basadas en el juego. El aprendizaje basado en juegos usa juegos que ya existen; la gamificación usa elementos del juego sin juegos propiamente dichos; y los juegos serios requieren la creación de juegos originales para desarrollar un conocimiento o habilidad específica. El diseño de juegos o videojuegos pasa por seis etapas: análisis de usuarios, definición del juego y su estructura, diseño de contenidos y requerimientos, diseño técnico y de interacción, diseño del prototipo y evaluación. Por eso, el punto de partida es conocer a los niños de 3.°, no programar. En la CNSC, respete el orden de las etapas que fija el documento.",
     U_OC_JUE, "Juegos serios: se crea un juego original; la primera etapa del diseño es el análisis de usuarios.",
     [(OC, T_OC_js2, U_OC_JUE), (OC, T_OC_js1, U_OC_JUE)])

U21 = "Ley 1620 de 2013, art. 21"
T21_ruta = "El manual de convivencia deberá incluir la ruta de atención integral y los protocolos de que trata la presente ley."
T21_dp = "señala el debido proceso que debe seguir el establecimiento educativo ante el incumplimiento del mismo."

caso("C702", "Un manual solo de sanciones",
     "En una institución oficial de Yopal, la docente de Tecnología integra la comisión que revisa el manual de convivencia. Encuentra que el documento tiene un extenso capítulo de faltas y sanciones, pero no incluye la ruta de atención integral ni los protocolos. Un integrante de la comisión opina que no hace falta incluirlos porque la ruta «ya está en la página de la secretaría»; otro propone incluir protocolos solo para las situaciones tipo III, «que son las graves».")
item("caso", "Q828", "C702", "NOR-SIST", 3, "Contenido obligatorio del manual de convivencia",
     "Según el artículo 21 de la Ley 1620 de 2013, el manual de convivencia de la institución",
     [("A", "puede remitir a la ruta publicada por la secretaría, siempre que defina las faltas y sus sanciones.",
       "Es incorrecta. Es la postura del primer integrante. El artículo 21 no permite reemplazar la inclusión por una remisión externa: dispone que el manual deberá incluir la ruta de atención integral y los protocolos de que trata la Ley 1620."),
      ("B", "debe incluir los protocolos de las situaciones tipo III y dejar las demás al criterio del docente.",
       "Es incorrecta. Es la propuesta del segundo integrante. El artículo 21 no limita la obligación a las situaciones más graves: ordena que el manual incluya la ruta de atención integral y los protocolos de la ley, sin excluir algún tipo de situación."),
      ("C", "debe incluir la ruta de atención integral y los protocolos de que trata la ley.",
       "Es correcta. El artículo 21 de la Ley 1620 dispone que el manual de convivencia deberá incluir la ruta de atención integral y los protocolos de que trata la ley, además de señalar el debido proceso ante el incumplimiento del manual.")],
     "C",
     "El artículo 21 de la Ley 1620 de 2013 regula el manual de convivencia en el marco del Sistema Nacional de Convivencia Escolar. Dispone que el manual deberá incluir la ruta de atención integral y los protocolos de que trata la ley, y que, acorde con el artículo 87 de la Ley 115, define los derechos y obligaciones de los miembros de la comunidad educativa y señala el debido proceso que debe seguir el establecimiento ante su incumplimiento. Un manual centrado solo en faltas y sanciones queda incompleto. Tampoco basta con remitir a una página externa ni incluir protocolos solo para algunas situaciones. En la CNSC, recuerde que la ruta y los protocolos forman parte del propio manual.",
     U21, "El manual de convivencia debe incluir la ruta de atención integral y los protocolos de la Ley 1620.",
     [(L1620, T21_ruta, U21), (L1620, T21_dp, U21)])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq}]
casos = [c for c in casos if c not in casos_q]
lote = {"id": "2026-12-22", "fecha": "2026-12-22", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-22.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    cuar = {"id": "2026-12-22", "fecha": "2026-12-22", "casos": casos_q, "fichas": [], "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-22.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
