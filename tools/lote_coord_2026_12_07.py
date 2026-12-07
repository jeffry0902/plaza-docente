# -*- coding: utf-8 -*-
"""Décimo lote de coordinación (2026-12-07). Cubre la lectura K021 (Guía 34, características institucionales: tiene ambientes
de aprendizaje apropiados, hace un uso apropiado y articulado de los recursos, tiene mecanismos de evaluación claros y usa los
resultados para mejorar, usa el tiempo adecuadamente y ofrece un ambiente favorable para la convivencia) con seis ítems. Rota
GAC-SIEE, GAC-SEGUIM, PED-EVAL, GAC-ACOMP, GDI-GOB y GAF-TALENTO (K021), y GDI-AUTON (Ley 715, art. 9), GAF-FONDOS (ejecución
y contratación), GCO-CONV (Ley 1620, art. 19, medios electrónicos), GDI-COMPET (competencias funcionales y comportamentales),
GDI-MEJORA (sistema de seguimiento) y PSI-COMRI. Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción
es un nivel de desempeño; la correcta es la de nivel avanzado). Genera data/lotes/coord-2026-12-07.json. Citas: texto literal
de fuentes/."""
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


G34, D1075, R3842, L715 = "guia34_mineducacion_2008", "decreto_1075_2015", "resolucion_3842_2022_ocr", "ley_715_2001"
L1620, CNSC = "ley_1620_2013", "guia_orientacion_cnsc_2022"
K021 = "Guía 34, Características institucionales: tiene ambientes de aprendizaje apropiados"

# ------------------------------------------------------------ K021 · Guía 34, ambientes, recursos, evaluación, tiempo y convivencia
caso("CK100", "Nadie sabe cómo se evalúa",
     "En la reunión de entrega de informes del primer periodo, varias familias de séptimo dicen que no saben en qué momentos se hacen las "
     "evaluaciones ni qué diferencia un desempeño básico de uno bajo. Cada docente lo explica de una manera distinta. El sistema de evaluación "
     "institucional existe y está articulado al plan de estudios, pero solo lo conocen los integrantes del consejo directivo y del consejo académico.")
item("CO132", "CK100", "GAC-SIEE", 2,
     "De acuerdo con la Guía 34, lo que corresponde hacer como coordinador es",
     [("pedir a cada docente que, al iniciar el periodo, explique a su grupo los criterios que él mismo usará para valorar los trabajos.",
       "Es incorrecta. Parece una solución de comunicación, pero mantiene el problema de fondo: cada docente seguiría usando criterios propios. La Guía 34 pide una estrategia de evaluación institucional articulada al PEI y al plan de estudios."),
      ("difundir la estrategia institucional de evaluación, para que todos sepan qué y cuándo se evalúa y con qué criterios se valora.",
       "Es correcta. La estrategia ya existe y está articulada al plan de estudios; lo que falta es que la comunidad la conozca. La Guía 34 pide difundirla para que todos sepan qué y cuándo se evaluará y cuáles son los criterios."),
      ("publicar cada semana las calificaciones en la plataforma, para que las familias puedan seguir de cerca el rendimiento de sus hijos.",
       "Es incorrecta. Informar las notas con frecuencia es útil, pero responde a otra necesidad: las familias conocerían los resultados y seguirían sin saber cuándo se evalúa ni qué criterio separa un desempeño básico de uno bajo.")],
     "B",
     "La lectura K021 describe un establecimiento que «tiene mecanismos de evaluación claros y conocidos por todos»: cuenta con una estrategia de evaluación articulada al PEI y al plan de estudios, con formas, procedimientos y momentos para evaluar, y la difunde para que todos sepan qué y cuándo se evaluará y cuáles son los criterios para determinar si un resultado es bueno o deficiente. En el caso, la estrategia existe, pero no es conocida. Por eso no se trata de que cada docente fije sus criterios ni de publicar más notas, sino de difundir lo que la institución ya definió. Palabra clave del enunciado: las familias no saben cómo ni cuándo se evalúa.",
     "Guía 34 MEN (2008), Características institucionales: tiene mecanismos de evaluación claros y conocidos por todos.",
     "Evaluación clara: estrategia institucional articulada al PEI y difundida (qué, cuándo y con qué criterios).",
     [(G34, "Cuenta con una estrategia de evaluación articulada al PEI y al plan de estudios en la que se establecen las formas, los procedimientos y los momentos para evaluar.", K021),
      (G34, "Difunde la estrategia de evaluación para que todos sepan qué y cuándo se evaluará, así como cuáles son los criterios para determinar si un resultado es bueno o deficiente.", K021)],
     "Difusión de la estrategia de evaluación")

caso("CK101", "Los resultados de noveno",
     "Llegan los resultados de las pruebas Saber de noveno: la institución bajó en matemáticas y la mayor dificultad está en la resolución de "
     "problemas. Al cruzarlos con las evaluaciones internas, usted nota que en el colegio casi todas las pruebas de matemáticas son ejercicios "
     "de procedimiento y que más de la mitad de los estudiantes aprobó el área con desempeño alto. El rector le pide liderar la respuesta.")
