# -*- coding: utf-8 -*-
"""Noveno lote de coordinación (2026-12-04). Cubre la lectura K020 (Guía 34, características institucionales: un
establecimiento educativo con buenos resultados y que mejora continuamente: altas expectativas, sabe hacia dónde va, plan de
estudios articulado, muchas oportunidades para aprender, apoya el talento de los docentes) con cinco ítems. Rota GAC-SEGUIM,
GDI-PEI, PED-CURR, GAC-ACOMP, GCO-INCL (K020), GDI-COMPET, GDI-AUTON, GDI-AREAS, GAF-TALENTO (asignación académica y dirección
de grupo), GAF-FONDOS (prohibiciones del gasto), GCO-COMUN (participación de la familia) y PSI-COMP. Formatos: ingreso 2022
(3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la de nivel avanzado).
Genera data/lotes/coord-2026-12-04.json. Citas: texto literal de fuentes/."""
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


G34, D1075, R3842, L115 = "guia34_mineducacion_2008", "decreto_1075_2015", "resolucion_3842_2022_ocr", "ley_115_1994"
D1421, L1620, CNSC = "decreto_1421_2017", "ley_1620_2013", "guia_orientacion_cnsc_2022"
K020 = "Guía 34, Características institucionales: un establecimiento educativo con buenos resultados y que mejora continuamente"

# ------------------------------------------------------------ K020 · Guía 34, características institucionales
caso("CK88", "El grupo de los mejores",
     "Al cerrar el primer periodo, la comisión de evaluación de undécimo informa que una tercera parte del grado no alcanzó los aprendizajes "
     "esperados en matemáticas y lectura crítica. Dos docentes proponen al consejo académico concentrar las horas de refuerzo en los estudiantes "
     "con mejores desempeños, para asegurar buenos puntajes en el examen de Estado, y dejar para el final del año una sola evaluación de "
     "recuperación para los demás. El rector le pide a usted su concepto antes de la sesión.")
item("CO120", "CK88", "GAC-SEGUIM", 3,
     "De acuerdo con la Guía 34, el concepto que usted presenta al consejo académico es",
     [("aceptar la propuesta, porque concentrar los apoyos en quienes tienen mejores desempeños asegura resultados institucionales visibles en el examen.",
       "Es incorrecta. Busca un resultado institucional, pero abandona a quienes no alcanzaron los aprendizajes y amplía la brecha; la Guía 34 pide trabajar para que todos obtengan buenos resultados y disminuir las diferencias entre altos y bajos desempeños."),
      ("usar desde ya los resultados del periodo para diseñar estrategias de recuperación y disminuir las diferencias entre altos y bajos desempeños.",
       "Es correcta. Usa la evaluación como la describe la Guía 34: identificar fortalezas y debilidades para diseñar estrategias de recuperación de quienes no alcanzaron los aprendizajes, y establecer estrategias que reduzcan la distancia entre los grupos."),
      ("ofrecer el mismo refuerzo a todo el grado y dejar la recuperación para el final del año, porque así se respeta el calendario de periodos.",
       "Es incorrecta. Es atractiva porque no excluye a nadie, pero trata igual a quienes tienen necesidades distintas y aplaza la recuperación; la Guía 34 pide usar las evaluaciones para diseñar a tiempo estrategias para quienes no han alcanzado lo esperado.")],
     "B",
     "La lectura K020 describe un establecimiento que mejora continuamente: identifica fortalezas y debilidades a partir de evaluaciones para diseñar estrategias de recuperación de los estudiantes que no han alcanzado los aprendizajes esperados, y trabaja para que todos obtengan buenos resultados, con estrategias para disminuir las diferencias entre quienes tienen altos y bajos desempeños. El caso tiene dos condiciones: hay un resultado del periodo que ya permite actuar, y hay una brecha que la propuesta ampliaría. Por eso el coordinador no concentra los apoyos en los mejores ni espera al final del año. En la CNSC, la respuesta correcta suele ser la que usa los datos a tiempo y busca que todos aprendan.",
     "Guía 34 MEN (2008), Características institucionales: tiene altas expectativas sobre las capacidades y el éxito de todos los estudiantes.",
     "Evaluar para recuperar a tiempo y cerrar brechas: «todos los estudiantes obtengan buenos resultados».",
     [(G34, "Identifica fortalezas y debilidades a partir de evaluaciones, lo que permite el diseño de estrategias para la recuperación de los estudiantes que no han alcanzado los aprendizajes esperados.", K020),
      (G34, "Trabaja para que todos los estudiantes obtengan buenos resultados, por lo que establece estrategias para disminuir las diferencias entre quienes tienen altos y bajos desempeños.", K020)],
     "Uso de resultados para la recuperación")

caso("CK89", "Una misión que no aparece en las metas",
     "La misión de una institución rural de Yopal habla de formación agroambiental y de cuidado del territorio, y fue construida con la "
     "comunidad. Al revisar el plan operativo del año, usted encuentra que los objetivos y los indicadores para evaluar los avances se copiaron "
     "del plan de un colegio urbano y ninguno se relaciona con la misión ni con la visión. Un docente comenta que la misión «es un texto para "
     "la entrada del colegio».")
