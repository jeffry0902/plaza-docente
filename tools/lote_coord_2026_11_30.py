# -*- coding: utf-8 -*-
"""Séptimo lote de coordinación (2026-11-30). Cubre la lectura K016 (Guía 34: grupos étnicos en el gobierno escolar y el
manual de convivencia; 1.6 Relaciones más dinámicas con otras entidades y organizaciones; 1.7 Uso de referentes nacionales
para mejorar) con cinco ítems. Rota GDI-COMPET (la familia con menos ítems), GAC-SIEE (escala de valoración), GAF-TALENTO
(control y novedades del personal), GAF-FONDOS (tesorería del Fondo), GCO-CONV (ciberacoso tipo II), GCO-INCL (traslado de
un estudiante con PIAR) y PSI-LID (liderazgo directivo). Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024
(cada opción es un nivel de desempeño; la correcta es la de nivel avanzado). Genera data/lotes/coord-2026-11-30.json.
Citas: texto literal de fuentes/."""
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
D1965, D1421 = "decreto_1965_2013", "decreto_1421_2017"
K016 = "Guía 34, 1.5 (grupos étnicos), 1.6 Relaciones con otras entidades y 1.7 Uso de referentes nacionales"

# ------------------------------------------------------------ K016 · Guía 34, entidades, grupos étnicos y referentes nacionales
caso("CK64", "Sin desayuno y sin psicólogo",
     "En la sede de primaria, los docentes le reportan a usted como coordinador que varios niños llegan sin desayunar y se duermen en clase, y que dos "
     "estudiantes de cuarto muestran señales de tristeza profunda desde que sus familias se separaron. La institución no tiene psicólogo y la orientadora "
     "atiende tres sedes. Algunos docentes proponen hacer una colecta mensual para comprar refrigerios.")
item("CO096", "CK64", "GCO-COMUN", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("apoyar la colecta de los docentes y organizar con ellos un turno para repartir los refrigerios a los niños que llegan sin desayunar.",
       "Es incorrecta (nivel mínimo). Es un gesto solidario que alivia el síntoma por unos días, pero depende de la buena voluntad de los docentes y deja sin atender la necesidad de apoyo psicológico; no gestiona ningún servicio."),
      ("remitir a la orientadora los casos de los dos estudiantes y pedir a las familias que mejoren la alimentación de los niños en casa.",
       "Es incorrecta (nivel satisfactorio). Activa la ruta interna y comunica a las familias, pero se queda dentro de la institución: no busca a las entidades que prestan apoyo nutricional y psicológico, que es lo que el caso necesita."),
      ("proponer al rector una estrategia con las entidades de apoyo nutricional y psicológico del municipio y hacer seguimiento a la atención.",
       "Es correcta (nivel avanzado). Reconoce que el problema supera lo que la institución puede resolver sola y gestiona, con el rector, relaciones con las entidades que prestan esos servicios complementarios, con seguimiento a su prestación.")],
     "C",
     "La Guía 34 (1.6) dice que los establecimientos no están solos: el rector y su equipo directivo deben establecer relaciones con autoridades y entidades que prestan servicios complementarios, como el apoyo nutricional y la asistencia psicológica, para obtenerlos, mantenerlos o hacerles seguimiento, porque esas relaciones permiten resolver problemas que la institución no puede solucionar por sí misma. La Resolución 3842 asigna al coordinador apoyar estrategias para relacionar al establecimiento con entidades orientadas a la atención comunitaria. El nivel avanzado gestiona la atención con esas entidades y la sigue; remitir a orientación es un paso interno necesario pero insuficiente, y la colecta solo cubre un síntoma.",
     "Guía 34 MEN (2008), 1.6; Resolución 3842 de 2022, 1.3.1, función 16.",
     "Problemas que la institución no resuelve sola (nutrición, salud, apoyo psicológico): relaciones con entidades que prestan servicios complementarios.",
     [(G34, "el rector o director y su equipo directivo deben establecer relaciones con diversas autoridades y entidades que prestan servicios complementarios, ya sea para obtenerlos, mantenerlos o hacerles seguimiento", K016),
      (G34, "Estas relaciones de colaboración permiten enfrentar y resolver problemas que el establecimiento educativo no puede solucionar por sí mismo.", K016),
      (R3842, "Apoyar el diseño e implementación de estrategias para relacionar al establecimiento con las diferentes entidades orientadas a la atención comunitaria", "Resolución 3842, 1.3.1, función 16")],
     "Relación con el entorno", "ascenso 2024")

caso("CK65", "Un manual que no los nombra",
     "La institución, que no es etnoeducativa, recibe cada año más estudiantes de un resguardo indígena cercano. Al revisar el manual de convivencia, el "
     "comité encuentra que la sanción por «uso de prendas y accesorios ajenos al uniforme» se ha aplicado a estudiantes que llevan collares y pintura facial "
     "propios de su pueblo. Un docente propone mantener el manual tal como está «para que todos sean iguales»; otro, hacer un manual aparte solo para ellos.")
