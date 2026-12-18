# -*- coding: utf-8 -*-
"""Decimoquinto lote de coordinación (2026-12-18). Cubre la lectura K029 (Decreto 1421 compilado en el Decreto 1075:
recursos por estudiante reportado en el Simat, líneas de inversión, instituciones privadas y responsabilidades del
Ministerio) con cuatro ítems GCO-INCL. Rota además GDI-ROL (Resolución 3842: apoyo a planes y proyectos en articulación
con el gobierno escolar), GDI-GOB (Ley 115, art. 145: consejo académico), GDI-PEI (Decreto 1075: contenido del PEI),
GAC-ACOMP (Resolución 3842: jornadas pedagógicas y buenas prácticas), GAC-SIEE (Decreto 1075: instancias para
reclamaciones), GAF-TALENTO (Decreto 1278, art. 36: consecuencias de la evaluación de desempeño de directivos),
GCO-CONV (Decreto 1965, art. 37: acciones de prevención) y PSI-INIC (iniciativa).
Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la
de nivel avanzado).
Genera data/lotes/coord-2026-12-18.json. Citas: texto literal de fuentes/."""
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


D1075, D1278, D1965 = "decreto_1075_2015", "decreto_1278_2002", "decreto_1965_2013"
D1421, R3842, L115, GCNSC = "decreto_1421_2017", "resolucion_3842_2022_ocr", "ley_115_1994", "guia_orientacion_cnsc_2022"

# ------------------------------------------------------------ K029 · Decreto 1421: recursos, líneas de inversión, privados, MEN
caso("CK158", "Las casillas vacías del Simat",
     "Al revisar la matrícula, usted descubre que seis de los nueve estudiantes con discapacidad de la sede, todos con PIAR, aparecen "
     "en el Simat sin el registro de su discapacidad, porque la auxiliar administrativa «no sabía que había que marcarlo». El rector "
     "opina que corregirlo no es urgente, porque «de todas formas los estamos atendiendo».")
item("CO192", "CK158", "GCO-INCL", 2,
     "Según el artículo 2.3.3.5.2.2.1 del Decreto 1075, lo que usted le explica al rector es que el registro en el Simat",
     [("sí importa, porque el giro adicional del Sistema General de Participaciones se hace por cada estudiante con discapacidad reportado allí.",
       "Es correcta. El artículo dice que, por cada estudiante con discapacidad reportado en el Simat, se gira un 20 % o porcentaje adicional según la disponibilidad presupuestal. Si no aparecen reportados, esos estudiantes no cuentan para ese giro."),
      ("sí importa, porque sin ese registro la institución no puede elaborar ni aplicar el PIAR de los estudiantes con alguna discapacidad.",
       "Es incorrecta. El PIAR se elabora a partir de la valoración pedagógica y del trabajo de los docentes con la familia; el artículo citado no lo condiciona al Simat. Lo que depende del reporte es el giro de recursos adicionales."),
      ("importa solo para la estadística, porque el giro adicional se calcula sobre el total de estudiantes matriculados en cada sede del colegio.",
       "Es incorrecta. Desconoce el criterio del artículo: el porcentaje adicional se gira por cada estudiante con discapacidad reportado en el Simat, no sobre la matrícula total. Por eso el error de registro sí tiene efectos sobre los recursos.")],
     "A",
     "El artículo 2.3.3.5.2.2.1 del Decreto 1075, incorporado por el Decreto 1421, financia la atención de la población con discapacidad con los recursos del Sistema General de Participaciones «por la atención a cada estudiante reportado en el sistema de matrícula Simat», y precisa que por cada estudiante con discapacidad reportado se girará «un 20% o porcentaje adicional», según la disponibilidad presupuestal de cada vigencia. La palabra clave es «reportado»: un estudiante atendido pero no registrado como estudiante con discapacidad no cuenta para ese giro. El distractor del PIAR es atractivo, pero confunde un deber pedagógico con una condición de financiación.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.2.1 (Decreto 1421 de 2017).",
     "Recursos para discapacidad: se giran por cada estudiante con discapacidad reportado en el Simat (20 % o porcentaje adicional, según disponibilidad).",
     [(D1421, "con los recursos que se giran a través del Sistema General de Participaciones por la atención a cada estudiante reportado en el sistema de matrícula Simat", "Decreto 1421, art. 2.3.3.5.2.2.1"),
      (D1421, "por cada estudiante con discapacidad reportado en el sistema de matrícula Simat, se girará un 20% o porcentaje adicional, de conformidad con la disponibilidad presupuestal que haya en cada vigencia", "Decreto 1421, art. 2.3.3.5.2.2.1")],
     "Inclusión y equidad")

caso("CK159", "«Nosotros somos privados»",
     "Una familia pide cupo en el colegio oficial donde usted es coordinador. Su hija, que tiene una discapacidad física, estudiaba en "
     "un colegio privado de Yopal que les dijo que no haría las adecuaciones de acceso ni los ajustes que ella necesita, porque «los "
     "recursos para discapacidad solo se giran a los colegios oficiales». La madre le pregunta si ese colegio podía negarse.")