item("CO121", "CK89", "GDI-PEI", 2,
     "Según la Guía 34, lo que corresponde hacer con el plan operativo es",
     [("redefinir sus objetivos, sus estrategias pedagógicas y sus formas de evaluar los avances con base en la misión y la visión institucionales.",
       "Es correcta. La Guía 34 dice que un establecimiento que sabe hacia dónde va define los objetivos, las estrategias pedagógicas y las formas de evaluar sus avances con base en la misión y la visión institucionales."),
      ("conservar los objetivos ya aprobados y ajustar la misión institucional para que quede alineada con lo que propone el plan operativo copiado.",
       "Es incorrecta. Invierte el orden: la misión concreta los principios del PEI y orienta los objetivos, no al revés. Cambiar la misión solo sería válido en una revisión del PEI hecha con la comunidad, no para acomodarla a un plan ajeno."),
      ("mantener la misión y los objetivos como documentos separados, porque la misión expresa la identidad y los objetivos atienden metas externas.",
       "Es incorrecta. Parte de una idea frecuente, que la misión es decorativa, y desconecta la identidad institucional de la gestión diaria; la Guía 34 pide concretar el PEI en la misión y derivar de ella objetivos y formas de evaluar.")],
     "A",
     "En la lectura K020, la característica «Sabe hacia dónde va» tiene tres rasgos: un PEI conocido y consensuado, unos principios que se concretan en la misión, la visión y los valores, y unos objetivos, estrategias pedagógicas y formas de evaluar los avances que se definen con base en la misión y la visión. El plan operativo copiado rompe esa cadena. El coordinador no ajusta la misión al plan ni deja ambos documentos separados: rehace los objetivos y los indicadores desde la identidad institucional que la comunidad construyó. En la prueba, recuerde la dirección de la cadena: PEI, luego misión y visión, luego objetivos y evaluación.",
     "Guía 34 MEN (2008), Características institucionales: sabe hacia dónde va.",
     "PEI → misión y visión → objetivos, estrategias y formas de evaluar. Nunca al revés.",
     [(G34, "Concreta los principios del PEI en la misión, la visión y los valores institucionales.", K020),
      (G34, "Define los objetivos, las estrategias pedagógicas y las formas de evaluar sus avances con base en la misión y la visión institucionales.", K020)],
     "Coherencia entre misión y planeación")

caso("CK90", "Cada uno con su programa",
     "En la revisión de inicio de año, usted encuentra que cada docente de ciencias sociales trabaja contenidos que escogió por su cuenta: en "
     "sexto y séptimo se repiten los mismos temas y algunos estándares no se abordan en ningún grado. Además, en la primera reunión de padres "
     "varias familias preguntan qué se va a trabajar en el año y nadie sabe responderles con precisión.")
item("CO122", "CK90", "PED-CURR", 2,
     "Según la Guía 34, la acción que responde a las dos dificultades del caso es",
     [("dejar que cada docente conserve su programa por autonomía de cátedra y publicar en la página web los temas que cada uno decida trabajar.",
       "Es incorrecta. Resuelve la divulgación, pero no la articulación: los temas seguirían repitiéndose y los estándares sin cubrir. La Guía 34 pide definir y articular los contenidos de las áreas para que todos desarrollen sus competencias."),
      ("unificar los contenidos con un libro de texto comercial para todos los grados y entregarlo a las familias como guía de lo que se trabajará.",
       "Es incorrecta. Ordena los contenidos desde un recurso externo y no desde la institución; la Guía 34 pide que el plan de estudios refleje los principios y objetivos del PEI y los lineamientos nacionales, no la secuencia de una editorial."),
      ("articular los contenidos del área por grados según el PEI y los lineamientos nacionales, y divulgar el plan de estudios a la comunidad.",
       "Es correcta. Atiende las dos dificultades: un plan de estudios que refleja el PEI y los lineamientos nacionales y articula los contenidos de las áreas, y su divulgación para que todos sepan qué se va a trabajar.")],
     "C",
     "La característica «Tiene un plan de estudios concreto y articulado» de la lectura K020 reúne tres rasgos: refleja los principios y objetivos del PEI y los lineamientos nacionales sobre lo que todos los estudiantes deben saber y saber hacer; define y articula los contenidos de las áreas; y se divulga para que todos sepan qué se va a trabajar. El caso tiene dos problemas, la falta de articulación y la falta de información a las familias, y solo una opción resuelve ambos. La Resolución 3842 asigna al coordinador coordinar la articulación del plan de estudios de acuerdo con los referentes de calidad del MEN y las estrategias del PEI.",
     "Guía 34 MEN (2008), Características institucionales: tiene un plan de estudios concreto y articulado; Resolución 3842 de 2022, 1.3.1, función 7.",
     "Plan de estudios: refleja PEI + lineamientos nacionales, articula contenidos y se divulga a todos.",
     [(G34, "Refleja en el plan de estudios los principios y objetivos del PEI, así como los lineamientos nacionales sobre lo que todos los estudiantes deben saber y saber hacer en su paso por el sistema educativo.", K020),
      (G34, "Define y articula los contenidos de las áreas para que todos los estudiantes desarrollen sus competencias.", K020),
      (G34, "Divulga el plan de estudios para que todos sepan qué se va a trabajar.", K020),
      (R3842, "Coordinar la articulación del plan de estudios, de acuerdo con los referentes de calidad del Ministerio de Educación Nacional y las estrategias pedagógicas definidas en el Proyecto Educativo Institucional", "Resolución 3842, 1.3.1, función 7")],
     "Articulación y divulgación del plan de estudios")