item("CO097", "CK65", "GDI-PEI", 3,
     "De acuerdo con la Guía 34, lo que usted como coordinador orienta en la revisión del manual es",
     [("conservar la misma norma para todos los estudiantes, porque el manual garantiza la igualdad cuando se aplica sin ninguna excepción.",
       "Es incorrecta. Confunde igualdad con uniformidad: la Guía 34 pide tener en cuenta las creencias, tradiciones y costumbres de los grupos étnicos al definir el manual, y una norma ciega a ellas termina sancionando su identidad cultural."),
      ("redactar un manual de convivencia aparte para los estudiantes indígenas, que adopten las autoridades tradicionales del resguardo.",
       "Es incorrecta. Reconoce la diferencia, pero fragmenta la institución en dos reglamentos y traslada a otra autoridad una decisión del gobierno escolar; la Guía 34 pide incluir esas tradiciones en el manual del propio establecimiento."),
      ("ajustar el manual del establecimiento, con esas familias, para que tenga en cuenta sus creencias, tradiciones y costumbres.",
       "Es correcta. Aplica lo que dice la Guía 34: las creencias, tradiciones y costumbres de los grupos étnicos deben tenerse en cuenta en las instancias del gobierno escolar y en la definición del manual de convivencia del establecimiento.")],
     "C",
     "El caso exige dos pasos. Primero, reconocer que el problema no es de disciplina sino de pertinencia cultural: la Guía 34 parte de que Colombia es pluriétnica y multicultural y pide que las creencias, tradiciones y costumbres de los grupos étnicos se tengan en cuenta en el gobierno escolar y en la definición del manual de convivencia de los establecimientos. Segundo, elegir la vía institucional: se ajusta el manual del propio establecimiento, con participación de las familias, sin crear un reglamento paralelo. Mantener la norma «igual para todos» sanciona la identidad; un manual aparte rompe la unidad de la comunidad educativa. En la CNSC, el enfoque diferencial se incorpora dentro de las instancias, no por fuera de ellas.",
     "Guía 34 MEN (2008), 1.5 (grupos étnicos).",
     "Grupos étnicos: sus creencias, tradiciones y costumbres se tienen en cuenta en el gobierno escolar y en el manual de convivencia del establecimiento.",
     [(G34, "las creencias, tradiciones y costumbres de los grupos étnicos deben tenerse en cuenta en la organización y funcionamiento de las diferentes instancias del gobierno escolar, así como en la definición del manual de convivencia de los establecimientos educativos", K016),
      (G34, "nuestro país es pluriétnico y multicultural y, por tanto, la atención educativa para estas poblaciones debe darse mediante estrategias pedagógicas acordes con su cultura, lengua y tradiciones", K016)],
     "Enfoque diferencial en el manual")

caso("CK66", "«Calidad es sacar buen puntaje»",
     "En una jornada pedagógica, al presentar el plan de mejoramiento, un docente afirma que el sistema de aseguramiento de la calidad del Ministerio «se "
     "reduce a las pruebas Saber: evalúan a los estudiantes y clasifican a los colegios». El rector le pide a usted como coordinador que aclare, con base en "
     "la Guía 34, cuáles son los elementos de ese sistema.")
item("CO098", "CK66", "GDI-MEJORA", 2,
     "Según la Guía 34, los tres elementos que constituyen el sistema de aseguramiento de la calidad son",
     [("la autoevaluación institucional, la elaboración del plan de mejoramiento y el seguimiento periódico a sus resultados en cada sede.",
       "Es incorrecta. Son las etapas de la ruta de mejoramiento continuo de cada establecimiento, no los elementos del sistema nacional de aseguramiento; es un distractor cercano porque ambos hablan de mejorar."),
      ("los estándares básicos de competencias, la aplicación de las pruebas Saber a los estudiantes y la clasificación de los colegios.",
       "Es incorrecta. Reproduce la idea del docente: reduce la evaluación a los estudiantes y cambia el mejoramiento por una clasificación; el sistema evalúa también a docentes, directivos e instituciones y busca mejorar."),
      ("los estándares y orientaciones, la evaluación de estudiantes, docentes, directivos e instituciones, y el mejoramiento.",
       "Es correcta. Es la composición que da la Guía 34: estándares y orientaciones, evaluación de estudiantes, docentes, directivos e instituciones, y mejoramiento.")],
     "C",
     "La Guía 34 (1.7) explica que el sistema de aseguramiento de la calidad está constituido por tres elementos: la definición y socialización de estándares básicos de competencias y orientaciones para las demás áreas; la evaluación de estudiantes, docentes, directivos e instituciones; y el mejoramiento. La evaluación, por tanto, no se limita a las pruebas de los estudiantes ni termina en una clasificación: su sentido es alimentar el mejoramiento. El distractor más cercano son las etapas de la ruta de mejoramiento de cada institución (autoevaluación, plan y seguimiento), que pertenecen a otro nivel. En la prueba, distinga el sistema nacional de la ruta institucional.",
     "Guía 34 MEN (2008), 1.7 Uso de referentes nacionales para mejorar.",
     "Aseguramiento de la calidad = estándares y orientaciones + evaluación (estudiantes, docentes, directivos, instituciones) + mejoramiento.",
     [(G34, "El sistema de aseguramiento está constituido por tres elementos: definición y socialización de estándares básicos de competencias para las áreas fundamentales, así como orientaciones para las demás áreas y para que las estrategias pedagógicas ofrecidas a los diversos grupos poblacionales sean pertinentes; evaluación de estudiantes, docentes, directivos e instituciones; y mejoramiento.", K016)],
     "Sistema de aseguramiento de la calidad")

