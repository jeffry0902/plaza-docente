# -*- coding: utf-8 -*-
"""Undécimo lote de coordinación (2026-12-09). Cubre la lectura K024 (Guía 34: promueve el desarrollo personal y social,
articula acciones con los padres y otras organizaciones, prepara para estudios postsecundarios u oportunidades laborales,
modelo organizativo basado en el liderazgo del rector y el trabajo en equipo, y dispone de mecanismos de apoyo) con seis
ítems (GAC-SEGUIM, GAC-ACOMP, GDI-ROL, GCO-COMUN x2 y PSI-NEGM). Rota además GDI-COMPET (para qué sirven las competencias de
la Resolución 3842), GDI-AUTON (Ley 715, art. 7.3, traslados), GDI-MEJORA (Guía 34, responsables del plan), GAF-TALENTO
(Decreto 1075, semanas de desarrollo institucional), GAC-SEGUIM (Decreto 1075, actividades de apoyo pedagógico) y GCO-CONV
(Decreto 1965, art. 43, después de la primera atención de una situación tipo II). Formatos: ingreso 2022 (3 opciones, una
correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la de nivel avanzado).
Genera data/lotes/coord-2026-12-09.json. Citas: texto literal de fuentes/."""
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
D1965 = "decreto_1965_2013"
K024 = "Guía 34, Características institucionales: promueve el desarrollo personal y social"

# ------------------------------------------------------------ K024 · egresados y pertinencia
caso("CK112", "¿Qué fue de los egresados?",
     "En una reunión del consejo académico, un docente de la media comenta que varios egresados de los últimos años le escribieron por "
     "WhatsApp: pocos siguieron estudiando y los que trabajan dicen que les cuesta redactar informes, resolver problemas imprevistos y manejar "
     "herramientas digitales. La institución no tiene ningún registro de sus egresados; lo que se sabe de ellos son estos comentarios sueltos. "
     "El rector le pide a usted, como coordinador, una propuesta para el consejo.")
item("CO144", "CK112", "GAC-SEGUIM", 3,
     "Según la Guía 34, la orientación que usted lleva al consejo académico es",
     [("reforzar en grado once la preparación para el examen de Estado, porque ese puntaje es lo que define si los egresados siguen estudiando después.",
       "Es incorrecta. Mejorar el examen de Estado puede ser una meta válida, pero no responde a lo que muestra el caso: la Guía 34 habla de una educación pertinente para seguir estudiando o para ingresar al mercado laboral, y de conocer el destino de los egresados."),
      ("organizar un seguimiento regular a los egresados, con indicadores y datos sobre su destino, y usarlo con lo que exige el entorno para revisar la formación.",
       "Es correcta. La Guía 34 describe una institución que hace seguimiento regular a los egresados, usa indicadores para orientar sus acciones pedagógicas y está pendiente de los cambios del entorno para garantizar que su educación sea pertinente."),
      ("incluir en el plan de estudios las habilidades que nombraron los egresados que escribieron, porque sus mensajes ya muestran lo que pide el sector productivo.",
       "Es incorrecta. Es la opción más tentadora porque responde a una necesidad real, pero decide con información anecdótica de unos pocos. La Guía 34 pide un seguimiento regular, con indicadores, antes de ajustar la formación; sería correcta si ya existiera ese seguimiento.")],
     "B",
     "La lectura K024 dice que un establecimiento que mejora garantiza a todos sus estudiantes que la educación que brinda es pertinente para seguir estudiando o para ingresar al mercado laboral con buenas oportunidades, y que para ello está pendiente de los cambios de su entorno. En el componente de seguimiento a egresados, la Guía 34 ubica en el nivel de apropiación a la institución que lo hace de manera regular y usa indicadores para orientar sus acciones pedagógicas. El caso tiene dos condiciones: hay una señal de falta de pertinencia y la información es anecdótica. Por eso no basta con reaccionar a los mensajes ni con preparar el examen: primero hay que conocer, con datos, el destino de los egresados.",
     "Guía 34 MEN (2008), Características institucionales: prepara a sus estudiantes para continuar sus estudios postsecundarios; Gestión académica, componente Seguimiento a los egresados.",
     "Egresados: seguimiento regular con indicadores → revisar la pertinencia de la formación según el entorno.",
     [(G34, "Garantiza a todos sus estudiantes que la educación que brinda es pertinente para que puedan seguir estudiando o, si así lo desean o necesitan, para ingresar al mercado laboral con buenas oportunidades.", K024),
      (G34, "Para ello, está pendiente de los cambios que ocurren en su entorno inmediato y en contextos más amplios.", K024),
      (G34, "La institución hace seguimiento a los egresados de manera regular, y utiliza indicadores para orientar sus acciones pedagógicas.", "Guía 34, Gestión académica, Seguimiento a los egresados (apropiación)")],
     "Seguimiento a egresados y pertinencia")