item("CO193", "CK159", "GCO-INCL", 2,
     "Según el Decreto 1421 de 2017, la respuesta que corresponde es que el colegio privado",
     [("sí podía negarse, porque las líneas de inversión a favor de los estudiantes con discapacidad se financian con recursos públicos.",
       "Es incorrecta. Es cierto que las líneas de inversión se financian con recursos del Sistema General de Participaciones, pero eso no exime a los privados: el decreto les impone por separado el deber de garantizar accesibilidad, recursos y ajustes."),
      ("solo podía negarse si remitía a la familia a un colegio oficial, que recibe por la estudiante el giro adicional del Simat.",
       "Es incorrecta. Convierte la remisión en una salida válida, pero el decreto no prevé esa excepción. El giro adicional por estudiante reportado es una regla para el sector oficial y no traslada la obligación del colegio privado."),
      ("no podía negarse, porque los colegios privados que prestan el servicio deben garantizar accesibilidad, recursos y ajustes razonables.",
       "Es correcta. El artículo 2.3.3.5.2.2.3 obliga a las instituciones privadas que presten el servicio de preescolar, básica y media a garantizar la accesibilidad, los recursos y los ajustes razonables para atender a los estudiantes con discapacidad.")],
     "C",
     "El artículo 2.3.3.5.2.2.3 del Decreto 1075, incorporado por el Decreto 1421, establece que «las instituciones educativas privadas que presten el servicio público de educación de preescolar, básica y media deberán garantizar la accesibilidad, los recursos y los ajustes razonables para atender a los estudiantes con discapacidad». La razón que dio el colegio mezcla dos reglas distintas: la financiación del sector oficial mediante el Sistema General de Participaciones y el deber de atención de los privados, que la norma establece sin condicionarlo a esos recursos. Como coordinador, además, la institución oficial debe recibir a la estudiante; pero lo que se pregunta es el deber del colegio privado.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.2.3 (Decreto 1421 de 2017).",
     "Colegios privados: también deben garantizar accesibilidad, recursos y ajustes razonables a los estudiantes con discapacidad.",
     [(D1421, "Las instituciones educativas privadas que presten el servicio público de educación de preescolar, básica y media deberán garantizar la accesibilidad, los recursos y los ajustes razonables para atender a los estudiantes con discapacidad.", "Decreto 1421, art. 2.3.3.5.2.2.3"),
      (D1421, "con cargo a los recursos del Sistema General de Participaciones más los recursos propios que decidan destinar, implementar las siguientes líneas de inversión a favor de los estudiantes con discapacidad", "Decreto 1421, art. 2.3.3.5.2.2.2")],
     "Inclusión y equidad")

caso("CK160", "Textos en braille para sexto",
     "Llega a sexto Mateo, un estudiante ciego que lee en braille. En la reunión de grado, la docente de aula pregunta quién debe "
     "encargarse del material en braille y en relieve. Un docente asegura que eso lo coordina el Ministerio de Educación con el Insor; "
     "otro dice que es tarea de cada colegio, que debe producirlo con sus propios docentes.")
item("CO194", "CK160", "GCO-INCL", 3,
     "Según el artículo 2.3.3.5.2.3.1 del Decreto 1075, coordinar la producción, dotación y distribución de ese material para los establecimientos oficiales le corresponde",
     [("al Ministerio de Educación, que debe hacerlo con el Insor junto con la oferta de modalidad bilingüe-bicultural en los establecimientos.",
       "Es incorrecta. Acierta en que es una responsabilidad del Ministerio, pero confunde la entidad: con el Insor el Ministerio consolida la modalidad bilingüe-bicultural para estudiantes con discapacidad auditiva, no el material en braille."),
      ("al Ministerio de Educación, que debe hacerlo con el INCI para los establecimientos que atienden estudiantes con discapacidad visual.",
       "Es correcta. El numeral 9 de las responsabilidades del Ministerio es coordinar con el INCI la producción, dotación y distribución de material en braille, macrotipos y relieve para los establecimientos oficiales que atienden discapacidad visual."),
      ("a cada establecimiento educativo, que debe elaborar el material en braille con sus docentes de aula y con el docente de apoyo.",
       "Es incorrecta. El establecimiento hace los ajustes razonables en el aula, pero el decreto asigna la coordinación de la producción, dotación y distribución del material en braille al Ministerio con el INCI, no a los docentes de cada colegio.")],
     "B",
     "El literal a) del artículo 2.3.3.5.2.3.1 del Decreto 1075 enumera las responsabilidades del Ministerio de Educación. El numeral 9 le asigna «coordinar con el INCI la producción, dotación y distribución de material didáctico en braille, macrotipos, relieve y productos especializados» para los establecimientos oficiales que atiendan personas con discapacidad visual y sordoceguera. El numeral 8, en cambio, le encarga consolidar con el Insor la modalidad bilingüe-bicultural para estudiantes con discapacidad auditiva. El ítem es de análisis porque dos opciones nombran al Ministerio: la diferencia está en la entidad aliada. Recuerde la pareja: INCI, discapacidad visual; Insor, discapacidad auditiva.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.1, literal a), numerales 8 y 9 (Decreto 1421 de 2017).",
     "Ministerio + INCI = material en braille, macrotipos y relieve (visual). Ministerio + Insor = modalidad bilingüe-bicultural (auditiva).",
     [(D1421, "9. Coordinar con el INCI la producción, dotación y distribución de material didáctico en braille, macrotipos, relieve y productos especializados en los establecimientos educativos oficiales de preescolar, básica y media, que atiendan personas con discapacidad visual y sordoceguera.", "Decreto 1421, art. 2.3.3.5.2.3.1, a), num. 9"),
      (D1421, "8. Consolidar con el Insor la oferta de Modalidad Bilingüe - Bicultural para estudiantes con discapacidad auditiva", "Decreto 1421, art. 2.3.3.5.2.3.1, a), num. 8")],
     "Inclusión y equidad")