caso("CK67", "Fechas y nombres para memorizar",
     "Al revisar los planes de área, usted encuentra que el plan de ciencias sociales de octavo es un listado de fechas, personajes y batallas, y que las "
     "evaluaciones del periodo son cuestionarios para recordar esos datos. El docente le explica que «así por lo menos se aprenden algo» y que sus resultados "
     "internos son aceptables. En las pruebas externas, en cambio, el grado sale bajo en las preguntas que piden analizar situaciones.")
item("CO099", "CK67", "GAC-ACOMP", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir al docente que agregue los estándares básicos de competencias en el encabezado de cada unidad del plan y que lo entregue de nuevo.",
       "Es incorrecta (nivel satisfactorio). Introduce el referente, pero solo en la forma del documento: el plan y las evaluaciones seguirían privilegiando la memorización, y los estándares no estarían orientando la práctica."),
      ("trabajar con el área los estándares como referente para rediseñar el plan y las evaluaciones, y acompañar su aplicación en el aula.",
       "Es correcta (nivel avanzado). Usa los estándares para lo que sirven según la Guía 34: orientar planes, estrategias y evaluaciones hacia el uso del conocimiento en situaciones diversas, con acompañamiento a la práctica."),
      ("respetar el enfoque del docente, ya que sus resultados internos son aceptables y la elección de la metodología hace parte de su autonomía.",
       "Es incorrecta (nivel inferior). Renuncia a la función de acompañamiento: los resultados internos miden lo que el docente enseña, y la evidencia externa muestra que el plan no está alineado con los referentes nacionales.")],
     "B",
     "La Guía 34 define los estándares básicos de competencias como criterios claros y públicos que orientan el diseño de los currículos y planes de estudio, las estrategias pedagógicas y las evaluaciones, y explica que con ellos se busca transformar la visión tradicional que privilegiaba la transmisión y memorización de contenidos por una pedagogía en la que los estudiantes usen lo aprendido para resolver problemas. La Resolución 3842 asigna al coordinador articular el plan de estudios con los referentes de calidad del MEN. El nivel avanzado trabaja con el área, rediseña plan y evaluaciones y acompaña el aula; poner los estándares en el encabezado es un cambio formal, y no intervenir desconoce la evidencia.",
     "Guía 34 MEN (2008), 1.7; Resolución 3842 de 2022, 1.3.1, función 7.",
     "Estándares: orientan plan de estudios, estrategias y evaluación hacia el uso del conocimiento, no la memorización.",
     [(G34, "Los estándares básicos de competencias son criterios claros y públicos que orientan el diseño de los currículos y planes de estudio, las estrategias pedagógicas y las evaluaciones de los aprendizajes.", K016),
      (G34, "se busca transformar la visión tradicional que privilegiaba la simple transmisión y memorización de contenidos, por la de una pedagogía que permita que los estudiantes utilicen los conocimientos adquiridos en situaciones diversas para solucionar creativamente diferentes tipos de problemas", K016),
      (R3842, "Coordinar la articulación del plan de estudios, de acuerdo con los referentes de calidad del Ministerio de Educación Nacional", "Resolución 3842, 1.3.1, función 7")],
     "Acompañamiento curricular", "ascenso 2024")

caso("CK68", "Metas a la medida de la vereda",
     "La institución es rural y está actualizando los objetivos de aprendizaje del PEI. En el consejo académico, una docente propone fijar metas por debajo de "
     "los referentes nacionales «porque nuestros estudiantes trabajan en el campo y no van a ir a la universidad». Otro docente propone, al contrario, "
     "borrar los objetivos propios del PEI y copiar los estándares del Ministerio. El rector le pide a usted orientar la decisión.")