# ------------------------------------------------------------ K024 · prácticas tradicionales y TIC
caso("CK113", "El video beam que proyecta el dictado",
     "Este año la institución recibió conectividad y un video beam para cada salón de la media. Al recorrer las aulas, usted observa que la mayoría "
     "de los docentes proyecta en el tablero el mismo texto que antes dictaba y los estudiantes lo copian en el cuaderno. En la jornada pedagógica, "
     "varios docentes dicen que ese método «siempre ha funcionado» y que la tecnología ya se está usando.")
item("CO145", "CK113", "GAC-ACOMP", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("recordar a los docentes que los equipos deben usarse en todas las clases y registrar cada semana las horas de uso por grupo para el informe al rector.",
       "Es incorrecta (nivel mínimo). Controla el uso de los equipos, pero confunde usar la tecnología con transformar la enseñanza: registrar horas no lleva a los docentes a revisar sus prácticas ni cambia la forma en que aprenden los estudiantes."),
      ("organizar un curso de herramientas digitales para los docentes de la media y pedir que cada uno incluya una actividad con TIC en su planeación.",
       "Es incorrecta (nivel satisfactorio). Fortalece las habilidades de los docentes y promueve el uso de las TIC, pero no abre la reflexión sobre la práctica tradicional que el caso muestra; los docentes podrían seguir proyectando el dictado con otra herramienta."),
      ("orientar en las reuniones de área una reflexión sobre la práctica de dictar y copiar, y acompañar el diseño de nuevas formas de aprender con las TIC.",
       "Es correcta (nivel avanzado). Parte de la evidencia del aula, lleva a los docentes a evaluar y reflexionar sobre la práctica tradicional y los acompaña para dar paso a nuevas formas de aprendizaje con las TIC, como lo describe la Guía 34.")],
     "C",
     "La lectura K024 describe una institución que evalúa y reflexiona acerca de las prácticas tradicionales de enseñanza para dar paso a nuevas formas de aprendizaje, teniendo en cuenta el uso de las TIC. En el caso, la tecnología llegó, pero la práctica no cambió: el video beam reemplaza al dictado. Por eso el nivel avanzado no se queda en controlar el uso de los equipos ni en capacitar en herramientas; promueve la reflexión sobre la práctica y acompaña el cambio. La Resolución 3842 asigna al coordinador motivar e impulsar estrategias de innovación pedagógica por parte de los docentes. Palabra clave: reflexionar sobre la práctica antes de cambiar la herramienta.",
     "Guía 34 MEN (2008), Características institucionales: prepara a sus estudiantes para continuar sus estudios; Resolución 3842 de 2022, 1.3.1, función 9.",
     "TIC sin cambio de práctica no es innovación: primero reflexionar sobre la enseñanza tradicional y luego acompañar.",
     [(G34, "Evalúa y reflexiona acerca de las prácticas tradicionales de enseñanza para dar paso a nuevas formas de aprendizaje. Para ello tiene en cuenta el uso de las tecnologías de la información y comunicación.", K024),
      (R3842, "Motivar e impulsar estrategias de innovación pedagógica y planes de mejoramiento por parte de los docentes, que potencien los procesos de enseñanza y aprendizaje.", "Resolución 3842, 1.3.1, función 9")],
     "Acompañamiento a la práctica docente", "ascenso 2024")

# ------------------------------------------------------------ K024 · liderazgo del rector y trabajo en equipo
caso("CK114", "Cuatro proyectos, cuatro docentes solos",
     "Los cuatro proyectos pedagógicos transversales de la institución están a cargo, cada uno, de un solo docente que los diseña y ejecuta sin "
     "apoyo; el coordinador anterior los asignó sin consultar. En la evaluación institucional, los docentes dicen que los proyectos no se conectan "
     "con las áreas y que nadie más sabe qué se hace en ellos. El rector le pide a usted una propuesta para reorganizarlos el próximo año.")
item("CO146", "CK114", "GDI-ROL", 3,
     "Según la Guía 34 y la Resolución 3842, la actuación que corresponde es",
     [("conformar con el rector equipos de docentes para cada proyecto, que revisen lo hecho y acuerden metas y tareas comunes, y presentarle la propuesta.",
       "Es correcta. Actúa junto con el rector, que lidera los procesos, y promueve el trabajo en equipo para que los docentes se involucren en tareas comunes y reflexionen sobre sus prácticas, como lo describen la Guía 34 y la Resolución 3842."),
      ("reasignar usted mismo los proyectos entre los docentes con mejores resultados y luego informar al rector, ya que coordinar a los docentes es su función.",
       "Es incorrecta. Coordinar el trabajo docente sí es función del cargo, pero la Resolución 3842 dice que se hace bajo las orientaciones del rector y junto con él; además, repite el error del caso: asignar sin construir equipos ni acuerdos."),
      ("dejar que cada área decida en su reunión cómo maneja el proyecto que le toque y después informar al rector, para respetar la experiencia de los docentes.",
       "Es incorrecta. Parece participativa, pero fragmenta aún más los proyectos y deja por fuera la orientación del rector. La Guía 34 pide trabajo en equipo sobre proyectos y tareas comunes, no decisiones aisladas de cada área.")],
     "A",
     "La lectura K024 describe un modelo organizativo basado en el liderazgo claro del rector, que lidera y orienta todos los procesos, y en el trabajo en equipo, para que docentes y directivos se involucren en proyectos y tareas comunes y reflexionen críticamente sobre sus prácticas. La Resolución 3842 dice que el coordinador lidera, participa y gestiona el trabajo de los docentes bajo las orientaciones del rector y junto con este. El caso tiene dos condiciones: el problema nació de una asignación unilateral y el rector pidió una propuesta. Por eso el coordinador no decide solo ni delega en cada área: arma equipos con acuerdos comunes y lo presenta al rector.",
     "Guía 34 MEN (2008), Características institucionales: tiene un modelo organizativo basado en el liderazgo claro del rector y en el trabajo en equipo; Resolución 3842 de 2022, 1.3.",
     "Coordinador: junto con el rector y con equipos de trabajo, nunca decisiones unilaterales ni aisladas.",
     [(G34, "Cuenta con un rector o director responsable del desarrollo del establecimiento educativo, que lidera y orienta todos los procesos que allí ocurren.", K024),
      (G34, "Promueve el trabajo en equipo para que los docentes y directivos se involucren en proyectos y tareas comunes, reflexionen críticamente sobre sus prácticas", K024),
      (R3842, "El Coordinador, lidera, participa y gestiona el trabajo de los docentes, bajo las orientaciones del rector y junto con éste", "Resolución 3842, 1.3 Cargo de coordinador")],
     "Liderazgo y trabajo en equipo")