caso("CK161", "La docente de apoyo como titular",
     "Queda vacante la plaza de un grupo de cuarto de primaria. Mientras llega el reemplazo, el rector propone que la docente de apoyo "
     "pedagógico asignada por la secretaría asuma ese grupo de tiempo completo, porque «está en la planta y no tiene un curso fijo». "
     "Antes de decidir, le pide a usted, como coordinador, su concepto.")
item("CO195", "CK161", "GCO-INCL", 2,
     "De acuerdo con el artículo 2.3.3.5.2.2.2 del Decreto 1075, su concepto es que la propuesta",
     [("procede, porque los docentes de apoyo quedan adscritos a la planta de la entidad territorial y pueden cubrir una vacante de aula.",
       "Es incorrecta. Toma un dato cierto del artículo, la adscripción a la planta de la entidad territorial, y le saca una conclusión que no tiene: esos empleos se crean con una finalidad específica que la norma define."),
      ("no procede, porque esos empleos se crean para el acompañamiento a los establecimientos educativos y a los docentes de aula.",
       "Es correcta. El artículo define los empleos temporales de docentes de apoyo pedagógico para el acompañamiento a establecimientos educativos y docentes de aula. Asignarle un grupo de tiempo completo cambia esa función y deja sin acompañamiento a los estudiantes con discapacidad."),
      ("procede por un tiempo, siempre que la docente de apoyo siga diligenciando los PIAR de los estudiantes con discapacidad del grado.",
       "Es incorrecta. Propone una condición que no está en la norma y que, además, no resuelve el problema: con un grupo a cargo de tiempo completo la docente no podría acompañar al establecimiento ni a los docentes de aula.")],
     "B",
     "El artículo 2.3.3.5.2.2.2 del Decreto 1075, incorporado por el Decreto 1421, incluye entre las líneas de inversión la «creación de empleos temporales de docentes de apoyo pedagógico» viabilizados por el Ministerio, «para el acompañamiento a establecimientos educativos y docentes de aula», adscritos a las plantas de las entidades territoriales. La palabra clave es «acompañamiento»: la docente de apoyo no es una docente de aula disponible para cubrir vacantes. La vacante debe gestionarse ante la secretaría por la vía ordinaria. El distractor más fuerte usa la adscripción a la planta, que es cierta pero no cambia la finalidad del empleo.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.2.2 (Decreto 1421 de 2017).",
     "Docente de apoyo pedagógico: empleo temporal para acompañar al establecimiento y a los docentes de aula; no es para cubrir vacantes de grupo.",
     [(D1421, "i) creación de empleos temporales de docentes de apoyo pedagógico, viabilizados anualmente por el Ministerio de Educación Nacional, para el acompañamiento a establecimientos educativos y docentes de aula, los cuales quedarán adscritos a las plantas de las respectivas entidades territoriales certificadas", "Decreto 1421, art. 2.3.3.5.2.2.2")],
     "Inclusión y equidad")

# ------------------------------------------------------------ GDI-ROL · apoyo a planes y proyectos (Res. 3842, función 3)
caso("CK162", "El proyecto ambiental de una sola persona",
     "El coordinador anterior manejaba solo el proyecto ambiental escolar: definía las actividades sin consultar a nadie. Este año, el "
     "consejo estudiantil propone una campaña de reciclaje por cursos y la asociación de padres ofrece jornadas de siembra los sábados. "
     "Un docente le sugiere a usted seguir como antes, «porque así todo sale más rápido».")
