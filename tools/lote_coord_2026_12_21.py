# -*- coding: utf-8 -*-
"""Decimosexto lote de coordinación (2026-12-21). Cubre la lectura K030 (Guía 34, cuadro de procesos y componentes:
relaciones con el entorno, procesos de la gestión académica y de la gestión administrativa y financiera) con cinco ítems
(GDI-AREAS, GAC-SEGUIM y GAF-TALENTO). Rota además GDI-COMPET (Resolución 3842: competencias de la gestión directiva),
GDI-AUTON (Ley 715, art. 7: competencias de la entidad territorial certificada frente al plan de mejoramiento),
GDI-PEI (Decreto 1075: modificaciones al PEI y segunda votación), GAC-ACOMP (Guía 34: evaluación en el aula),
GCO-COMUN (Ley 1620, art. 22: participación de la familia en el manual de convivencia), GAF-FONDOS (Decreto 1075:
contabilidad del Fondo de Servicios Educativos) y PSI-COMP (compromiso social e institucional).
Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la
de nivel avanzado).
Genera data/lotes/coord-2026-12-21.json. Citas: texto literal de fuentes/."""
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


G34, R3842, D1075, L715, L1620 = "guia34_mineducacion_2008", "resolucion_3842_2022_ocr", "decreto_1075_2015", "ley_715_2001", "ley_1620_2013"

# ------------------------------------------------------------ K030 · Guía 34: relaciones con el entorno
caso("CK170", "La alianza con la empresa de energía",
     "Una de las metas del plan de mejoramiento es que los estudiantes de la media técnica hagan prácticas reales. Usted logra que una "
     "empresa de energía de la región y la secretaría de educación firmen con el colegio un acuerdo para recibir practicantes y dotar el "
     "taller de electricidad. Al registrar la acción en la autoevaluación, el equipo de gestión discute en qué proceso de la Guía 34 se ubica.")
item("CO204", "CK170", "GDI-AREAS", 2,
     "Según el cuadro de procesos y componentes de la Guía 34, esa acción corresponde al proceso de",
     [("prácticas pedagógicas de la gestión académica, porque organiza actividades para que los estudiantes desarrollen sus competencias.",
       "Es incorrecta. Las prácticas en la empresa servirán al aprendizaje, pero lo que se registra es el acuerdo con otros estamentos. Prácticas pedagógicas sería correcto si la acción fuera organizar las opciones didácticas o los tiempos de aprendizaje del aula."),
      ("relaciones con el entorno de la gestión directiva, porque coordina esfuerzos con el sector productivo y las autoridades educativas.",
       "Es correcta. La Guía 34 define relaciones con el entorno como aunar y coordinar esfuerzos entre el establecimiento y otros estamentos para lograr los objetivos del PEI y del plan de mejoramiento; sus componentes incluyen autoridades educativas y sector productivo."),
      ("administración de la planta física y de los recursos, porque el acuerdo garantiza la dotación del taller de electricidad del colegio.",
       "Es incorrecta. La dotación es una consecuencia del acuerdo, no su naturaleza. Este proceso de la gestión administrativa sería el correcto si la acción fuera adquirir, mantener o hacer seguimiento al uso de los equipos del taller.")],
     "B",
     "En el cuadro de procesos y componentes de la Guía 34, el proceso «relaciones con el entorno» pertenece a la gestión directiva y se define como «aunar y coordinar esfuerzos entre el establecimiento y otros estamentos para cumplir su misión y lograr los objetivos específicos de su PEI y su plan de mejoramiento». Sus componentes son padres de familia, autoridades educativas, otras instituciones y sector productivo: en el caso intervienen la secretaría y una empresa. La Resolución 3842 le asigna además al coordinador apoyar estrategias para relacionar el establecimiento con otras entidades. Los distractores clasifican la acción por uno de sus efectos, el aprendizaje o la dotación, y no por lo que es.",
     "Guía 34 (2008), cuadro de procesos y componentes, gestión directiva; Resolución 3842 de 2022, 1.3.1, función 16.",
     "Relaciones con el entorno (gestión directiva): alianzas con padres, autoridades educativas, otras instituciones y sector productivo.",
     [(G34, "Aunar y coordinar esfuerzos entre el establecimiento y otros estamentos para cumplir su misión y lograr los objetivos específicos de su PEI y su plan de mejoramiento.", "Guía 34, cuadro de procesos, gestión directiva"),
      (G34, "Padres de familia, autoridades educativas, otras instituciones, sector productivo.", "Guía 34, cuadro de procesos, componentes de relaciones con el entorno"),
      (R3842, "Apoyar el diseño e implementación de estrategias para relacionar al establecimiento con las diferentes entidades orientadas a la atención comunitaria que promuevan el desarrollo de actividades educativas.", "Resolución 3842, 1.3.1, función 16")],
     "Áreas de gestión de la Guía 34")

# ------------------------------------------------------------ K030 · diseño pedagógico frente a prácticas pedagógicas
caso("CK171", "Un plan de estudios que es solo una lista",
     "Al revisar el plan de estudios de ciencias sociales, el consejo académico encuentra que para octavo solo hay una lista de temas: no "
     "dice en qué periodo se aborda cada uno, qué recursos se usarán ni cómo se evaluarán los aprendizajes. Las clases, en cambio, son "
     "variadas: los docentes usan debates, salidas de campo y proyectos.")