# ------------------------------------------------------------ K024 · redes y mecanismos de apoyo
caso("CK115", "La invitación a la red",
     "La Secretaría de Educación y una universidad invitan a la institución a una red municipal de colegios que se reunirá una vez al mes para "
     "compartir estrategias de lectura en primaria, con acompañamiento de investigadores. Los resultados de lectura de la institución son bajos. "
     "Algunos docentes dicen que no vale la pena ir: «primero tenemos que resolver nuestros propios problemas». El rector le pide su concepto.")
item("CO147", "CK115", "GCO-COMUN", 2,
     "De acuerdo con la Guía 34, el concepto que usted da es que la institución",
     [("participe solo cuando haya superado sus bajos resultados, porque la red sirve para mostrar experiencias exitosas que ya estén consolidadas.",
       "Es incorrecta. Supone que a una red se va a mostrar logros. La Guía 34 dice lo contrario: las redes sirven también para discutir y resolver problemas, con instituciones externas que ayudan a interpretar ideas y a decidir mejor."),
      ("delegue la asistencia en un docente voluntario, porque la red es una actividad externa que no hace parte de los procesos de gestión institucional.",
       "Es incorrecta. Enviar a un docente puede ser parte de la organización, pero el argumento es errado: la Guía 34 incluye la participación en redes entre los mecanismos de apoyo de un establecimiento que mejora, no como algo ajeno a su gestión."),
      ("participe en la red, porque compartir prácticas con otras instituciones y con acompañantes externos ayuda a entender sus problemas y a decidir mejor.",
       "Es correcta. La Guía 34 describe un establecimiento que participa en redes para compartir ideas y buenas prácticas y resolver problemas, apoyado por instituciones externas que contribuyen a una mejor toma de decisiones.")],
     "C",
     "Entre los mecanismos de apoyo de un establecimiento que mejora, la lectura K024 señala que reconoce que no es el único responsable del éxito o fracaso de sus estudiantes, porque se encuentra dentro de una comunidad y una sociedad más amplia, y que participa en redes para compartir ideas y buenas prácticas, además de discutir y resolver problemas, con instituciones externas que ayudan a una mejor toma de decisiones. Los bajos resultados no son una razón para no ir, sino para participar. Delegar sin sentido institucional tampoco responde a la Guía. En la CNSC, la respuesta correcta suele ser la que abre la institución a apoyos externos en lugar de aislarla.",
     "Guía 34 MEN (2008), Características institucionales: dispone de mecanismos de apoyo.",
     "Redes: para compartir prácticas y también para resolver problemas; la institución no está sola.",
     [(G34, "Reconoce que no es el único responsable del éxito o fracaso de sus estudiantes, pues se encuentra dentro de una comunidad y de una sociedad más amplia.", K024),
      (G34, "Participa en redes para compartir ideas y buenas prácticas, además de discutir y resolver problemas. En éstas cuenta con instituciones externas que acompañan los procesos y ayudan a organizar, comprender e interpretar ideas para contribuir a una mejor toma de decisiones.", K024)],
     "Redes y mecanismos de apoyo")

# ------------------------------------------------------------ K024 · necesidades específicas e instituciones especializadas
caso("CK116", "No ven el tablero",
     "En la sede rural, las docentes de primaria le cuentan a usted que varios niños se acercan mucho al cuaderno, entrecierran los ojos y no "
     "logran copiar del tablero. Ninguno tiene valoración visual. Las familias dicen que en la vereda no hay servicio de optometría y que viajar "
     "al casco urbano es costoso. La sede no tiene docente orientador.")
