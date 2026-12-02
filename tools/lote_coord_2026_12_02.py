# -*- coding: utf-8 -*-
"""Octavo lote de coordinación (2026-12-02). Cubre la lectura K018 (Guía 34, parte 5: evaluación y mejoramiento en el ciclo
de la calidad; 1.8 Características de un establecimiento educativo en proceso de mejoramiento) con cinco ítems. Rota
GAC-SEGUIM, GAC-SIEE (registro escolar), GAF-TALENTO (uso de la evaluación de desempeño), GAF-FONDOS (préstamo eventual de
bienes), GDI-MEJORA, GDI-PEI, GDI-AREAS (cultura institucional), GDI-ROL (límites de las funciones asignadas), GCO-CONV
(clima y confidencialidad del protocolo), GCO-INCL (apoyos para un estudiante sordo) y PSI-INIC (iniciativa). Formatos:
ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la de nivel
avanzado). Genera data/lotes/coord-2026-12-02.json. Citas: texto literal de fuentes/."""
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
D1965, D1421, L1620, CNSC = "decreto_1965_2013", "decreto_1421_2017", "ley_1620_2013", "guia_orientacion_cnsc_2022"
K018 = "Guía 34, 1.7 (evaluación y mejoramiento) y 1.8 Características de un establecimiento en proceso de mejoramiento"

# ------------------------------------------------------------ K018 · Guía 34, evaluación, mejoramiento y características
caso("CK76", "Dos fuentes que no se hablan",
     "En el consejo académico de cierre de año, el área de matemáticas informa que casi todos los estudiantes de noveno aprobaron la asignatura, "
     "pero en las pruebas Saber el grado quedó mayoritariamente en el nivel más bajo. Un docente sostiene que las pruebas externas no reflejan el "
     "trabajo del aula y que deben dejarse de lado; otro responde que las notas internas no dicen nada y que solo cuentan las pruebas Saber. "
     "El rector le pide a usted que oriente el análisis.")
item("CO108", "CK76", "GAC-SEGUIM", 2,
     "Según la Guía 34, la orientación que usted da para el análisis es",
     [("tomar como referencia solo las pruebas Saber, porque son externas y estandarizadas y por eso miden mejor lo que saben los estudiantes del grado.",
       "Es incorrecta. Da por buena solo una de las dos fuentes: la Guía 34 reconoce que también las evaluaciones que hacen los docentes en sus actividades pedagógicas dan información valiosa sobre lo que saben y saben hacer."),
      ("analizar juntas las evaluaciones del aula y las pruebas Saber, porque ambas informan qué saben y saben hacer, y definir acciones de mejora.",
       "Es correcta. Integra las dos fuentes que nombra la Guía 34 y les da su sentido: evaluar permite saber cómo se está frente a las metas y, con base en los resultados, definir acciones concretas para mejorar."),
      ("privilegiar las valoraciones de los docentes, porque la evaluación del aula es permanente y conoce mejor el proceso de cada estudiante del grado.",
       "Es incorrecta. Es el error contrario: descarta las pruebas periódicas, que la Guía 34 incluye entre las fuentes de información valiosa, y deja sin explicar la distancia entre aprobar la asignatura y el resultado externo.")],
     "B",
     "La Guía 34 (1.7) explica que evaluar permite saber cómo se está frente a los objetivos y metas y, con base en los resultados, definir acciones concretas para mejorar. Añade que tanto las evaluaciones que hacen los docentes en sus actividades pedagógicas como las periódicas (pruebas Saber y examen de Estado) dan información valiosa sobre qué tanto saben y saben hacer los estudiantes. Por eso el coordinador no elige una fuente contra la otra: las cruza, interpreta la diferencia entre ellas y la convierte en acciones de mejora. En la CNSC, desconfíe de las opciones que descartan una fuente de información; la respuesta suele integrar los datos y terminar en una acción.",
     "Guía 34 MEN (2008), 1.7 Uso de referentes nacionales para mejorar.",
     "Evaluaciones del aula + pruebas periódicas (Saber, examen de Estado): ambas informan; se cruzan para definir acciones concretas de mejora.",
     [(G34, "evaluar permite saber cómo se está frente a los objetivos y metas propuestas y, con base en los resultados obtenidos, definir acciones concretas para mejorar", K018),
      (G34, "Las evaluaciones realizadas a los estudiantes por los docentes en desarrollo de las actividades pedagógicas, así como las que se llevan a cabo periódicamente (pruebas SABER y examen de Estado), dan información valiosa sobre qué tanto saben y saben hacer en las áreas fundamentales.", K018)],
     "Uso de resultados de evaluación")

caso("CK77", "Después de la evaluación de desempeño",
     "Usted apoyó al rector en la evaluación anual de desempeño de los docentes. Al consolidar los resultados, encuentra que siete docentes obtuvieron "
     "su valoración más baja en la misma competencia: la evaluación de los aprendizajes de sus estudiantes. El rector ya notificó los resultados y le "
     "pregunta a usted qué hacer ahora con esa información.")