caso("CK91", "La docente que innovó sola",
     "Una docente de cuarto grado diseñó un proyecto de lectura con la emisora escolar que mejoró la comprensión lectora de su grupo. Los demás "
     "docentes de la sede no lo conocen: en las reuniones de área solo se tratan asuntos operativos, como horarios, formatos y entrega de "
     "notas. El rector le pide a usted que la institución aproveche esa experiencia.")
item("CO123", "CK91", "GAC-ACOMP", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("abrir en las reuniones de área espacios fijos para que los docentes intercambien experiencias y diseñen juntos clases y evaluaciones.",
       "Es correcta (nivel avanzado). Convierte una experiencia aislada en práctica institucional: abre espacios de trabajo colaborativo, propicia el intercambio sistemático de experiencias y orienta las reuniones de área hacia lo pedagógico, como pide su función."),
      ("pedir a la docente que exponga su proyecto en la próxima jornada pedagógica y sugerir a los demás docentes que lo repliquen en sus grupos.",
       "Es incorrecta (nivel satisfactorio). Socializa la experiencia, lo cual está bien, pero en un solo momento y como réplica; no crea el intercambio sistemático ni el trabajo colaborativo en el diseño de clases y evaluaciones que describe la Guía 34."),
      ("felicitar a la docente en la reunión general de profesores y registrar el proyecto en el informe de gestión del año como buena práctica.",
       "Es incorrecta (nivel mínimo). Reconoce el logro, pero no lo aprovecha: el proyecto queda registrado y los demás docentes no aprenden de él. Reconocer es un primer paso, no el acompañamiento pedagógico que se espera del coordinador.")],
     "A",
     "La lectura K020 dice que un establecimiento que mejora continuamente apoya y aprovecha el talento de sus docentes: abre espacios para que trabajen colaborativamente en el diseño de clases, proyectos y evaluaciones, y propicia el intercambio sistemático de experiencias y la búsqueda conjunta de soluciones. La Resolución 3842 asigna al coordinador orientar las reuniones de área para promover la coherencia de las prácticas pedagógicas con los propósitos institucionales. Por eso el nivel avanzado transforma las reuniones de área en espacios pedagógicos permanentes. Exponer una vez es satisfactorio; felicitar y archivar es mínimo. La palabra clave para recordar es «sistemático».",
     "Guía 34 MEN (2008), Características institucionales: apoya y aprovecha el talento de su equipo de docentes; Resolución 3842 de 2022, 1.3.1, función 10.",
     "Talento docente: espacios colaborativos e intercambio sistemático de experiencias, no una exposición aislada.",
     [(G34, "Abre espacios para que los docentes trabajen colaborativamente en el diseño de sus clases, los proyectos transversales, las actividades extracurriculares y las evaluaciones de los aprendizajes.", K020),
      (G34, "Propicia el intercambio sistemático de experiencias y la búsqueda conjunta de soluciones a los problemas encontrados.", K020),
      (R3842, "Orientar las reuniones de área, de ciclos y de otros equipos pedagógicos escolares, para promover la coherencia de las prácticas pedagógicas con los propósitos de los diferentes planes y programas institucionales", "Resolución 3842, 1.3.1, función 10")],
     "Comunidades de docentes", "ascenso 2024")

caso("CK92", "«Esos niños no dan para más»",
     "A la sede llegan doce estudiantes de familias que se trasladaron desde veredas lejanas; varios están en extraedad y tienen vacíos en "
     "lectura y escritura. En la comisión de evaluación, un docente propone ubicarlos en un grupo aparte con un programa reducido, «porque con "
     "sus condiciones no van a alcanzar lo mismo que los demás». Los otros docentes guardan silencio y miran a la coordinación.")