item("CO148", "CK116", "GCO-COMUN", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a las docentes que sienten a esos niños en las primeras filas y enviar una circular a las familias recomendando una valoración visual.",
       "Es incorrecta (nivel satisfactorio). Responde de inmediato en el aula y avisa a las familias, pero deja en ellas todo el problema que el caso describe como difícil de resolver solas, y no identifica a una institución especializada ni articula apoyos."),
      ("identificar con las docentes a los niños afectados, definir apoyos en el aula y gestionar con las familias y una entidad de salud su valoración.",
       "Es correcta (nivel avanzado). Conoce las necesidades específicas de los estudiantes, define acciones de apoyo e identifica la institución especializada adecuada, y se vincula con las familias para resolver lo que el colegio no podría resolver solo."),
      ("dejar constancia de la situación en el acta de la reunión de docentes y esperar a que la secretaría asigne un orientador que pueda atenderla.",
       "Es incorrecta (nivel mínimo). Registra el hecho, pero aplaza la respuesta y la condiciona a un recurso que no existe; los niños siguen sin apoyo. La Guía 34 pide conocer las necesidades y actuar con orientación, prevención y apoyo.")],
     "B",
     "La lectura K024 dice que un establecimiento que promueve el desarrollo personal y social conoce las necesidades específicas de sus estudiantes, lo que le permite definir acciones de orientación, prevención y apoyo e identificar las instituciones especializadas más adecuadas para prestar esos servicios. También establece vínculos con las familias y la comunidad para enfrentar problemas que no podría resolver de manera aislada. El caso tiene dos condiciones: una necesidad que el aula sola no resuelve y familias con barreras para acceder al servicio. Por eso el nivel avanzado combina apoyos en el aula con gestión ante una entidad especializada y con las familias. Ubicar a los niños adelante es satisfactorio; esperar al orientador es mínimo.",
     "Guía 34 MEN (2008), Características institucionales: promueve el desarrollo personal y social; articula acciones con los padres de familia y otras organizaciones comunitarias.",
     "Necesidad específica → apoyo en el aula + institución especializada + vínculo con las familias.",
     [(G34, "Conoce las necesidades y requerimientos específicos de sus estudiantes, lo que le permite definir las acciones más apropiadas de orientación, prevención y apoyo; así como identificar las instituciones especializadas más adecuadas para prestar este tipo de servicios.", K024),
      (G34, "Establece vínculos con las organizaciones de la comunidad y los padres de familia, con el fin de potenciar su acción para enfrentar problemas que no podría resolver si lo hiciera de manera aislada.", K024)],
     "Orientación, prevención y apoyo", "ascenso 2024")

# ------------------------------------------------------------ K024 · negociación y mediación
caso("CK117", "Celulares en el descanso",
     "Mientras se revisa el manual de convivencia, el consejo de estudiantes pide que se permita el uso del celular en los descansos para escuchar "
     "música y comunicarse con las familias. Un grupo de docentes exige prohibirlo por completo en toda la jornada, porque lo asocia con distracción "
     "y con burlas en redes. Las dos partes le llevan a usted sus quejas y la discusión en la sala de profesores ya es tensa.")
item("CO149", "CK117", "PSI-NEGM", 2,
     "La actuación que mejor demuestra la competencia de negociación y mediación es",
     [("reunir a representantes de ambas partes, escuchar los intereses de cada una y construir con ellas una propuesta de acuerdo para la revisión del manual.",
       "Es correcta. Media entre las partes: identifica lo que cada una necesita y facilita un acuerdo que luego se tramita por las instancias que revisan el manual, como corresponde a un directivo que ayuda a llegar a acuerdos básicos."),
      ("acoger la posición de los docentes y comunicarla al consejo de estudiantes, porque la autoridad pedagógica en la jornada escolar es de los adultos.",
       "Es incorrecta. Resuelve rápido, pero impone una posición sin escuchar a la otra parte; no hay negociación ni mediación. Además, deja por fuera la participación de los estudiantes en un asunto que los afecta directamente."),
      ("hacer una votación entre todos los estudiantes y adoptar lo que decida la mayoría, porque los estudiantes son quienes cumplen esa norma del manual.",
       "Es incorrecta. Promueve la participación, pero reemplaza el acuerdo por una votación de una sola parte; los docentes quedan excluidos y el conflicto continúa. Mediar es construir una solución con los intereses de ambas partes.")],
     "A",
     "La Resolución 3842 incluye la negociación y mediación entre las competencias comportamentales del directivo docente. La lectura K024 describe una institución que promueve el trabajo en equipo para que docentes y directivos desarrollen sus capacidades para comunicarse, negociar y llegar a acuerdos básicos sobre los temas fundamentales de la vida institucional. En el caso hay dos partes con intereses legítimos y un proceso formal en curso: la revisión del manual. La opción que demuestra la competencia no le da la razón a nadie de entrada: escucha a ambas partes, busca un acuerdo y lo lleva a la instancia que corresponde. Imponer y votar con una sola parte no son mediación.",
     "Resolución 3842 de 2022, 1.1.3 Competencias comportamentales; Guía 34 MEN (2008), Características institucionales: modelo organizativo y trabajo en equipo.",
     "Mediar: escuchar intereses de ambas partes, construir el acuerdo y llevarlo a la instancia que decide.",
     [(R3842, "trabajo en equipo; negociación y mediación; compromiso social e institucional;", "Resolución 3842, 1.1.3 Competencias comportamentales"),
      (G34, "desarrollen sus capacidades para comunicarse, negociar y llegar a acuerdos básicos sobre los temas fundamentales de la vida institucional.", K024)],
     "Negociación y mediación")