item("CO196", "CK162", "GDI-ROL", 2,
     "Según la Resolución 3842 de 2022, la actuación que corresponde a su función como coordinador es",
     [("apoyar el desarrollo del proyecto articulándolo con el consejo estudiantil, la asociación de padres y los demás estamentos.",
       "Es correcta. La función 3 del coordinador es apoyar el desarrollo de los planes y proyectos de la institución en articulación con los órganos del gobierno escolar y los estamentos de la comunidad educativa, que es lo que proponen el consejo estudiantil y los padres."),
      ("mantener el proyecto bajo su dirección y comunicar a los estamentos las actividades ya decididas para que se sumen a ellas.",
       "Es incorrecta. Comunicar es útil, pero la propuesta conserva la forma de trabajo aislada que el caso describe: los estamentos solo se suman a lo que otro decidió y no hay articulación real con el gobierno escolar."),
      ("trasladar el proyecto al consejo directivo, para que esa instancia decida qué propuestas de los estamentos se incluyen en él.",
       "Es incorrecta. El consejo directivo es la máxima instancia del gobierno escolar, pero apoyar el desarrollo de los proyectos y articularlos con los estamentos es una función propia del coordinador que no debe delegarse en esa instancia.")],
     "A",
     "La Resolución 3842 de 2022 describe al coordinador como quien lidera y gestiona el trabajo de los docentes en las acciones que favorecen el desarrollo de los programas institucionales, y su función específica 3 es «apoyar el desarrollo de los planes y proyectos de la institución, en articulación con los diferentes órganos del gobierno escolar y estamentos de la comunidad educativa». En el caso, el consejo estudiantil y la asociación de padres ofrecen propuestas concretas: articularlas es justamente la función. Las opciones incorrectas son errores típicos: seguir decidiendo solo, aunque se informe, o subir a otra instancia una tarea que es propia del cargo.",
     "Resolución 3842 de 2022, 1.3 y 1.3.1, función 3.",
     "Coordinador y proyectos: apoyar su desarrollo en articulación con el gobierno escolar y los estamentos, no ejecutarlos en solitario.",
     [(R3842, "Apoyar el desarrollo de los planes y proyectos de la institución, en articulación con los diferentes órganos del gobierno escolar y estamentos de la comunidad educativa.", "Resolución 3842, 1.3.1, función 3"),
      (R3842, "en las acciones que favorecen el desarrollo de los programas institucionales e interinstitucionales", "Resolución 3842, 1.3")],
     "Rol del coordinador")

# ------------------------------------------------------------ GDI-GOB · consejo académico (Ley 115, art. 145)
caso("CK163", "¿Quién se sienta en el consejo académico?",
     "Al iniciar el año, el rector le pide a usted organizar la conformación del consejo académico. En la reunión de profesores, un "
     "docente propone incluir al personero estudiantil y a dos padres de familia «para que sea más participativo», y otro sugiere que "
     "lo presida usted, «que es quien conoce lo académico».")
item("CO197", "CK163", "GDI-GOB", 1,
     "Según el artículo 145 de la Ley 115 de 1994, el consejo académico",
     [("lo integran los directivos docentes, un docente por área y representantes de estudiantes y padres, y lo preside el coordinador.",
       "Es incorrecta. Mezcla la composición de otra instancia: los representantes de estudiantes y de padres hacen parte del consejo directivo, no del académico. Además, la ley asigna la convocatoria y la presidencia al rector."),
      ("lo integran un docente por cada área o grado y el personero estudiantil, y lo convoca y preside el coordinador académico.",
       "Es incorrecta. Deja por fuera a los directivos docentes, incluye al personero, que no es integrante según la ley, y le atribuye al coordinador una presidencia que el artículo 145 le asigna al rector."),
      ("lo integran los directivos docentes y un docente por cada área o grado, y lo convoca y preside el rector de la institución.",
       "Es correcta. Reproduce el artículo 145 de la Ley 115: el consejo académico, convocado y presidido por el rector, está integrado por los directivos docentes y un docente por cada área o grado que ofrezca la institución.")],
     "C",
     "El artículo 145 de la Ley 115 de 1994 dispone que el consejo académico, «convocado y presidido por el rector o director», está integrado «por los directivos docentes y un docente por cada área o grado que ofrezca la respectiva institución», y que se reúne para participar en el estudio y ajuste del currículo, la organización del plan de estudio y la evaluación anual e institucional. Es una instancia pedagógica, por eso no incluye estudiantes ni padres, que participan en el consejo directivo. El coordinador sí integra el consejo académico como directivo docente, pero no lo preside. La CNSC suele intercambiar la composición de los dos consejos.",
     "Ley 115 de 1994, art. 145.",
     "Consejo académico: rector (convoca y preside) + directivos docentes + un docente por área o grado. Sin padres ni estudiantes.",
     [(L115, "El Consejo Académico, convocado y presidido por el rector o director, estará integrado por los directivos docentes y un docente por cada área o grado que ofrezca la respectiva institución.", "Ley 115 de 1994, art. 145"),
      (L115, "a) El estudio, modificación y ajustes al currículo, de conformidad con lo establecido en la presente ley;", "Ley 115 de 1994, art. 145, literal a")],
     "Gobierno escolar")

# ------------------------------------------------------------ GDI-PEI · contenido del PEI (Decreto 1075, art. 2.3.3.1.4.1)
caso("CK164", "Un diagnóstico de hace diez años",
     "El análisis de la situación institucional del PEI se escribió hace diez años. No menciona que hoy la sede recibe estudiantes de "
     "veredas lejanas y familias que llegaron de otras regiones, ni el aumento de la deserción en la media. Tampoco incluye estrategias "
     "para articular la institución con las expresiones culturales llaneras de la región. El rector le encarga a usted coordinar la "
     "actualización.")