item("CO205", "CK171", "GDI-AREAS", 3,
     "Según la Guía 34, la debilidad que encontró el consejo académico se ubica en el proceso de",
     [("diseño pedagógico, porque es el que define qué se aprende en cada área y grado, cuándo, con qué recursos y cómo se evalúa.",
       "Es correcta. El vacío está en lo que el plan debe definir: el momento del aprendizaje, los recursos y la forma de evaluar. La Guía 34 asigna justamente esa definición al proceso de diseño pedagógico (curricular), cuyos componentes incluyen plan de estudios y evaluación."),
      ("prácticas pedagógicas, porque es el que organiza las opciones didácticas y el uso articulado de los recursos y los tiempos.",
       "Es incorrecta. Las prácticas pedagógicas tratan de cómo se organizan las actividades para aprender, y en el caso las clases son variadas. Esta opción sería la correcta si el problema fueran clases sin estrategias didácticas, no un plan incompleto."),
      ("seguimiento académico, porque es el que define los resultados de la evaluación, las calificaciones y la promoción del grado.",
       "Es incorrecta. El seguimiento académico mira los resultados de las actividades, como calificaciones o promoción. Aquí no hay resultados en discusión: falta definir de antemano cómo se evaluará, y eso es parte del diseño curricular.")],
     "A",
     "La Guía 34 define el proceso de diseño pedagógico (curricular), de la gestión académica, como «definir lo que los estudiantes van a aprender en cada área, asignatura, grado y proyecto transversal, el momento en el que lo van a aprender, los recursos a emplear, y la forma de evaluar los aprendizajes». El plan de octavo solo tiene los temas: le faltan el momento, los recursos y la forma de evaluar. Las prácticas pedagógicas, en cambio, organizan las actividades y las opciones didácticas, que en el caso funcionan bien. El ítem es de análisis porque las tres opciones son procesos académicos y la palabra «evaluación» aparece en varios: hay que leer qué falta exactamente.",
     "Guía 34 (2008), cuadro de procesos y componentes, gestión académica.",
     "Diseño pedagógico = qué, cuándo, con qué recursos y cómo se evalúa. Prácticas pedagógicas = cómo se organizan las actividades.",
     [(G34, "Definir lo que los estudiantes van a aprender en cada área, asignatura, grado y proyecto transversal, el momento en el que lo van a aprender, los recursos a emplear, y la forma de evaluar los aprendizajes.", "Guía 34, cuadro de procesos, diseño pedagógico"),
      (G34, "Opciones didácticas para las áreas, asignaturas y proyectos transversales, estrategias para las tareas escolares, uso articulado de los recursos y los tiempos para el aprendizaje.", "Guía 34, cuadro de procesos, componentes de prácticas pedagógicas")],
     "Procesos del área académica")

# ------------------------------------------------------------ K030 · seguimiento académico (ascenso 2024)
caso("CK172", "Los resultados en el mural",
     "Llegaron los resultados de la prueba Saber 11 y, como cada año, se publicaron en el mural de la sala de profesores con el puesto del "
     "colegio en el municipio. Los docentes comentan el puntaje, pero nadie los ha analizado por área ni se han definido acciones. "
     "Además, el colegio no sabe qué hacen sus egresados de los últimos tres años.")
item("CO206", "CK172", "GAC-SEGUIM", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("felicitar a los docentes de las áreas con mejores puntajes y pedirles a los demás un compromiso escrito para mejorar el resultado.",
       "Es incorrecta (nivel mínimo). Reacciona al puntaje, pero sin análisis pedagógico, y trata el resultado como asunto individual de cada docente. No hay uso pedagógico de la evaluación externa, ni apoyos para los estudiantes, ni seguimiento a egresados."),
      ("analizar con cada área los resultados de la prueba en una jornada pedagógica y archivar las conclusiones en las actas de área del año.",
       "Es incorrecta (nivel satisfactorio). Da un paso real hacia el uso pedagógico de la prueba, pero se queda en el diagnóstico: no se convierten las conclusiones en acciones de apoyo ni se atiende el vacío sobre los egresados."),
      ("liderar con el consejo académico el análisis por área, definir apoyos y recuperaciones con seguimiento e iniciar el registro de egresados.",
       "Es correcta (nivel avanzado). Atiende todo lo que la Guía 34 incluye en el seguimiento académico: uso pedagógico de las evaluaciones externas, actividades de recuperación y apoyos, y seguimiento a los egresados, con acciones colaborativas y verificables.")],
     "C",
     "La Guía 34 define el seguimiento académico como el proceso de «definir los resultados de las actividades» y le asigna componentes concretos: el seguimiento a los resultados académicos, a la asistencia y a los egresados, el «uso pedagógico de las evaluaciones externas» y las actividades de recuperación y apoyos pedagógicos. La Resolución 3842 pide al coordinador promover acciones de seguimiento al desempeño académico que generen acciones pedagógicas colaborativas. El nivel avanzado convierte el resultado en análisis, acciones y seguimiento, y cubre el vacío de los egresados; el satisfactorio analiza pero no actúa, y el mínimo solo reacciona al puntaje.",
     "Guía 34 (2008), cuadro de procesos y componentes, seguimiento académico; Resolución 3842 de 2022, 1.3.1, función 11.",
     "Seguimiento académico: resultados, asistencia, egresados, uso pedagógico de pruebas externas, recuperación y apoyos.",
     [(G34, "Seguimiento a los resultados académicos, a la asistencia de los estudiantes y a los egresados, uso pedagógico de las evaluaciones externas, actividades de recuperación y apoyos pedagógicos adicionales para estudiantes con necesidades educativas especiales.", "Guía 34, cuadro de procesos, componentes de seguimiento académico"),
      (R3842, "Promover acciones de seguimiento al desempeño académico y disciplinario de los estudiantes, que generen acciones pedagógicas colaborativas en favor de los estudiantes, donde participen docentes y familias.", "Resolución 3842, 1.3.1, función 11")],
     "Uso de resultados internos y externos", "ascenso 2024")