# ------------------------------------------------------------ GDI-COMPET · para qué sirven las competencias
caso("CK118", "«Eso es solo para el examen»",
     "En una jornada pedagógica, usted presenta las competencias funcionales y comportamentales del directivo docente que trae la Resolución 3842. "
     "Un docente que está en encargo como coordinador en otra sede comenta: «Eso solo sirve para el concurso de la CNSC; una vez nombrados, nadie "
     "vuelve a mirar esas competencias». Otros asienten.")
item("CO150", "CK118", "GDI-COMPET", 2,
     "Según la Resolución 3842, la aclaración que usted hace es que esas competencias",
     [("son la base de los concursos, de la valoración en los encargos y de los protocolos de evaluación del período de prueba y del desempeño anual.",
       "Es correcta. La Resolución 3842 dice que las competencias funcionales y comportamentales son la base para el diseño de las pruebas de los concursos, para la valoración que hacen las entidades territoriales en los encargos y para los protocolos de evaluación."),
      ("orientan los concursos y los encargos, pero la evaluación anual se hace con los criterios que fija cada institución en su manual de convivencia.",
       "Es incorrecta. Acierta en los concursos y los encargos, pero deja por fuera la evaluación: la Resolución 3842 incluye de forma expresa los protocolos de evaluación de período de prueba y de evaluación anual de desempeño laboral."),
      ("se usan en la evaluación del período de prueba y del desempeño anual, pero los concursos se diseñan solo con los ejes temáticos de la convocatoria.",
       "Es incorrecta. Acierta en la evaluación, pero niega lo que la norma dice primero: las competencias son la base para el diseño de las pruebas de los concursos públicos que se adelanten para la selección por mérito de directivos docentes.")],
     "A",
     "La Resolución 3842, en el numeral 1.1.1, dice que las competencias funcionales y comportamentales del directivo docente serán la base para tres cosas: el diseño de las pruebas de los concursos públicos, la valoración de aptitudes, habilidades y competencias que hacen las entidades territoriales en los encargos, y el diseño y adopción de los protocolos de evaluación de período de prueba y de evaluación anual de desempeño laboral de quienes se rigen por el Decreto Ley 1278. Las dos opciones incorrectas aciertan en una parte y dejan la otra por fuera. Para la prueba, recuerde el trío: concurso, encargo y evaluación.",
     "Resolución 3842 de 2022, 1.1.1 Competencias generales.",
     "Competencias de la Resolución 3842: base de concursos, encargos y evaluación (período de prueba y anual).",
     [(R3842, "Estas competencias funcionales y comportamentales serán la base para el diseño de las pruebas de los concursos públicos que se adelanten para la selección por mérito de:", "Resolución 3842, 1.1.1 Competencias generales"),
      (R3842, "la valoración de aptitudes, habilidades y competencias que hagan las entidades territoriales en los procesos de encargo para proveer vacantes definitivas o temporales de directivos docentes", "Resolución 3842, 1.1.1 Competencias generales"),
      (R3842, "adopción de los protocolos de evaluación de período de prueba y evaluación anual de desempeño laboral de los directivos docentes que se rigen por el Decreto Ley 1278 de 2002.", "Resolución 3842, 1.1.1 Competencias generales")],
     "Competencias del directivo docente")

# ------------------------------------------------------------ GDI-AUTON · traslados (Ley 715, art. 7.3)
caso("CK119", "El traslado que llegó por resolución",
     "La Secretaría de Educación de Yopal, entidad territorial certificada, expide un acto administrativo motivado que traslada a una docente de "
     "ciencias de la institución a otro colegio del municipio. El consejo directivo, molesto porque la docente lideraba el proyecto ambiental, "
     "propone «no aceptar» el traslado amparado en la autonomía del PEI y, si no hay otra salida, escoger su reemplazo por convocatoria interna "
     "entre docentes conocidos.")