item("CO198", "CK164", "GDI-PEI", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("redactar usted mismo el nuevo análisis con los datos de matrícula y deserción y presentarlo al consejo directivo para su adopción.",
       "Es incorrecta (nivel satisfactorio). Actualiza el diagnóstico con datos reales, lo que mejora el PEI, pero lo hace sin participación de la comunidad educativa y deja por fuera las estrategias de articulación con la cultura local."),
      ("convocar a los estamentos a actualizar el análisis situacional y a formular estrategias de articulación cultural para el consejo directivo.",
       "Es correcta (nivel avanzado). Atiende los dos vacíos del PEI que exige el decreto, el análisis de la situación institucional y la articulación con las expresiones culturales locales, con participación de la comunidad y por la ruta de adopción."),
      ("programar una semana cultural llanera en el calendario escolar y dejar la revisión del análisis situacional para la próxima autoevaluación.",
       "Es incorrecta (nivel mínimo). Una actividad aislada no es una estrategia del PEI, y aplazar el diagnóstico desconoce el encargo del rector y la función del coordinador de coordinar la revisión y actualización del proyecto educativo.")],
     "B",
     "El artículo 2.3.3.1.4.1 del Decreto 1075 exige que todo establecimiento elabore y ponga en práctica su PEI «con la participación de la comunidad educativa», teniendo en cuenta las condiciones de su medio, y señala entre sus contenidos mínimos «el análisis de la situación institucional que permita la identificación de problemas y sus orígenes» y «las estrategias para articular la institución educativa con las expresiones culturales locales y regionales». La Resolución 3842 le asigna al coordinador coordinar y participar en la revisión y actualización del PEI. El nivel avanzado atiende los dos vacíos con participación; el satisfactorio actualiza el diagnóstico sin la comunidad, y el mínimo reemplaza la estrategia por una actividad suelta.",
     "Decreto 1075 de 2015, art. 2.3.3.1.4.1, numerales 2 y 12; Resolución 3842 de 2022, 1.3.1, función 1.",
     "PEI: se construye con la comunidad; incluye análisis de la situación institucional y estrategias de articulación con la cultura local y regional.",
     [(D1075, "Todo establecimiento educativo debe elaborar y poner en práctica con la participación de la comunidad educativa, un proyecto educativo institucional que exprese la forma como se ha decidido alcanzar los fines de la educación definidos por la ley, teniendo en cuenta las condiciones sociales, económicas y culturales de su medio.", "Decreto 1075, art. 2.3.3.1.4.1"),
      (D1075, "2. El análisis de la situación institucional que permita la identificación de problemas y sus orígenes.", "Decreto 1075, art. 2.3.3.1.4.1, num. 2"),
      (D1075, "12. Las estrategias para articular la institución educativa con las expresiones culturales locales y regionales.", "Decreto 1075, art. 2.3.3.1.4.1, num. 12"),
      (R3842, "Coordinar y participar en la formulación, revisión y actualización del Proyecto Educativo Institucional", "Resolución 3842, 1.3.1, función 1")],
     "Proyecto educativo institucional", "ascenso 2024")

# ------------------------------------------------------------ GAC-ACOMP · jornadas pedagógicas y buenas prácticas
caso("CK165", "Buenas prácticas que nadie conoce",
     "En las visitas de aula del primer semestre, usted encontró dos prácticas exitosas: una docente de tercero logró que sus estudiantes "
     "leyeran en voz alta con fluidez mediante tertulias literarias, y el docente de tecnología desarrolla proyectos en los que los "
     "estudiantes de noveno resuelven problemas del barrio. Ninguna se conoce fuera de su aula. Se acerca la semana de desarrollo "
     "institucional y el rector le pide organizar la jornada pedagógica.")