item("CO133", "CK101", "GAC-SEGUIM", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("presentar los resultados en la reunión general de docentes y pedir al área de matemáticas que prepare mejor a los estudiantes para la próxima prueba.",
       "Es incorrecta (nivel mínimo). Comunica los resultados, pero los convierte en una exigencia de preparación para la prueba; no los usa para revisar el plan de estudios, las didácticas ni los propios mecanismos de evaluación de la institución."),
      ("analizar con el área los resultados para ajustar el plan de estudios, diseñar acciones de recuperación y formar a los docentes del área en la resolución de problemas.",
       "Es incorrecta (nivel satisfactorio). Usa bien los resultados en tres frentes, pero omite lo que el caso revela: la evaluación interna mide procedimientos y da desempeños altos que no coinciden con la prueba externa, así que también hay que revisarla."),
      ("analizar con el área los resultados externos e internos para ajustar el plan y las didácticas, recuperar, formar a los docentes y revisar la evaluación propia.",
       "Es correcta (nivel avanzado). Usa los resultados como lo describe la Guía 34: ajusta el plan de estudios y las actividades didácticas, diseña recuperación, complementa la formación de los docentes y revisa sus propios mecanismos de evaluación.")],
     "C",
     "Según la lectura K021, la institución que mejora usa los resultados de las evaluaciones internas y externas para identificar fortalezas y debilidades y, a partir de ellas, hace cuatro cosas: ajusta el plan de estudios y las actividades didácticas, diseña acciones de recuperación, complementa la formación de los docentes y revisa sus propios mecanismos de evaluación. El caso tiene una segunda condición: las pruebas internas no coinciden con la externa. Por eso el nivel avanzado incluye revisar la evaluación propia, que el nivel satisfactorio omite. Pedir preparación para la prueba es mínimo. En la CNSC, la respuesta avanzada suele ser la que atiende todas las condiciones del caso.",
     "Guía 34 MEN (2008), Características institucionales: utiliza los resultados de la evaluación para mejorar; Resolución 3842 de 2022, 1.3.1, función 11.",
     "Resultados Saber → ajustar plan y didáctica, recuperar, formar docentes y revisar la propia evaluación.",
     [(G34, "Usa los resultados de las evaluaciones internas y externas (pruebas SABER y examen de Estado) para identificar sus fortalezas y debilidades. A partir de ellas ajusta el plan de estudios y las actividades didácticas, diseña acciones de recuperación, complementa la formación de los docentes y revisa sus propios mecanismos de evaluación.", K021)],
     "Uso de resultados internos y externos", "ascenso 2024")

caso("CK102", "Un solo examen para ser justos",
     "A sexto grado llegaron cinco estudiantes de una comunidad indígena de la región que comprenden bien el castellano hablado, pero todavía "
     "leen y escriben con dificultad en esa lengua. El docente de ciencias naturales evalúa el periodo con un único examen escrito, igual para "
     "todo el grupo, «para ser justos con todos». Los cinco estudiantes obtienen desempeño bajo, aunque en clase explican oralmente los "
     "fenómenos con claridad.")
item("CO134", "CK102", "PED-EVAL", 2,
     "Según la Guía 34, la orientación que usted da al docente es",
     [("mantener el examen escrito igual para todos, porque aplicar el mismo instrumento es la manera de garantizar la equidad entre todos en el grupo.",
       "Es incorrecta. Confunde igualdad de instrumento con equidad: el examen escrito mide sobre todo la lectura y la escritura en castellano y oculta lo que los estudiantes sí saben. La Guía 34 pide prácticas de evaluación flexibles."),
      ("eximir a los cinco estudiantes de la evaluación del periodo, hasta que mejoren su lectura y escritura en castellano con un refuerzo.",
       "Es incorrecta. Parece una medida de cuidado, pero deja a los estudiantes sin evaluación y sin información sobre sus avances; la Guía 34 reconoce que la evaluación permite conocer avances y dificultades y definir cómo superarlas."),
      ("usar también formas orales y prácticas de evaluar los mismos aprendizajes, para conocer sus avances y dificultades reales en el área.",
       "Es correcta. Mantiene los aprendizajes esperados y ajusta la forma de evaluar a las características de los estudiantes, como pide la Guía 34, para que la evaluación muestre avances y dificultades y oriente las estrategias de mejora.")],
     "C",
     "La lectura K021 dice que las prácticas de evaluación son flexibles y responden a las diferentes características y condiciones de los estudiantes, y que la evaluación permite conocer sus avances y dificultades e identificar estrategias para superarlas. En el caso, el examen único mide la lectura en castellano más que el aprendizaje de ciencias, porque los estudiantes explican bien los fenómenos de forma oral. La salida no es eximirlos, porque se perdería la información, ni mantener el mismo instrumento por una idea equivocada de justicia. Lo que se flexibiliza es la forma de evaluar; los aprendizajes esperados se mantienen. Recuerde: evaluar con equidad no es evaluar a todos con el mismo instrumento.",
     "Guía 34 MEN (2008), Características institucionales: tiene mecanismos de evaluación claros y utiliza los resultados para mejorar.",
     "Evaluación flexible: cambia la forma, no el aprendizaje esperado; ni examen único ni eximir.",
     [(G34, "Las prácticas de evaluación son flexibles y responden a las diferentes características y condiciones de los estudiantes.", K021),
      (G34, "Reconoce que la evaluación permite conocer sus avances y dificultades, además de los elementos que contribuyen a identificar las estrategias para superar estas últimas.", K021)],
     "Evaluación flexible")