item("CO151", "CK119", "GDI-AUTON", 3,
     "Según la Ley 715 de 2001, lo que usted le explica al consejo directivo es que",
     [("puede oponerse al traslado si demuestra que afecta un proyecto del PEI, pero que el reemplazo debe escogerlo la secretaría con la planta de cargos.",
       "Es incorrecta. Acierta en que la institución no escoge al reemplazo, pero da a la autonomía del PEI un alcance que no tiene: la ley no condiciona el traslado a la aprobación del consejo directivo ni a la defensa de un proyecto."),
      ("el traslado necesita el visto bueno del rector, pero que el consejo sí puede escoger el reemplazo, porque la autonomía le permite organizar su personal.",
       "Es incorrecta. Invierte las competencias: la ley no exige el visto bueno del rector para el traslado y tampoco le da a la institución la facultad de seleccionar docentes; administrar el personal y distribuir la planta es del municipio certificado."),
      ("trasladar docentes entre instituciones le corresponde al municipio certificado con acto motivado, y que la institución no escoge al reemplazo.",
       "Es correcta. La Ley 715 asigna a los municipios certificados administrar el personal docente y trasladar docentes entre instituciones sin más requisito que el acto administrativo motivado, y distribuir los docentes entre las instituciones según las necesidades del servicio.")],
     "C",
     "El artículo 7 de la Ley 715 asigna a los distritos y municipios certificados, como Yopal, administrar las instituciones educativas y el personal docente: realizan concursos, hacen los nombramientos y trasladan docentes entre instituciones educativas sin más requisito legal que la expedición de los actos administrativos debidamente motivados. También les corresponde distribuir entre las instituciones los docentes y la planta de cargos. El caso tiene dos pretensiones del consejo directivo y ambas desbordan la autonomía escolar, que se refiere al PEI, al plan de estudios y a la organización pedagógica, no a la administración del personal. Lo que sí puede hacer la institución es informar sus necesidades a la secretaría.",
     "Ley 715 de 2001, art. 7, numerales 7.3 y 7.4.",
     "Traslados y nombramientos: los decide el municipio certificado con acto motivado; la institución no veta ni selecciona.",
     [(L715, "trasladará docentes entre instituciones educativas, sin más requisito legal que la expedición de los respectivos actos administrativos debidamente motivados.", "Ley 715, art. 7.3"),
      (L715, "Distribuir entre las instituciones educativas los docentes y la planta de cargos, de acuerdo con las necesidades del servicio", "Ley 715, art. 7.4")],
     "Autonomía y competencias de la entidad territorial")

# ------------------------------------------------------------ GDI-MEJORA · responsables del plan
caso("CK120", "Nueve tareas para la coordinación",
     "Al revisar el borrador del plan de mejoramiento, usted nota que la coordinación aparece como responsable de nueve de las catorce actividades. "
     "En otras tres, el responsable es «docentes de matemáticas y coordinación», sin un nombre concreto. Dos docentes de la sede rural no tienen "
     "ninguna tarea, aunque una de ellas lidera con éxito el proyecto de lectura de su sede.")
item("CO152", "CK120", "GDI-MEJORA", 2,
     "De acuerdo con la Guía 34, el ajuste que usted propone al equipo de gestión es",
     [("mantener a la coordinación en esas actividades y nombrar a los docentes como apoyo, porque el seguimiento del plan es responsabilidad de los directivos.",
       "Es incorrecta. Los directivos sí lideran el seguimiento, pero eso no implica ejecutar casi todas las actividades. La Guía 34 advierte que la distribución de tareas no debe dejar personas con exceso de funciones."),
      ("dar un solo responsable a cada actividad, asignado según los perfiles y funciones del personal y cuidando que nadie quede con exceso de funciones.",
       "Es correcta. La Guía 34 aconseja que cada actividad tenga un solo responsable, para evitar duplicidad de liderazgo, y pide asignar a partir de los perfiles y funciones, teniendo en cuenta las cargas de trabajo."),
      ("abrir una inscripción voluntaria y dejar dos responsables por actividad, para que el plan no se detenga si alguno de ellos se ausenta durante el año.",
       "Es incorrecta. Busca continuidad, pero contradice la recomendación de la Guía 34 de un solo responsable por actividad, y la inscripción voluntaria reemplaza el análisis de perfiles y funciones que la Guía pide para asignar.")],
     "B",
     "En la definición de actividades y responsables del plan de mejoramiento, la Guía 34 aconseja que cada actividad tenga un solo responsable, para evitar la duplicidad de liderazgo y posibles conflictos de intereses. Agrega que la asignación debe partir de un análisis previo de los perfiles y funciones de quienes laboran en el establecimiento, teniendo en cuenta las cargas y la frecuencia de trabajo para que nadie quede con exceso de funciones. El borrador del caso tiene los tres problemas: concentración en la coordinación, responsables compartidos y talento sin aprovechar. Solo una opción los corrige todos. En la prueba, recuerde: un responsable por actividad, según el perfil, sin sobrecarga.",
     "Guía 34 MEN (2008), Paso 5: definición de las actividades y de sus responsables.",
     "Plan de mejoramiento: un solo responsable por actividad, asignado por perfil y sin sobrecargar a nadie.",
     [(G34, "También es aconsejable que cada actividad tenga un solo responsable, para evitar la duplicidad de liderazgo y posibles conflictos de intereses.", "Guía 34, definición de las actividades y de sus responsables"),
      (G34, "Para la asignación de los responsables es clave partir de un análisis previo de los perfiles y funciones de quienes laboran en el establecimiento educativo.", "Guía 34, definición de las actividades y de sus responsables"),
      (G34, "En esta reflexión deben tenerse en cuenta las cargas y la frecuencia de trabajo para que en la distribución de tareas no haya personas con exceso de funciones.", "Guía 34, definición de las actividades y de sus responsables")],
     "Plan de mejoramiento")