item("CO109", "CK77", "GAF-TALENTO", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("enviar a los siete docentes un listado de cursos virtuales sobre evaluación y pedirles que entreguen el certificado antes de terminar el año.",
       "Es incorrecta (nivel satisfactorio). Reconoce la necesidad de formación, pero la atiende de forma individual y sin concertar con cada docente un plan ni hacerle seguimiento; tampoco lleva la necesidad común al plan institucional."),
      ("archivar los protocolos en la carpeta de cada docente, porque la evaluación ya fue notificada y el proceso de este año quedó concluido.",
       "Es incorrecta (nivel inferior). Trata la evaluación como un trámite terminado. La norma dice que sus resultados sirven para diseñar los planes de mejoramiento institucional y de desarrollo personal y profesional."),
      ("proponer al rector concertar con cada docente su plan de desarrollo profesional y llevar la necesidad común al plan de mejoramiento.",
       "Es correcta (nivel avanzado). Usa la evaluación para lo que sirve: identificar necesidades de formación, concertar planes de desarrollo con seguimiento periódico e incorporar al plan de mejoramiento institucional la debilidad común.")],
     "C",
     "La Guía 34 (1.7) dice que la valoración periódica del desempeño de docentes y directivos da elementos para identificar sus fortalezas y necesidades de formación para superar las dificultades. El Decreto 1075 (art. 2.4.1.5.1.3) agrega que los resultados de la evaluación de desempeño hacen parte de la autoevaluación institucional y sirven para diseñar los planes de mejoramiento institucional y de desarrollo personal y profesional, y el evaluador debe concertar con el evaluado ese plan, con seguimiento periódico. El coordinador apoya al rector en este proceso. El nivel avanzado convierte un patrón común en acción institucional; mandar cursos sueltos es satisfactorio y archivar es inferior.",
     "Guía 34 MEN (2008), 1.7; Decreto 1075 de 2015, arts. 2.4.1.5.1.3, 2.4.1.5.1.6 y 2.4.1.5.1.11.",
     "Evaluación de desempeño: identifica necesidades de formación y alimenta el plan de desarrollo profesional y el plan de mejoramiento.",
     [(G34, "la valoración periódica del desempeño de los docentes y directivos da elementos para identificar sus fortalezas y necesidades de formación para superar las dificultades", K018),
      (D1075, "Los resultados de la evaluación anual de desempeño laboral harán parte de la autoevaluación institucional y servirán para el diseño de los planes de mejoramiento institucional y de desarrollo personal y profesional de docentes y directivos docentes.", "Decreto 1075, art. 2.4.1.5.1.3"),
      (D1075, "Concertar con el evaluado un plan de desarrollo personal y profesional, objeto de seguimiento periódico", "Decreto 1075, art. 2.4.1.5.1.11, literal d"),
      (D1075, "el evaluador contará con el apoyo de los coordinadores del establecimiento educativo", "Decreto 1075, art. 2.4.1.5.1.6")],
     "Evaluación de desempeño y formación", "ascenso 2024")

caso("CK78", "Un plan hecho por fuera",
     "La secretaría de educación ofrece a la institución el apoyo de una firma consultora. En la reunión del equipo directivo, el rector propone que la "
     "firma haga la autoevaluación y redacte el plan de mejoramiento completo «para no cargar a los docentes», y que la institución solo lo apruebe y "
     "lo ejecute. Le pide a usted su concepto antes de responder a la secretaría.")
item("CO110", "CK78", "GDI-MEJORA", 3,
     "De acuerdo con la Guía 34, el concepto que usted da es que el mejoramiento",
     [("se logra fortaleciendo la capacidad de la institución para formular, ejecutar y seguir su propio plan, con la firma como apoyo y asesoría.",
       "Es correcta. La Guía 34 dice que el mejoramiento se logra fortaleciendo la capacidad de los establecimientos para formular, ejecutar y hacer seguimiento a sus planes; el apoyo externo sirve si fortalece esa capacidad y no la reemplaza."),
      ("se logra con un plan técnicamente sólido, por lo que conviene que lo redacte la firma y que la institución se dedique a ejecutarlo.",
       "Es incorrecta. Es el distractor más atractivo porque cuida el tiempo de los docentes, pero separa a la institución de la formulación de su plan y de la autoevaluación, que es donde se construye la capacidad de mejorar."),
      ("se logra al subir los resultados en las pruebas externas, por lo que el plan debe concentrarse en preparar a los estudiantes para ellas.",
       "Es incorrecta. Reduce el mejoramiento a un resultado y lo convierte en entrenamiento para la prueba; la Guía 34 lo define como capacidad institucional para formular, ejecutar y hacer seguimiento a los planes.")],
     "A",
     "El caso pide dos pasos. Primero, recordar que la Guía 34 define el mejoramiento como el tercer elemento del ciclo de la calidad y dice que se logra fortaleciendo la capacidad de los establecimientos para formular, ejecutar y hacer seguimiento a los resultados de sus planes. Segundo, aplicar esa idea al ofrecimiento: la autoevaluación permite a la propia institución conocer en qué aspectos debe centrar la atención, y la Resolución 3842 asigna al coordinador participar en ella y en el plan. Una firma puede asesorar, pero si redacta todo, la institución no gana capacidad. La CNSC premia las opciones que dejan el proceso en manos de la comunidad educativa.",
     "Guía 34 MEN (2008), 1.7; Resolución 3842 de 2022, 1.3.1, función 12.",
     "Mejoramiento = fortalecer la capacidad propia para formular, ejecutar y hacer seguimiento al plan; el apoyo externo asesora, no reemplaza.",
     [(G34, "El tercer elemento del ciclo de la calidad es el mejoramiento. Éste se logra mediante el fortalecimiento de la capacidad de los establecimientos y centros educativos para formular, ejecutar y hacer seguimiento a los resultados de sus planes de mejoramiento.", K018),
      (G34, "la autoevaluación permite conocer cuáles son los aspectos que contribuyen al logro de los objetivos institucionales y en los que es necesario centrar la atención para seguir avanzando", K018),
      (R3842, "Participar y apoyar el proceso anual de autoevaluación institucional y el desarrollo del Plan de Mejoramiento Institucional.", "Resolución 3842, 1.3.1, función 12")],
     "Mejoramiento como capacidad institucional")