item("CO100", "CK68", "GDI-AUTON", 3,
     "Según la Guía 34, la orientación que corresponde es",
     [("definir objetivos propios según las características de los estudiantes, teniendo en cuenta los referentes nacionales de calidad.",
       "Es correcta. El PEI fija sus objetivos según las características y necesidades de sus estudiantes, pero la Guía 34 exige que esos propósitos tengan en cuenta los referentes nacionales, por un principio de equidad."),
      ("fijar metas por debajo de los referentes nacionales, porque el PEI expresa la identidad y las condiciones rurales de sus estudiantes.",
       "Es incorrecta. Usa la identidad del PEI para rebajar expectativas: la Guía 34 dice que la calidad exige que todos alcancen niveles satisfactorios independientemente de sus condiciones o del lugar donde viven."),
      ("sustituir los objetivos del PEI por los estándares nacionales, porque estos ya definen lo que todos los estudiantes deben aprender.",
       "Es incorrecta. Es el error opuesto: los estándares son referentes que orientan, no reemplazan los propósitos institucionales; el PEI sigue reflejando la identidad y las necesidades de sus estudiantes.")],
     "A",
     "La Guía 34 (1.7) sostiene las dos ideas a la vez. El PEI refleja la identidad institucional y señala los objetivos que los estudiantes deben alcanzar según sus características y necesidades; pero esos propósitos también deben tener en cuenta los referentes nacionales, porque una educación de calidad permite que todos alcancen niveles satisfactorios de competencias independientemente de sus condiciones o del lugar donde viven, «un principio básico de equidad y justicia social». Rebajar metas por ser rurales vulnera la equidad; copiar los estándares anula la autonomía. La CNSC suele poner dos extremos atractivos y una respuesta que integra identidad institucional y referentes nacionales.",
     "Guía 34 MEN (2008), 1.7 Uso de referentes nacionales para mejorar.",
     "PEI: objetivos propios según el contexto + referentes nacionales; rebajar expectativas por el contexto va contra la equidad.",
     [(G34, "Estos propósitos y las acciones implementadas para lograrlos también deben tener en cuenta los referentes nacionales", K016),
      (G34, "independientemente de sus condiciones o del lugar donde viven. Se trata de un principio básico de equidad y justicia social.", K016)],
     "Autonomía y referentes nacionales")

# ------------------------------------------------------------ GDI · competencias funcionales del directivo
caso("CK69", "La evidencia del transporte",
     "Usted organiza su portafolio para la evaluación anual de desempeño. Una de sus evidencias dice: «Gestioné con la alcaldía la continuidad de los "
     "servicios complementarios de transporte y alimentación escolar de la sede rural, y organicé su distribución entre los estudiantes según el PEI». Debe "
     "ubicarla en una de las cuatro áreas de gestión de la Resolución 3842.")
item("CO101", "CK69", "GDI-COMPET", 2,
     "Según la Resolución 3842, esa evidencia corresponde al área de gestión",
     [("comunitaria, porque conduce las relaciones de la institución con el entorno y con otros sectores para crear y consolidar redes de apoyo.",
       "Es incorrecta. Es el distractor más cercano porque hubo contacto con la alcaldía, pero la Resolución 3842 ubica expresamente la gestión de los servicios complementarios en la gestión administrativa."),
      ("administrativa, que incluye obtener, distribuir y articular recursos y la gestión de los servicios complementarios del establecimiento.",
       "Es correcta. La Resolución 3842 define la gestión administrativa como la capacidad de obtener, distribuir y articular recursos, así como de gestionar los servicios complementarios, que es lo que describe la evidencia."),
      ("directiva, porque orienta y dirige el establecimiento en función del PEI y de las directrices de las autoridades del sector educativo.",
       "Es incorrecta. La gestión directiva orienta el establecimiento hacia sus metas institucionales; mencionar el PEI en la evidencia no la convierte en directiva, porque la acción concreta es gestionar recursos y servicios.")],
     "B",
     "La Resolución 3842 describe cuatro áreas de gestión del directivo docente. La administrativa organiza y optimiza los recursos e «involucra la capacidad de implementar acciones para la obtención, distribución y articulación de recursos humanos, físicos y financieros, así como la gestión de los servicios complementarios del establecimiento». El transporte y la alimentación escolar son servicios complementarios, por eso la evidencia va en esa área. La comunitaria también habla de relaciones con otros sectores, pero para crear redes de apoyo y un buen clima institucional. Para clasificar, fíjese en el objeto de la acción (un servicio o un recurso) y no en el interlocutor (la alcaldía).",
     "Resolución 3842 de 2022, 1.1.2 Competencias funcionales.",
     "Servicios complementarios (transporte, alimentación) = gestión administrativa en la Resolución 3842.",
     [(R3842, "Involucra la capacidad de implementar acciones para la obtención, distribución y articulación de recursos humanos, físicos y financieros, así como la gestión de los servicios complementarios del establecimiento.", "Resolución 3842, 1.1.2, Gestión Administrativa"),
      (R3842, "conducir las relaciones de la institución con el entorno y otros sectores para crear y consolidar redes de apoyo", "Resolución 3842, 1.1.2, Gestión Comunitaria")],
     "Áreas de gestión del directivo")