# ------------------------------------------------------------ GAF-TALENTO · semanas de desarrollo institucional
caso("CK121", "Una semana sin estudiantes",
     "En el calendario académico, la primera semana de julio es de actividades de desarrollo institucional. Un grupo de docentes propone que, como "
     "no habrá estudiantes, cada uno trabaje desde su casa en sus planeaciones y entregue un informe al final. Otro grupo prefiere usar esos días "
     "para dar clases de refuerzo a los cursos más atrasados. El rector le pide a usted que prepare la organización de esa semana.")
item("CO153", "CK121", "GAF-TALENTO", 2,
     "Según el Decreto 1075, lo que usted le explica al rector para organizar esa semana es que",
     [("el rector adopta un plan de trabajo para directivos y docentes durante toda la jornada laboral, con tareas como revisar el PEI y el plan de estudios.",
       "Es correcta. El Decreto 1075 dice que el rector adopta o define un plan de trabajo para los directivos y docentes durante toda la jornada laboral, dedicado a actividades como el PEI, el plan de estudios y la evaluación institucional."),
      ("cada docente organiza esas actividades de forma autónoma, porque sin estudiantes no rige la permanencia en la institución y basta con un informe final.",
       "Es incorrecta. Confunde estas semanas con el tiempo que el docente completa autónomamente en las semanas lectivas. Para el desarrollo institucional, la norma exige un plan de trabajo que adopta el rector durante toda la jornada laboral."),
      ("la semana puede dedicarse a clases de refuerzo con los cursos atrasados, porque las semanas de desarrollo institucional hacen parte de las cuarenta lectivas.",
       "Es incorrecta. El Decreto 1075 dice que estas cinco semanas son distintas a las cuarenta semanas lectivas de trabajo académico con estudiantes. El refuerzo a los cursos atrasados debe organizarse dentro de las semanas lectivas.")],
     "A",
     "El artículo 2.4.3.2.4 del Decreto 1075 define las actividades de desarrollo institucional como el tiempo que directivos y docentes dedican a formular, revisar o ajustar el PEI, a elaborar y evaluar el plan de estudios, a la investigación y actualización pedagógica, a la evaluación institucional anual y a la coordinación con otras instituciones. Se realizan durante cinco semanas del calendario, distintas a las cuarenta semanas lectivas, y para ellas el rector adopta o define un plan de trabajo durante toda la jornada laboral. Por eso ninguna de las dos propuestas del caso procede: ni trabajo autónomo desde casa ni clases con estudiantes. Palabras clave: cinco semanas, plan del rector, toda la jornada.",
     "Decreto 1075 de 2015, art. 2.4.3.2.4.",
     "Desarrollo institucional: 5 semanas distintas a las 40 lectivas, con plan de trabajo del rector durante toda la jornada.",
     [(D1075, "Estas actividades deberán realizarse durante cinco (5) semanas del calendario académico y serán distintas a las cuarenta (40) semanas lectivas", "Decreto 1075, art. 2.4.3.2.4"),
      (D1075, "el rector o director adoptará o definirá un plan de trabajo para los directivos docentes y docentes del establecimiento educativo, durante toda la jornada laboral.", "Decreto 1075, art. 2.4.3.2.4")],
     "Organización del tiempo del personal")

# ------------------------------------------------------------ GAC-SEGUIM · actividades de apoyo pedagógico
caso("CK122", "La semana de recuperación",
     "El consejo académico propone que la última semana del tercer periodo se suspendan las clases para todos los grados y que solo asistan los "
     "estudiantes con desempeño bajo, para hacer actividades de recuperación. Los demás estudiantes se quedarían en casa con una guía. "
     "El rector le pide a usted revisar si la propuesta se ajusta a la norma antes de llevarla al consejo directivo.")
item("CO154", "CK122", "GAC-SEGUIM", 2,
     "Según el Decreto 1075, lo que usted le responde al rector es que",
     [("la propuesta es válida si el consejo directivo la aprueba y se informa a las familias, porque organizar las recuperaciones hace parte de la autonomía.",
       "Es incorrecta. La institución sí organiza las actividades de apoyo, pero la aprobación del consejo directivo no puede autorizar lo que la norma prohíbe: programar semanas específicas que afecten la permanencia de todos los estudiantes."),
      ("el apoyo a quienes lo necesitan hace parte de las actividades ordinarias, y que no se pueden programar semanas que afecten la permanencia de todos.",
       "Es correcta. El Decreto 1075 dice que las actividades de apoyo pedagógico son un componente esencial de las actividades pedagógicas ordinarias y que no se pueden programar semanas específicas que afecten la permanencia de todos los estudiantes."),
      ("la propuesta es válida si queda escrita en el SIEE como estrategia de apoyo, porque el sistema de evaluación define cómo se recuperan los desempeños.",
       "Es incorrecta. El SIEE sí debe incluir estrategias de apoyo, pero no puede contrariar la regla del Decreto 1075: el apoyo se integra a las actividades ordinarias y no puede suspender la asistencia de todos los estudiantes durante una semana.")],
     "B",
     "El artículo 2.4.3.4.3 del Decreto 1075 dice que las actividades grupales o individuales que organiza la institución para los estudiantes que requieren apoyo especial para superar sus insuficiencias son un componente esencial de las actividades pedagógicas ordinarias y que, por lo tanto, no se pueden programar semanas específicas que afecten la permanencia de todos los estudiantes. La propuesta del caso hace justamente eso. Ni la aprobación del consejo directivo ni su inclusión en el SIEE la vuelven válida. El coordinador debe proponer que el apoyo se integre a las semanas ordinarias, por ejemplo con actividades en clase o en horarios definidos, sin suspender las clases para los demás.",
     "Decreto 1075 de 2015, art. 2.4.3.4.3.",
     "Apoyo pedagógico: dentro de las actividades ordinarias; nunca semanas que saquen a todos de la institución.",
     [(D1075, "Las actividades grupales o individuales que organice la institución educativa para estudiantes que requieran apoyo especial para superar las insuficiencias en la consecución de logros educativos es un componente esencial de las actividades pedagógicas ordinarias.", "Decreto 1075, art. 2.4.3.4.3"),
      (D1075, "no se podrán programar semanas específicas que afecten la permanencia de todos los estudiantes en la institución.", "Decreto 1075, art. 2.4.3.4.3")],
     "Actividades de apoyo pedagógico")