caso("CK79", "Sin jornadas de integración",
     "Durante la jornada deportiva y cultural del mes pasado se presentaron dos conflictos fuertes entre grupos de décimo. En la reunión de docentes, "
     "varios proponen suprimir por el resto del año las jornadas de integración, las salidas y los torneos, y usar ese tiempo en refuerzo académico, "
     "«porque allí es donde empiezan los problemas». Le piden a usted como coordinador que tome la decisión.")
item("CO111", "CK79", "GCO-CONV", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("suprimir las jornadas por el resto del año, como proponen los docentes, y retomarlas cuando los grupos de décimo mejoren su comportamiento.",
       "Es incorrecta (nivel inferior). Elimina los espacios donde los estudiantes construyen relaciones y aprenden a convivir, y deja el conflicto sin tratar; el problema se traslada a otros momentos de la jornada."),
      ("mantener las jornadas con más docentes vigilando a décimo y advertir que cualquier nuevo conflicto llevará a suspenderlas.",
       "Es incorrecta (nivel mínimo). Conserva el espacio, pero solo desde el control y la amenaza de sanción; no aprovecha el conflicto como oportunidad pedagógica ni involucra a los estudiantes en la solución."),
      ("mantener las jornadas y planear con orientación y los estudiantes estrategias para tratar los conflictos como oportunidad de aprender.",
       "Es correcta (nivel avanzado). Reconoce el valor formativo de los espacios lúdicos que describe la Guía 34 y asume los conflictos como oportunidad pedagógica, como pide la Ley 1620, con participación de los estudiantes.")],
     "C",
     "La Guía 34 (1.8) dice que para niñas, niños y jóvenes el establecimiento es también un espacio lúdico donde construyen relaciones de amistad y afecto, y donde viven sus temores y conflictos; esas relaciones contribuyen a construir sus estructuras éticas, emocionales y cognitivas. La Ley 1620 (art. 20) pide ambientes donde los conflictos se asumen como oportunidad pedagógica, resuelta con diálogo y concertación. Por eso el nivel avanzado no suprime el espacio ni se limita a vigilarlo: lo mantiene y le da intención formativa con orientación y estudiantes. La Resolución 3842 asigna al coordinador promover una sana convivencia y clima institucional. Suprimir es inferior; vigilar y amenazar es mínimo.",
     "Guía 34 MEN (2008), 1.8; Ley 1620 de 2013, art. 20; Resolución 3842 de 2022, 1.3.1, función 5.",
     "Los espacios lúdicos forman; el conflicto se asume como oportunidad pedagógica, no como razón para suprimir la convivencia.",
     [(G34, "Para las niñas, niños y jóvenes, el establecimiento educativo es también un espacio lúdico donde, además de aprender y desarrollar sus competencias, construyen relaciones de amistad y afecto tanto con sus iguales como con personas mayores.", K018),
      (G34, "En él también viven sus temores y conflictos. Estas relaciones contribuirán, de manera significativa, a la construcción de sus estructuras éticas, emocionales y cognitivas, así como a sus formas de comportamiento.", K018),
      (L1620, "donde los conflictos se asumen como oportunidad pedagógica que permite su solución mediante el diálogo, la concertación y el reconocimiento a la diferencia", "Ley 1620 de 2013, art. 20"),
      (R3842, "Promover y propiciar una sana convivencia y clima institucional", "Resolución 3842, 1.3.1, función 5")],
     "Clima escolar y conflicto como oportunidad", "ascenso 2024")

caso("CK80", "La carta de navegación en un cajón",
     "En una reunión de docentes, usted pregunta por las metas del plan de mejoramiento aprobado el año pasado y casi nadie las conoce. La secretaria "
     "académica explica que el PEI, el plan de mejoramiento y el plan de estudios están en la rectoría «para quien los quiera consultar». Desde su "
     "aprobación nadie ha revisado cómo van las acciones del plan. El rector le pide a usted una propuesta.")