# ------------------------------------------------------------ K030 · talento humano frente a clima escolar
caso("CK173", "Cinco docentes nuevos en febrero",
     "En febrero llegan cinco docentes nombrados en período de prueba. Nadie les presentó el PEI ni el manual de convivencia, y dos de "
     "ellos se enteraron del horario el mismo día. En la autoevaluación, una docente propone registrar el problema en el proceso de clima "
     "escolar, «porque allí la Guía 34 habla de inducción».")
item("CO207", "CK173", "GAF-TALENTO", 3,
     "Según la Guía 34, la inducción de estos docentes se ubica en el proceso de",
     [("clima escolar de la gestión directiva, porque la inducción es uno de los componentes de ese proceso en el cuadro de la guía.",
       "Es incorrecta. Es cierto que la inducción aparece en clima escolar, pero allí se refiere a los nuevos estudiantes. La opción sería correcta si los recién llegados fueran estudiantes que no conocen la institución ni su manual."),
      ("talento humano de la gestión administrativa y financiera, porque se ocupa de las personas vinculadas al establecimiento.",
       "Es correcta. La Guía 34 define el talento humano como garantizar buenas condiciones de trabajo y desarrollo profesional a las personas vinculadas al establecimiento, y entre sus componentes están perfiles, inducción y formación."),
      ("prácticas pedagógicas de la gestión académica, porque los docentes nuevos deben conocer el modelo pedagógico de la institución.",
       "Es incorrecta. Conocer el modelo pedagógico es parte del contenido de la inducción, pero no convierte el problema en un asunto de prácticas pedagógicas, que organizan las actividades de aprendizaje de los estudiantes.")],
     "B",
     "El cuadro de la Guía 34 ubica el talento humano en la gestión administrativa y financiera y lo define como «garantizar buenas condiciones de trabajo y desarrollo profesional a las personas vinculadas al establecimiento educativo»; su primer grupo de componentes es «perfiles, inducción, formación y capacitación». La trampa del caso es real: el proceso de clima escolar también menciona la inducción, pero «inducción a los nuevos estudiantes». La clave está en quién llega: son docentes. La Resolución 3842 también le asigna al coordinador participar en la inducción a los docentes nuevos sobre el PEI y el manual de convivencia.",
     "Guía 34 (2008), cuadro de procesos y componentes (talento humano y clima escolar); Resolución 3842 de 2022, 1.3.1, función 15.",
     "Inducción de docentes = talento humano (gestión administrativa). Inducción de estudiantes = clima escolar (gestión directiva).",
     [(G34, "Garantizar buenas condiciones de trabajo y desarrollo profesional a las personas vinculadas al establecimiento educativo.", "Guía 34, cuadro de procesos, talento humano"),
      (G34, "Perfiles, inducción, formación y capacitación, asignación académica, pertenencia a la institución, evaluación del desempeño", "Guía 34, cuadro de procesos, componentes de talento humano"),
      (G34, "Pertenencia y participación, ambiente físico, inducción a los nuevos estudiantes, motivación hacia el aprendizaje", "Guía 34, cuadro de procesos, componentes de clima escolar"),
      (R3842, "Participar en la inducción a los docentes nuevos sobre el Proyecto Educativo Institucional", "Resolución 3842, 1.3.1, función 15")],
     "Talento humano")

# ------------------------------------------------------------ K030 · servicios complementarios frente a seguimiento académico
caso("CK174", "La ruta de la vereda El Charte",
     "Desde marzo, la ruta escolar que trae a los estudiantes de la vereda El Charte pasa solo tres días por semana, y la inasistencia de "
     "esos estudiantes se duplicó. En el comité de calidad, un docente propone tratar el tema en el proceso de seguimiento académico, "
     "«porque lo que está fallando es la asistencia».")