# ------------------------------------------------------------ GAC · escala de valoración del SIEE
caso("CK70", "¿Notas de 1 a 100?",
     "En el consejo académico se discute una propuesta para que el SIEE adopte una escala numérica de 1 a 100. Una docente se opone y asegura que «la ley "
     "solo permite calificar con Superior, Alto, Básico y Bajo». Otro docente responde que, si se aprueba, cada profesor podrá decidir en su área desde qué "
     "puntaje se aprueba. El rector le pide a usted aclarar la norma antes de votar.")
item("CO102", "CK70", "GAC-SIEE", 3,
     "De acuerdo con el Decreto 1075, lo que usted aclara es que",
     [("la institución puede adoptar en el SIEE su propia escala, que debe expresar su equivalencia con la escala de valoración nacional.",
       "Es correcta. El Decreto 1075 permite que cada establecimiento defina y adopte su escala en el SIEE y le exige expresar su equivalencia con la escala nacional; la equivalencia es institucional, no de cada docente."),
      ("las instituciones deben calificar solo con los cuatro desempeños de la escala nacional y no pueden adoptar escalas numéricas propias.",
       "Es incorrecta. Confunde la escala nacional con una escala obligatoria: la norma deja que cada establecimiento defina su escala y solo le pide expresar su equivalencia con los cuatro desempeños nacionales."),
      ("la institución puede adoptar la escala numérica y cada docente puede fijar en su área el puntaje mínimo con el que se aprueba.",
       "Es incorrecta. Acierta en la escala propia, pero la equivalencia y los criterios hacen parte del SIEE del establecimiento; dejar que cada docente fije su puntaje rompe la unidad de la evaluación institucional.")],
     "A",
     "El caso combina dos reglas del Decreto 1075 (Decreto 1290). Primera: el artículo 2.3.3.3.3.5 dice que cada establecimiento define y adopta su escala de valoración en el SIEE y que, para facilitar la movilidad de los estudiantes, esa escala debe expresar su equivalencia con la escala nacional: Superior, Alto, Básico y Bajo. Segunda: el artículo 2.3.3.3.3.4 incluye en el contenido del SIEE la escala institucional y su equivalencia, es decir, se define para toda la institución. Por eso la docente se equivoca al prohibir la escala numérica, y el otro docente se equivoca al dejar el punto de aprobación a cada área. Escala propia, sí; equivalencia institucional, siempre.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.4 y 2.3.3.3.3.5 (Decreto 1290 de 2009, arts. 4 y 5).",
     "Escala de valoración: la define cada institución en su SIEE y debe expresar su equivalencia con Superior, Alto, Básico y Bajo.",
     [(D1075, "Cada establecimiento educativo definirá y adoptará su escala de valoración de los desempeños de los estudiantes en su sistema de evaluación.", "Decreto 1075, art. 2.3.3.3.3.5"),
      (D1075, "cada escala deberá expresar su equivalencia con la escala de valoración nacional", "Decreto 1075, art. 2.3.3.3.3.5"),
      (D1075, "La escala de valoración institucional y su respectiva equivalencia con la escala nacional.", "Decreto 1075, art. 2.3.3.3.3.4, num. 2")],
     "SIEE: escala de valoración")

# ------------------------------------------------------------ GAF · talento humano y Fondo
caso("CK71", "Los lunes sin profesor",
     "Desde hace seis semanas, un docente de la jornada de la mañana falta casi todos los lunes sin presentar permiso ni incapacidad. Usted ha registrado las "
     "ausencias en el seguimiento al cumplimiento de las asignaciones académicas y ha conversado con él, sin cambios. Un colega le sugiere «arreglarlo entre "
     "ustedes» para no perjudicarlo.")