item("CO112", "CK80", "GDI-PEI", 2,
     "Según la Guía 34, lo que corresponde hacer con el PEI, el plan de mejoramiento y el plan de estudios es",
     [("mantenerlos disponibles en la rectoría para quien los solicite y revisarlos completos cuando termine la vigencia del plan de mejoramiento.",
       "Es incorrecta. Tenerlos disponibles no es lo mismo que darlos a conocer, y esperar al final de la vigencia impide saber a tiempo si las acciones están dando resultado y qué ajustes introducir."),
      ("darlos a conocer a toda la comunidad para lograr su compromiso y hacer seguimiento permanente a los planes para introducir ajustes.",
       "Es correcta. Es lo que dice la Guía 34: la carta de navegación debe ser conocida por todos para lograr su compromiso, con seguimiento y evaluación permanentes de los planes para saber qué ajustes se deben introducir."),
      ("entregar una copia a cada jefe de área para que la socialice y evaluar el avance del plan cuando la secretaría de educación lo solicite.",
       "Es incorrecta. Mejora la difusión, pero deja el seguimiento a merced de una solicitud externa; la Guía 34 pide seguimiento y evaluación permanentes, liderados por el rector y su equipo directivo.")],
     "B",
     "La Guía 34 (1.8) llama al PEI, al plan de mejoramiento y al plan de estudios herramientas para orientar las acciones escolares hacia las metas, una «carta de navegación» que debe ser conocida por todos para lograr su compromiso, bajo el liderazgo del rector y su equipo directivo. Ese compromiso incluye el seguimiento y la evaluación permanentes de los planes, para saber si lo hecho permite alcanzar las metas y qué ajustes introducir. Por eso no basta con guardar los documentos ni con revisarlos al final o cuando lo pida la secretaría. En la prueba, las palabras clave son «conocida por todos» y «seguimiento permanente».",
     "Guía 34 MEN (2008), 1.8 Características de un establecimiento educativo en proceso de mejoramiento.",
     "PEI, plan de mejoramiento y plan de estudios = carta de navegación: conocida por todos y con seguimiento permanente para ajustar.",
     [(G34, "la institución tiene una “carta de navegación”, la cual debe ser conocida por todos para lograr su compromiso, bajo el liderazgo del rector y de su equipo directivo", K018),
      (G34, "además del seguimiento y la evaluación permanentes de los planes y acciones para saber si lo que se ha hecho permite alcanzar las metas y los resultados propuestos, y qué ajustes se deben introducir", K018)],
     "Socialización y seguimiento del PEI")

# ------------------------------------------------------------ GAF · Fondo de Servicios Educativos
caso("CK81", "El auditorio para el bazar comunal",
     "La junta de acción comunal del barrio pide el auditorio de la institución para un bazar un solo sábado y ofrece pagar una suma por su uso. "
     "La misma semana, una cooperativa propone tomar en arriendo la cafetería escolar durante todo el año. El rector le pide a usted que revise qué "
     "exige el Decreto 1075 para responder primero a la junta.")
item("CO113", "CK81", "GAF-FONDOS", 3,
     "Según el Decreto 1075, para el uso del auditorio ese sábado se requiere",
     [("un estudio previo que garantice la cobertura de costos y la aprobación de la entidad territorial, porque se cobra por usar el bien.",
       "Es incorrecta. Es la regla para la explotación permanente de bienes, que aplica a la propuesta de la cooperativa; el bazar es un uso eventual y la norma le fija otros requisitos."),
      ("la autorización previa del consejo directivo, y que la junta restituya el auditorio en las mismas condiciones en que le fue entregado.",
       "Es correcta. El Decreto 1075 dice que cuando la explotación del bien es eventual debe contar con la autorización previa del consejo directivo y que quien lo usa debe restituirlo en las mismas condiciones."),
      ("solo la autorización del rector como ordenador del gasto, y que el pago de la junta se consigne en la cuenta del Fondo de Servicios.",
       "Es incorrecta. Es atractiva porque el rector administra el Fondo, pero la norma exige para el uso eventual la autorización previa del consejo directivo, no una decisión del rector solo.")],
     "B",
     "El Decreto 1075 (art. 2.3.1.6.3.8, num. 1) distingue dos casos de ingresos operacionales por explotación de bienes. Si la explotación es permanente, como el arriendo de la cafetería todo el año, debe sustentarse con un estudio previo que garantice la cobertura de costos y someterse a aprobación de la entidad territorial. Si es eventual, como el bazar de un sábado, requiere la autorización previa del consejo directivo, y quien usa el bien debe restituirlo en las mismas condiciones en que lo recibió. El razonamiento tiene dos pasos: clasificar el uso (eventual o permanente) y aplicar el requisito que corresponde. La CNSC suele poner como distractor el requisito del otro caso.",
     "Decreto 1075 de 2015, art. 2.3.1.6.3.8, num. 1 (Decreto 4791 de 2008).",
     "Explotación eventual de un bien: autorización previa del consejo directivo y restitución en las mismas condiciones; permanente: estudio previo y aprobación de la entidad territorial.",
     [(D1075, "Cuando la explotación del bien sea eventual debe contar con la autorización previa del consejo directivo y quien lo usa deberá restituirlo en las mismas condiciones que le fue entregado.", "Decreto 1075, art. 2.3.1.6.3.8, num. 1"),
      (D1075, "En aquellos casos en que los ingresos operacionales sean por la explotación de bienes de manera permanente, debe sustentarse con estudio previo que garantice la cobertura de costos y someterse a aprobación de la entidad territorial.", "Decreto 1075, art. 2.3.1.6.3.8, num. 1")],
     "Uso de bienes e ingresos operacionales")