caso("CK103", "Tabletas en las cajas",
     "La institución recibió cuarenta tabletas con software educativo, suficientes para trabajar con un grupo completo, y están en buen estado. "
     "Seis meses después siguen guardadas en la coordinación: solo se prestan cuando algún docente las pide, casi siempre para que los "
     "estudiantes de undécimo hagan simulacros. Ningún plan de área las incluye y varios docentes dicen que no saben qué hacer con ellas en clase.")
item("CO135", "CK103", "GAC-ACOMP", 2,
     "Según la Guía 34, la acción del coordinador que mejor responde a la situación es",
     [("organizar un horario de préstamo por grados y acompañar a las áreas para incluir las tabletas en sus planeaciones según el PEI.",
       "Es correcta. Busca que el recurso esté disponible para todos los estudiantes y articulado a las estrategias pedagógicas del PEI, y acompaña a los docentes en su uso, que es la dificultad que el caso describe."),
      ("reservar las tabletas para undécimo durante el año, porque esos estudiantes tienen el examen de Estado más cercano en el tiempo.",
       "Es incorrecta. Responde a una urgencia real, pero deja el recurso para un solo grado y con un único uso; la Guía 34 pide que los materiales sean accesibles y suficientes para que todos los estudiantes realicen las actividades."),
      ("entregar las tabletas a los directores de grupo para que cada uno decida libremente cuándo usarlas en las clases con su grupo.",
       "Es incorrecta. Mejora el acceso, pero no resuelve que los docentes no saben usarlas ni las articula al plan de área; sin orientación pedagógica, el uso dependería de cada docente y no de las estrategias del PEI.")],
     "A",
     "La lectura K021 dice que el establecimiento hace un uso apropiado y articulado de los recursos: gestiona su disponibilidad oportuna, entre ellos software educativo, y busca que los materiales sean accesibles y suficientes para que todos los estudiantes realicen las actividades, en concordancia con las estrategias pedagógicas del PEI. El caso tiene dos problemas: el acceso, limitado a undécimo, y el uso pedagógico, porque ningún plan de área incluye las tabletas. La Resolución 3842 asigna al coordinador orientar y acompañar la implementación del modelo pedagógico y didáctico del PEI. Por eso la respuesta combina acceso para todos y acompañamiento a las áreas. Recuerde: un recurso guardado no mejora el aprendizaje.",
     "Guía 34 MEN (2008), Características institucionales: hace un uso apropiado y articulado de los recursos; Resolución 3842 de 2022, 1.3.1, función 8.",
     "Recursos: disponibles, accesibles y suficientes para todos, y articulados a las estrategias pedagógicas del PEI.",
     [(G34, "Gestiona la disponibilidad oportuna de diferentes recursos pedagógicos: libros de texto, bibliotecas, laboratorios, materiales audiovisuales, aulas de informática, software educativo, materiales artísticos y deportivos, entre otros.", K021),
      (G34, "Busca que estos materiales sean accesibles y suficientes para que todos los estudiantes realicen las actividades, en concordancia con las estrategias pedagógicas definidas en el PEI.", K021),
      (R3842, "Orientar y acompañar la implementación del modelo pedagógico, didáctico y curricular definido en el Proyecto Educativo Institucional", "Resolución 3842, 1.3.1, función 8")],
     "Uso articulado de los recursos para el aprendizaje")

caso("CK104", "Peleas en el recreo",
     "En el último mes aumentaron los empujones y los insultos durante el recreo, sobre todo en la cancha. En la reunión de docentes se propone "
     "que la coordinación redacte esta semana una lista de nuevas prohibiciones para el recreo y la agregue al manual de convivencia. El consejo "
     "de estudiantes y el personero no han sido consultados, y varios estudiantes dicen que no conocen las reglas del manual vigente.")