item("CO103", "CK71", "GAF-TALENTO", 2,
     "Según la Ley 715 y la Resolución 3842, lo que corresponde hacer como coordinador es",
     [("reportar usted mismo las ausencias a la secretaría de educación, porque es quien lleva el seguimiento a las asignaciones académicas.",
       "Es incorrecta. El coordinador lleva el seguimiento, pero reportar las novedades e irregularidades del personal a la secretaría es una función que la Ley 715 asigna al rector; saltarse al superior inmediato desordena el conducto."),
      ("acordar con el docente que reponga las clases perdidas en otra jornada y dejar el acuerdo firmado en la carpeta de coordinación.",
       "Es incorrecta. Reponer clases puede ser una medida pedagógica útil, pero ocultar al rector una irregularidad reiterada le impide ejercer el control del personal y reportar la novedad, como le corresponde."),
      ("entregar al rector el registro de ausencias, pues a él le corresponde controlar al personal y reportar sus novedades.",
       "Es correcta. El coordinador aporta el seguimiento documentado y el rector, que controla el cumplimiento de las funciones del personal, reporta las novedades e irregularidades a la secretaría de educación, según la Ley 715.")],
     "C",
     "La Resolución 3842 asigna al coordinador coordinar el seguimiento al cumplimiento de las asignaciones y actividades académicas de los docentes; la Ley 715 (art. 10.6) asigna al rector realizar el control sobre el cumplimiento de las funciones del personal y reportar las novedades e irregularidades a la secretaría de educación. Las dos funciones se complementan: el coordinador documenta y entrega la información; el rector controla y reporta. Arreglarlo en privado oculta la irregularidad, y reportar directamente a la secretaría usurpa una función del rector. En la prueba, el coordinador actúa dentro de su cargo y por el conducto de su superior inmediato.",
     "Ley 715 de 2001, art. 10.6; Resolución 3842 de 2022, 1.3.1, función 14.",
     "Ausencias injustificadas: el coordinador documenta el seguimiento; el rector controla y reporta las novedades a la secretaría.",
     [(L715, "Realizar el control sobre el cumplimiento de las funciones correspondientes al personal docente y administrativo y reportar las novedades e irregularidades del personal a la secretaría de educación", "Ley 715, art. 10.6"),
      (R3842, "Coordinar la implementación del proceso de seguimiento al cumplimiento de las asignaciones y actividades académicas de los docentes", "Resolución 3842, 1.3.1, función 14")],
     "Control del personal")

caso("CK72", "Renunció la pagadora",
     "La persona que cumplía la función de tesorería del Fondo de Servicios Educativos renunció y hay pagos pendientes a proveedores. Mientras la secretaría "
     "de educación designa un reemplazo, el rector le propone a usted como coordinador asumir temporalmente la tesorería y retirar con su sola firma los "
     "recursos para los pagos urgentes, «porque usted es de confianza».")
item("CO104", "CK72", "GAF-FONDOS", 2,
     "De acuerdo con el Decreto 1075, lo que usted le responde al rector es que",
     [("puede asumir la tesorería si el consejo directivo lo autoriza mediante acuerdo, y que los retiros deben llevar además la firma del rector.",
       "Es incorrecta. Acierta en la doble firma, pero el consejo directivo no puede autorizar lo que la norma prohíbe: la función de tesorería no puede ser ejercida por docentes ni directivos docentes."),
      ("no puede asumir la tesorería por ser directivo docente, y que todo retiro exige al menos dos firmas, una de ellas la del rector.",
       "Es correcta. El Decreto 1075 prohíbe que la tesorería o pagaduría del Fondo sea ejercida por personal docente o directivo docente y exige al menos dos firmas para retirar recursos, una del rector como ordenador del gasto."),
      ("puede asumirla de forma transitoria mientras llega el reemplazo, siempre que constituya una póliza de manejo por el valor presupuestado.",
       "Es incorrecta. La póliza de manejo sí es un requisito de quien ejerce la tesorería, pero no levanta la prohibición: ningún docente ni directivo docente puede ejercerla, ni siquiera de forma transitoria.")],
     "B",
     "El artículo 2.3.1.6.3.15 del Decreto 1075 (Decreto 4791 de 2008) regula el manejo de la tesorería del Fondo de Servicios Educativos con dos reglas que el caso pone a prueba. Primera: la función de tesorería o pagaduría no puede ser ejercida por el personal docente o directivo docente, y debe estar amparada por una póliza de manejo. Segunda: el retiro de recursos requiere al menos dos firmas, una de ellas la del rector como ordenador del gasto. Por eso el coordinador no puede asumirla, ni con autorización del consejo directivo ni con póliza, y nadie retira con una sola firma. Los distractores mezclan requisitos reales con una excepción que la norma no prevé.",
     "Decreto 1075 de 2015, art. 2.3.1.6.3.15 (Decreto 4791 de 2008, art. 15).",
     "Tesorería del FSE: nunca la ejercen docentes ni directivos; retiros con al menos dos firmas, una del rector.",
     [(D1075, "La función de tesorería o pagaduría del Fondo no puede ser ejercida por el personal docente o directivo docente", "Decreto 1075, art. 2.3.1.6.3.15"),
      (D1075, "El retiro de recursos requerirá la concurrencia de al menos dos firmas, una de las cuales deberá ser la del rector o director rural en su calidad de ordenador del gasto.", "Decreto 1075, art. 2.3.1.6.3.15")],
     "Fondo de Servicios Educativos")

# ------------------------------------------------------------ GCO · convivencia e inclusión
caso("CK73", "Los stickers de séptimo",
     "Durante tres semanas, un grupo de estudiantes de séptimo ha creado y compartido en el chat del curso stickers con la foto de una compañera y apodos "
     "sobre su cuerpo. Ella dejó de participar en clase y su madre llegó a coordinación con capturas de pantalla. No hay lesiones físicas ni contenido "
     "sexual. La directora de grupo opina que, como no hubo golpes, basta con una conversación entre las estudiantes.")