# ------------------------------------------------------------ GCO · inclusión
caso("CK82", "Llega un estudiante sordo",
     "En febrero se matricula en sexto un estudiante sordo que se comunica en Lengua de Señas Colombiana. La institución no cuenta con intérprete y "
     "los docentes dicen que no saben cómo trabajar con él. La familia pregunta quién debe garantizar el apoyo y teme que su hijo pierda las primeras "
     "semanas de clase.")
item("CO114", "CK82", "GCO-INCL", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a los docentes que le entreguen guías escritas y lo sienten adelante mientras la familia consigue por su cuenta un intérprete particular.",
       "Es incorrecta (nivel mínimo). Ofrece algunos ajustes, pero traslada a la familia un apoyo que la norma ubica en la entidad territorial y no verifica el reporte del estudiante en el Simat."),
      ("verificar su reporte en el Simat, gestionar con el rector ante la secretaría el intérprete y acordar mientras tanto ajustes en el aula.",
       "Es correcta (nivel avanzado). Cumple el reporte que exige el decreto, gestiona el apoyo ante la entidad territorial, que puede contratar intérpretes, y no deja al estudiante sin ajustes razonables mientras llega el apoyo."),
      ("verificar su reporte en el Simat, solicitar a la secretaría el intérprete y esperar su respuesta antes de hacer cambios en el aula.",
       "Es incorrecta (nivel satisfactorio). Hace bien el reporte y la solicitud, pero deja al estudiante sin ajustes mientras tanto; los ajustes razonables dependen de las barreras presentes, no de que llegue primero el apoyo externo.")],
     "B",
     "El Decreto 1075 (Decreto 1421) dice que por cada estudiante con discapacidad reportado en el Simat se gira un porcentaje adicional, y que la entidad territorial puede usar esos recursos en líneas de inversión como la contratación de apoyos, priorizando intérpretes de Lengua de Señas Colombiana. El establecimiento debe reportar en el Simat al estudiante en la matrícula. Además, los ajustes razonables no dependen de un diagnóstico, sino de las barreras que impiden el derecho a la educación. El nivel avanzado combina tres acciones: reporte, gestión del apoyo ante la secretaría con el rector y ajustes inmediatos en el aula. Esperar la respuesta (satisfactorio) o pasar la carga a la familia (mínimo) dejan semanas sin apoyo.",
     "Decreto 1075 de 2015, arts. 2.3.3.5.2.2.1, 2.3.3.5.2.2.2, 2.3.3.5.2.3.1 lit. c, num. 2, y 2.3.3.5.1.4, num. 4 (Decreto 1421 de 2017).",
     "Intérprete de LSC: apoyo que contrata la entidad territorial; la institución reporta en el Simat, gestiona y hace ajustes razonables desde ya.",
     [(D1421, "por cada estudiante con discapacidad reportado en el sistema de matrícula Simat, se girará un 20% o porcentaje adicional", "Decreto 1421, art. 2.3.3.5.2.2.1"),
      (D1421, "contratación de apoyos que requieran los estudiantes, priorizando intérpretes de la Lengua de señas Colombiana", "Decreto 1421, art. 2.3.3.5.2.2.2"),
      (D1421, "Reportar en el Simat a los estudiantes con discapacidad en el momento de la matrícula, el retiro o el traslado.", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. c, num. 2"),
      (D1421, "Los ajustes razonables pueden ser materiales e inmateriales y su realización no depende de un diagnóstico médico de deficiencia, sino de las barreras visibles e invisibles que se puedan presentar", "Decreto 1421, art. 2.3.3.5.1.4, num. 4")],
     "Apoyos y ajustes razonables", "ascenso 2024")

# ------------------------------------------------------------ GCO · convivencia (protocolos)
caso("CK83", "La nota sin firma",
     "Una estudiante de octavo le entrega a usted una nota en la que cuenta que tres compañeros les exigen dinero a otros a la salida del colegio, y "
     "le pide que no digan que fue ella quien informó. El director de grupo propone hacer un careo en el salón entre ella y los señalados «para que se "
     "aclare todo»; otro docente sugiere informar a las familias de los señalados quién hizo la denuncia, «por debido proceso».")