item("CO208", "CK174", "GDI-AREAS", 3,
     "Según la Guía 34, asegurar que el servicio de transporte se preste adecuadamente es un asunto del proceso de",
     [("administración de servicios complementarios, que busca su adecuada prestación para facilitar la asistencia de los estudiantes.",
       "Es correcta. El enunciado pregunta por la prestación del transporte, y la Guía 34 define este proceso como asegurar la adecuada prestación de los servicios complementarios para facilitar la asistencia; el transporte es uno de sus componentes."),
      ("seguimiento académico, que se encarga de los resultados de las actividades en términos de la asistencia de los estudiantes.",
       "Es incorrecta. El seguimiento a la asistencia sí es de este proceso y servirá para medir el problema, pero lo que pregunta el enunciado es cómo asegurar el servicio de transporte, que la guía ubica en otro proceso."),
      ("administración de la planta física y de los recursos, que busca buenas condiciones de dotación para la prestación de servicios.",
       "Es incorrecta. Este proceso cuida la infraestructura, los equipos y los suministros del colegio. Sería el correcto si el problema fuera, por ejemplo, el mantenimiento de un vehículo propio, no la prestación del servicio de transporte.")],
     "A",
     "En el cuadro de la Guía 34, la administración de servicios complementarios, de la gestión administrativa y financiera, busca «asegurar la adecuada prestación de los servicios complementarios disponibles en la institución educativa para facilitar la asistencia de los estudiantes», y sus componentes incluyen «servicios de transporte, restaurante, cafetería y salud». El seguimiento académico también menciona la asistencia, pero como resultado que se mide. El ítem es de análisis: la palabra clave del enunciado es «servicio de transporte». Medir la inasistencia es seguimiento académico; asegurar que la ruta funcione es servicio complementario.",
     "Guía 34 (2008), cuadro de procesos y componentes, gestión administrativa y financiera.",
     "Transporte, restaurante, cafetería y salud = servicios complementarios. Medir la asistencia = seguimiento académico.",
     [(G34, "Asegurar la adecuada prestación de los servicios complementarios disponibles en la institución educativa para facilitar la asistencia de los estudiantes, mejorar sus procesos de aprendizaje y desarrollar sus competencias.", "Guía 34, cuadro de procesos, administración de servicios complementarios"),
      (G34, "Servicios de transporte, restaurante, cafetería y salud (enfermería, odontología, psicología)", "Guía 34, cuadro de procesos, componentes de servicios complementarios"),
      (G34, "Definir los resultados de las actividades en términos de asistencia de los estudiantes, calificaciones, pertinencia de la formación recibida, promoción y recuperación de problemas de aprendizaje.", "Guía 34, cuadro de procesos, seguimiento académico")],
     "Áreas y procesos de gestión")

# ------------------------------------------------------------ GDI-COMPET · competencias de la gestión directiva (Res. 3842)
caso("CK175", "La evidencia del plan de acción",
     "En su portafolio de período de prueba, usted presenta esta evidencia: «Formulé con el rector el plan de acción anual de la sede, en "
     "función del PEI y de las directrices de la secretaría de educación, y lo ejecuté guiando a la comunidad hacia las metas fijadas». "
     "El evaluador le pide indicar el área de gestión y las competencias que se demuestran con ella.")
item("CO209", "CK175", "GDI-COMPET", 3,
     "Según la Resolución 3842 de 2022, lo correcto es ubicar la evidencia en la gestión",
     [("académica, cuyas dos competencias son pedagogía y didáctica, e innovación y direccionamiento académico.",
       "Es incorrecta. El término «direccionamiento» confunde, pero la gestión académica organiza los procesos de enseñanza y aprendizaje y el currículo. La evidencia trata de orientar el establecimiento según el PEI y de guiar a la comunidad hacia las metas."),
      ("comunitaria, cuyas dos competencias son comunicación institucional, e interacción con la comunidad y el entorno.",
       "Es incorrecta. Mencionar las directrices de la secretaría no vuelve comunitaria la evidencia: la gestión comunitaria conduce las relaciones con el entorno y crea redes de apoyo, mientras que aquí se planea y ejecuta la marcha del establecimiento."),
      ("directiva, cuyas dos competencias son planeación y organización, y ejecución, según el manual de funciones.",
       "Es correcta. La gestión directiva comprende orientar y dirigir el establecimiento en función del PEI y las directrices de las autoridades, y guiar a la comunidad hacia las metas; sus dos competencias son planeación y organización, y ejecución.")],
     "C",
     "La Resolución 3842 señala que las competencias funcionales del directivo se demuestran en cuatro áreas. La gestión directiva «comprende competencias para orientar y dirigir el establecimiento educativo en función del Proyecto Educativo Institucional — (PEI) y las directrices de las autoridades del sector», e involucra la capacidad de guiar a la comunidad hacia las metas; sus competencias son «a) Planeación y Organización. b) Ejecución.» La evidencia, formular y ejecutar el plan de acción, encaja exactamente. El ítem es de análisis en dos pasos: ubicar el área y recordar sus competencias, sin dejarse llevar por la palabra «direccionamiento», que pertenece a la gestión académica.",
     "Resolución 3842 de 2022, 1.1.2 Competencias funcionales.",
     "Directiva: planeación y organización + ejecución. Académica: pedagogía y didáctica + innovación y direccionamiento académico.",
     [(R3842, "Comprende competencias para orientar y dirigir el establecimiento educativo en función del Proyecto Educativo Institucional — (PEI) y las directrices de las autoridades del sector.", "Resolución 3842, 1.1.2, gestión directiva"),
      (R3842, "a) Planeación y Organización. b) Ejecución.", "Resolución 3842, 1.1.2, competencias de la gestión directiva"),
      (R3842, "a) Pedagogía y Didáctica. b) Innovación y Direccionamiento Académico", "Resolución 3842, 1.1.2, competencias de la gestión académica"),
      (R3842, "a) Comunicación Institucional, b) Interacción con la Comunidad y el Entorno.", "Resolución 3842, 1.1.2, competencias de la gestión comunitaria")],
     "Competencias funcionales del directivo")