item("CO124", "CK92", "GCO-INCL", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("aceptar el grupo aparte durante el primer semestre mientras se nivelan, y reintegrarlos a sus cursos cuando alcancen al resto del grado.",
       "Es incorrecta (nivel mínimo). Parece una medida de apoyo, pero separa a los estudiantes de sus pares y condiciona su regreso a que «alcancen» a los demás; la educación inclusiva promueve el aprendizaje con pares de su misma edad en un ambiente común."),
      ("mantenerlos con su grupo y acordar con los docentes didácticas flexibles y apoyos acordes con sus ritmos, con altas expectativas para todos.",
       "Es correcta (nivel avanzado). Parte de la convicción de que todos pueden aprender, cualquiera sea su condición, y organiza la respuesta pedagógica con didácticas flexibles que tienen en cuenta características, estilos y ritmos, en el aula común."),
      ("mantenerlos en sus cursos y pedir a cada docente que les asigne talleres más sencillos, para que aprueben sin afectar el ritmo del grupo.",
       "Es incorrecta (nivel satisfactorio). Conserva la inclusión en el aula, que es un avance, pero baja las expectativas: simplificar para que aprueben no es lo mismo que ajustar la didáctica para que aprendan lo que el grado espera.")],
     "B",
     "La lectura K020 dice que un establecimiento con buenos resultados está seguro de que todos sus estudiantes pueden aprender, independientemente de sus condiciones personales, sociales, culturales y económicas, y que utiliza didácticas flexibles según características, estilos y ritmos. El Decreto 1421 define la educación inclusiva como un proceso que promueve el aprendizaje con pares de la misma edad, en un ambiente común, sin discriminación ni exclusión. El caso exige dos pasos: descartar la separación y, además, no confundir incluir con bajar la exigencia. Por eso el nivel avanzado combina aula común, didáctica flexible y altas expectativas. Separar es mínimo; simplificar es satisfactorio.",
     "Guía 34 MEN (2008), Características institucionales: altas expectativas y muchas oportunidades para aprender; Decreto 1421 de 2017 (Decreto 1075, art. 2.3.3.5.1.4, num. 7).",
     "Todos pueden aprender: aula común + didáctica flexible + altas expectativas. Ni grupo aparte ni talleres «más fáciles».",
     [(G34, "Está seguro que todos sus estudiantes pueden aprender, independientemente de sus condiciones personales, sociales, culturales y económicas.", K020),
      (G34, "Utiliza enfoques metodológicos y didácticas flexibles que permiten que cada estudiante aprenda colaborativamente teniendo en cuenta sus características, estilos y ritmos de aprendizaje.", K020),
      (D1421, "cuyo objetivo es promover su desarrollo, aprendizaje y participación, con pares de su misma edad, en un ambiente de aprendizaje común, sin discriminación o exclusión alguna", "Decreto 1421, art. 2.3.3.5.1.4, num. 7")],
     "Altas expectativas e inclusión", "ascenso 2024")

# ------------------------------------------------------------ GDI · competencias, autonomía y áreas de gestión
caso("CK93", "Cuatro áreas para todos",
     "Usted prepara la inducción de los docentes nuevos sobre la evaluación de desempeño. En el borrador de la presentación, un compañero "
     "directivo escribió que docentes y directivos docentes demuestran sus competencias funcionales en las mismas cuatro áreas de gestión, "
     "incluida la gestión directiva. Le pide que revise esa diapositiva antes de la jornada.")
item("CO125", "CK93", "GDI-COMPET", 1,
     "Según la Resolución 3842, la corrección que usted hace es que",
     [("ambos cargos las demuestran en tres áreas, académica, administrativa y comunitaria, y la directiva se evalúa como competencia comportamental.",
       "Es incorrecta. Confunde los dos tipos de competencias: la gestión directiva es un área de las competencias funcionales de los directivos, y las comportamentales son otras (liderazgo, trabajo en equipo, iniciativa, entre otras)."),
      ("los directivos docentes las demuestran en tres áreas y los docentes en cuatro, porque a los docentes se les suma la gestión de aula como área.",
       "Es incorrecta. Invierte los números y crea un área que la Resolución 3842 no nombra; la gestión de aula es un proceso del área académica en la Guía 34, no un área de competencias funcionales del docente."),
      ("los directivos docentes las demuestran en cuatro áreas y los docentes en tres, académica, administrativa y comunitaria, sin la directiva.",
       "Es correcta. La Resolución 3842 dice que las competencias funcionales de los directivos se demuestran en cuatro áreas de la gestión institucional y las de los docentes en tres: académica, administrativa y comunitaria.")],
     "C",
     "La Resolución 3842 distingue los cargos. Para los directivos docentes (1.1.2), las competencias funcionales se demuestran en cuatro áreas de la gestión institucional: directiva, académica, administrativa y comunitaria. Para los docentes (2.1.1), se demuestran en tres áreas: académica, administrativa y comunitaria. La gestión directiva, que orienta el establecimiento en función del PEI, es propia de los directivos. No hay que confundir estas áreas con las competencias comportamentales, que son actitudes, valores e intereses comunes a ambos cargos. En la prueba, recuerde la cifra: cuatro áreas para el directivo, tres para el docente.",
     "Resolución 3842 de 2022, 1.1.2 y 2.1.1 Competencias funcionales.",
     "Competencias funcionales: directivo = 4 áreas (con la directiva); docente = 3 áreas (académica, administrativa, comunitaria).",
     [(R3842, "las competencias funcionales de los directivos docentes se demuestran en cuatro (4) áreas de la gestión institucional", "Resolución 3842, 1.1.2"),
      (R3842, "las competencias funcionales de los docentes se demuestran en tres (3) áreas de la gestión institucional", "Resolución 3842, 2.1.1")],
     "Áreas de las competencias funcionales")