item("CO115", "CK83", "GCO-CONV", 3,
     "Según el Decreto 1965, al atender la información recibida usted debe",
     [("reunir a la estudiante con los compañeros señalados para contrastar las versiones, porque el protocolo exige escuchar a todas las partes.",
       "Es incorrecta. Escuchar a las partes es parte del debido proceso, pero confrontar a quien informó con los señalados la expone; el protocolo debe proteger a quien informa de posibles acciones en su contra."),
      ("informar a las familias de los señalados quién hizo la denuncia, porque el debido proceso exige que conozcan el origen de la queja.",
       "Es incorrecta. Usa el debido proceso como argumento, pero revela la identidad de quien informó; el Decreto 1965 exige mecanismos de confidencialidad de la información y de protección del informante."),
      ("garantizar la confidencialidad de la información y proteger a la estudiante de posibles acciones en su contra al activar el protocolo.",
       "Es correcta. Aplica lo que el Decreto 1965 exige a todo protocolo: mecanismos para garantizar la intimidad y la confidencialidad de la información y mecanismos para proteger a quien informa de posibles acciones en su contra.")],
     "C",
     "El Decreto 1965 (art. 41) fija lo que, como mínimo, deben definir los protocolos del establecimiento. Entre esos aspectos están los mecanismos para garantizar el derecho a la intimidad y a la confidencialidad de las informaciones suministradas por quienes intervienen, y los mecanismos para proteger a quien informe sobre situaciones que afectan la convivencia de posibles acciones en su contra. Por eso, al activar el protocolo, el coordinador escucha a las partes sin exponer a la estudiante: ni careo con los señalados ni revelar su nombre a las familias. Los dos distractores invocan el debido proceso; la CNSC espera que lo combine con la confidencialidad y la protección del informante.",
     "Decreto 1965 de 2013, art. 41, nums. 2 y 3.",
     "Protocolo: confidencialidad de la información y protección de quien informa; el debido proceso no autoriza exponer al informante.",
     [(D1965, "Los mecanismos para garantizar el derecho a la intimidad y a la confidencialidad de los documentos en medio físico o electrónico, así como de las informaciones suministradas por las personas que intervengan en las actuaciones", "Decreto 1965, art. 41, num. 2"),
      (D1965, "Los mecanismos mediante los cuales se proteja a quien informe sobre la ocurrencia de situaciones que afecten la convivencia escolar y el ejercicio de los Derechos Humanos, sexuales y reproductivos, de posibles acciones en su contra.", "Decreto 1965, art. 41, num. 3")],
     "Confidencialidad y protección del informante")

# ------------------------------------------------------------ GDI · áreas de gestión
caso("CK84", "Buenas prácticas que nadie conoce",
     "En la autoevaluación institucional, los docentes señalan que las experiencias exitosas de aula (un club de robótica en una sede, un proyecto de "
     "lectura en otra) no se identifican ni se divulgan, que no existen mecanismos de comunicación interna y que cada sede trabaja por su cuenta. Usted "
     "debe ubicar este hallazgo en el proceso que le corresponde según el Cuadro 3 de la Guía 34.")
item("CO116", "CK84", "GDI-AREAS", 2,
     "Según la Guía 34, este hallazgo corresponde al proceso de",
     [("cultura institucional, del área directiva, que incluye mecanismos de comunicación, trabajo en equipo y divulgación de buenas prácticas.",
       "Es correcta. El Cuadro 3 de la Guía 34 ubica en la cultura institucional los mecanismos de comunicación, el trabajo en equipo, el reconocimiento de logros y la identificación y divulgación de buenas prácticas."),
      ("clima escolar, del área directiva, que incluye pertenencia y participación, motivación hacia el aprendizaje y actividades extracurriculares.",
       "Es incorrecta. El clima escolar busca un ambiente sano que propicie el desarrollo y la convivencia de los estudiantes; el club de robótica es extracurricular, pero el hallazgo es que no se identifica ni se divulga."),
      ("gestión estratégica, del área directiva, que incluye liderazgo, articulación de planes y proyectos, y uso de información para decidir.",
       "Es incorrecta. La gestión estratégica da herramientas para liderar y articular las acciones institucionales; el hallazgo no trata de articular planes, sino de comunicar y divulgar lo que ya funciona.")],
     "A",
     "El Cuadro 3 de la Guía 34 define la cultura institucional, dentro del área directiva, como el proceso que busca dar sentido, reconocimiento y legitimidad a las acciones institucionales, y le asigna como componentes los mecanismos de comunicación, el trabajo en equipo, el reconocimiento de logros y la identificación y divulgación de buenas prácticas. Los tres elementos del hallazgo (experiencias exitosas sin divulgar, falta de comunicación interna y sedes aisladas) están en esa lista. Clima escolar y gestión estratégica son procesos de la misma área, y por eso confunden. Para clasificar, busque en el hallazgo las palabras que coinciden con los componentes del proceso.",
     "Guía 34 MEN (2008), Cuadro No. 3, Gestión directiva, Cultura institucional.",
     "Cultura institucional: comunicación, trabajo en equipo, reconocimiento de logros y divulgación de buenas prácticas.",
     [(G34, "Mecanismos de comunicación, trabajo en equipo, reconocimiento de logros, identificación y divulgación de buenas prácticas.", "Guía 34, Cuadro No. 3, Cultura institucional"),
      (G34, "Dar sentido, reconocimiento y legitimidad a las acciones institucionales.", "Guía 34, Cuadro No. 3, Cultura institucional")],
     "Áreas y procesos de gestión")