item("CO105", "CK73", "GCO-CONV", 3,
     "De acuerdo con el Decreto 1965, lo que usted como coordinador orienta es",
     [("tratarla como situación tipo I: reunir de inmediato a las estudiantes, mediar para que se disculpen y dejar constancia del acuerdo.",
       "Es incorrecta. La ausencia de golpes no la vuelve tipo I: es ciberacoso que se ha repetido durante semanas, y la repetición basta para clasificarlo como tipo II, que exige más que una mediación."),
      ("tratarla como situación tipo III: el presidente del comité debe ponerla de inmediato en conocimiento de la Policía de Infancia y Adolescencia.",
       "Es incorrecta. El protocolo tipo III aplica cuando los hechos constituyen presuntos delitos; el caso aclara que no hay contenido sexual ni lesiones, así que sobredimensiona la situación."),
      ("tratarla como situación tipo II: proteger a la estudiante e informar de inmediato a los acudientes de todas las involucradas.",
       "Es correcta. El ciberacoso repetido sin características de delito es tipo II, y su protocolo incluye proteger a los involucrados e informar de manera inmediata a los padres o acudientes de todos los estudiantes involucrados.")],
     "C",
     "Primero se clasifica. El Decreto 1965 (art. 40) define como tipo II el acoso escolar y el ciberacoso que no constituyen delito y que se presentan de manera repetida o sistemática, o causan daño sin incapacidad: basta una de las dos características. Tres semanas de stickers humillantes son ciberacoso repetido, aunque no haya golpes. Luego se aplica el protocolo del artículo 43: entre otros pasos, adoptar medidas para proteger a los involucrados e informar de inmediato a los padres o acudientes de todos los estudiantes involucrados, dejando constancia. La CNSC suele usar dos trampas: «sin golpes es tipo I» y «todo ciberacoso es delito». Clasifique con las características de la norma.",
     "Decreto 1965 de 2013, arts. 40 y 43.",
     "Ciberacoso repetido sin delito = tipo II: proteger a los involucrados e informar de inmediato a los acudientes de todos.",
     [(D1965, "Corresponden a esta tipo las situaciones de agresión escolar, acoso escolar (bullying) y ciberacoso (Ciberbullying), que no revistan las características de la comisión de un delito", "Decreto 1965, art. 40, num. 2"),
      (D1965, "Que se presenten de manera repetida o sistemática.", "Decreto 1965, art. 40, num. 2, literal a"),
      (D1965, "Adoptar las medidas para proteger a los involucrados en la situación de posibles acciones en su contra", "Decreto 1965, art. 43, num. 2"),
      (D1965, "Informar de manera inmediata a los padres, madres o acudientes de todos los estudiantes involucrados", "Decreto 1965, art. 43, num. 3")],
     "Situaciones tipo II")

caso("CK74", "Llega en mayo con su historia escolar",
     "En mayo llega por traslado un estudiante de quinto con discapacidad auditiva. La institución de origen, en coordinación con la familia, entregó su "
     "historia escolar con el PIAR del año, diseñado para un colegio con intérprete y aulas pequeñas; aquí no hay intérprete, los grupos son de cuarenta "
     "estudiantes y hay una docente de apoyo para toda la sede. La docente de quinto le pregunta a usted qué hacer con ese PIAR.")
item("CO106", "CK74", "GCO-INCL", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a la docente que aplique el PIAR recibido tal como viene, porque ya fue diseñado y firmado este año en la institución de origen.",
       "Es incorrecta (nivel mínimo). Da continuidad formal al proceso, pero ignora que los ajustes se diseñaron para otro contexto escolar; un PIAR que no se puede cumplir no garantiza el derecho del estudiante."),
      ("organizar con la docente, el docente de apoyo y la familia la actualización del PIAR al nuevo contexto y la firma de una nueva acta de acuerdo.",
       "Es correcta (nivel avanzado). Cumple lo que pide el Decreto 1075: la institución receptora actualiza el PIAR al nuevo contexto escolar, con los actores que lo lideran, y formaliza los compromisos en un acta de acuerdo."),
      ("guardar la historia escolar y programar el diseño de un PIAR nuevo para el primer trimestre del próximo año escolar con la nueva docente.",
       "Es incorrecta (nivel inferior). Conserva el documento, pero deja al estudiante sin ajustes por más de medio año; la norma pide actualizar el PIAR al nuevo contexto, no esperar al siguiente año escolar.")],
     "B",
     "El Decreto 1075 (art. 2.3.3.5.2.3.5, parágrafo 2, Decreto 1421) regula el traslado: la institución de origen entrega la historia escolar y la receptora debe actualizar el PIAR al nuevo contexto escolar y conservar la historia del estudiante. El mismo artículo dice que el diseño del PIAR lo lideran los docentes de aula con el docente de apoyo, la familia y el estudiante, y el artículo 2.3.3.5.2.3.6 exige un acta de acuerdo firmada con los compromisos. El nivel avanzado combina las tres cosas; aplicar el PIAR sin ajustarlo (mínimo) o esperar al año siguiente (inferior) dejan los apoyos desconectados de la realidad del aula.",
     "Decreto 1075 de 2015, arts. 2.3.3.5.2.3.5, parágrafo 2, y 2.3.3.5.2.3.6 (Decreto 1421 de 2017).",
     "Traslado con PIAR: la institución receptora lo actualiza al nuevo contexto, con docente, docente de apoyo y familia, y firma acta de acuerdo.",
     [(D1421, "Esta última deberá actualizar el PIAR al nuevo contexto escolar y conservar la historia", "Decreto 1421, art. 2.3.3.5.2.3.5, parágrafo 2"),
      (D1421, "El diseño de los PIAR lo liderarán el o los docentes de aula con el docente de apoyo, la familia y el estudiante.", "Decreto 1421, art. 2.3.3.5.2.3.5"),
      (D1421, "Una vez finalizado el diseño del PIAR, se elaborará un acta de acuerdo con los compromisos que se adquieren frente a las situaciones particulares requeridas por cada estudiante", "Decreto 1421, art. 2.3.3.5.2.3.6")],
     "PIAR y transiciones", "ascenso 2024")