item("CO136", "CK104", "GDI-GOB", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("redactar las nuevas reglas del recreo desde la coordinación y presentarlas al consejo de estudiantes antes de publicarlas en el manual.",
       "Es incorrecta (nivel satisfactorio). Informa a los estudiantes, lo cual es mejor que no hacerlo, pero los deja como receptores de reglas ya escritas; la Guía 34 pide aprovechar el gobierno escolar para que la participación sea real."),
      ("aumentar los turnos de vigilancia docente en la cancha y aplicar con rigor las sanciones del manual vigente a quienes provoquen las peleas.",
       "Es incorrecta (nivel mínimo). Controla el problema en el corto plazo, pero no fortalece las relaciones ni hace conocidas las reglas; además, actúa sobre un manual que los estudiantes dicen no conocer."),
      ("construir con el consejo de estudiantes y el personero reglas claras para el recreo y acciones que mejoren las relaciones en ese espacio.",
       "Es correcta (nivel avanzado). Usa las instancias del gobierno escolar para que los estudiantes participen, trabaja las relaciones en el recreo y busca reglas de interacción claras, como describe la Guía 34 para un ambiente favorable a la convivencia.")],
     "C",
     "La lectura K021 describe un establecimiento que ofrece un ambiente favorable para la convivencia: fortalece las buenas relaciones en los diferentes espacios, incluidos los sitios de recreo, aprovecha las instancias del gobierno escolar para materializar diversas formas de participación y tiene un manual con reglas básicas de interacción claramente presentadas. El caso tiene dos condiciones: el gobierno escolar no ha sido consultado y los estudiantes no conocen las reglas. El nivel avanzado atiende ambas al construir las reglas con el consejo de estudiantes y el personero. Presentar reglas ya escritas es satisfactorio; vigilar y sancionar es mínimo. En la CNSC, desconfíe de la opción que solo agrega prohibiciones.",
     "Guía 34 MEN (2008), Características institucionales: ofrece un ambiente favorable para la convivencia.",
     "Convivencia: participación real por medio del gobierno escolar y reglas claras; no solo más prohibiciones.",
     [(G34, "Posibilita el establecimiento o el fortalecimiento de buenas relaciones entre sus integrantes en los diferentes espacios: aulas, sitios de recreo, actividades culturales y deportivas, salón de profesores, entre otros.", K021),
      (G34, "Aprovecha las instancias del gobierno escolar para materializar diversas formas de participación.", K021),
      (G34, "Tiene un manual de convivencia en el que están claramente presentadas las reglas básicas de interacción, los derechos y deberes de cada integrante de la comunidad educativa, así como los mecanismos para lograr su cumplimiento.", K021)],
     "Gobierno escolar y ambiente de convivencia", "ascenso 2024")

caso("CK105", "Las horas que se pierden",
     "Al revisar el registro de clases del primer semestre, usted encuentra que la sede perdió muchas horas de clase: ensayos de actos que se "
     "organizan el mismo día, reuniones de docentes citadas en horario de clase y salidas tempranas que no estaban programadas. Ninguna de esas "
     "actividades figuraba en el cronograma institucional. Los docentes dicen que no alcanzarán a desarrollar los planes de área.")
item("CO137", "CK105", "GAF-TALENTO", 2,
     "Según la Guía 34, la medida que corresponde para el segundo semestre es",
     [("programar en el cronograma todas las actividades del semestre, prever el tiempo de cada jornada y hacer seguimiento a que se respete.",
       "Es correcta. Ataca la causa que muestra el caso, la falta de programación, y aplica lo que dice la Guía 34: una rigurosa programación de las actividades del año y la previsión del uso del tiempo en cada jornada, con seguimiento."),
      ("reponer los sábados las horas de clase que se perdieron, para que los docentes alcancen a desarrollar completos los planes de cada área.",
       "Es incorrecta. Intenta recuperar lo perdido, pero no cambia lo que lo causó: si las actividades siguen sin programarse, las horas se seguirán perdiendo. Reponer tiempo no sustituye la programación rigurosa que pide la Guía 34."),
      ("suspender los actos y las reuniones de docentes durante el semestre, para que no se pierda ninguna hora de clase en la sede.",
       "Es incorrecta. Protege las horas de clase, pero elimina actividades que también hacen parte del PEI; la Guía 34 no pide suprimirlas, sino programarlas de antemano para que el tiempo se aproveche en función de todos los objetivos.")],
     "A",
     "La lectura K021 dice que el establecimiento usa el tiempo adecuadamente: hace una rigurosa programación de todas las actividades del año lectivo, porque el tiempo debe aprovecharse para lograr todos los objetivos del PEI, y prevé el uso del tiempo en cada jornada y se encarga de que se respete. En el caso, la pérdida de horas tiene una causa clara: actividades que no estaban en el cronograma. La Resolución 3842 asigna al coordinador el seguimiento al cumplimiento de las asignaciones y actividades académicas de los docentes. Reponer horas o suspender actividades no corrige la causa. En la prueba, busque la opción que resuelve el origen del problema y no solo su efecto.",
     "Guía 34 MEN (2008), Características institucionales: usa el tiempo adecuadamente; Resolución 3842 de 2022, 1.3.1, función 14.",
     "Tiempo escolar: programar todo con anticipación, prever cada jornada y vigilar que se respete.",
     [(G34, "Hace una rigurosa programación de todas las actividades que realizará durante el año lectivo, pues sabe que el tiempo debe ser aprovechado de la mejor manera posible para lograr todos los objetivos previstos en el PEI.", K021),
      (G34, "Prevé el uso del tiempo en cada jornada y se encarga de que éste sea respetado.", K021),
      (R3842, "Coordinar la implementación del proceso de seguimiento al cumplimiento de las asignaciones y actividades académicas de los docentes", "Resolución 3842, 1.3.1, función 14")],
     "Uso adecuado del tiempo escolar")