# ------------------------------------------------------------ GAC · SIEE (registro escolar)
caso("CK85", "La promoción anticipada que no aparece",
     "En marzo, el consejo directivo aprobó la promoción anticipada de una estudiante de quinto a sexto, por recomendación del consejo académico y con "
     "el consentimiento de sus padres. En junio, la familia solicita una constancia y la secretaría encuentra que la decisión solo figura en el acta del "
     "consejo directivo. La secretaria le pregunta a usted qué debe quedar en el registro escolar.")
item("CO117", "CK85", "GAC-SIEE", 2,
     "Según el Decreto 1075, lo que corresponde es",
     [("consignar la promoción en el registro escolar, que además de la identificación lleva valoraciones por grado y novedades académicas.",
       "Es correcta. La promoción anticipada aprobada se consigna en el acta y en el registro escolar, que debe estar actualizado con los datos de identificación, el informe de valoración por grados y las novedades académicas."),
      ("dejar la decisión solo en el acta del consejo directivo, porque es la instancia que la aprobó y su acta ya tiene valor de registro oficial.",
       "Es incorrecta. Es una verdad a medias: la decisión sí se consigna en el acta del consejo directivo, pero la norma agrega que, si es positiva, también se consigna en el registro escolar."),
      ("anotar la promoción en el registro escolar al terminar el año, porque el registro solo recoge las valoraciones finales de cada grado cursado.",
       "Es incorrecta. El registro escolar debe mantenerse actualizado e incluir el estado de la evaluación con las novedades académicas que surjan; no se limita a las valoraciones finales de fin de año.")],
     "A",
     "El Decreto 1075 regula los dos momentos. El artículo 2.3.3.3.3.7 dice que la decisión de promoción anticipada se consigna en el acta del consejo directivo y, si es positiva, en el registro escolar. El artículo 2.3.3.3.3.16 exige llevar un registro actualizado de los estudiantes con los datos de identificación personal, el informe de valoración por grados y el estado de la evaluación, incluidas las novedades académicas que surjan. Por eso la promoción se anota ya, no al final del año, y no basta con el acta. El distractor del acta es la verdad a medias típica de la CNSC: correcto en lo que dice, incompleto en lo que omite.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.7 y 2.3.3.3.3.16 (Decreto 1290 de 2009).",
     "Registro escolar: actualizado, con identificación, valoración por grados y novedades académicas (como una promoción anticipada).",
     [(D1075, "La decisión será consignada en el acta del consejo directivo y, si es positiva, en el registro escolar.", "Decreto 1075, art. 2.3.3.3.3.7"),
      (D1075, "Los establecimientos educativos deben llevar un registro actualizado de los estudiantes que contenga, además de los datos de identificación personal, el informe de valoración por grados y el estado de la evaluación, que incluya las novedades académicas que surjan.", "Decreto 1075, art. 2.3.3.3.3.16")],
     "SIEE: registro escolar")

# ------------------------------------------------------------ GDI · rol del coordinador
caso("CK86", "«Firma tú los contratos»",
     "El rector saldrá dos semanas a una capacitación y le dice a usted: «Quedas a cargo. Firma los contratos del Fondo que están pendientes y ordena "
     "los pagos; la Resolución 3842 dice que haces las demás funciones que yo te asigne». La secretaría de educación no ha expedido ningún acto que lo "
     "encargue a usted de la rectoría.")