item("CO199", "CK165", "GAC-ACOMP", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("organizar una jornada en la que los dos docentes expongan sus prácticas al claustro y entregar a todos un resumen escrito de cada una.",
       "Es incorrecta (nivel satisfactorio). Da a conocer las prácticas, que ya es un avance, pero se queda en la exposición: no hay análisis colectivo ni acuerdos para adaptarlas, y tampoco se prevén seguimiento ni acompañamiento."),
      ("invitar a un conferencista externo sobre innovación pedagógica y reconocer públicamente a los dos docentes al cierre de la jornada.",
       "Es incorrecta (nivel mínimo). Reconocer a los docentes motiva, pero la jornada gira en torno a un saber externo y desaprovecha las buenas prácticas de la propia institución, sin evaluarlas ni acompañar su réplica."),
      ("organizar con los docentes una jornada en la que presenten y analicen esas prácticas, acuerden cómo adaptarlas y definan su seguimiento.",
       "Es correcta (nivel avanzado). Usa la jornada pedagógica para promover, evaluar, hacer seguimiento y acompañar las buenas prácticas de la institución, e impulsa que otros docentes las incorporen en sus planes de mejoramiento.")],
     "C",
     "La Resolución 3842 de 2022 le asigna al coordinador participar en la organización de jornadas pedagógicas «para promover, actualizar, evaluar, hacer seguimiento y acompañar las buenas prácticas sociales y académicas de la institución», y motivar e impulsar estrategias de innovación pedagógica por parte de los docentes. El nivel avanzado cumple todos los verbos de la función: presenta, analiza, acuerda la adaptación y define seguimiento. El satisfactorio solo promueve, porque se queda en exponer. El mínimo busca la innovación afuera y deja sin aprovechar el saber de los propios docentes. La CNSC premia la acción que convierte una experiencia aislada en práctica institucional.",
     "Resolución 3842 de 2022, 1.3.1, funciones 4 y 9.",
     "Jornada pedagógica: promover, evaluar, hacer seguimiento y acompañar las buenas prácticas propias, no solo exponerlas.",
     [(R3842, "Participar en la organización y desarrollo de jornadas pedagógicas con los docentes y la comunidad educativa para promover, actualizar, evaluar, hacer seguimiento y acompañar las buenas prácticas sociales y académicas de la institución.", "Resolución 3842, 1.3.1, función 4"),
      (R3842, "Motivar e impulsar estrategias de innovación pedagógica y planes de mejoramiento por parte de los docentes, que potencien los procesos de enseñanza y aprendizaje.", "Resolución 3842, 1.3.1, función 9")],
     "Acompañamiento pedagógico", "ascenso 2024")

# ------------------------------------------------------------ GAC-SIEE · instancias para reclamaciones (Decreto 1075)
caso("CK166", "Dos reclamaciones en diciembre",
     "Al cierre del año llegan dos reclamaciones. La familia de Laura, de noveno, no está de acuerdo con la decisión de no promoverla y "
     "ya agotó ante el docente y la comisión de evaluación las instancias previstas en el SIEE. La familia de Andrés, que se trasladó "
     "desde otro colegio oficial de Yopal, reclama porque los dos establecimientos no se ponen de acuerdo sobre el grado en el que debe "
     "quedar matriculado.")
item("CO200", "CK166", "GAC-SIEE", 3,
     "Según los artículos 2.3.3.3.3.10 y 2.3.3.3.3.11 del Decreto 1075, las reclamaciones deben decidirse así:",
     [("la de Laura, el consejo directivo del colegio; la de Andrés, la secretaría de educación de la entidad territorial.",
       "Es correcta. El establecimiento decide, a través del consejo directivo, las reclamaciones sobre evaluación o promoción, y la entidad territorial certificada resuelve las reclamaciones sobre la movilidad de estudiantes entre establecimientos de su jurisdicción."),
      ("las dos, el consejo directivo del colegio, porque ambas se refieren a la evaluación y a la promoción de los estudiantes.",
       "Es incorrecta. Acierta con Laura, pero la reclamación de Andrés no es sobre una decisión de evaluación del colegio, sino sobre su movilidad entre dos establecimientos, que el decreto asigna a la secretaría de educación."),
      ("la de Laura, el consejo académico que aprobó el SIEE; la de Andrés, el consejo directivo del colegio que lo recibe.",
       "Es incorrecta. El consejo académico aprueba el SIEE, pero no es la instancia para decidir reclamaciones de promoción, que el decreto pone en el consejo directivo. La movilidad entre establecimientos la resuelve la entidad territorial.")],
     "A",
     "El artículo 2.3.3.3.3.11 del Decreto 1075 establece que el establecimiento debe, «a través de consejo directivo», servir de instancia para decidir sobre las reclamaciones de estudiantes o padres en relación con la evaluación o promoción. El artículo 2.3.3.3.3.10, en cambio, le asigna a la entidad territorial certificada «resolver las reclamaciones que se presenten con respecto de la movilidad de estudiantes entre establecimientos educativos de su jurisdicción». El caso tiene dos condiciones: Laura ya agotó las instancias internas, y el desacuerdo de Andrés es entre dos colegios oficiales de Yopal. El distractor del consejo académico es atractivo porque ese consejo aprueba el SIEE, pero aprobar no es decidir reclamaciones.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.10, num. 4, y 2.3.3.3.3.11, num. 7.",
     "Reclamación por evaluación o promoción → consejo directivo. Reclamación por movilidad entre colegios de la jurisdicción → secretaría de educación.",
     [(D1075, "7. A través de consejo directivo servir de instancia para decidir sobre reclamaciones que presenten los estudiantes o sus padres de familia en relación con la evaluación o promoción.", "Decreto 1075, art. 2.3.3.3.3.11, num. 7"),
      (D1075, "4. Resolver las reclamaciones que se presenten con respecto de la movilidad de estudiantes entre establecimientos educativos de su jurisdicción.", "Decreto 1075, art. 2.3.3.3.3.10, num. 4"),
      (D1075, "1. Definir, adoptar y divulgar el sistema institucional de evaluación de estudiantes, después de su aprobación por el consejo académico.", "Decreto 1075, art. 2.3.3.3.3.11, num. 1")],
     "Evaluación y promoción")