# ------------------------------------------------------------ GDI-AUTON · la entidad territorial y el plan de mejoramiento (Ley 715, art. 7)
caso("CK176", "«Que la secretaría nos haga el plan»",
     "Terminada la autoevaluación, el rector propone enviar los resultados a la secretaría de educación de la entidad territorial "
     "certificada para que ella redacte el plan de mejoramiento del colegio, «porque así no nos equivocamos». Un docente le responde que "
     "la secretaría no tiene nada que ver con ese plan, porque «es un asunto de nuestra autonomía».")
item("CO210", "CK176", "GDI-AUTON", 2,
     "Según la Ley 715 de 2001 y la Guía 34, lo que usted como coordinador aclara sobre la secretaría de educación es que",
     [("le corresponde promover la ejecución de los planes de mejoramiento de sus instituciones y acompañarlas en su desarrollo.",
       "Es correcta. La Ley 715 asigna a los municipios certificados promover la aplicación y ejecución de los planes de mejoramiento, y la Guía 34 espera que las secretarías acompañen a las instituciones en el desarrollo de esos planes, sin reemplazarlas."),
      ("le corresponde redactar y aprobar el plan de mejoramiento de cada institución, con base en los resultados de su autoevaluación.",
       "Es incorrecta. Ni la Ley 715 ni la Guía 34 le asignan a la secretaría redactar el plan de cada colegio: la ley habla de promover su aplicación y la guía de acompañar. Elaborarlo es parte de la ruta de mejoramiento de la propia institución."),
      ("no le corresponde ninguna función frente al plan, porque su formulación y ejecución hacen parte de la autonomía institucional.",
       "Es incorrecta. Es cierto que el plan lo elabora la institución, pero eso no deja a la secretaría sin papel: la Ley 715 le asigna promover la aplicación de los planes y prestar asistencia técnica a las instituciones cuando haya lugar.")],
     "A",
     "El artículo 7 de la Ley 715 de 2001 asigna a los distritos y municipios certificados, entre otras, la competencia de «promover la aplicación y ejecución de los planes de mejoramiento de la calidad en sus instituciones» y la de «prestar asistencia técnica y administrativa a las instituciones educativas cuando a ello haya lugar». La Guía 34 añade que la intención es que las secretarías «acompañen sus instituciones educativas en el desarrollo de sus planes de mejoramiento institucional». Ninguna de las dos fuentes traslada a la secretaría la elaboración del plan, ni deja a la institución sola: promover y acompañar son las palabras clave.",
     "Ley 715 de 2001, art. 7, numerales 7.9 y 7.11; Guía 34 (2008), presentación.",
     "Plan de mejoramiento: lo elabora la institución; la secretaría certificada promueve su ejecución, acompaña y presta asistencia técnica.",
     [(L715, "7.11. Promover la aplicación y ejecución de los planes de mejoramiento de la calidad en sus instituciones.", "Ley 715, art. 7, num. 7.11"),
      (L715, "7.9. Prestar asistencia técnica y administrativa a las instituciones educativas cuando a ello haya lugar.", "Ley 715, art. 7, num. 7.9"),
      (G34, "Nuestra intención es que sean las mismas secretarías de educación, quienes a su vez acompañen sus instituciones educativas en el desarrollo de sus planes de mejoramiento institucional.", "Guía 34, presentación")],
     "Autonomía y competencias de la entidad territorial")

# ------------------------------------------------------------ GDI-PEI · modificaciones al PEI y segunda votación (Decreto 1075)
caso("CK177", "La propuesta que el consejo no aceptó",
     "El consejo estudiantil, apoyado por la asociación de padres, pidió al rector modificar los principios y fundamentos del PEI para "
     "incluir el cuidado del río Cravo Sur. Tras la discusión con los estamentos, el consejo directivo, previa consulta con el consejo "
     "académico, votó y no aceptó la propuesta. Los estudiantes le preguntan a usted si el trámite terminó.")
