"""Lote 2026-12-18 (lecturas L179, L180, L181, L182; ficha F61 sobre L182; DIS-DIDAC, DIS-COMP, NOR-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"; L1620 = "ley_1620_2013"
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


# ---------------- L179 · Ley 115 de 1994, arts. 94 a 99 ----------------
U94 = "Ley 115 de 1994, art. 94"; U96 = "Ley 115 de 1994, art. 96"; U97 = "Ley 115 de 1994, art. 97"
T94a = "En todos los establecimientos de educación básica y de educación media y en cada año lectivo, los estudiantes elegirán a un alumno del último grado que ofrezca el establecimiento, para que actúe como personero de los estudiantes y promotor de sus derechos y deberes."
T94b = "Presentar ante el rector del establecimiento las solicitudes que considere necesarias para proteger los derechos de los estudiantes y facilitar el cumplimiento de sus deberes."
T94p = "Las decisiones respecto a las solicitudes del personero de los estudiantes serán resueltas en última instancia por el Consejo directivo el organismo que haga las veces de suprema autoridad del establecimiento."
T96a = "El reglamento interno de la institución educativa establecerá las condiciones de permanencia del alumno en el plantel y el procedimiento en caso de exclusión."
T96b = "La reprobación por primera vez de un determinado grado por parte del alumno, no será causal de exclusión del respectivo establecimiento, cuando no esté asociada a otra causal expresamente contemplada en el reglamento institucional o manual de convivencia."
T97 = "Los estudiantes de educación media prestarán un servicio social obligatorio durante los dos (2) grados de estudios, de acuerdo con la reglamentación que expida el Gobierno Nacional."

caso("C613", "Un candidato de noveno",
     "Una institución oficial de Yopal ofrece desde transición hasta 11.°. En la jornada democrática, un estudiante de 9.°, muy reconocido por liderar el club de robótica, quiere inscribirse como candidato a personero. Además, un docente propone que, para ahorrar tiempo, el personero lo escojan los profesores en reunión de área. La docente de Tecnología, que acompaña el proceso electoral con un tarjetón digital, consulta la Ley General de Educación.")
item("caso", "Q739", "C613", "NOR-ORG", 2, "Quién elige al personero y entre qué estudiantes",
     "Según el artículo 94 de la Ley 115 de 1994, el personero de los estudiantes de esta institución",
     [("A", "lo eligen los estudiantes entre todos los alumnos de secundaria que se inscriban, para cada año lectivo.",
       "Es incorrecta. Acierta en que eligen los estudiantes y en que la elección es anual, pero amplía los candidatos. El artículo 94 limita la candidatura a un alumno del último grado que ofrezca el establecimiento, que aquí es 11.°."),
      ("B", "lo eligen los estudiantes entre los alumnos de 11.°, el último grado que se ofrece, para cada año lectivo.",
       "Es correcta. El artículo 94 dispone que en cada año lectivo los estudiantes elegirán a un alumno del último grado que ofrezca el establecimiento. Como la institución llega hasta 11.°, el candidato debe ser de ese grado y lo eligen sus compañeros."),
      ("C", "lo eligen los docentes entre los alumnos de 11.°, el último grado que se ofrece, para cada año lectivo.",
       "Es incorrecta. Acierta en el grado del que sale el personero, pero cambia quién elige. El artículo 94 dice que los estudiantes elegirán al personero; si lo escogieran los docentes, se perdería su carácter de representante y promotor de los derechos estudiantiles.")],
     "B",
     "El artículo 94 de la Ley 115 de 1994 fija tres condiciones para el personero de los estudiantes: se elige en cada año lectivo, lo eligen los propios estudiantes y debe ser un alumno del último grado que ofrezca el establecimiento. En el caso, la institución llega hasta 11.°, de modo que el estudiante de 9.° no puede ser candidato, por destacado que sea, y la propuesta de que lo escojan los profesores contradice la norma. El personero actúa como promotor de los derechos y deberes de los estudiantes. En la CNSC, ante preguntas de gobierno escolar, verifique siempre quién elige, entre quiénes y por cuánto tiempo.",
     U94, "Personero: lo eligen los estudiantes, cada año, entre los alumnos del último grado que ofrece la institución.",
     [(L115, T94a, U94)])

caso("C614", "La solicitud negada",
     "La personera de una institución oficial de Yopal presentó al rector una solicitud para que la sala de informática se abra en la jornada contraria, porque muchos estudiantes no tienen computador en casa para hacer sus trabajos. El rector la negó por escrito. La personera pregunta a la docente de Tecnología ante quién puede insistir y quién tiene la última palabra sobre sus solicitudes.")
item("caso", "Q740", "C614", "NOR-ORG", 3, "Instancia que resuelve en última instancia las solicitudes del personero",
     "De acuerdo con el artículo 94 de la Ley 115 de 1994, la docente debe explicarle que la decisión final corresponde",
     [("A", "al consejo académico, porque la apertura de la sala de informática es un asunto pedagógico del currículo.",
       "Es incorrecta. El consejo académico orienta lo pedagógico, pero el parágrafo del artículo 94 no le asigna las solicitudes del personero. Las resuelve en última instancia el consejo directivo, como suprema autoridad del establecimiento."),
      ("B", "a la secretaría de educación, porque la negativa del rector solo la puede revisar una autoridad externa.",
       "Es incorrecta. Supone que la última palabra está fuera de la institución. El parágrafo del artículo 94 dispone que las decisiones sobre las solicitudes del personero las resuelve en última instancia el consejo directivo del propio establecimiento."),
      ("C", "al consejo directivo, porque es quien resuelve en última instancia las solicitudes del personero.",
       "Es correcta. El artículo 94 da al personero la función de presentar solicitudes ante el rector y su parágrafo precisa que esas decisiones serán resueltas en última instancia por el consejo directivo, que hace las veces de suprema autoridad del establecimiento.")],
     "C",
     "El artículo 94 de la Ley 115 de 1994 asigna al personero la función de presentar ante el rector las solicitudes necesarias para proteger los derechos de los estudiantes y facilitar el cumplimiento de sus deberes. Si el rector niega la solicitud, el asunto no termina allí: el parágrafo del mismo artículo establece que las decisiones sobre esas solicitudes serán resueltas en última instancia por el Consejo Directivo, el organismo que hace las veces de suprema autoridad del establecimiento. El tema de la sala de informática parece pedagógico, pero la norma no distingue por tema. En la CNSC, recuerde la secuencia: primero el rector, y en última instancia el consejo directivo.",
     U94, "Solicitudes del personero: se presentan al rector y las resuelve en última instancia el consejo directivo.",
     [(L115, T94b, U94), (L115, T94p, U94)])

caso("C615", "Perdió octavo por primera vez",
     "Camilo, estudiante de una institución oficial de Yopal, reprobó 8.° este año. Es la primera vez que pierde un grado, no tiene procesos disciplinarios abiertos y el manual de convivencia no asocia su situación a ninguna otra causal. En la comisión de evaluación, un docente propone pedir a la familia que lo matricule en otro colegio, porque «repetir aquí le hará daño al grupo».")
item("caso", "Q741", "C615", "NOR-SERV", 2, "La primera reprobación no es causal de exclusión",
     "Según el artículo 96 de la Ley 115 de 1994, frente a la propuesta del docente, la institución",
     [("A", "puede excluirlo si el consejo directivo lo aprueba, porque reprobar un grado afecta los indicadores del colegio.",
       "Es incorrecta. Ninguna instancia puede convertir la primera reprobación en causal de exclusión cuando no se asocia a otra causal del manual. El artículo 96 lo prohíbe expresamente, y los indicadores institucionales no son una razón prevista por la ley."),
      ("B", "no puede excluirlo por esa razón, porque reprobar por primera vez no es causal si no se asocia a otra del manual.",
       "Es correcta. El artículo 96 dispone que la reprobación por primera vez de un grado no será causal de exclusión cuando no esté asociada a otra causal expresamente contemplada en el manual de convivencia, que es exactamente la situación de Camilo."),
      ("C", "puede excluirlo si la familia firma un acta, porque reprobar un grado obliga a buscar otro ambiente escolar.",
       "Es incorrecta. Disfraza la exclusión como un acuerdo con la familia. El artículo 96 protege la permanencia del estudiante que reprueba por primera vez, y presionar el traslado con un acta produce el mismo efecto que la norma prohíbe.")],
     "B",
     "El artículo 96 de la Ley 115 de 1994 deja al reglamento interno las condiciones de permanencia y el procedimiento de exclusión, pero pone un límite expreso: la reprobación por primera vez de un grado no es causal de exclusión cuando no esté asociada a otra causal expresamente contemplada en el reglamento o manual de convivencia. Camilo reprueba por primera vez y no tiene otra causal, así que la institución debe garantizar su permanencia y su proceso de recuperación. La propuesta del docente, aunque se presente como sugerencia a la familia, busca el mismo efecto que la norma prohíbe. En la CNSC, la permanencia del estudiante prevalece sobre la comodidad del grupo.",
     U96, "Reprobar por primera vez un grado no es causal de exclusión si no se asocia a otra causal del manual.",
     [(L115, T96a, U96), (L115, T96b, U96)])

caso("C616", "Alfabetizadores digitales",
     "La docente de Tecnología de una institución oficial de Yopal organiza un proyecto en el que estudiantes enseñan a adultos mayores del barrio a usar el celular para citas médicas. Una estudiante de 9.° pide que esas horas le cuenten como servicio social obligatorio, y un estudiante de 11.° dice que él prefiere hacer todo el servicio social en su último año. La coordinadora revisa la Ley General de Educación.")
item("caso", "Q742", "C616", "NOR-SERV", 2, "Quiénes prestan el servicio social obligatorio y durante cuánto tiempo",
     "Según el artículo 97 de la Ley 115 de 1994, el servicio social obligatorio",
     [("A", "lo prestan los estudiantes de la media durante sus dos grados, según la reglamentación del Gobierno Nacional.",
       "Es correcta. El artículo 97 dispone que los estudiantes de educación media prestarán un servicio social obligatorio durante los dos grados de estudios, de acuerdo con la reglamentación del Gobierno Nacional. Por eso no aplica a 9.° ni se concentra en un solo año."),
      ("B", "lo prestan los estudiantes desde 9.° y hasta 11.°, según el horario que defina el docente que acompaña el proyecto.",
       "Es incorrecta. Amplía el servicio a un grado de la básica secundaria y deja su organización al docente. El artículo 97 lo ubica en la educación media, durante sus dos grados, conforme a la reglamentación que expida el Gobierno Nacional."),
      ("C", "lo prestan los estudiantes de 11.° durante el último año, según el proyecto que apruebe el consejo académico.",
       "Es incorrecta. Reduce el servicio a un solo grado, como pide el estudiante de 11.°. El artículo 97 dice que se presta durante los dos grados de la educación media y remite a la reglamentación del Gobierno Nacional, no solo a una decisión institucional.")],
     "A",
     "El artículo 97 de la Ley 115 de 1994 establece que los estudiantes de educación media prestarán un servicio social obligatorio durante los dos grados de estudios, de acuerdo con la reglamentación que expida el Gobierno Nacional. De ahí salen dos ideas para el caso: el servicio corresponde a la media, es decir, a 10.° y 11.°, y no a 9.°; y se presta a lo largo de los dos grados, no concentrado en el último año. El proyecto de alfabetización digital puede ser un excelente escenario de servicio social para los estudiantes de la media. En la CNSC, asocie el servicio social obligatorio con la educación media y sus dos grados.",
     U97, "Servicio social obligatorio: estudiantes de la media, durante sus dos grados, según reglamentación nacional.",
     [(L115, T97, U97)])

# ---------------- L180 · Decreto 1278 de 2002, arts. 64 a 68 ----------------
U64 = "Decreto 1278 de 2002, art. 64"; U65 = "Decreto 1278 de 2002, art. 65"; U66 = "Decreto 1278 de 2002, art. 66"; U68 = "Decreto 1278 de 2002, art. 68"
T64 = "El retiro del servicio por cualquiera de las causales previstas en el artículo anterior conlleva la exclusión del escalafón docente y la pérdida de los derechos de carrera."
T65a = "podrán asimilarse al nuevo escalafón si se someten a la misma evaluación de desempeño y de competencias realizadas para superar el período de prueba aplicadas a los educadores que poseen su misma formación profesional"
T65b = "serán inscritos en el nuevo escalafón en el grado que les corresponda de conformidad con la formación que acrediten de acuerdo con el artículo 20 de este decreto, y serán ubicados en el primer nivel salarial de dicho grado"
T66 = "Para ser asimilado al nuevo escalafón docente se requiere renunciar al cargo anterior y ser nombrado de nuevo."
T68a = "El régimen laboral aplicable a los educadores de los establecimientos educativos privados, será el establecido en el Código Sustantivo del Trabajo y en los reglamentos internos."

caso("C617", "Volver después del retiro",
     "Hernán fue docente de Tecnología en propiedad en Yopal, regido por el Decreto 1278 y ubicado en el grado 2 del escalafón. Hace dos años fue retirado del servicio por una de las causales del artículo 63 del decreto. Ahora quiere volver a la docencia oficial y pregunta si conserva su grado en el escalafón y sus derechos de carrera para reintegrarse.")
item("caso", "Q743", "C617", "NOR-ESTATUTO", 2, "Efectos del retiro del servicio sobre el escalafón",
     "Según el artículo 64 del Decreto 1278 de 2002, la situación de Hernán es que",
     [("A", "conserva su grado y sus derechos de carrera, siempre que solicite el reintegro dentro de los tres años siguientes.",
       "Es incorrecta. Inventa un plazo de reintegro que no aparece en el artículo 64. La norma dice que el retiro por cualquiera de las causales del artículo 63 conlleva la exclusión del escalafón y la pérdida de los derechos de carrera."),
      ("B", "conserva su grado en el escalafón, pero pierde los derechos de carrera hasta que supere un nuevo concurso.",
       "Es incorrecta. Es una verdad a medias: acierta en la pérdida de los derechos de carrera, pero sostiene que conserva el grado. El artículo 64 dice que el retiro conlleva también la exclusión del escalafón docente."),
      ("C", "quedó excluido del escalafón y perdió los derechos de carrera como consecuencia de su retiro del servicio.",
       "Es correcta. El artículo 64 dispone que el retiro del servicio por cualquiera de las causales previstas en el artículo anterior conlleva la exclusión del escalafón docente y la pérdida de los derechos de carrera, sin excepciones ni plazos de conservación.")],
     "C",
     "El artículo 64 del Decreto 1278 de 2002 establece una consecuencia directa: el retiro del servicio por cualquiera de las causales previstas en el artículo 63 conlleva la exclusión del escalafón docente y la pérdida de los derechos de carrera. Son dos efectos que van juntos y la norma no prevé plazos para conservarlos. Por eso Hernán no puede reintegrarse con su antiguo grado; tendría que volver a ingresar a la carrera por las vías que establece el estatuto. Las opciones que le conservan el grado o le dan un plazo agregan condiciones que el decreto no contiene. En la CNSC, asocie retiro con exclusión del escalafón y pérdida de derechos de carrera.",
     U64, "Retiro del servicio = exclusión del escalafón + pérdida de los derechos de carrera.",
     [(D1278, T64, U64)])

caso("C618", "Pasar al nuevo escalafón",
     "Martha es licenciada en Informática, está inscrita en el escalafón del Decreto 2277 de 1979 y vinculada en propiedad como docente en Yopal. Quiere asimilarse al escalafón del Decreto 1278. Una compañera le dice que basta con pedirlo a la secretaría y que conservará su nivel salarial; otra, que primero debe presentar una evaluación. Martha revisa el decreto.")
item("caso", "Q744", "C618", "NOR-ESTATUTO", 3, "Requisito y ubicación salarial en la asimilación al nuevo escalafón",
     "De acuerdo con el artículo 65 del Decreto 1278 de 2002, para asimilarse Martha debe",
     [("A", "presentar la evaluación de desempeño y competencias del periodo de prueba y, si la aprueba, conservar su nivel salarial actual.",
       "Es incorrecta. Acierta en la evaluación que debe presentar, pero se equivoca en el efecto. El artículo 65 dice que quien obtiene calificación satisfactoria es ubicado en el primer nivel salarial del grado que le corresponda, no en su nivel actual."),
      ("B", "presentar la evaluación de desempeño y competencias del periodo de prueba y, si la aprueba, quedar en el primer nivel salarial del grado.",
       "Es correcta. El artículo 65 exige someterse a la misma evaluación de desempeño y de competencias del periodo de prueba y dispone que quienes la superen serán inscritos en el grado que corresponda a su formación y ubicados en el primer nivel salarial."),
      ("C", "solicitar el cambio de régimen ante la secretaría y quedar en el grado y nivel salarial equivalentes a los que tiene en el 2277.",
       "Es incorrecta. Describe lo que dice la primera compañera. El artículo 65 no prevé una equivalencia automática: condiciona la asimilación a superar la evaluación del periodo de prueba y ubica al educador en el primer nivel salarial del grado.")],
     "B",
     "El artículo 65 del Decreto 1278 de 2002 permite a los educadores con título profesional, inscritos en el escalafón del Decreto 2277 y vinculados en propiedad, asimilarse al nuevo escalafón con una condición: someterse a la misma evaluación de desempeño y de competencias que se aplica para superar el periodo de prueba a los educadores de su misma formación. Si obtienen calificación satisfactoria, son inscritos en el grado que corresponda a la formación que acrediten y ubicados en el primer nivel salarial de ese grado, y deben superar las demás evaluaciones para cambiar de nivel. Las dos opciones falsas fallan en el requisito o en la ubicación. En la CNSC, asimilación significa evaluación previa y primer nivel salarial.",
     U65, "Asimilación al 1278: evaluación del periodo de prueba; si la supera, grado según formación y primer nivel salarial.",
     [(D1278, T65a, U65), (D1278, T65b, U65)])

caso("C619", "¿Renunciar para asimilarse?",
     "Luis, docente de Tecnología del Decreto 2277 en Yopal, obtuvo calificación satisfactoria en la evaluación para asimilarse al Decreto 1278. La secretaría de educación le informa el siguiente paso del trámite. Luis cree que es un error, porque piensa que la asimilación solo cambia la tabla salarial y que debería seguir en su cargo con el mismo nombramiento.")
item("caso", "Q745", "C619", "NOR-ESTATUTO", 2, "Consecuencia de la asimilación: renuncia y nuevo nombramiento",
     "Según el artículo 66 del Decreto 1278 de 2002, para ser asimilado Luis debe",
     [("A", "conservar su nombramiento con un acto de reconocimiento, porque la asimilación solo cambia el régimen salarial.",
       "Es incorrecta. Describe lo que cree Luis. El artículo 66 dispone lo contrario: para ser asimilado al nuevo escalafón se requiere renunciar al cargo anterior y ser nombrado de nuevo, no un simple acto de reconocimiento."),
      ("B", "conservar su nombramiento con un nuevo periodo de prueba, porque la asimilación equivale a un ascenso de grado.",
       "Es incorrecta. Confunde la asimilación con un ascenso y le añade un periodo de prueba que el artículo 66 no menciona. La consecuencia que fija la norma es la renuncia al cargo anterior y un nuevo nombramiento."),
      ("C", "renunciar al cargo anterior y ser nombrado de nuevo, porque así lo exige el decreto para la asimilación.",
       "Es correcta. El artículo 66 establece expresamente que para ser asimilado al nuevo escalafón docente se requiere renunciar al cargo anterior y ser nombrado de nuevo. La asimilación no es un simple cambio de tabla salarial dentro del mismo nombramiento.")],
     "C",
     "El artículo 66 del Decreto 1278 de 2002, titulado consecuencias de la asimilación, dice que para ser asimilado al nuevo escalafón docente se requiere renunciar al cargo anterior y ser nombrado de nuevo. Es decir, la asimilación implica una nueva vinculación bajo el régimen del Decreto 1278, no un ajuste de la tabla salarial dentro del mismo nombramiento. Su parágrafo, además, remite al Gobierno Nacional la reglamentación del procedimiento. El error de Luis es frecuente: pensar que pasar de un estatuto a otro es solo un trámite administrativo. En la CNSC, si la pregunta es qué exige la asimilación, recuerde los dos artículos: evaluación del periodo de prueba y, luego, renuncia y nuevo nombramiento.",
     U66, "Asimilarse al 1278 exige renunciar al cargo anterior y ser nombrado de nuevo.",
     [(D1278, T66, U66)])

caso("C620", "La experiencia en el colegio privado",
     "Antes de presentarse al concurso, Paula, ingeniera de sistemas, trabajó tres años como docente de Tecnología en un colegio privado de Yopal. En una charla de preparación para la prueba, un compañero afirma que en ese colegio ella también estaba regida por el Decreto 1278, porque es el estatuto de todos los docentes del país. Paula revisa el decreto.")
item("caso", "Q746", "C620", "NOR-ESTATUTO", 1, "Régimen laboral de los educadores de establecimientos privados",
     "Según el artículo 68 del Decreto 1278 de 2002, el régimen laboral de los educadores de establecimientos privados es el establecido en",
     [("A", "el Decreto 1278 de 2002 y en los reglamentos internos del establecimiento educativo.",
       "Es incorrecta. Es lo que afirma el compañero de Paula. El Decreto 1278 regula a los docentes estatales; su artículo 68 remite a los educadores de establecimientos privados al Código Sustantivo del Trabajo y a los reglamentos internos."),
      ("B", "las normas de carrera administrativa y en los reglamentos internos del establecimiento.",
       "Es incorrecta. Confunde con el artículo 67, que remite a la carrera administrativa al personal administrativo de los establecimientos estatales. Para los educadores privados, el artículo 68 señala el Código Sustantivo del Trabajo y los reglamentos internos."),
      ("C", "el Código Sustantivo del Trabajo y en los reglamentos internos del establecimiento.",
       "Es correcta. El artículo 68 dispone textualmente que el régimen laboral aplicable a los educadores de los establecimientos educativos privados será el establecido en el Código Sustantivo del Trabajo y en los reglamentos internos.")],
     "C",
     "El artículo 68 del Decreto 1278 de 2002 aclara el alcance del estatuto: el régimen laboral de los educadores de los establecimientos educativos privados es el establecido en el Código Sustantivo del Trabajo y en los reglamentos internos. El Decreto 1278 regula la profesión docente en el sector estatal. El mismo artículo agrega que los establecimientos privados solo pueden vincular personas de reconocida idoneidad ética y pedagógica. El distractor de la carrera administrativa viene del artículo 67, que regula al personal administrativo de los establecimientos estatales. En la CNSC, distinga los tres regímenes: docentes estatales con el 1278, administrativos con carrera administrativa y docentes privados con el Código Sustantivo del Trabajo.",
     U68, "Docentes de colegios privados: Código Sustantivo del Trabajo y reglamentos internos.",
     [(D1278, T68a, U68)])

# ---------------- L181 · Ley 1098 de 2006, arts. 53 a 56 ----------------
U53 = "Ley 1098 de 2006, art. 53"; U54 = "Ley 1098 de 2006, art. 54"; U55 = "Ley 1098 de 2006, art. 55"; U56 = "Ley 1098 de 2006, art. 56"
T53 = "Para el restablecimiento de los derechos establecidos en este Código, la autoridad competente tomará alguna o varias de las siguientes medidas:"
T54 = "La medida de amonestación consiste en la conminación a los padres o a las personas responsables del cuidado del niño, niña o adolescente sobre el cumplimiento de las obligaciones que les corresponden o que la ley les impone. Comprende la orden perentoria de que cesen las conductas que puedan vulnerar o amenazar los derechos de los niños, las niñas y los adolescentes, con la obligación de asistir a un curso pedagógico sobre derechos de la niñez, a cargo de la Defensoría del Pueblo, so pena de multa convertible en arresto."
T55a = "El incumplimiento de las obligaciones impuestas en la diligencia de amonestación, acarreará a los infractores la sanción de multa"
T55b = "Esta sanción será impuesta por el Defensor de Familia."
T56a = "parientes de acuerdo con lo establecido en el artículo 61 del Código Civil, cuando éstos ofrezcan las condiciones para garantizarles el ejercicio de sus derechos."
T56b = "Si de la verificación del estado de sus derechos se desprende que la familia carece de recursos económicos necesarios para garantizarle el nivel de vida adecuado, la autoridad competente informará a las entidades del Sistema Nacional de Bienestar Familiar, para que le brinden a la familia los recursos adecuados mientras ella puede garantizarlos."

caso("C621", "«Nosotros mismos lo amonestamos»",
     "La docente de Tecnología de una institución oficial de Yopal detecta que Sofía, estudiante de 6.°, falta con frecuencia porque sus padres la ponen a cuidar a sus hermanos menores y a vender en la plaza en horario escolar. En el comité escolar de convivencia, un integrante propone que el comité cite a los padres, les imponga una amonestación formal y decida si la niña debe irse a vivir con una tía.")
item("caso", "Q747", "C621", "NOR-DERECHOS", 3, "Quién toma las medidas de restablecimiento de derechos",
     "De acuerdo con el artículo 53 de la Ley 1098 de 2006, lo que corresponde a la institución es",
     [("A", "decretar desde el comité la amonestación a los padres, porque la institución conoce de cerca la situación de la estudiante.",
       "Es incorrecta. Atribuye al comité una facultad que no tiene. El artículo 53 dice que la autoridad competente tomará las medidas de restablecimiento, entre ellas la amonestación; la institución conoce la situación y debe ponerla en su conocimiento."),
      ("B", "poner el caso en conocimiento de la autoridad competente, porque es ella quien toma las medidas de restablecimiento.",
       "Es correcta. Según el artículo 53, para restablecer los derechos la autoridad competente tomará alguna o varias de las medidas enumeradas, como la amonestación o la ubicación en medio familiar. A la institución le corresponde informar para que esa autoridad actúe."),
      ("C", "esperar a que los padres acepten un compromiso escrito, porque las medidas de restablecimiento requieren su aceptación.",
       "Es incorrecta. Condiciona la protección a la voluntad de los padres, que son quienes vulneran los derechos. El artículo 53 no exige su aceptación: la autoridad competente toma las medidas que garanticen el restablecimiento de los derechos de la niña.")],
     "B",
     "El artículo 53 de la Ley 1098 de 2006 enumera las medidas de restablecimiento de derechos: amonestación con asistencia obligatoria a curso pedagógico, retiro de la actividad que vulnera los derechos, ubicación en medio familiar, ubicación en centros de emergencia, adopción, entre otras. La norma es clara sobre quién las toma: la autoridad competente. El comité escolar de convivencia no puede imponer una amonestación ni decidir dónde vive la niña; lo que sí debe hacer la institución es poner la situación en conocimiento de la autoridad para que actúe. En la CNSC, la escuela detecta, reporta y acompaña; las medidas de restablecimiento las decreta la autoridad competente.",
     U53, "Las medidas de restablecimiento de derechos las toma la autoridad competente, no la institución.",
     [(L1098, T53, U53)])

caso("C622", "Lo que implica la amonestación",
     "La comisaría de familia impuso una medida de amonestación a los padres de Julián, estudiante de 8.° de una institución oficial de Yopal, porque lo dejaban trabajar de noche en un taller de motos. En la reunión de docentes, el director de grupo pregunta en qué consiste exactamente esa medida, para saber qué cambios esperar en la familia.")
item("caso", "Q748", "C622", "NOR-DERECHOS", 3, "Contenido de la medida de amonestación",
     "Según el artículo 54 de la Ley 1098 de 2006, la amonestación consiste en",
     [("A", "una conminación a los padres para que cesen las conductas, con un curso sobre derechos de la niñez de la Defensoría del Pueblo.",
       "Es correcta. El artículo 54 define la amonestación como la conminación a los padres o responsables del cuidado, con la orden perentoria de que cesen las conductas que vulneran derechos y la obligación de asistir a un curso pedagógico a cargo de la Defensoría del Pueblo."),
      ("B", "una conminación a los padres para que cesen las conductas, con un taller de escuela de padres a cargo del orientador escolar.",
       "Es incorrecta. Acierta en la conminación, pero cambia el curso y su responsable. La escuela de padres es una estrategia institucional valiosa, pero el artículo 54 ordena un curso pedagógico sobre derechos de la niñez a cargo de la Defensoría del Pueblo."),
      ("C", "una conminación al estudiante para que cumpla sus deberes, con un curso sobre derechos de la niñez a cargo de la Defensoría.",
       "Es incorrecta. Dirige la medida al adolescente, que es la víctima. El artículo 54 conmina a los padres o a las personas responsables de su cuidado sobre el cumplimiento de sus obligaciones, y son ellos quienes deben asistir al curso pedagógico.")],
     "A",
     "El artículo 54 de la Ley 1098 de 2006 define la amonestación con tres elementos. Primero, a quién se dirige: a los padres o a las personas responsables del cuidado del niño, niña o adolescente. Segundo, qué ordena: que cesen de manera perentoria las conductas que puedan vulnerar o amenazar sus derechos. Tercero, qué obligación impone: asistir a un curso pedagógico sobre derechos de la niñez a cargo de la Defensoría del Pueblo, so pena de multa convertible en arresto. Las opciones falsas cambian a quién se dirige o quién dicta el curso. En la CNSC, recuerde que la amonestación recae sobre los adultos responsables, nunca sobre el estudiante.",
     U54, "Amonestación: conminación a los padres, cese de conductas y curso pedagógico de la Defensoría del Pueblo.",
     [(L1098, T54, U54)])

caso("C623", "Si no cumplen",
     "Meses después de la amonestación, el director de grupo de una estudiante de 9.° de una institución oficial de Yopal informa que los padres no asistieron al curso pedagógico y que la niña sigue trabajando en las noches. La rectora pregunta qué consecuencia prevé el Código de la Infancia y la Adolescencia para ese incumplimiento y qué autoridad la impone.")
item("caso", "Q749", "C623", "NOR-DERECHOS", 3, "Sanción por incumplir la amonestación y autoridad que la impone",
     "Según el artículo 55 de la Ley 1098 de 2006, el incumplimiento de lo impuesto en la amonestación acarrea",
     [("A", "una multa a los padres, convertible en arresto, que impone la Defensoría del Pueblo.",
       "Es incorrecta. Mezcla dos artículos. La Defensoría del Pueblo tiene a su cargo el curso pedagógico de la amonestación, según el artículo 54, pero el artículo 55 dice que la sanción por incumplimiento la impone el Defensor de Familia."),
      ("B", "una multa a los padres, convertible en arresto, que impone el rector de la institución.",
       "Es incorrecta. El rector no tiene facultades sancionatorias sobre los padres de familia en materia de restablecimiento de derechos. El artículo 55 asigna expresamente la imposición de la multa por incumplimiento de la amonestación al Defensor de Familia."),
      ("C", "una multa a los padres, convertible en arresto, que impone el defensor de familia.",
       "Es correcta. El artículo 55 dispone que el incumplimiento de las obligaciones impuestas en la diligencia de amonestación acarreará a los infractores la sanción de multa, convertible en arresto, y precisa que esta sanción será impuesta por el Defensor de Familia.")],
     "C",
     "El artículo 55 de la Ley 1098 de 2006 regula lo que ocurre si los padres incumplen la amonestación: el incumplimiento de las obligaciones impuestas en esa diligencia acarrea a los infractores una sanción de multa, convertible en arresto, y esa sanción la impone el Defensor de Familia. La trampa del ítem está en la cercanía de dos autoridades con nombre parecido: la Defensoría del Pueblo dicta el curso pedagógico de la amonestación, mientras que el Defensor de Familia impone la multa. La institución no sanciona; informa el incumplimiento. En la CNSC, lea con cuidado el nombre de cada autoridad, porque los distractores suelen intercambiarlas.",
     U55, "Incumplir la amonestación = multa convertible en arresto, que impone el Defensor de Familia.",
     [(L1098, T55a, U55), (L1098, T55b, U55)])

caso("C624", "Con la abuela, pero sin recursos",
     "Valentina, estudiante de 6.° de una institución oficial de Yopal, tiene una medida de protección. La autoridad competente verifica que su abuela materna la quiere, la cuida y le garantiza ir al colegio y estar sana, pero vive con muy pocos ingresos. En el comité de convivencia, un docente opina que por esa falta de recursos la niña no podrá quedarse con la abuela y tendrá que ir a un hogar sustituto.")
item("caso", "Q750", "C624", "NOR-DERECHOS", 3, "Ubicación en familia extensa cuando faltan recursos económicos",
     "De acuerdo con el artículo 56 de la Ley 1098 de 2006, lo que prevé la norma en este caso es",
     [("A", "descartar la ubicación con la abuela y buscar un hogar sustituto, porque la familia no puede garantizar un nivel de vida adecuado.",
       "Es incorrecta. Es lo que opina el docente. El artículo 56 no descarta la ubicación con la familia por falta de recursos: ordena informar al Sistema Nacional de Bienestar Familiar para que brinde a la familia los recursos adecuados."),
      ("B", "mantener la ubicación con la abuela e informar al Sistema Nacional de Bienestar Familiar para que le brinden los recursos adecuados.",
       "Es correcta. El artículo 56 permite la ubicación con parientes que ofrezcan condiciones para garantizar los derechos y dispone que, si la familia carece de recursos, la autoridad informará al Sistema Nacional de Bienestar Familiar para que le brinden los recursos adecuados."),
      ("C", "mantener la ubicación con la abuela y pedir a la institución educativa que asuma los gastos de la estudiante mientras tanto.",
       "Es incorrecta. Acierta en mantener la ubicación, pero traslada los gastos a la institución. El artículo 56 dice que la autoridad competente informará a las entidades del Sistema Nacional de Bienestar Familiar para que brinden a la familia los recursos.")],
     "B",
     "El artículo 56 de la Ley 1098 de 2006 regula la ubicación en familia de origen o familia extensa: el niño, niña o adolescente se ubica con sus padres o parientes cuando estos ofrezcan las condiciones para garantizarle el ejercicio de sus derechos. La abuela de Valentina las ofrece en afecto, cuidado, educación y salud. La falta de dinero no es motivo para separarlas: si la familia carece de recursos económicos para un nivel de vida adecuado, la autoridad competente informará a las entidades del Sistema Nacional de Bienestar Familiar para que le brinden los recursos mientras ella puede garantizarlos. En la CNSC, la pobreza por sí sola no justifica separar a un niño de su familia.",
     U56, "Familia extensa sin recursos: se mantiene la ubicación y se informa al SNBF para que brinde recursos.",
     [(L1098, T56a, U56), (L1098, T56b, U56)])

# ---------------- L182 · Ley 115 de 1994, arts. 100 a 105 (ficha F61) ----------------
U102 = "Ley 115 de 1994, art. 102"; U104 = "Ley 115 de 1994, art. 104"; U105 = "Ley 115 de 1994, art. 105"
T102 = "Los textos escolares que se adquieran, deberán ser definidos de acuerdo con el Proyecto Educativo Institucional y harán parte de la biblioteca del respectivo establecimiento."
T104a = "El educador es el orientador en los establecimientos educativos, de un proceso de formación, enseñanza y aprendizaje de los educandos, acorde con las expectativas sociales, culturales, éticas y morales de la familia y la sociedad."
T104c = "Llevará a la práctica el Proyecto Educativo Institucional"
T104d = "Mejorará permanentemente el proceso educativo mediante el aporte de ideas y sugerencias a través del Consejo Directivo, el Consejo Académico y las Juntas Educativas."
T105a = "La vinculación de personal docente, directivo y administrativo al servicio público educativo estatal, sólo podrá efectuarse mediante nombramiento hecho por decreto y dentro de la planta de personal aprobada por la respectiva entidad territorial."
T105b = "Unicamente podrán ser nombrados como educadores o funcionarios administrativos de la educación estatal, dentro de la planta de personal, quienes previo concurso, hayan sido seleccionados y acrediten los requisitos legales."
T105p2 = "Los educadores de los servicios educativos estatales tienen el carácter de servidores públicos de régimen especial."

ficha = {
    "id": "F61", "familia": "PED-CURR",
    "titulo": "El educador y su vinculación al servicio estatal (Ley 115, arts. 104 y 105)",
    "lectura": "El Título VI de la Ley General de Educación se dedica a los educadores. El artículo 104 define al educador como el orientador, en los establecimientos educativos, de un proceso de formación, enseñanza y aprendizaje de los educandos, acorde con las expectativas sociales, culturales, éticas y morales de la familia y la sociedad. Como factor fundamental del proceso educativo, recibirá capacitación y actualización profesional, no será discriminado por sus creencias filosóficas, políticas o religiosas, llevará a la práctica el Proyecto Educativo Institucional y mejorará permanentemente el proceso educativo aportando ideas y sugerencias a través del Consejo Directivo, el Consejo Académico y las Juntas Educativas. El artículo 105 regula la vinculación al servicio educativo estatal: solo puede hacerse mediante nombramiento por decreto y dentro de la planta de personal aprobada por la entidad territorial, y únicamente pueden ser nombrados quienes, previo concurso, hayan sido seleccionados y acrediten los requisitos legales. Su parágrafo segundo agrega que los educadores estatales son servidores públicos de régimen especial. Por eso usted presenta hoy un concurso de méritos.",
    "puntos": [
        "Art. 104: el educador es el orientador de un proceso de formación, enseñanza y aprendizaje, acorde con las expectativas de la familia y la sociedad.",
        "Como factor fundamental: capacitación y actualización, no discriminación por creencias, llevar a la práctica el PEI y aportar ideas por el Consejo Directivo, el Consejo Académico y las Juntas Educativas.",
        "Art. 105: la vinculación estatal solo se hace por nombramiento por decreto, dentro de la planta aprobada por la entidad territorial.",
        "Solo pueden ser nombrados quienes, previo concurso, hayan sido seleccionados y acrediten los requisitos legales; los educadores estatales son servidores públicos de régimen especial.",
    ],
    "citas": [
        {"doc": L115, "texto": T104a, "ubicacion": U104},
        {"doc": L115, "texto": T105b, "ubicacion": U105},
    ],
}

item("conocimiento", "K121", "F61", "PED-CURR", 1, "Definición de educador en la Ley General de Educación",
     "Según el artículo 104 de la Ley 115 de 1994, el educador es",
     [("A", "el transmisor de los contenidos del plan de estudios, acorde con los lineamientos del Ministerio de Educación.",
       "Es incorrecta. Reduce la labor del educador a transmitir contenidos. El artículo 104 lo define como orientador de un proceso de formación, enseñanza y aprendizaje, acorde con las expectativas sociales, culturales, éticas y morales de la familia y la sociedad."),
      ("B", "el orientador de un proceso de formación, enseñanza y aprendizaje, acorde con las expectativas de la familia y la sociedad.",
       "Es correcta. El artículo 104 dice que el educador es el orientador en los establecimientos educativos de un proceso de formación, enseñanza y aprendizaje de los educandos, acorde con las expectativas sociales, culturales, éticas y morales de la familia y la sociedad."),
      ("C", "el evaluador del rendimiento académico de los educandos, acorde con las metas de calidad de la entidad territorial.",
       "Es incorrecta. La evaluación hace parte del trabajo docente, pero no es la definición que da la ley. El artículo 104 presenta al educador como orientador de un proceso de formación, enseñanza y aprendizaje, no como evaluador del rendimiento.")],
     "B",
     "El artículo 104 de la Ley 115 de 1994 abre el título de los educadores con su definición: el educador es el orientador, en los establecimientos educativos, de un proceso de formación, enseñanza y aprendizaje de los educandos, acorde con las expectativas sociales, culturales, éticas y morales de la familia y la sociedad. La palabra clave es orientador: el docente acompaña y guía un proceso que incluye formar, enseñar y aprender, y no se limita a transmitir contenidos ni a calificar. Esta idea encaja con el artículo 91, que pone al educando en el centro del proceso. En la CNSC, las respuestas que muestran al docente como orientador suelen coincidir con la ley.",
     U104, "El educador es el orientador de un proceso de formación, enseñanza y aprendizaje.",
     [(L115, T104a, U104)])

item("conocimiento", "K122", "F61", "PED-CURR", 2, "Requisitos de la vinculación al servicio educativo estatal",
     "Según el artículo 105 de la Ley 115 de 1994, únicamente pueden ser nombrados como educadores estatales quienes",
     [("A", "hayan prestado servicios por contrato, sean evaluados y acrediten los requisitos, con nombramiento por decreto en la planta.",
       "Es incorrecta. Acierta en el nombramiento por decreto, pero cambia la vía de ingreso. El artículo 105 no habilita a quienes hayan trabajado por contrato: exige que, previo concurso, hayan sido seleccionados y acrediten los requisitos legales."),
      ("B", "presenten su hoja de vida al rector, sean entrevistados y acrediten los requisitos, con nombramiento por resolución.",
       "Es incorrecta. Describe una vinculación directa desde la institución. El artículo 105 dice que la vinculación solo se hace mediante nombramiento por decreto, dentro de la planta de la entidad territorial, y únicamente para quienes superen un concurso."),
      ("C", "previo concurso, hayan sido seleccionados y acrediten los requisitos legales, con nombramiento por decreto en la planta.",
       "Es correcta. El artículo 105 establece que la vinculación solo puede efectuarse mediante nombramiento por decreto dentro de la planta aprobada, y que únicamente pueden ser nombrados quienes, previo concurso, hayan sido seleccionados y acrediten los requisitos legales.")],
     "C",
     "El artículo 105 de la Ley 115 de 1994 fija dos reglas para la vinculación al servicio educativo estatal. La primera es de forma: solo puede hacerse mediante nombramiento por decreto y dentro de la planta de personal aprobada por la entidad territorial. La segunda es de mérito: únicamente pueden ser nombrados quienes, previo concurso, hayan sido seleccionados y acrediten los requisitos legales. Esa es la razón de ser del concurso que usted presenta. Haber trabajado por contrato o ser escogido por el rector no reemplaza el concurso. El parágrafo segundo añade que los educadores estatales son servidores públicos de régimen especial. En la CNSC, vinculación estatal significa concurso, requisitos y nombramiento por decreto.",
     U105, "Vinculación estatal: previo concurso, requisitos legales y nombramiento por decreto dentro de la planta.",
     [(L115, T105a, U105), (L115, T105b, U105)])

caso("C625", "Los libros nuevos de Tecnología",
     "Una institución oficial de Yopal va a adquirir textos escolares para el área de Tecnología e Informática. El docente del área propone escoger la editorial que le regaló material el año pasado y guardar los libros en el locker de su aula, porque «en la biblioteca se pierden». La coordinadora recuerda que la Ley General de Educación trae una regla expresa sobre estos textos.")
item("caso", "Q751", "C625", "PED-CURR", 2, "Criterio de selección y destino de los textos escolares",
     "Según el artículo 102 de la Ley 115 de 1994, los textos escolares que se adquieran deben",
     [("A", "definirse de acuerdo con el criterio del docente del área y quedar bajo su custodia en el aula de clase.",
       "Es incorrecta. Describe la propuesta del docente. El artículo 102 no deja la selección al criterio de un docente ni los asigna a su aula: ordena definirlos de acuerdo con el PEI y que hagan parte de la biblioteca del establecimiento."),
      ("B", "definirse de acuerdo con el Proyecto Educativo Institucional y hacer parte de la biblioteca del establecimiento.",
       "Es correcta. El artículo 102 dispone que los textos escolares que se adquieran deberán ser definidos de acuerdo con el Proyecto Educativo Institucional y harán parte de la biblioteca del respectivo establecimiento, al servicio de toda la comunidad."),
      ("C", "definirse de acuerdo con la mejor oferta de las editoriales y entregarse en propiedad a cada uno de los estudiantes.",
       "Es incorrecta. El precio puede ser un criterio administrativo, pero la ley no lo pone como criterio de selección ni ordena entregar los libros en propiedad. El artículo 102 exige definirlos según el PEI y que hagan parte de la biblioteca.")],
     "B",
     "El artículo 102 de la Ley 115 de 1994 se ocupa de los textos y materiales educativos y trae una regla que se aplica en el aula: los textos escolares que se adquieran deberán ser definidos de acuerdo con el Proyecto Educativo Institucional y harán parte de la biblioteca del respectivo establecimiento. Esto significa que el criterio de selección es pedagógico e institucional, no la preferencia de un docente ni el obsequio de una editorial, y que los libros son un bien de la institución al servicio de todos. El temor a que se pierdan se resuelve con préstamo y control, no apartándolos de la biblioteca. En la CNSC, los recursos pedagógicos responden al PEI.",
     U102, "Textos escolares: se definen según el PEI y hacen parte de la biblioteca del establecimiento.",
     [(L115, T102, U102)])

caso("C626", "Una propuesta para la sala de sistemas",
     "La docente de Tecnología de una institución oficial de Yopal diseñó una propuesta para integrar el pensamiento computacional en las áreas de Matemáticas y Ciencias de 6.° a 9.°, lo que implica ajustar el plan de estudios. Un compañero le aconseja no proponer nada, porque «los docentes solo ejecutamos lo que decide el rector», y otro le sugiere aplicarla en sus clases sin consultar a nadie.")
item("caso", "Q752", "C626", "NOR-ORG", 3, "Cauce institucional para el aporte de ideas del educador",
     "De acuerdo con el artículo 104 de la Ley 115 de 1994, lo más adecuado es que la docente",
     [("A", "la aplique primero en sus propias clases, porque el educador tiene autonomía para ajustar el plan de estudios de su área.",
       "Es incorrecta. Es lo que sugiere el segundo compañero. Aunque el docente tiene autonomía en su aula, la propuesta afecta el plan de estudios de otras áreas, y el artículo 104 canaliza el aporte de ideas a través de los órganos institucionales."),
      ("B", "la guarde hasta la evaluación institucional, porque el educador solo propone cambios cuando termina el año lectivo.",
       "Es incorrecta. El artículo 104 dice que el educador mejorará permanentemente el proceso educativo, no solo al final del año. Esperar a la evaluación institucional anual retrasa sin razón un aporte que puede presentarse por el consejo académico."),
      ("C", "la presente ante el consejo académico, porque el educador mejora el proceso aportando ideas por los órganos institucionales.",
       "Es correcta. El artículo 104 señala que el educador mejorará permanentemente el proceso educativo mediante el aporte de ideas y sugerencias a través del Consejo Directivo, el Consejo Académico y las Juntas Educativas. Una propuesta curricular encaja en el consejo académico.")],
     "C",
     "El artículo 104 de la Ley 115 de 1994 describe al educador como factor fundamental del proceso educativo y le asigna, entre otros, dos compromisos que el caso pone en juego: llevar a la práctica el Proyecto Educativo Institucional y mejorar permanentemente el proceso educativo mediante el aporte de ideas y sugerencias a través del Consejo Directivo, el Consejo Académico y las Juntas Educativas. Por eso la docente no debe callar su propuesta ni aplicarla por su cuenta cuando afecta otras áreas: debe llevarla al órgano institucional pertinente. Como implica ajustar el plan de estudios, el consejo académico es el cauce natural. En la CNSC, las iniciativas docentes se canalizan por el gobierno escolar.",
     U104, "El educador aporta ideas para mejorar el proceso a través del Consejo Directivo, el Consejo Académico y las Juntas Educativas.",
     [(L115, T104c, U104), (L115, T104d, U104)])

# ---------------- Familias priorizadas: DIS-DIDAC, DIS-COMP, NOR-SIST ----------------
U_STEM = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.3.2 STEM+"
T_STEM_a = "contribuye a superar la fragmentación curricular entre las áreas ya nombradas en inglés de tecnología, ciencias, ingeniería y matemáticas"
T_STEM_b = "promueve la construcción interdisciplinar en contextos reales, mediante la realización de proyectos y la solución de problemas, a través de la realización de los siguientes pasos (Santillán, 2019): 1) diagnóstico y reconocimiento de la situación problema inicial, 2) identificación de metas, 3) planteamiento de acciones para alcanzar las metas, 4) implementación interdisciplinar para mejorar la situación diagnosticada, y 5) evaluación del nivel de logro alcanzado en el proyecto."

caso("C627", "El filtro de agua de la vereda",
     "En una sede rural de Yopal, los docentes de Tecnología, Ciencias Naturales y Matemáticas de 10.° desarrollan un proyecto con enfoque STEM+ sobre el agua turbia que llega a la escuela. Los estudiantes ya analizaron muestras, reconocieron el problema y definieron como meta reducir la turbidez en el tanque de la sede. Un estudiante quiere empezar a construir el filtro de inmediato; otra propone medir primero cuánto se logró.")
item("caso", "Q753", "C627", "DIS-DIDAC", 3, "Secuencia de pasos de la estrategia STEM+",
     "Según los pasos de STEM+ que presentan las Orientaciones Curriculares, lo que sigue en el proyecto es",
     [("A", "implementar ya el filtro en la escuela, porque con la meta definida no hace falta planear más acciones.",
       "Es incorrecta. Es lo que propone el estudiante impaciente. En la secuencia de las Orientaciones, la implementación interdisciplinar es el cuarto paso y va después del planteamiento de acciones para alcanzar las metas, que aquí aún no se ha hecho."),
      ("B", "plantear las acciones para alcanzar la meta, antes de la implementación interdisciplinar del filtro.",
       "Es correcta. Las Orientaciones presentan los pasos de STEM+ así: diagnóstico, identificación de metas, planteamiento de acciones para alcanzarlas, implementación interdisciplinar y evaluación del logro. Ya hay diagnóstico y meta, así que corresponde plantear las acciones."),
      ("C", "evaluar el nivel de logro alcanzado, antes de implementar el filtro, para confirmar que el proyecto es viable.",
       "Es incorrecta. Es lo que propone la otra estudiante. La evaluación del nivel de logro es el último paso de STEM+ en las Orientaciones; solo tiene sentido después de implementar la solución, porque mide cuánto se mejoró la situación diagnosticada.")],
     "B",
     "Las Orientaciones Curriculares de Tecnología e Informática presentan STEM+ como un enfoque que supera la fragmentación curricular y promueve la construcción interdisciplinar en contextos reales mediante proyectos y solución de problemas, con cinco pasos: diagnóstico y reconocimiento de la situación problema inicial, identificación de metas, planteamiento de acciones para alcanzar las metas, implementación interdisciplinar para mejorar la situación diagnosticada y evaluación del nivel de logro alcanzado. El grupo ya cumplió los dos primeros, así que el siguiente es planear las acciones, por ejemplo qué materiales probar y cómo medir la turbidez, antes de construir. En la CNSC, ubique el paso exacto en que va el caso antes de elegir.",
     U_STEM, "STEM+: diagnóstico → metas → acciones → implementación interdisciplinar → evaluación del logro.",
     [(OC, T_STEM_b, U_STEM)])

U_TRANS = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.4.2 Narrativas transmedia"
T_TRANS_a = "Esta estrategia tiene como fin estimular el pensamiento crítico de las niñas, niños o adolescentes y la construcción conjunta de narrativas utilizando medios digitales diversos."
T_TRANS_b = "mediante cinco etapas: 1) planteamiento de un núcleo narrativo común, 2) el desarrollo individual o colaborativo de narrativas paralelas, 3) organización hipertextual e hipermedial de las historias, a partir de su expansión y profundidad, 4) construcción de mundos narrativos alternos y relacionadas entre sí por elementos de verosimilitud del relato, 5) producción en multimedios."

caso("C628", "La historia del radio del abuelo",
     "La docente de Tecnología de 7.° de una institución oficial de Yopal quiere trabajar la evolución de los medios de comunicación con narrativas transmedia. Su idea es que los grupos cuenten, en podcast, video corto, cómic digital y una página web, la historia de un radio antiguo que pasa de generación en generación en una familia llanera. Antes de iniciar, revisa cómo proponen las Orientaciones Curriculares desarrollar esta estrategia.")
item("caso", "Q754", "C628", "DIS-DIDAC", 2, "Etapas de la estrategia de narrativas transmedia",
     "Según las Orientaciones Curriculares, la primera etapa que debe proponer la docente es",
     [("A", "el planteamiento de un núcleo narrativo común, del que luego se desarrollen narrativas paralelas.",
       "Es correcta. Las Orientaciones señalan que los estudiantes desarrollan las competencias transmediáticas mediante cinco etapas, y la primera es el planteamiento de un núcleo narrativo común; sobre él se desarrollan después, individual o colaborativamente, las narrativas paralelas."),
      ("B", "la producción en multimedios de la historia de cada grupo, de la que luego se derive un núcleo narrativo común.",
       "Es incorrecta. Invierte la secuencia. La producción en multimedios es la quinta y última etapa de la estrategia según las Orientaciones; el núcleo narrativo común no se deriva al final, sino que se plantea al comienzo del proceso."),
      ("C", "la construcción de mundos narrativos alternos en cada grupo, de los que luego se elija el relato más verosímil.",
       "Es incorrecta. La construcción de mundos narrativos alternos, relacionados por la verosimilitud del relato, es la cuarta etapa. Empezar por ella deja a los grupos sin el núcleo común que da unidad a toda la construcción narrativa.")],
     "A",
     "Las Orientaciones Curriculares presentan las narrativas transmedia como una estrategia didáctica con uso de las TIC cuyo fin es estimular el pensamiento crítico y la construcción conjunta de narrativas con medios digitales diversos. El docente actúa como narrador que despierta la curiosidad, y los estudiantes avanzan por cinco etapas: núcleo narrativo común, narrativas paralelas individuales o colaborativas, organización hipertextual e hipermedial, mundos narrativos alternos relacionados por la verosimilitud y producción en multimedios. En el caso, la historia del radio familiar sería el núcleo común que luego cada grupo expande en su medio. En la CNSC, las preguntas de estrategias didácticas suelen evaluar la secuencia exacta que propone el documento.",
     U_TRANS, "Narrativas transmedia: núcleo común → narrativas paralelas → organización hipermedial → mundos alternos → producción multimedia.",
     [(OC, T_TRANS_a, U_TRANS), (OC, T_TRANS_b, U_TRANS)])

U_G30C = "Guía 30 MEN (2008), componentes del área"
U_G30_13 = "Guía 30 MEN (2008), Primero a Tercero, Solución de problemas con tecnología"
T_G30_pres = "Los componentes que se describen a continuación están presentes en cada uno de los grupos de grados"
T_G30_sol = "Comprende estrategias que van desde la detección de fallas y necesidades, hasta llegar al diseño y a su evaluación. Utiliza niveles crecientes de complejidad según el grupo de grados de que se trate."
T_G30_13 = "Detecto fallas simples en el funcionamiento de algunos artefactos sencillos, actúo de manera segura frente a ellos e informo a los adultos mis observaciones."

caso("C629", "La linterna que no prende",
     "La docente de Tecnología de 2.° de una institución oficial de Yopal planea una actividad: los niños reciben linternas sencillas, observan cuáles no encienden, revisan con cuidado si es por las pilas o por el bombillo y cuentan a la profesora lo que encontraron, sin desarmar nada peligroso. Una colega opina que en 1.° a 3.° no se trabaja Solución de problemas con tecnología, porque detectar fallas es propio de los grados superiores.")
item("caso", "Q755", "C629", "DIS-COMP", 3, "Presencia de los cuatro componentes en todos los grupos de grados",
     "Según la Guía 30, la posición correcta frente a la colega es que la actividad",
     [("A", "no corresponde a 2.°, porque la detección de fallas se trabaja desde 6.°, cuando los estudiantes ya diseñan soluciones.",
       "Es incorrecta. Es la opinión de la colega. La Guía 30 incluye para 1.° a 3.° el desempeño de detectar fallas simples en artefactos sencillos, actuar de manera segura e informar a los adultos, de modo que la detección de fallas sí está presente en esos grados."),
      ("B", "corresponde a 2.°, pero como Apropiación y uso, porque en los primeros grados no se trabaja Solución de problemas.",
       "Es incorrecta. Acierta en que la actividad es pertinente, pero la ubica en otro componente. La Guía 30 afirma que los cuatro componentes están presentes en cada grupo de grados y define Solución de problemas como estrategias que incluyen la detección de fallas."),
      ("C", "corresponde a 2.°, porque los cuatro componentes están en todos los grupos de grados, con complejidad creciente.",
       "Es correcta. La Guía 30 dice que los componentes están presentes en cada uno de los grupos de grados y que Solución de problemas utiliza niveles crecientes de complejidad. Para 1.° a 3.° plantea detectar fallas simples, actuar de manera segura e informar a los adultos.")],
     "C",
     "La Guía 30 organiza las competencias en cuatro componentes interconectados y aclara que están presentes en cada uno de los grupos de grados. El componente de Solución de problemas con tecnología comprende estrategias que van desde la detección de fallas y necesidades hasta el diseño y su evaluación, con niveles crecientes de complejidad según el grupo de grados. Para 1.° a 3.°, el desempeño es «Detecto fallas simples en el funcionamiento de algunos artefactos sencillos, actúo de manera segura frente a ellos e informo a los adultos mis observaciones», que es justo la actividad de las linternas. Lo que cambia entre grados es la complejidad, no la presencia del componente. En la CNSC, recuerde: cuatro componentes en todos los grupos.",
     U_G30_13, "Los cuatro componentes de la Guía 30 están en todos los grupos de grados; cambia la complejidad.",
     [(G30, T_G30_pres, U_G30C), (G30, T_G30_sol, U_G30C), (G30, T_G30_13, U_G30_13)])

U1620_17 = "Ley 1620 de 2013, art. 17, num. 7"; U1620_17_8 = "Ley 1620 de 2013, art. 17, num. 8"
T17_7 = "Desarrollar estrategias e instrumentos destinados a promover la convivencia escolar a partir de evaluaciones y seguimiento de las formas de acoso y violencia escolar más frecuentes."
T17_8 = "Adoptar estrategias para estimular actitudes entre los miembros de la comunidad educativa que promuevan y fortalezcan la convivencia escolar, la mediación y reconciliación y la divulgación de estas experiencias exitosas."

caso("C630", "Copiar la campaña del otro colegio",
     "Una institución oficial de Yopal debe definir su estrategia de convivencia para el próximo año. El rector propone copiar tal cual la campaña de carteles que usó un colegio de Bogotá, porque allí «funcionó muy bien». La docente de Tecnología propone, en cambio, aplicar primero una encuesta anónima en línea para saber qué formas de acoso y violencia se presentan con más frecuencia en la institución, incluidas las que ocurren por redes sociales, y hacerles seguimiento.")
item("caso", "Q756", "C630", "NOR-SIST", 3, "Estrategias de convivencia basadas en la evaluación de las formas de acoso más frecuentes",
     "Según el artículo 17 de la Ley 1620 de 2013, la propuesta más coherente con las responsabilidades del establecimiento es",
     [("A", "adoptar la campaña que funcionó en el otro colegio, porque la ley pide divulgar las experiencias exitosas de convivencia.",
       "Es incorrecta. Es una verdad a medias: el numeral 8 del artículo 17 habla de divulgar experiencias exitosas, pero de la propia comunidad. El numeral 7 pide desarrollar estrategias a partir de la evaluación de las formas de acoso más frecuentes en el establecimiento."),
      ("B", "diseñar la estrategia a partir de la evaluación y el seguimiento de las formas de acoso y violencia más frecuentes.",
       "Es correcta. El numeral 7 del artículo 17 asigna al establecimiento la responsabilidad de desarrollar estrategias e instrumentos para promover la convivencia a partir de evaluaciones y seguimiento de las formas de acoso y violencia escolar más frecuentes, como propone la docente."),
      ("C", "aplazar la estrategia hasta que ocurra un caso grave, porque la ley ordena atender primero las situaciones más graves.",
       "Es incorrecta. Confunde la atención de situaciones con la promoción de la convivencia. El artículo 17 pide al establecimiento desarrollar estrategias de convivencia de manera anticipada, a partir de la evaluación de las formas de acoso más frecuentes, sin esperar casos graves.")],
     "B",
     "El artículo 17 de la Ley 1620 de 2013 enumera las responsabilidades de los establecimientos educativos en el Sistema Nacional de Convivencia Escolar. Su numeral 7 es preciso: desarrollar estrategias e instrumentos destinados a promover la convivencia escolar a partir de evaluaciones y seguimiento de las formas de acoso y violencia escolar más frecuentes. La propuesta de la docente cumple esa lógica: primero conocer la realidad propia con un instrumento, incluido el ciberacoso, y luego diseñar la estrategia. Copiar una campaña ajena ignora el diagnóstico, y el numeral 8 sobre experiencias exitosas se refiere a las de la propia comunidad. En la CNSC, las estrategias de convivencia parten del diagnóstico del contexto.",
     U1620_17, "Las estrategias de convivencia se diseñan a partir de la evaluación y el seguimiento de las formas de acoso más frecuentes.",
     [(L1620, T17_7, U1620_17), (L1620, T17_8, U1620_17_8)])

# Reubicar claves para equilibrar A/B/C
MOVER = {"Q743": "A", "Q749": "A", "Q751": "A", "Q756": "A", "Q741": "C"}
for it in items:
    dest = MOVER.get(it["id"])
    if not dest:
        continue
    ops = it["opciones"]
    correcta = next(o for o in ops if o["l"] == it["clave"])
    otras = [o for o in ops if o is not correcta]
    pos = "ABC".index(dest)
    nuevas = otras[:pos] + [correcta] + otras[pos:]
    for l, o in zip("ABC", nuevas):
        o["l"] = l
    it["opciones"] = nuevas
    it["clave"] = dest

lote = {"id": "2026-12-18", "fecha": "2026-12-18", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-18.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems")