# ------------------------------------------------------------ GDI · autonomía, competencias y mejoramiento
caso("CK106", "La escuela de la vereda",
     "Una escuela oficial de una vereda de Yopal ofrece preescolar y básica primaria, de primero a quinto, y no está asociada a ninguna otra. "
     "Los padres quieren que en el letrero diga «Institución Educativa» y preguntan qué pasará con sus hijos cuando terminen quinto, porque el "
     "colegio con secundaria más cercano queda a una hora.")
item("CO138", "CK106", "GDI-AUTON", 1,
     "Según la Ley 715 de 2001, la escuela de la vereda",
     [("es una institución educativa, porque ofrece el preescolar y la básica primaria completa con un rector propio.",
       "Es incorrecta. Ofrecer preescolar y primaria no basta: la Ley 715 define la institución educativa por prestar como mínimo un año de preescolar, nueve grados de básica y la media. Además, el caso no dice que tenga rector propio."),
      ("es un centro educativo y debe asociarse con otras instituciones para ofrecer la básica completa.",
       "Es correcta. La Ley 715 llama centros educativos a los que no ofrecen la totalidad de los grados y les exige asociarse con otras instituciones para ofrecer el ciclo de educación básica completa a los estudiantes."),
      ("es un centro educativo y debe ampliar por sí sola su oferta hasta la media para conservar su licencia.",
       "Es incorrecta. Acierta en la denominación, pero inventa la consecuencia: la ley no le exige ampliar por sí sola la oferta, sino asociarse con otras instituciones para que los estudiantes completen el ciclo de educación básica.")],
     "B",
     "El artículo 9 de la Ley 715 define la institución educativa como un conjunto de personas y bienes cuya finalidad es prestar un año de educación preescolar y nueve grados de educación básica como mínimo, y la media. Las que no ofrecen todos esos grados se denominan centros educativos y deben asociarse con otras instituciones para ofrecer el ciclo de educación básica completa. La escuela del caso ofrece solo hasta quinto, así que es un centro educativo, y la respuesta a la pregunta de los padres está en la asociación, no en el letrero. En la prueba, fíjese en las dos partes de la regla: la denominación y la obligación de asociarse.",
     "Ley 715 de 2001, art. 9.",
     "Institución educativa: preescolar + 9 grados de básica + media. Si no, centro educativo que se asocia.",
     [(L715, "prestar un año de educación preescolar y nueve grados de educación básica como mínimo, y la media.", "Ley 715, art. 9"),
      (L715, "Las que no ofrecen la totalidad de dichos grados se denominarán centros educativos y deberán asociarse con otras instituciones", "Ley 715, art. 9")],
     "Institución y centro educativo")

caso("CK107", "Dos evidencias que se parecen",
     "Usted prepara el portafolio de su evaluación de desempeño. Tiene dos evidencias: 1) diseñó con el equipo directivo los canales y "
     "boletines con los que la institución informa a las familias y a las entidades del municipio sobre sus programas; 2) recibió a una "
     "docente que llegó molesta, la escuchó con empatía y acordaron una salida con un trato cordial y respetuoso. Un colega le dice que ambas "
     "evidencias son de la misma competencia, porque las dos tratan de comunicación.")