item("CO211", "CK177", "GDI-PEI", 3,
     "Según el artículo 2.3.3.1.4.2 del Decreto 1075, lo que usted les responde es que",
     [("el trámite terminó, porque la decisión sobre las modificaciones del PEI le corresponde al consejo directivo tras consultar al académico.",
       "Es incorrecta. Describe bien la regla general del numeral 3, pero olvida la excepción: cuando la modificación no aceptada toca los principios y fundamentos del PEI, la norma ordena una segunda votación."),
      ("la propuesta debe someterse a una segunda votación, porque toca los principios y fundamentos del PEI y no fue aceptada.",
       "Es correcta. Los principios y fundamentos son el numeral 1 del contenido del PEI, y para las materias de los numerales 1, 3, 5, 7 y 8 las propuestas no aceptadas por el consejo directivo deben someterse a una segunda votación."),
      ("la propuesta debe enviarse a la secretaría de educación, porque solo ella decide cuando el consejo directivo rechaza una modificación.",
       "Es incorrecta. El decreto no traslada la decisión a la secretaría de educación: el PEI se adopta y se modifica dentro de la institución, con la participación de sus estamentos y una segunda votación en los casos que la norma señala.")],
     "B",
     "El artículo 2.3.3.1.4.2 del Decreto 1075 establece que las modificaciones al PEI pueden ser solicitadas al rector por cualquier estamento y que el consejo directivo decide, previa consulta con el consejo académico. Pero añade una excepción: «si se trata de materias relacionadas con los numerales 1, 3, 5, 7 y 8», las propuestas no aceptadas «deberán ser sometidas a una segunda votación», con un plazo que permita consultar a los estamentos. El numeral 1 del artículo anterior son «los principios y fundamentos». El ítem es de análisis en dos pasos: identificar el numeral que toca la propuesta y aplicar la excepción, no solo la regla general.",
     "Decreto 1075 de 2015, arts. 2.3.3.1.4.1, num. 1, y 2.3.3.1.4.2, num. 3.",
     "PEI: si se rechaza una modificación de los numerales 1, 3, 5, 7 u 8 (principios, objetivos, planes de estudio, manual, gobierno escolar), va a segunda votación.",
     [(D1075, "Las modificaciones al proyecto educativo institucional podrán ser solicitadas al rector por cualquiera de los estamentos de la comunidad educativa.", "Decreto 1075, art. 2.3.3.1.4.2, num. 3"),
      (D1075, "Si se trata de materias relacionadas con los numerales 1, 3, 5, 7 y 8 del ARTÍCULO anterior del presente Decreto, las propuestas de modificación que no hayan sido aceptadas por el Consejo Directivo deberán ser sometidas a una segunda votación", "Decreto 1075, art. 2.3.3.1.4.2, num. 3"),
      (D1075, "1. Los principios y fundamentos que orientan la acción de la comunidad educativa en la institución.", "Decreto 1075, art. 2.3.3.1.4.1, num. 1")],
     "Proyecto educativo institucional")

# ------------------------------------------------------------ GAC-ACOMP · evaluación en el aula (ascenso 2024)
caso("CK178", "La evaluación que se aplica de vez en cuando",
     "En la autoevaluación, el componente de evaluación en el aula quedó así: el sistema de evaluación es conocido por la comunidad y los "
     "docentes eligen estrategias según las características de sus estudiantes, pero solo las aplican ocasionalmente; la mayoría de las "
     "notas sale de un examen final por periodo. Usted orienta las reuniones de área del próximo semestre.")
item("CO212", "CK178", "GAC-ACOMP", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a cada área que reemplace el examen final por talleres en clase y que entregue al final del semestre un informe de notas.",
       "Es incorrecta (nivel mínimo). Cambia un instrumento por otro sin acordar criterios ni hacer seguimiento, y el informe final llega cuando ya no se puede ajustar nada. No mueve el componente hacia una evaluación permanente."),
      ("presentar en las reuniones de área el resultado de la autoevaluación y recordar a los docentes que el sistema exige evaluar de forma continua.",
       "Es incorrecta (nivel satisfactorio). Socializa el diagnóstico y la norma institucional, lo que es necesario, pero se queda en la recomendación: no hay acuerdos, seguimiento ni revisión del sistema según la diversidad de los estudiantes."),
      ("acordar con cada área estrategias de evaluación permanente, hacer seguimiento a su uso y revisar con ellas el sistema según los estudiantes.",
       "Es correcta (nivel avanzado). Lleva el componente hacia el nivel más alto que describe la Guía 34: evaluación aplicada permanentemente, con seguimiento y con revisión periódica del sistema según la diversidad, desde la función de orientar las reuniones de área.")],
     "C",
     "La Guía 34 describe la escala del componente de evaluación en el aula. En el nivel que muestra el caso, los mecanismos son conocidos y las estrategias se eligen según la población, «pero sólo se aplican ocasionalmente». En el nivel más alto, el sistema «se aplica permanentemente», se hace seguimiento y la institución lo «evalúa periódicamente» y lo ajusta según la diversidad de los estudiantes. La Resolución 3842 le asigna al coordinador orientar las reuniones de área para promover la coherencia de las prácticas con lo institucional. El nivel avanzado acuerda, hace seguimiento y revisa; el satisfactorio solo informa, y el mínimo cambia un instrumento sin acompañar.",
     "Guía 34 (2008), anexo 1, gestión académica, componente evaluación en el aula; Resolución 3842 de 2022, 1.3.1, función 10.",
     "Evaluación en el aula: de «se aplica ocasionalmente» a «se aplica permanentemente, con seguimiento y revisión según la diversidad».",
     [(G34, "se eligen estrategias de evaluación de acuerdo con las características de la población, pero sólo se aplican ocasionalmente.", "Guía 34, anexo 1, evaluación en el aula"),
      (G34, "El sistema de evaluación del rendimiento académico de la institución se aplica permanentemente. Se hace seguimiento y se cuenta con un buen sistema de información.", "Guía 34, anexo 1, evaluación en el aula"),
      (G34, "la institución evalúa periódicamente este sistema y lo ajusta de acuerdo con las necesidades de la diversidad de los estudiantes.", "Guía 34, anexo 1, evaluación en el aula"),
      (R3842, "Orientar las reuniones de área, de ciclos y de otros equipos pedagógicos escolares, para promover la coherencia de las prácticas pedagógicas con los propósitos de los diferentes planes y programas institucionales", "Resolución 3842, 1.3.1, función 10")],
     "Acompañamiento pedagógico", "ascenso 2024")