# ------------------------------------------------------------ PSI · liderazgo directivo
caso("CK75", "El descanso de las peleas",
     "En el último mes se han presentado varias riñas durante el descanso de bachillerato, casi siempre en la cancha. El rector le encarga a usted "
     "reorganizar el descanso. Usted tiene ideas claras sobre cómo hacerlo, pero sabe que los docentes de turno se quejan de que «las decisiones siempre "
     "llegan hechas» y que los estudiantes sienten la cancha como el único espacio que es suyo.")
item("CO107", "CK75", "PSI-LID", 2,
     "La actuación que mejor demuestra liderazgo directivo es",
     [("diseñar usted mismo un esquema de turnos y zonas para el descanso, presentarlo en la reunión de docentes y supervisar que se aplique.",
       "Es incorrecta. Puede ser eficaz a corto plazo, pero repite el patrón que los docentes rechazan: decisiones que llegan hechas, sin acciones colectivas que generen colaboración ni participación de los estudiantes."),
      ("conformar con docentes de turno, estudiantes y familias un equipo que proponga la reorganización, la ensaye y evalúe sus efectos.",
       "Es correcta. Ejerce el liderazgo como lo describe el Decreto 1075: buscar acciones colectivas y comunicativas que favorezcan la cultura de la colaboración y la participación, en lugar de imponer una solución propia."),
      ("delegar la reorganización en el área de educación física, que conoce la cancha, y respaldar ante los demás docentes lo que ella decida.",
       "Es incorrecta. Delegar en quienes conocen el espacio parece participativo, pero el coordinador se desentiende de un encargo recibido y deja por fuera a los estudiantes y a los demás docentes de turno.")],
     "B",
     "El Decreto 1075 (art. 2.4.6.3.6) define la dimensión democrática, de política y de responsabilidad en el liderazgo del directivo docente como la habilidad para buscar acciones colectivas y comunicativas que favorezcan en la comunidad educativa la cultura de la colaboración, la participación y el desarrollo de los objetivos del PEI. Liderar no es decidir solo ni delegar todo: es convocar a quienes viven el problema (docentes de turno, estudiantes y familias), construir con ellos la solución y evaluarla. La Resolución 3842 incluye el liderazgo entre las competencias comportamentales del directivo. En la psicotécnica, desconfíe tanto del directivo que impone como del que se desentiende.",
     "Decreto 1075 de 2015, art. 2.4.6.3.6, num. 3; Resolución 3842 de 2022, 1.1.3.",
     "Liderazgo directivo: acciones colectivas y comunicativas que generen colaboración y participación; ni imponer ni desentenderse.",
     [(D1075, "Es la habilidad del directivo docente para buscar acciones colectivas y comunicativas que favorezcan en la comunidad educativa la cultura de la colaboración, la participación y el desarrollo de los objetivos del Proyecto Educativo Institucional", "Decreto 1075, art. 2.4.6.3.6, num. 3"),
      (R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales;", "Resolución 3842, 1.1.3 Competencias comportamentales")],
     "Liderazgo")

lote = {"id": "coord-2026-11-30", "fecha": "2026-11-30", "cargo": "coordinador",
        "nota": "Lectura K016 (Guía 34: grupos étnicos, 1.6 relaciones con otras entidades y 1.7 referentes nacionales) con cinco ítems. Rota GDI-COMPET, GAC-SIEE, GAF-TALENTO, GAF-FONDOS, GCO-CONV, GCO-INCL y PSI-LID. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-11-30.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