# ------------------------------------------------------------ GCO-CONV · tipo II después de la primera atención
caso("CK123", "Después de la primera atención",
     "Durante varias semanas, dos estudiantes de noveno se burlaron de un compañero y lo empujaron en los pasillos. Ya se activó el protocolo de "
     "situación tipo II: se adoptaron medidas para protegerlo y se informó a las tres familias, con constancia de cada actuación. No hubo daño al "
     "cuerpo ni indicios de un delito. El rector, presidente del comité escolar de convivencia, le pide a usted proponer los pasos siguientes.")
item("CO155", "CK123", "GCO-CONV", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("aplicar a los dos estudiantes la suspensión prevista en el manual para las faltas graves y citar a sus familias para notificarles la decisión.",
       "Es incorrecta (nivel mínimo). Sanciona, pero salta los pasos del protocolo: no da a las partes y a las familias un espacio para exponer lo ocurrido, no busca reparar el daño ni la reconciliación y no pasa por el comité."),
      ("reunir a las partes y a sus familias para que expongan lo ocurrido, acordar acciones restaurativas y consecuencias, y archivar el caso en la carpeta del grado.",
       "Es incorrecta (nivel satisfactorio). Cumple bien los pasos de escucha y de reparación, pero se detiene ahí: omite que el presidente informe al comité para que analice y haga seguimiento, y que todo quede en un acta del comité."),
      ("reunir con reserva a las partes y sus familias para que expongan lo ocurrido, acordar acciones restaurativas y consecuencias, e informar al comité para su seguimiento.",
       "Es correcta (nivel avanzado). Sigue el artículo 43 del Decreto 1965: espacio para exponer lo ocurrido preservando la intimidad, acciones restaurativas y consecuencias, e información al comité para que verifique si la solución fue efectiva.")],
     "C",
     "El artículo 43 del Decreto 1965 fija el protocolo de las situaciones tipo II. Después de atender, proteger e informar a las familias, se generan espacios para que las partes y sus familias expongan lo ocurrido, preservando la intimidad y la confidencialidad; se determinan acciones restaurativas que busquen la reparación de los daños y la reconciliación, y las consecuencias para quienes participaron; y el presidente informa al comité, que hace el análisis y seguimiento para verificar si la solución fue efectiva. El caso ya cumplió los primeros pasos. El nivel avanzado completa los demás, incluido el seguimiento del comité, que el nivel satisfactorio omite. Sancionar sin protocolo es mínimo.",
     "Decreto 1965 de 2013, art. 43, numerales 4, 5 y 7.",
     "Tipo II: escuchar con reserva → reparar y fijar consecuencias → el comité hace seguimiento y deja acta.",
     [(D1965, "Generar espacios en los que las partes involucradas y los padres, madres o acudientes de los estudiantes, puedan exponer y precisar lo acontecido, preservando, en cualquier caso, el derecho a la intimidad, confidencialidad y demás derechos.", "Decreto 1965, art. 43, num. 4"),
      (D1965, "se determinarán las acciones restaurativas que busquen la reparación de los daños causados, el restablecimiento de los derechos y la reconciliación", "Decreto 1965, art. 43, num. 5"),
      (D1965, "El Comité realizará el análisis y seguimiento, a fin de verificar si la solución fue efectiva", "Decreto 1965, art. 43, num. 7")],
     "Protocolo de situaciones tipo II", "ascenso 2024")

lote = {"id": "coord-2026-12-09", "fecha": "2026-12-09", "cargo": "coordinador",
        "nota": "Lectura K024 (Guía 34: desarrollo personal y social, articulación con padres y organizaciones, pertinencia para estudios y trabajo, liderazgo del rector y trabajo en equipo, mecanismos de apoyo) con seis ítems. Rota GAC-SEGUIM, GAC-ACOMP, GDI-ROL, GCO-COMUN, PSI-NEGM, GDI-COMPET, GDI-AUTON, GDI-MEJORA, GAF-TALENTO y GCO-CONV. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-09.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