# ------------------------------------------------------------ GCO-COMUN · la familia y el manual de convivencia (ascenso 2024)
caso("CK179", "Un manual que los padres no conocían",
     "El comité de convivencia terminó en noviembre la actualización del manual de convivencia. En la entrega de informes, varios padres "
     "reclaman que nunca fueron consultados y que se enteraron de los cambios por sus hijos. El rector le encarga a usted organizar cómo "
     "se hará la próxima revisión del manual, prevista para el segundo semestre.")
item("CO213", "CK179", "GCO-COMUN", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("organizar la revisión con la participación de las familias a través de las instancias definidas en el PEI, con un cronograma conocido por todos.",
       "Es correcta (nivel avanzado). La Ley 1620 establece como deber de la familia participar en la revisión y ajuste del manual a través de las instancias de participación del PEI; organizarlo así, con tiempos conocidos, responde al reclamo y a la norma."),
      ("enviar a cada familia una circular con los cambios aprobados, para que los firmen y se comprometan a cumplir el manual de convivencia.",
       "Es incorrecta (nivel mínimo). Informa a las familias y recuerda su deber de cumplir el manual, pero las trata como destinatarias de una decisión ya tomada y no les abre la participación que la norma prevé en la revisión."),
      ("invitar a la presidenta del consejo de padres a la última sesión del comité, para que revise el documento antes de su aprobación final.",
       "Es incorrecta (nivel satisfactorio). Incluye a una representante de las familias, lo que es un avance, pero llega al final del proceso y con una sola persona; la participación de las familias en la revisión queda reducida a un visto bueno.")],
     "A",
     "El artículo 22 de la Ley 1620 de 2013 enumera los deberes de la familia en el Sistema Nacional de Convivencia Escolar. Uno de ellos es «participar en la revisión y ajuste del manual de convivencia a través de las instancias de participación definidas en el proyecto educativo institucional», y otro, cumplir las obligaciones del manual. Para que la familia pueda cumplir el primero, la institución debe abrirle esos espacios desde el inicio. El nivel avanzado organiza la participación por las instancias del PEI y con tiempos claros; el satisfactorio invita tarde a una sola representante, y el mínimo solo pide firmar lo ya decidido.",
     "Ley 1620 de 2013, art. 22, numerales 4 y 6.",
     "Familia y manual de convivencia: participa en su revisión y ajuste por las instancias del PEI, no solo firma lo aprobado.",
     [(L1620, "4. Participar en la revisión y ajuste del manual de convivencia a través de las instancias de participación definidas en el proyecto educativo institucional del establecimiento educativo.", "Ley 1620, art. 22, num. 4"),
      (L1620, "6. Cumplir con las condiciones y obligaciones establecidas en el manual de convivencia y responder cuando su hijo incumple alguna de las normas allí definidas.", "Ley 1620, art. 22, num. 6")],
     "Participación de la familia en la convivencia", "ascenso 2024")

# ------------------------------------------------------------ GAF-FONDOS · contabilidad del Fondo (Decreto 1075)
caso("CK180", "Sin plata para el contador",
     "Usted es coordinador de una institución rural pequeña. El rector le cuenta que el contrato del contador del Fondo de Servicios "
     "Educativos vence y que el presupuesto ya no alcanza para pagar uno solo. A diez minutos queda otra institución rural en la misma "
     "situación. El rector le pide revisar qué permite la norma antes de reunirse con el consejo directivo.")