item("CO118", "CK86", "GDI-ROL", 3,
     "Según las normas citadas, la respuesta que corresponde dar al rector es",
     [("aceptar la tarea, porque la Resolución 3842 permite al rector asignarle las demás funciones que considere, siempre que lo haga por escrito.",
       "Es incorrecta. Lee solo la mitad de la función: la Resolución 3842 dice que las funciones que asigne el rector deben ser acordes con el cargo y estar en correspondencia con la normatividad vigente."),
      ("aceptar solo los contratos de menor valor, siempre que el consejo directivo los apruebe antes en una sesión extraordinaria convocada para eso.",
       "Es incorrecta. Busca un punto medio razonable, pero la aprobación del consejo directivo no traslada al coordinador una responsabilidad que el Decreto 1075 asigna al rector en relación con el Fondo."),
      ("explicar que las tareas asignadas deben ser acordes con el cargo y la norma, y que contratar y ordenar gastos del Fondo es del rector.",
       "Es correcta. Combina las dos normas: la función residual del coordinador exige que lo asignado sea acorde con el cargo y la normatividad, y el Decreto 1075 asigna al rector celebrar contratos y ordenar gastos del Fondo.")],
     "C",
     "El caso se resuelve en dos pasos. Primero, la Resolución 3842 (función 17 del coordinador) permite al rector asignar otras funciones, pero con una condición: deben ser acordes con el cargo y estar en correspondencia con la normatividad vigente. Segundo, el Decreto 1075 (art. 2.3.1.6.3.6, num. 4) dice que, en relación con el Fondo de Servicios Educativos, son los rectores o directores rurales los responsables de celebrar los contratos y ordenar los gastos. Sin un acto de la secretaría que lo encargue de la rectoría, el coordinador no asume esas responsabilidades por una instrucción verbal. La CNSC suele usar la función residual «las demás que asigne» como trampa: siempre tiene límites.",
     "Resolución 3842 de 2022, 1.3.1, función 17; Decreto 1075 de 2015, art. 2.3.1.6.3.6, num. 4.",
     "«Las demás que asigne el rector»: solo si son acordes con el cargo y la norma; contratar y ordenar gastos del Fondo es del rector.",
     [(R3842, "Las demás que asigne el rector, las cuales deben estar acordes con el cargo y en correspondencia con la normatividad vigente.", "Resolución 3842, 1.3.1, función 17"),
      (D1075, "En relación con el Fondo de Servicios Educativos, los rectores o directores rurales son responsables de:", "Decreto 1075, art. 2.3.1.6.3.6"),
      (D1075, "Celebrar los contratos, suscribir los actos administrativos y ordenar los gastos con cargo a los recursos del Fondo de Servicios Educativos", "Decreto 1075, art. 2.3.1.6.3.6, num. 4")],
     "Límites de las funciones asignadas")

# ------------------------------------------------------------ PSI · iniciativa
caso("CK87", "Antes de que llueva",
     "Usted coordina también una sede rural a la que se llega por una vía destapada. Los pronósticos anuncian lluvias fuertes para el próximo mes y, "
     "según los docentes, en temporadas anteriores la vía quedó cerrada varios días y los niños perdieron clases sin ninguna actividad. Faltan cuatro "
     "semanas para que empiece la temporada.")
item("CO119", "CK87", "PSI-INIC", 2,
     "La actuación que mejor demuestra la competencia de iniciativa es",
     [("proponer al rector, desde ahora, un plan alterno con los docentes de la sede, con guías y ajustes de horario, e informarlo a las familias.",
       "Es correcta. Se anticipa al problema que ya conoce y propone una alternativa de solución antes de que ocurra, con los docentes y las familias, que es como la CNSC define la iniciativa."),
      ("informar a la secretaría de educación sobre el riesgo de la vía y esperar sus instrucciones, para no tomar decisiones fuera de su competencia.",
       "Es incorrecta. Informar es responsable, pero quedarse esperando no anticipa nada: la iniciativa pide proponer alternativas de solución y trabajar con autonomía frente a las propias responsabilidades."),
      ("suspender las clases en la sede cuando se cierre la vía y reprogramar con los docentes las actividades perdidas una vez pase la temporada.",
       "Es incorrecta. Reacciona cuando el problema ya ocurrió y acepta de antemano la pérdida de clases; es una respuesta válida ante una emergencia imprevista, pero aquí el riesgo se conocía con semanas de anticipación.")],
     "A",
     "La guía de orientación de la CNSC define la iniciativa como anticiparse a los problemas proponiendo alternativas de solución, con la habilidad de trabajar proactivamente y con autonomía frente a las responsabilidades. La Resolución 3842 incluye la iniciativa entre las competencias comportamentales del directivo docente. En el caso, el riesgo es conocido y hay cuatro semanas para preparar una respuesta: el coordinador diseña un plan alterno con los docentes, lo presenta al rector y avisa a las familias. Esperar instrucciones o reaccionar cuando la vía ya está cerrada no muestran la competencia. En la psicotécnica, la palabra clave de la iniciativa es «anticiparse».",
     "Guía de orientación al aspirante CNSC 2022, competencia Iniciativa; Resolución 3842 de 2022, 1.1.3.",
     "Iniciativa: anticiparse a los problemas proponiendo alternativas de solución, sin esperar instrucciones ni reaccionar tarde.",
     [(CNSC, "Anticiparse a los problemas proponiendo alternativas de solución.", "Guía de orientación CNSC 2022, competencia Iniciativa"),
      (R3842, "trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3 Competencias comportamentales")],
     "Iniciativa")

lote = {"id": "coord-2026-12-02", "fecha": "2026-12-02", "cargo": "coordinador",
        "nota": "Lectura K018 (Guía 34: evaluación y mejoramiento en el ciclo de la calidad; 1.8 características de un establecimiento en proceso de mejoramiento) con cinco ítems. Rota GAC-SEGUIM, GAC-SIEE, GAF-TALENTO, GAF-FONDOS, GDI-MEJORA, GDI-PEI, GDI-AREAS, GDI-ROL, GCO-CONV, GCO-INCL y PSI-INIC. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-02.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