caso("CK94", "Más horas para el énfasis",
     "La institución quiere fortalecer su énfasis agropecuario. En el consejo académico, un grupo de docentes propone, «en uso de la autonomía "
     "escolar», suprimir la educación artística en octavo y noveno y usar esas horas para una asignatura optativa de producción agrícola adaptada "
     "a la región. Otro docente responde que nada de eso puede hacerse sin que la secretaría de educación apruebe antes el nuevo currículo. El "
     "rector le pide a usted su concepto.")
item("CO126", "CK94", "GDI-AUTON", 3,
     "Según la Ley 115, el concepto que usted da es que la institución",
     [("puede suprimir el área, porque la autonomía escolar le permite organizar el plan de estudios según su énfasis si el consejo directivo lo aprueba.",
       "Es incorrecta. Estira la autonomía más allá de sus límites: la Ley 115 dice que las áreas obligatorias y fundamentales necesariamente se tendrán que ofrecer, y la educación artística es una de ellas."),
      ("puede introducir la optativa dentro de las áreas de la ley y adaptar áreas a la región, pero debe seguir ofreciendo todas las obligatorias.",
       "Es correcta. Recoge las dos caras del artículo 77: la autonomía permite introducir asignaturas optativas y adaptar áreas a las características regionales, dentro de los límites de la ley, que exige ofrecer todas las áreas obligatorias."),
      ("no puede crear la optativa ni adaptar áreas mientras la secretaría de educación no apruebe antes el diseño del nuevo currículo institucional.",
       "Es incorrecta. Confunde asesoría con aprobación: la Ley 115 dice que las secretarías son responsables de la asesoría para el diseño y desarrollo del currículo, pero la facultad de organizar las áreas es de la institución.")],
     "B",
     "El caso pide equilibrar dos posiciones equivocadas. La Ley 115 (art. 77) da a las instituciones autonomía para organizar las áreas fundamentales, introducir asignaturas optativas dentro de las áreas establecidas en la ley y adaptar algunas áreas a las necesidades regionales, pero dentro de los límites de la misma ley. El artículo 23 fija las áreas obligatorias y fundamentales que necesariamente se tendrán que ofrecer, entre ellas la educación artística. Y el parágrafo del artículo 77 asigna a las secretarías la asesoría, no la aprobación previa. Por eso el énfasis se fortalece sin suprimir áreas. En la CNSC, autonomía siempre significa «dentro de los límites de la ley».",
     "Ley 115 de 1994, arts. 23 y 77.",
     "Autonomía escolar: organizar, adaptar e introducir optativas sí; suprimir áreas obligatorias no. La secretaría asesora.",
     [(L115, "Dentro de los límites fijados por la presente ley y el proyecto educativo institucional, las instituciones de educación formal gozan de autonomía para organizar las áreas fundamentales de conocimientos definidas para cada nivel, introducir asignaturas optativas dentro de las áreas establecidas en la ley, adaptar algunas áreas a las necesidades y características regionales", "Ley 115, art. 77"),
      (L115, "se establecen áreas obligatorias y fundamentales del conocimiento y de la formación que necesariamente se tendrán que ofrecer de acuerdo con el currículo y el Proyecto Educativo Institucional.", "Ley 115, art. 23"),
      (L115, "serán las responsables de la asesoría para el diseño y desarrollo del currículo", "Ley 115, art. 77, parágrafo")],
     "Límites de la autonomía escolar")

caso("CK95", "Clases sin planear",
     "En la autoevaluación institucional, el equipo de gestión registra este hallazgo: en varias aulas de secundaria no hay planeación de "
     "clases, el estilo de relación con los estudiantes es distante y la evaluación en el aula se limita a un examen escrito al final de cada "
     "periodo. Usted debe ubicar el hallazgo en el proceso de gestión que corresponde para priorizarlo en el plan de mejoramiento.")