item("CO214", "CK180", "GAF-FONDOS", 2,
     "Según el Decreto 1075 de 2015, lo que usted le informa al rector es que",
     [("la contabilidad del Fondo debe asumirla la secretaría de educación, porque a ella le corresponde el control interno de los fondos.",
       "Es incorrecta. La entidad territorial ejerce el control interno, la asesoría y el apoyo contable y fija las condiciones del proceso, pero el decreto no le traslada la contabilidad: los fondos deben llevarla."),
      ("la institución puede celebrar un acuerdo con la otra institución rural para contratar en conjunto los servicios contables.",
       "Es correcta. El parágrafo del artículo 2.3.1.6.3.16 permite que dos o más establecimientos celebren acuerdos entre sí para contratar conjuntamente los servicios contables, con el fin de optimizar el uso de los recursos."),
      ("la institución puede suspender la contabilidad mientras publique cada mes la ejecución del presupuesto en un lugar visible.",
       "Es incorrecta. Publicar la ejecución es una obligación de rendición de cuentas distinta, que no reemplaza la contabilidad. El decreto exige que los fondos estatales lleven contabilidad según las normas del Contador General.")],
     "B",
     "El artículo 2.3.1.6.3.16 del Decreto 1075 ordena que los fondos de servicios educativos estatales «deben llevar contabilidad» según las normas del Contador General de la Nación, y su parágrafo prevé que, «con el fin de optimizar el uso de los recursos, dos o más establecimientos educativos podrán celebrar acuerdos entre sí con el fin de contratar conjuntamente los servicios contables requeridos». El artículo 2.3.1.6.3.18 le asigna a la entidad territorial el control interno, la asesoría y el apoyo contable, sin quitarle al Fondo su obligación. La solución que la norma ofrece al caso es el acuerdo entre las dos instituciones rurales.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.16 y 2.3.1.6.3.18.",
     "Contabilidad del Fondo: obligatoria; dos o más establecimientos pueden contratar juntos los servicios contables.",
     [(D1075, "Los fondos de servicios educativos estatales deben llevar contabilidad de acuerdo con las normas vigentes expedidas por el Contador General de la Nación.", "Decreto 1075, art. 2.3.1.6.3.16"),
      (D1075, "Con el fin de optimizar el uso de los recursos, dos o más establecimientos educativos podrán celebrar acuerdos entre sí con el fin de contratar conjuntamente los servicios contables requeridos.", "Decreto 1075, art. 2.3.1.6.3.16, parágrafo"),
      (D1075, "corresponde a las entidades territoriales certificadas en educación ejercer el control interno, brindar asesoría y apoyo administrativo, contractual, financiero, presupuestal y contable", "Decreto 1075, art. 2.3.1.6.3.18")],
     "Fondo de Servicios Educativos")

# ------------------------------------------------------------ PSI-COMP · compromiso social e institucional
caso("CK181", "Las familias que trabajan de lunes a sábado",
     "En una sede rural, la mayoría de las familias trabaja en fincas ganaderas de lunes a sábado al mediodía y no puede asistir a las "
     "reuniones de entrega de informes, que se programan los martes en la mañana. En el último periodo asistió el 30 % de los acudientes. "
     "Los docentes de la sede están dispuestos a ajustar el horario si se organiza con tiempo.")
item("CO215", "CK181", "PSI-COMP", 2,
     "La actuación que mejor demuestra la competencia de compromiso social e institucional es",
     [("mantener la reunión del martes, porque está en el cronograma, y enviar el informe con los estudiantes a quienes no asistan.",
       "Es incorrecta. Cumple el cronograma y hace llegar el informe, pero no atiende la necesidad de la comunidad: las familias siguen sin poder conversar con los docentes sobre el proceso de sus hijos, que es el propósito institucional de la entrega."),
      ("solicitar a la secretaría de educación que fije un día distinto para la sede, porque el cronograma institucional no depende de usted.",
       "Es incorrecta. Reconoce el problema, pero lo traslada a otra instancia sin proponer una solución viable desde la institución, cuando el rector y los docentes pueden ajustar el horario de la sede en el marco de la jornada."),
      ("proponer al rector un horario ajustado al de las familias, acordarlo con los docentes y avisarlo con tiempo a los acudientes.",
       "Es correcta. Pone las necesidades de la comunidad y el propósito institucional por encima de la comodidad del cronograma, y lo hace por el conducto regular, con el acuerdo de los docentes y con información oportuna a las familias.")],
     "C",
     "El compromiso social e institucional es una de las siete competencias comportamentales que la Resolución 3842 exige al directivo docente. En una prueba de juicio situacional se reconoce en la conducta que pone las necesidades de la comunidad y la misión de la institución en el centro de las decisiones, y actúa para atenderlas dentro del marco institucional. En el caso, el horario impide la participación de las familias: el directivo comprometido busca una solución viable con el rector y los docentes. Mantener el horario cumple la forma pero no el propósito, y trasladar el problema a otra instancia evita asumir la responsabilidad.",
     "Resolución 3842 de 2022, 1.1.3 Competencias comportamentales.",
     "Compromiso social e institucional: ajustar lo que está a su alcance para responder a las necesidades de la comunidad, por el conducto regular.",
     [(R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3")],
     "Psicotécnica directiva")

orden = ["CO204", "CO205", "CO206", "CO207", "CO208", "CO209", "CO210", "CO211", "CO212", "CO213", "CO214", "CO215"]
items.sort(key=lambda it: orden.index(it["id"]))
lote = {"id": "coord-2026-12-21", "fecha": "2026-12-21", "cargo": "coordinador",
        "nota": "Lectura K030 (Guía 34, cuadro de procesos y componentes: relaciones con el entorno, gestión académica y gestión administrativa y financiera) con cinco ítems (GDI-AREAS, GAC-SEGUIM, GAF-TALENTO). Rota GDI-COMPET, GDI-AUTON, GDI-PEI, GAC-ACOMP, GCO-COMUN, GAF-FONDOS y PSI-COMP. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-21.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