item("CO139", "CK107", "GDI-COMPET", 2,
     "Según la Resolución 3842, lo correcto es ubicar",
     [("las dos evidencias en la competencia comportamental de comunicación y relaciones interpersonales, porque en ambas usted comunica algo.",
       "Es incorrecta. Es la idea del colega: une las dos evidencias por la palabra «comunicación». La Resolución 3842 distingue la comunicación institucional, que es funcional, de la competencia comportamental de comunicación y relaciones interpersonales."),
      ("la primera en la competencia comportamental de comunicación, y la segunda en la competencia funcional de interacción con la comunidad.",
       "Es incorrecta. Invierte la clasificación: los canales y boletines institucionales son una competencia funcional de la gestión comunitaria, y la conversación empática con la docente demuestra una actitud, propia de una competencia comportamental."),
      ("la primera en la funcional de comunicación institucional, y la segunda en la comportamental de comunicación y relaciones interpersonales.",
       "Es correcta. La comunicación institucional es una de las dos competencias de la gestión comunitaria; la comunicación y relaciones interpersonales es comportamental, porque se refiere a actitudes y valores que se demuestran en el trato con otros.")],
     "C",
     "La Resolución 3842 separa dos tipos de competencias. Las funcionales del directivo se demuestran en cuatro áreas de gestión, y la gestión comunitaria comprende dos: comunicación institucional e interacción con la comunidad y el entorno. Las comportamentales se refieren a actitudes, valores, intereses y motivaciones, y entre ellas está la comunicación y relaciones interpersonales. La primera evidencia es un proceso institucional de información a la comunidad; la segunda muestra una actitud en el trato con una persona. Que ambas usen la palabra «comunicación» no las vuelve la misma competencia. En la CNSC, pregúntese si la evidencia es una gestión del área o una actitud personal.",
     "Resolución 3842 de 2022, 1.1.2 (Gestión Comunitaria) y 1.1.3 (Competencias comportamentales).",
     "Comunicación institucional = funcional (gestión comunitaria). Comunicación y relaciones interpersonales = comportamental.",
     [(R3842, "Esta área de gestión comprende dos (2) competencias, a saber: a) Comunicación Institucional, b) Interacción con la Comunidad y el Entorno.", "Resolución 3842, 1.1.2, Gestión Comunitaria"),
      (R3842, "las competencias comportamentales se refieren a las actitudes, los valores, los intereses y las motivaciones que demuestran los docentes en el cumplimiento de sus funciones.", "Resolución 3842, 1.1.3"),
      (R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales;", "Resolución 3842, 1.1.3")],
     "Competencias funcionales y comportamentales")

caso("CK108", "«No hay tiempo para medir»",
     "Es julio y el plan de mejoramiento tiene metas e indicadores para cada objetivo, con fichas que señalan la periodicidad y los "
     "responsables. Sin embargo, nadie ha recogido información desde febrero. En la reunión del equipo de gestión, dos integrantes dicen que "
     "«no hay tiempo para medir» y proponen revisar todo el plan en la autoevaluación de noviembre. El rector le pide a usted organizar el seguimiento.")
item("CO140", "CK108", "GDI-MEJORA", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("diseñar con el equipo formatos sencillos desde los indicadores del plan, recoger la información en las mismas actividades y analizarla cada periodo.",
       "Es correcta (nivel avanzado). Monta el sistema de seguimiento que describe la Guía 34: parte de los indicadores ya definidos, recoge la información de manera periódica y sin actividades adicionales, y permite al equipo analizar avances y tomar decisiones."),
      ("pedir a cada responsable un informe escrito sobre el avance de su objetivo para la reunión del equipo de gestión del mes de septiembre.",
       "Es incorrecta (nivel satisfactorio). Reactiva el seguimiento, lo cual está bien, pero de forma aislada y sin formatos comunes construidos desde los indicadores; la Guía 34 pide un sistema que entregue la información periódicamente."),
      ("aceptar la propuesta y dejar la revisión completa del plan para la autoevaluación de noviembre, cuando ya se tendrán los resultados del año completo.",
       "Es incorrecta (nivel mínimo). Asume como cierta la idea de que no hay tiempo para medir, que la Guía 34 califica como falsa, y renuncia a detectar a tiempo avances, estancamientos y retrocesos en la ejecución del plan.")],
     "A",
     "En la tercera etapa de la ruta, la Guía 34 dice que el seguimiento y la evaluación del plan se facilitan si existe un sistema que entregue periódicamente la información para que el rector y el equipo de gestión analicen avances y dificultades y tomen decisiones. Los formatos deben partir de los indicadores definidos en el plan. Además, la Guía desmiente la idea de que «no hay tiempo para medir»: muchas mediciones se hacen en el momento mismo de los procesos. El caso ya tiene indicadores y fichas; falta el sistema. Por eso el nivel avanzado lo monta. Un informe aislado es satisfactorio; esperar a noviembre es mínimo. Recuerde: el seguimiento es periódico.",
     "Guía 34 MEN (2008), Tercera etapa: seguimiento y evaluación, paso 1.",
     "Seguimiento al plan: sistema periódico desde los indicadores; medir es posible en las mismas actividades.",
     [(G34, "El seguimiento y la evaluación del plan de mejoramiento se facilitan si existe un sistema, a través del cual se obtenga periódicamente la información necesaria, para que el rector o director y su equipo de gestión analicen los avances y dificultades, y tomen decisiones pertinentes.", "Guía 34, Tercera etapa, paso 1"),
      (G34, "El diseño de estos instrumentos o formatos debe partir del conjunto de indicadores definidos durante la formulación del plan de mejoramiento", "Guía 34, Tercera etapa, paso 1"),
      (G34, "No hay tiempo para medir” o “las mediciones son difíciles, dispendiosas y requieren capacidades especiales”. Falso. Muchas pueden realizarse en el momento mismo en el que se efectúan los procesos y, por lo tanto, no necesitan actividades adicionales.", "Guía 34, Tercera etapa")],
     "Sistema de seguimiento al plan de mejoramiento", "ascenso 2024")

# ------------------------------------------------------------ GAF · Fondo de Servicios Educativos
caso("CK109", "La pintura con la plata que viene",
     "En marzo, la secretaría de educación informó a la institución el valor y la fecha de la transferencia de este año, prevista para "
     "septiembre. Es junio y el rector quiere firmar ya un contrato para pintar los salones, por una cuantía inferior a veinte salarios mínimos, "
     "pagadero con esa transferencia, porque «la plata ya está asegurada». En el equipo directivo le piden a usted su concepto.")
item("CO141", "CK109", "GAF-FONDOS", 3,
     "Según el Decreto 1075, el concepto correcto es que el contrato",
     [("puede firmarse ya, porque la cuantía es inferior a veinte salarios mínimos y el contrato no requiere ningún procedimiento especial.",
       "Es incorrecta. Falla en las dos reglas: la transferencia no puede comprometerse antes de recibirse, y los contratos de menor cuantía sí tienen procedimiento, el que fija el reglamento expedido por el consejo directivo."),
      ("debe esperar a que la transferencia llegue a las cuentas del Fondo y celebrarse según el reglamento expedido por el consejo directivo.",
       "Es correcta. El rector no puede comprometer las transferencias hasta que se reciban en las cuentas del Fondo, y por ser inferior a veinte salarios mínimos el contrato sigue el reglamento expedido por el consejo directivo."),
      ("puede firmarse ya, porque la entidad informó el valor y la fecha, siempre que se aplique el estatuto contractual de la administración pública.",
       "Es incorrecta. Confunde información con recursos disponibles: que la entidad informe el valor y la fecha no autoriza a comprometerlos antes de recibirlos. Además, el estatuto contractual se exige cuando la cuantía supera veinte salarios mínimos.")],
     "B",
     "El caso exige aplicar dos artículos del Decreto 1075. El 2.3.1.6.3.10, parágrafo 1, dice que las transferencias de las entidades territoriales no pueden ser comprometidas por el rector hasta que se reciban en las cuentas del Fondo; que la entidad informe el valor y las fechas es una obligación de ella, no un permiso para gastar. El 2.3.1.6.3.17 dice que, si la cuantía es inferior a veinte salarios mínimos, se siguen los procedimientos del reglamento expedido por el consejo directivo. Por eso el contrato debe esperar y seguir ese reglamento. En la CNSC, ante un gasto del Fondo, verifique primero si el recurso ya está en las cuentas.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.10, parágrafo 1, y 2.3.1.6.3.17.",
     "Fondo: no se compromete lo que no ha llegado; menos de 20 SMLMV → reglamento del consejo directivo.",
     [(D1075, "Las transferencias o giros que las entidades territoriales efectúen al Fondo de Servicios Educativos no pueden ser comprometidos por el rector o director rural hasta tanto se reciban los recursos en las cuentas del respectivo Fondo.", "Decreto 1075, art. 2.3.1.6.3.10, parágrafo 1"),
      (D1075, "Si la cuantía es inferior a los veinte (20) salarios mínimos legales mensuales vigentes se deben seguir los procedimientos establecidos en el reglamento expedido por el consejo directivo", "Decreto 1075, art. 2.3.1.6.3.17")],
     "Ejecución del presupuesto y contratación del Fondo")

# ------------------------------------------------------------ GCO · convivencia y medios electrónicos
caso("CK110", "El grupo de WhatsApp de octavo",
     "Un director de grupo de octavo le cuenta que, desde hace tres semanas, en un grupo de WhatsApp del curso circulan memes y mensajes "
     "humillantes contra una estudiante, casi siempre en las noches y los fines de semana. La estudiante ya no quiere salir al recreo. El docente "
     "dice que no lo ha reportado porque «eso pasa fuera del colegio y les corresponde a las familias».")
item("CO142", "CK110", "GCO-CONV", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("citar a las familias de los estudiantes del grupo de WhatsApp para pedirles que controlen el uso que sus hijos hacen del celular en la casa.",
       "Es incorrecta (nivel satisfactorio). Involucra a las familias, lo cual ayuda, pero deja el caso por fuera de la ruta: la Ley 1620 exige que el docente reporte al comité de convivencia la intimidación por medios electrónicos para activar el protocolo."),
      ("orientar al docente para que reporte el caso al comité de convivencia y se active el protocolo, y hacer con él seguimiento a la estudiante.",
       "Es correcta (nivel avanzado). Corrige la idea equivocada del docente con la norma: la intimidación por medios electrónicos también se reporta al comité de convivencia para activar el protocolo, y el docente debe hacer seguimiento al caso."),
      ("aceptar que el asunto ocurre fuera de la jornada y recomendar a la estudiante que salga del grupo y bloquee a quienes le envían los mensajes.",
       "Es incorrecta (nivel inferior). Acepta el argumento del docente y traslada la carga a la estudiante afectada; la Ley 1620 no excluye la intimidación por medios electrónicos y obliga a identificar, reportar y hacer seguimiento.")],
     "B",
     "La Ley 1620 (art. 19, num. 1) dice que los docentes deben identificar, reportar y realizar el seguimiento a los casos de acoso escolar y violencia escolar que afecten a estudiantes del establecimiento, y agrega que, si la intimidación de la que tienen conocimiento se hace por medios electrónicos, igualmente deben reportarla al comité de convivencia para activar el protocolo respectivo. El caso afecta a una estudiante del colegio aunque los mensajes se envíen de noche. Por eso el nivel avanzado orienta el reporte y el seguimiento. Llamar a las familias es satisfactorio; pedirle a la víctima que se retire es inferior. Palabra clave: «igualmente deberá reportar».",
     "Ley 1620 de 2013, art. 19, num. 1.",
     "Intimidación por medios electrónicos: también se reporta al comité de convivencia para activar el protocolo.",
     [(L1620, "Identificar, reportar y realizar el seguimiento a los casos de acoso escolar, violencia escolar y vulneración de derechos sexuales y reproductivos que afecten a estudiantes del establecimiento educativo", "Ley 1620, art. 19, num. 1"),
      (L1620, "Si la situación de intimidación de la que tienen conocimiento se hace a través de medios electrónicos, igualmente deberá reportar al comité de convivencia para activar el protocolo respectivo.", "Ley 1620, art. 19, num. 1")],
     "Reporte de intimidación por medios electrónicos", "ascenso 2024")