item("CO127", "CK95", "GDI-AREAS", 2,
     "Según el cuadro de procesos y componentes de la Guía 34, el hallazgo corresponde al proceso de",
     [("gestión de aula, del área académica, cuyos componentes son la relación y estilo pedagógico, planeación de clases y evaluación en el aula.",
       "Es correcta. El hallazgo describe justamente los tres componentes de la gestión de aula, el proceso que concreta los actos de enseñanza y aprendizaje en el aula de clase según el cuadro de la Guía 34."),
      ("diseño pedagógico, del área académica, cuyos componentes son el plan de estudios, el enfoque metodológico, la jornada escolar y la evaluación.",
       "Es incorrecta. Es el distractor más cercano porque incluye la evaluación, pero el diseño pedagógico define qué, cuándo y cómo se aprende en el currículo; sería correcto si el hallazgo fuera sobre el plan de estudios o el enfoque."),
      ("prácticas pedagógicas, del área académica, cuyos componentes son las opciones didácticas, las estrategias para tareas y el uso de los tiempos.",
       "Es incorrecta. Este proceso organiza las actividades de la institución para que los estudiantes aprendan; sería el indicado si el hallazgo tratara de las opciones didácticas o de las tareas escolares, no de lo que pasa en cada clase.")],
     "A",
     "El cuadro de procesos y componentes de la Guía 34 divide el área académica en cuatro procesos: diseño pedagógico (qué se aprende, cuándo, con qué recursos y cómo se evalúa en el currículo), prácticas pedagógicas (organización de las actividades para que los estudiantes aprendan), gestión de aula (concretar los actos de enseñanza y aprendizaje en el aula de clase) y seguimiento académico. El hallazgo nombra la planeación de clases, el estilo de relación y la evaluación en el aula, que son literalmente los componentes de la gestión de aula. Clasificar bien un hallazgo permite asignarle responsables y acciones precisas en el plan de mejoramiento. Busque en el enunciado las palabras del componente.",
     "Guía 34 MEN (2008), Cuadro No. 3. Procesos y componentes de las áreas de gestión institucional.",
     "Gestión de aula = relación y estilo pedagógico + planeación de clases + evaluación en el aula.",
     [(G34, "Concretar los actos de enseñanza y aprendizaje en el aula de clase.", "Guía 34, Cuadro No. 3 (área académica, gestión de aula)"),
      (G34, "Relación y estilo pedagógico, planeación de clases y evaluación en el aula.", "Guía 34, Cuadro No. 3 (área académica, gestión de aula)")],
     "Procesos del área académica")

# ------------------------------------------------------------ GAF · talento humano y Fondo de Servicios Educativos
caso("CK96", "Dirección de grupo y horas de clase",
     "Al organizar la asignación académica del año, un docente de básica secundaria al que se le asignó la dirección de grupo de octavo pide "
     "que le reduzcan dos horas de clase semanales, porque la dirección de grupo le exige tiempo para orientar a sus estudiantes y atender a "
     "las familias. El rector le pide a usted que revise la solicitud antes de responderle.")
item("CO128", "CK96", "GAF-TALENTO", 2,
     "Según el Decreto 1075, la respuesta que corresponde es que",
     [("procede reducirle dos horas, porque la orientación de su grupo hace parte de la asignación académica y debe descontarse del total semanal.",
       "Es incorrecta. Confunde los conceptos: la asignación académica es el tiempo de atención directa de los estudiantes en periodos de clase, y la norma dice expresamente que la dirección de grupo no la disminuye."),
      ("la dirección de grupo no disminuye su asignación de veintidós horas semanales, porque orientar a los estudiantes es deber de todos.",
       "Es correcta. El Decreto 1075 dice que todos los directivos y docentes deben brindar orientación a sus estudiantes, sin que la dirección de grupo implique para el docente de secundaria y media disminuir sus veintidós horas."),
      ("procede reducirle las horas si el consejo académico lo aprueba, porque la distribución de la jornada se hace en consulta con ese consejo.",
       "Es incorrecta. Usa una verdad a medias: la jornada y los periodos los distribuye el rector en consulta con los consejos, pero esa consulta no permite desconocer la regla expresa sobre la dirección de grupo.")],
     "B",
     "El Decreto 1075 (art. 2.4.3.2.2) establece que todos los directivos docentes y docentes deben brindar orientación a sus estudiantes, en forma grupal o individual, para contribuir a su formación integral, sin que la dirección de grupo implique para el docente de básica secundaria y media una disminución de su asignación académica de veintidós horas efectivas semanales. La asignación académica es el tiempo que el docente dedica, en periodos de clase, a la atención directa de sus estudiantes. Por eso el coordinador, que apoya al rector en la organización académica, explica la regla y busca otros apoyos para la dirección de grupo. En la prueba, la cifra clave es veintidós.",
     "Decreto 1075 de 2015, arts. 2.4.3.2.1 y 2.4.3.2.2.",
     "Dirección de grupo: no reduce las 22 horas de asignación académica en secundaria y media; orientar es deber de todos.",
     [(D1075, "Todos los directivos docentes y los docentes deben brindar orientación a sus estudiantes, en forma grupal o individual, con el propósito de contribuir a su formación integral, sin que la dirección de grupo implique para el docente de educación básica secundaria y educación media una disminución de su asignación académica de veintidós (22) horas efectivas semanales.", "Decreto 1075, art. 2.4.3.2.2"),
      (D1075, "Es el tiempo que, distribuido en períodos de clase, dedica el docente a la atención directa de sus estudiantes en actividades pedagógicas de acuerdo con el Proyecto Educativo Institucional (PEI) o el instrumento que haga sus veces.", "Decreto 1075, art. 2.4.3.2.1")],
     "Asignación académica y dirección de grupo")