# ------------------------------------------------------------ GAF-TALENTO · consecuencias de la evaluación de desempeño
caso("CK167", "La pregunta del coordinador nuevo",
     "En una reunión de directivos, un coordinador que llegó al cargo por concurso, y que antes era docente de aula en un colegio "
     "oficial, pregunta qué consecuencia tendría para él obtener una calificación inferior al 60 % en la evaluación de desempeño "
     "durante dos años consecutivos.")
item("CO201", "CK167", "GAF-TALENTO", 1,
     "Según el artículo 36 del Decreto 1278 de 2002, la respuesta correcta es que",
     [("sería excluido del escalafón y retirado del servicio, como ocurre con todo educador que obtiene esa calificación dos años seguidos.",
       "Es incorrecta. Esa es la consecuencia para los docentes y para los directivos que no provenían de la docencia estatal. Para el directivo que sí provenía de ella, el artículo prevé el regreso a la docencia."),
      ("sería regresado a la docencia una vez exista vacante, con el salario del grado y el nivel salarial que tenía en el escalafón.",
       "Es correcta. El artículo 36 dispone que los directivos con calificación inferior al 60 % durante dos años consecutivos, si provenían de la docencia estatal, regresan a la docencia una vez exista vacante, con el salario de su grado y nivel."),
      ("debería repetir el período de prueba en el cargo de coordinador y presentar una nueva evaluación al terminar el siguiente año.",
       "Es incorrecta. El período de prueba se aplica al nombramiento inicial tras el concurso; el artículo 36 no prevé repetirlo como consecuencia de la evaluación ordinaria de desempeño de un directivo ya vinculado.")],
     "B",
     "El artículo 36 del Decreto 1278 regula las consecuencias de la evaluación ordinaria de desempeño. Para los directivos docentes que obtengan una calificación inferior al 60 % durante dos años consecutivos distingue dos situaciones: si provenían de la docencia estatal, «serán regresados a la docencia una vez exista vacante», con el salario del grado y nivel que poseían; si no provenían de ella, serán excluidos del escalafón y retirados del servicio. La condición clave del caso es que el coordinador era docente de aula oficial. El distractor más fuerte aplica la regla de los docentes, que sí son excluidos y retirados.",
     "Decreto 1278 de 2002, art. 36, numeral 1.",
     "Directivo con menos del 60 % dos años seguidos: si venía de la docencia estatal, regresa a la docencia; si no, sale del escalafón y del servicio.",
     [(D1278, "Los directivos docentes que obtengan una calificación inferior al sesenta por ciento (60%) durante dos (2) años consecutivos, serán regresados a la docencia una vez exista vacante, si provenían de la docencia estatal; en cuyo caso percibirán el salario que corresponda a dicho cargo, de acuerdo con el grado y el nivel salarial que poseían.", "Decreto 1278, art. 36, num. 1"),
      (D1278, "Si no provenían de la docencia estatal, serán excluidos del Escalafón Docente y retirados del servicio.", "Decreto 1278, art. 36, num. 1")],
     "Talento humano")

# ------------------------------------------------------------ GCO-CONV · acciones de prevención (Decreto 1965, art. 37)
caso("CK168", "Las riñas a la salida",
     "En el último mes se han presentado varias riñas a la salida de la jornada de la tarde entre estudiantes de octavo y noveno. El "
     "comité escolar de convivencia encuentra que coinciden con la presencia de grupos de jóvenes del barrio que esperan a los "
     "estudiantes y que los docentes no tienen claro cómo actuar cuando ocurren. Usted, como coordinador e integrante del comité, debe "
     "proponer las acciones de prevención.")