# ------------------------------------------------------------ PSI · comunicación y relaciones interpersonales
caso("CK111", "El nuevo horario de la sede rural",
     "Por un cambio en la ruta de transporte escolar que definió la alcaldía, la jornada de la sede rural empezará media hora más tarde y "
     "terminará media hora después. Usted debe explicarlo en una reunión con las familias, muchas de las cuales trabajan en fincas, tienen poco "
     "tiempo y llegan molestas porque se enteraron del cambio por un rumor.")
item("CO143", "CK111", "PSI-COMRI", 2,
     "La actuación que mejor demuestra la competencia de comunicación y relaciones interpersonales es",
     [("leer la circular oficial de la alcaldía al iniciar la reunión y abrir un espacio de preguntas al final, para no alargar la sesión.",
       "Es incorrecta. Informa con exactitud y respeta el tiempo de las familias, pero usa un solo recurso formal y deja la escucha para el final; no se adapta a un auditorio que llega molesto y con información incompleta."),
      ("escuchar primero sus inquietudes, explicar el cambio y sus razones con palabras sencillas y acordar cómo se les informará en adelante.",
       "Es correcta. Se adapta al contexto y a los participantes: empieza por escuchar, explica con claridad y en lenguaje cercano, y acuerda canales para el futuro, lo que reconstruye la confianza que el rumor había dañado."),
      ("pedir al docente de la sede, que conoce mejor a las familias, que les explique el cambio, para evitar una discusión con la coordinación.",
       "Es incorrecta. Aprovechar la cercanía del docente puede ayudar, pero aquí sirve para evitar la conversación; el directivo renuncia a intercambiar ideas con las familias y a construir con ellas una relación basada en la confianza.")],
     "B",
     "La guía de orientación de la CNSC describe la comunicación y relaciones interpersonales como la habilidad para intercambiar con efectividad y empatía conceptos, criterios e ideas, a través de diferentes estrategias y recursos, según las características del contexto y los participantes, favoreciendo relaciones cordiales, asertivas y basadas en la confianza. La Resolución 3842 la incluye entre las competencias comportamentales. En el caso, las familias llegan molestas, con poco tiempo y con información de un rumor. Leer la circular no se adapta a ellas y delegar evita el diálogo. La respuesta que demuestra la competencia escucha primero, explica con claridad y acuerda canales. Palabras clave: «empatía» y «confianza».",
     "Guía de orientación al aspirante CNSC 2022, competencia Comunicación y relaciones interpersonales; Resolución 3842 de 2022, 1.1.3.",
     "Comunicar bien: escuchar, explicar según el contexto y los participantes, y construir confianza.",
     [(CNSC, "Habilidad para intercambiar con efectividad y empatía conceptos, criterios e ideas, a través de diferentes estrategias y recursos, según las características del contexto y los participantes del proceso comunicativo, favoreciendo las relaciones interpersonales cordiales, asertivas y basadas en la confianza", "Guía de orientación CNSC 2022, competencia Comunicación y relaciones interpersonales"),
      (R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales;", "Resolución 3842, 1.1.3 Competencias comportamentales")],
     "Comunicación y relaciones interpersonales")

lote = {"id": "coord-2026-12-07", "fecha": "2026-12-07", "cargo": "coordinador",
        "nota": "Lectura K021 (Guía 34, características institucionales: ambientes de aprendizaje, recursos, evaluación, tiempo y convivencia) con seis ítems. Rota GAC-SIEE, GAC-SEGUIM, PED-EVAL, GAC-ACOMP, GDI-GOB, GAF-TALENTO, GDI-AUTON, GDI-COMPET, GDI-MEJORA, GAF-FONDOS, GCO-CONV y PSI-COMRI. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-07.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