caso("CK97", "Dos propuestas para el presupuesto",
     "Al preparar el proyecto de presupuesto del Fondo de Servicios Educativos, el consejo académico propone dos gastos: pagar a una empresa un "
     "curso preparatorio del examen de Estado para undécimo y cubrir la inscripción de un equipo de estudiantes en una feria científica "
     "departamental. Ambos aparecen como acciones del plan de mejoramiento. El rector le pide a usted que revise qué permite el Decreto 1075.")
item("CO129", "CK97", "GAF-FONDOS", 3,
     "Según el Decreto 1075, con recursos del Fondo de Servicios Educativos",
     [("pueden financiarse los dos gastos, siempre que el consejo directivo los apruebe antes y ambos estén incluidos en el plan de mejoramiento.",
       "Es incorrecta. Es atractiva porque los dos gastos tienen relación con el plan de mejoramiento, pero la aprobación del consejo directivo no levanta una prohibición expresa: el ordenador del gasto no puede financiar cursos preparatorios del examen del ICFES."),
      ("puede financiarse la inscripción en la feria, con aprobación previa del consejo directivo, pero no el curso preparatorio, que está prohibido.",
       "Es correcta. El Decreto 1075 incluye entre los usos permitidos la inscripción de los educandos en competencias científicas, previa aprobación del consejo directivo, y prohíbe financiar cursos preparatorios del examen del ICFES."),
      ("puede financiarse el curso preparatorio por su relación con las metas académicas, pero no la feria, porque es una actividad extracurricular.",
       "Es incorrecta. Invierte la regla: la feria científica es un uso permitido de los recursos y el curso preparatorio es una prohibición expresa del gasto, aunque se relacione con las metas académicas de la institución.")],
     "B",
     "El caso exige revisar dos artículos. El 2.3.1.6.3.11 del Decreto 1075 dice que los recursos solo pueden utilizarse en los conceptos que enumera, en estricta relación con el PEI, y uno de ellos es la inscripción y participación de los educandos en competencias deportivas, culturales, pedagógicas y científicas, previa aprobación del consejo directivo. El 2.3.1.6.3.13 prohíbe al ordenador del gasto financiar cursos preparatorios del examen del ICFES. Que una acción esté en el plan de mejoramiento no la vuelve financiable si está prohibida. En la CNSC, ante un gasto del Fondo, verifique primero las prohibiciones y luego los usos permitidos.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.11, num. 13, y 2.3.1.6.3.13, num. 5.",
     "Fondo: competencias y ferias de los estudiantes sí (previa aprobación del consejo directivo); preicfes no (prohibido).",
     [(D1075, "Inscripción y participación de los educandos en competencias deportivas, culturales, pedagógicas y científicas de orden local, regional, nacional o internacional, previa aprobación del consejo directivo.", "Decreto 1075, art. 2.3.1.6.3.11, num. 13"),
      (D1075, "El ordenador del gasto del Fondo de Servicios Educativos no puede:", "Decreto 1075, art. 2.3.1.6.3.13"),
      (D1075, "Financiar cursos preparatorios del examen del ICFES, entre otros que defina el Ministerio de Educación Nacional.", "Decreto 1075, art. 2.3.1.6.3.13, num. 5")],
     "Prohibiciones en la ejecución del gasto")

# ------------------------------------------------------------ GCO · familias
caso("CK98", "Una charla a la que nadie viene",
     "El comité escolar de convivencia diseñó una estrategia de prevención del ciberacoso para séptimo grado. Se convocó a las familias a una "
     "charla informativa un martes a las diez de la mañana y asistieron cinco acudientes de ciento veinte. Los docentes concluyen que «a las "
     "familias no les interesa» y proponen seguir la estrategia sin ellas. Usted debe decidir cómo continuar.")