item("CO202", "CK168", "GCO-CONV", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("proponer que el comité identifique los riesgos del clima escolar y del entorno, fortalezca la mitigación y diseñe un protocolo de atención.",
       "Es correcta (nivel avanzado). Recoge las tres acciones de prevención del artículo 37: identificar los riesgos a partir del clima escolar y de las características externas, fortalecer las acciones de mitigación y diseñar protocolos de atención oportuna."),
      ("proponer talleres de resolución de conflictos para octavo y noveno y una campaña de convivencia liderada por la orientación escolar.",
       "Es incorrecta (nivel satisfactorio). Son acciones formativas valiosas, pero genéricas: no parten del análisis de los riesgos del entorno que encontró el comité ni resuelven que los docentes no sepan cómo actuar cuando ocurre una riña."),
      ("proponer que los docentes vigilen la salida el resto del año y que se registren en el observador los nombres de los involucrados.",
       "Es incorrecta (nivel mínimo). La vigilancia puede contener momentáneamente las riñas y el registro deja constancia, pero ninguna de las dos acciones identifica riesgos, mitiga sus causas ni orienta a los docentes con un protocolo.")],
     "A",
     "El artículo 37 del Decreto 1965 define las acciones de prevención como las que buscan intervenir oportunamente en los comportamientos que podrían afectar la convivencia, para evitar que se vuelvan patrones de interacción. Señala tres: la identificación de los riesgos «a partir de las particularidades del clima escolar y del análisis de las características familiares, sociales, políticas, económicas y culturales externas», el fortalecimiento de las acciones de mitigación y «el diseño de protocolos para la atención oportuna e integral» de las situaciones más comunes. El caso da las pistas: riesgo del entorno y docentes sin claridad. El nivel avanzado responde a ambas; los otros niveles hacen talleres genéricos o solo vigilan.",
     "Decreto 1965 de 2013, art. 37, numerales 1 a 3.",
     "Prevención (Decreto 1965): identificar riesgos (clima escolar y entorno), fortalecer la mitigación y diseñar protocolos de atención.",
     [(D1965, "Se consideran acciones de prevención las que buscan intervenir oportunamente en los comportamientos que podrían afectar la realización efectiva de los Derechos Humanos, sexuales y reproductivos en el contexto escolar", "Decreto 1965, art. 37"),
      (D1965, "1. La identificación de los riesgos de ocurrencia de las situaciones más comunes que afectan la convivencia escolar y el ejercicio de los Derechos Humanos, sexuales y reproductivos, a partir de las particularidades del clima escolar y del análisis de las características familiares, sociales, políticas, económicas y culturales externas", "Decreto 1965, art. 37, num. 1"),
      (D1965, "2. El fortalecimiento de las acciones que contribuyan a la mitigación de las situaciones que afectan la convivencia escolar", "Decreto 1965, art. 37, num. 2"),
      (D1965, "3. El diseño de protocolos para la atención oportuna e integral de las situaciones más comunes que afectan la convivencia escolar", "Decreto 1965, art. 37, num. 3")],
     "Convivencia escolar", "ascenso 2024")

# ------------------------------------------------------------ PSI-INIC · iniciativa
caso("CK169", "Cuarenta estudiantes más",
     "En octubre, la secretaría de educación informa que el próximo año cerrará una escuela rural cercana y que unos cuarenta "
     "estudiantes de primaria serán matriculados en su sede. Todavía no hay instrucciones sobre salones, docentes ni transporte, y "
     "algunos docentes comentan que «ya se verá en enero».")
item("CO203", "CK169", "PSI-INIC", 2,
     "La actuación que mejor demuestra la competencia de iniciativa es",
     [("esperar las instrucciones de la secretaría para no tomar decisiones que deban cambiarse y, en enero, ubicar a los niños en los grupos con cupo.",
       "Es incorrecta. Evita decisiones prematuras, pero deja que el problema llegue sin preparación: en enero no habrá tiempo para resolver salones, transporte ni la llegada de los niños. Es lo contrario de anticiparse."),
      ("enviar un oficio a la secretaría advirtiendo que la sede no tiene capacidad y pidiendo que reubique a esos estudiantes en otra institución.",
       "Es incorrecta. Anticipa el problema, pero en lugar de proponer alternativas de solución lo devuelve a otra instancia, y puede dejar a los niños sin una respuesta cercana a su lugar de vivienda."),
      ("proponer al rector un plan de espacios, grupos, transporte e inducción de los niños y gestionar con la secretaría lo que no dependa de la sede.",
       "Es correcta. Se anticipa al problema y propone alternativas de solución desde su rol: organiza lo que depende de la institución y gestiona a tiempo lo que corresponde a la secretaría, como el transporte o los docentes.")],
     "C",
     "La guía de orientación de la CNSC define la iniciativa como «anticiparse a los problemas proponiendo alternativas de solución», y la Resolución 3842 la incluye entre las competencias comportamentales del directivo docente. En el caso, el problema ya es previsible en octubre: llegarán cuarenta niños sin que haya salones, grupos ni transporte definidos. La opción correcta actúa antes de que el problema ocurra y con propuestas concretas, distinguiendo lo que la sede puede resolver de lo que debe gestionar ante la secretaría. Esperar a enero es pasividad, y pedir la reubicación anticipa el problema pero no propone soluciones.",
     "Guía de orientación al aspirante CNSC 2022, competencia iniciativa; Resolución 3842 de 2022, 1.1.3.",
     "Iniciativa: anticiparse al problema con alternativas de solución concretas, no esperar instrucciones ni devolver el problema.",
     [(GCNSC, "Anticiparse a los problemas proponiendo alternativas de solución.", "Guía de orientación CNSC 2022, competencia iniciativa"),
      (R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3")],
     "Psicotécnica directiva")

orden = ["CO192", "CO193", "CO194", "CO195", "CO196", "CO197", "CO198", "CO199", "CO200", "CO201", "CO202", "CO203"]
items.sort(key=lambda it: orden.index(it["id"]))
lote = {"id": "coord-2026-12-18", "fecha": "2026-12-18", "cargo": "coordinador",
        "nota": "Lectura K029 (Decreto 1421: recursos por estudiante reportado en el Simat, líneas de inversión, instituciones privadas y responsabilidades del Ministerio) con cuatro ítems GCO-INCL. Rota GDI-ROL, GDI-GOB, GDI-PEI, GAC-ACOMP, GAC-SIEE, GAF-TALENTO, GCO-CONV y PSI-INIC. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-18.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