item("CO130", "CK98", "GCO-COMUN", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("continuar la estrategia solo con los estudiantes y dejar constancia en el acta de que las familias fueron convocadas y no asistieron.",
       "Es incorrecta (nivel inferior). Cumple el trámite de convocar, pero renuncia a la participación de la familia que la Ley 1620 exige y atribuye el fracaso a las familias sin revisar cómo se las convocó."),
      ("enviar a las familias una circular con las recomendaciones de la charla y pedirles que la devuelvan firmada como constancia de lectura.",
       "Es incorrecta (nivel satisfactorio). Mantiene informadas a las familias, lo cual ayuda, pero las deja como receptoras de mensajes; la Ley 1620 les pide participar en la formulación, planeación y desarrollo de las estrategias."),
      ("invitar a las familias a participar en la planeación y el desarrollo de la estrategia, con horarios y formatos acordados con ellas mismas.",
       "Es correcta (nivel avanzado). Revisa la causa de la baja asistencia, que pudo ser el horario, y vincula a las familias como lo dice la Ley 1620: participando en la formulación, planeación y desarrollo de las estrategias de convivencia.")],
     "C",
     "La Ley 1620 (art. 22) dice que la familia, como parte de la comunidad educativa, debe participar en la formulación, planeación y desarrollo de estrategias que promuevan la convivencia escolar, y acompañar de forma permanente y activa a sus hijos en el proceso pedagógico para la convivencia. En el caso, la baja asistencia tiene una causa probable: la hora de la charla. El nivel avanzado no concluye que a las familias no les importa: ajusta las condiciones y las vincula en la planeación. Informar por circular es satisfactorio; seguir sin ellas es inferior. En la prueba, desconfíe de las opciones que convierten a la familia solo en destinataria de información.",
     "Ley 1620 de 2013, art. 22, nums. 2 y 3.",
     "Familia en la convivencia: participa en formular, planear y desarrollar estrategias; no solo recibe circulares.",
     [(L1620, "Participar en la formulación, planeación y desarrollo de estrategias que promuevan la convivencia escolar, los derechos humanos, sexuales y reproductivos, la participación y la democracia, y el fomento de estilos de vida saludable.", "Ley 1620, art. 22, num. 2"),
      (L1620, "Acompañar de forma permanente y activa a sus hijos en el proceso pedagógico que adelante el establecimiento educativo para la convivencia y la sexualidad.", "Ley 1620, art. 22, num. 3")],
     "Participación de la familia en la convivencia", "ascenso 2024")

# ------------------------------------------------------------ PSI · compromiso social e institucional
caso("CK99", "Su hijo está en el caso",
     "Usted es coordinador de convivencia y su hijo cursa noveno en la misma institución. Un docente le informa que su hijo y otros dos "
     "estudiantes están señalados en una situación de agresión verbal reiterada contra un compañero. La familia del estudiante afectado ya "
     "pidió una cita con la coordinación para mañana.")
item("CO131", "CK99", "PSI-COMP", 2,
     "La actuación que mejor demuestra la competencia de compromiso social e institucional es",
     [("atender usted mismo el caso para resolverlo rápido y con discreción, porque conoce bien a los estudiantes y puede evitar que escale.",
       "Es incorrecta. La rapidez y el conocimiento de los estudiantes parecen ventajas, pero su interés personal en el caso compromete la imparcialidad del proceso; el compromiso institucional pide anteponer los intereses institucionales a los personales."),
      ("pedir a la familia del afectado que espere unos días mientras usted habla con su hijo, para llegar a la cita con el asunto ya resuelto.",
       "Es incorrecta. Aplaza la atención del estudiante afectado para proteger un interés personal; aunque hablar con el propio hijo es razonable como padre, no puede hacerse retrasando la respuesta institucional a la otra familia."),
      ("informar al rector su relación con uno de los implicados, apartarse del caso y pedir que se aplique el protocolo como a todos.",
       "Es correcta. Actúa con ética y profesionalismo: hace visible su conflicto de interés, deja el caso en manos de otra instancia y pide que se trate igual que cualquier otro, anteponiendo los intereses institucionales a los personales.")],
     "C",
     "La guía de orientación de la CNSC define el compromiso social e institucional como la habilidad para asumir responsabilidades con ética y profesionalismo, dentro y fuera del establecimiento, anteponiendo los intereses institucionales a los personales. La Resolución 3842 la incluye entre las competencias comportamentales del directivo docente. En el caso, el coordinador tiene un interés personal evidente. Resolverlo él mismo o pedir tiempo a la otra familia pone ese interés por delante. Lo que demuestra la competencia es transparentar la situación ante el rector, apartarse y garantizar que el protocolo se aplique igual que con cualquier estudiante. Palabra clave: «anteponiendo».",
     "Guía de orientación al aspirante CNSC 2022, competencia Compromiso social e institucional; Resolución 3842 de 2022, 1.1.3.",
     "Compromiso institucional: lo institucional antes que lo personal; ante un conflicto de interés, transparentar y apartarse.",
     [(CNSC, "Habilidad para asumir responsabilidades con ética y profesionalismo, dentro y fuera del establecimiento, anteponiendo los intereses institucionales a los personales e identificándose con los valores, principios y políticas institucionales", "Guía de orientación CNSC 2022, competencia Compromiso social e institucional"),
      (R3842, "trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3 Competencias comportamentales")],
     "Compromiso social e institucional")

lote = {"id": "coord-2026-12-04", "fecha": "2026-12-04", "cargo": "coordinador",
        "nota": "Lectura K020 (Guía 34, características institucionales: un establecimiento con buenos resultados y que mejora continuamente) con cinco ítems. Rota GAC-SEGUIM, GDI-PEI, PED-CURR, GAC-ACOMP, GCO-INCL, GDI-COMPET, GDI-AUTON, GDI-AREAS, GAF-TALENTO, GAF-FONDOS, GCO-COMUN y PSI-COMP. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-04.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
