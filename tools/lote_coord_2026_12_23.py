# -*- coding: utf-8 -*-
"""Decimoséptimo lote de coordinación (2026-12-23). Cubre la lectura K031 (Ley 1620 de 2013, arts. 7 y 8: conformación y
funciones del Comité Nacional de Convivencia Escolar) con cinco ítems (GCO-CONV y GCO-COMUN), contrastando el nivel
nacional con el territorial y el escolar. Rota además GDI-ROL (Resolución 3842: sustentar proyectos ante el consejo
académico), GDI-GOB (Decreto 1075: el consejo directivo como instancia de conflictos), GDI-PEI (Decreto 1075: registro
de avances del PEI ante la secretaría), GAF-FONDOS (Decreto 1075: equilibrio del presupuesto de gastos), GAC-SEGUIM
(Guía 34: seguimiento a la asistencia), GAC-SIEE (Decreto 1075: derechos y deberes para superar debilidades) y
PSI-LOGRO (orientación al logro).
Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la
de nivel avanzado).
Genera data/lotes/coord-2026-12-23.json. Citas: texto literal de fuentes/."""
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


G34, R3842, D1075, L1620 = "guia34_mineducacion_2008", "resolucion_3842_2022_ocr", "decreto_1075_2015", "ley_1620_2013"

# ------------------------------------------------------------ K031 · ciberacoso: función nacional frente a función escolar
caso("CK182", "El perfil falso de noveno",
     "Una estudiante de noveno denuncia que alguien creó en una red social un perfil falso con su nombre y publica cada semana "
     "burlas y fotos alteradas; los mensajes los comparten varios compañeros de su curso. En la sesión del comité escolar de "
     "convivencia, un docente afirma: «La Ley 1620 le da al Comité Nacional la tarea de los mecanismos de denuncia en internet, "
     "así que este caso no es del colegio».")
item("CO216", "CK182", "GCO-CONV", 3,
     "Según la Ley 1620 de 2013, lo que usted como coordinador aclara en el comité es que",
     [("el Comité Nacional coordina la creación de mecanismos de denuncia en internet, y el comité escolar sigue a cargo de atender el caso.",
       "Es correcta. El numeral 9 del artículo 8 le asigna al Comité Nacional coordinar la creación de mecanismos de denuncia y seguimiento en internet, que es una tarea general del sistema. Identificar, documentar, analizar y resolver el conflicto entre estudiantes sigue siendo función del comité escolar."),
      ("el caso debe remitirse al Comité Nacional, porque es la instancia que hace seguimiento a los casos de ciberbullying en las redes sociales.",
       "Es incorrecta. Confunde coordinar la creación de mecanismos con atender casos concretos. El Comité Nacional no recibe casos individuales; los casos se identifican y se remiten al comité escolar, que solo activa la ruta hacia otras entidades cuando el hecho trasciende el ámbito escolar."),
      ("el caso debe remitirse al comité municipal, porque coordina las acciones del sistema en el territorio cuando el acoso ocurre fuera del aula.",
       "Es incorrecta. El comité municipal coordina funciones y acciones del sistema en su jurisdicción, pero no atiende casos de estudiantes. Que el acoso ocurra en una red social no lo saca del comité escolar, porque es un conflicto entre estudiantes del mismo establecimiento.")],
     "A",
     "El artículo 8 de la Ley 1620 asigna al Comité Nacional la función de «coordinar la creación de mecanismos de denuncia y seguimiento en internet, redes sociales y demás tecnologías de información a los casos de ciberbullying». Es una función del nivel nacional: crear y coordinar mecanismos, no atender casos. El artículo 13 mantiene en el comité escolar la tarea de identificar, documentar, analizar y resolver los conflictos entre estudiantes, y de activar la ruta cuando el hecho trasciende el ámbito escolar. El ítem es de análisis: la palabra «internet» atrae hacia el nivel nacional, pero la pregunta es quién atiende este caso, y el caso es de la comunidad educativa.",
     "Ley 1620 de 2013, art. 8, num. 9; art. 13, nums. 1 y 5.",
     "Comité Nacional: crea y coordina mecanismos de denuncia en internet. Comité escolar: atiende los casos de sus estudiantes.",
     [(L1620, "9. Coordinar la creación de mecanismos de denuncia y seguimiento en internet, redes sociales y demás tecnologías de información a los casos de ciberbullying.", "Ley 1620, art. 8, num. 9"),
      (L1620, "1. Identificar, documentar, analizar y resolver los conflictos que se presenten entre docentes y estudiantes, directivos y estudiantes, entre estudiantes y entre docentes.", "Ley 1620, art. 13, num. 1"),
      (L1620, "– Ciberbullying o ciberacoso escolar: Forma de intimidación con uso deliberado de tecnologías de información (internet, redes sociales virtuales, telefonía móvil y videojuegos online) para ejercer maltrato psicológico y continuado.", "Ley 1620, art. 2")],
     "Niveles del Sistema Nacional de Convivencia Escolar")

# ------------------------------------------------------------ K031 · conformación: nivel nacional frente a nivel territorial
caso("CK183", "El mejor puntaje de Yopal",
     "Su colegio oficial obtuvo el año pasado el puntaje más alto de las pruebas Saber 11 entre los colegios oficiales del "
     "municipio, aunque no a nivel nacional. En la reunión de docentes, alguien felicita al rector «porque ahora va a hacer parte "
     "del Comité Nacional de Convivencia Escolar». El rector le pide a usted que revise lo que dice la ley antes de anunciarlo.")
item("CO217", "CK183", "GCO-CONV", 3,
     "Según los artículos 7 y 9 de la Ley 1620 de 2013, lo que usted le informa al rector es que",
     [("hará parte del Comité Nacional, porque la ley incluye al rector oficial con los puntajes más altos en Saber 11 del año anterior.",
       "Es incorrecta. Es cierto que el Comité Nacional incluye a un rector oficial por sus puntajes en Saber 11, pero el caso dice que el colegio no tiene el puntaje más alto del país, solo del municipio. El nivel municipal tiene su propia regla de representación."),
      ("podría integrar el comité municipal, que incluye al rector oficial con mejores puntajes del municipio, según la elección que defina el Nacional.",
       "Es correcta. El artículo 9 incluye en los comités municipales al rector oficial con los más altos puntajes del municipio en Saber 11 del año anterior, y agrega que la elección del representante de los rectores la define el Comité Nacional. Por eso es una posibilidad, no un hecho automático."),
      ("integrará el comité departamental, porque los comités municipales se conforman solo con los secretarios de despacho y las autoridades de protección.",
       "Es incorrecta. Los comités municipales no se forman solo con secretarios y autoridades: el artículo 9 incluye también a los rectores oficial y privado con los puntajes más altos del municipio. Ubicar al rector en el nivel departamental no tiene apoyo en el caso.")],
     "B",
     "El artículo 7 de la Ley 1620 integra el Comité Nacional, presidido por el Ministro o el Viceministro de Educación, con autoridades nacionales y con «el rector de la institución educativa oficial con los más altos puntajes en las pruebas Saber 11 del año anterior». El artículo 9 replica la idea en el territorio: los comités municipales incluyen al rector oficial que «en el departamento, municipio o distrito» obtuvo los más altos puntajes, y la elección del representante de los rectores la define el Comité Nacional. El colegio es el mejor del municipio, no del país. El ítem exige dos pasos: ubicar el nivel y recordar que la elección no es automática.",
     "Ley 1620 de 2013, arts. 7 y 9.",
     "Rector con mejor Saber 11 del país → Comité Nacional. Mejor del municipio o del departamento → comité territorial, según la elección que defina el Nacional.",
     [(L1620, "– El rector de la institución educativa oficial con los más altos puntajes en las pruebas Saber 11 del año anterior.", "Ley 1620, art. 7"),
      (L1620, "– El Ministro de Educación Nacional, o el Viceministro de Educación, quien lo presidirá", "Ley 1620, art. 7"),
      (L1620, "10. El rector de la institución educativa oficial que en el departamento, municipio o distrito haya obtenido los más altos puntajes en las pruebas Saber 11 del año anterior.", "Ley 1620, art. 9, num. 10"),
      (L1620, "La elección del representante de los rectores a estos comités será definida por el Comité Nacional de Convivencia Escolar.", "Ley 1620, art. 9")],
     "Niveles del Sistema Nacional de Convivencia Escolar")

# ------------------------------------------------------------ K031 · el Sistema de Información Unificado
caso("CK184", "«Nadie mira esos registros»",
     "La docente orientadora le dice a usted que dejará de registrar en el Sistema de Información Unificado de Convivencia Escolar "
     "los casos que atiende el colegio: «Eso es papeleo; los casos ya quedan en las actas del comité y nadie más mira esos "
     "registros». Le pide que lo apruebe para ganar tiempo en la atención de los estudiantes.")
item("CO218", "CK184", "GCO-CONV", 2,
     "Según la Ley 1620 de 2013, lo que usted le explica a la orientadora es que esos registros",
     [("sirven para que el Comité Nacional sancione a los establecimientos que reportan más casos de acoso y violencia escolar en el año.",
       "Es incorrecta. La ley no le asigna al Comité Nacional sancionar establecimientos según sus reportes. Usa la información para definir, vigilar, evaluar y hacer seguimiento a las acciones del sistema, y los comités territoriales, para ajustar sus estrategias."),
      ("solo son obligatorios para los casos que el rector traslada al ICBF, a la comisaría de familia o a la Policía de Infancia y Adolescencia.",
       "Es incorrecta. La ley no limita el registro a los casos trasladados a otras entidades. El componente de seguimiento de la ruta exige reportar el estado de cada caso atendido, y quien apoya la orientación escolar debe documentar y registrar los casos en el sistema."),
      ("son la base con la que el Comité Nacional evalúa y hace seguimiento a las acciones del sistema, y la ruta exige reportar el estado de los casos.",
       "Es correcta. El numeral 5 del artículo 8 dice que el Comité Nacional define, vigila, evalúa y hace seguimiento a las acciones del sistema a partir de los reportes del Sistema de Información Unificado, y el artículo 30 centra el componente de seguimiento en ese reporte.")],
     "C",
     "El artículo 8 de la Ley 1620 le asigna al Comité Nacional «definir, vigilar, evaluar y realizar seguimiento a las acciones del Sistema» a partir de los reportes del Sistema de Información Unificado del artículo 28. Sin registros, el nivel nacional y los comités territoriales no tienen con qué orientar sus políticas. Además, el artículo 30 define el componente de seguimiento de la ruta como «el reporte oportuno de la información» del estado de cada caso, y el artículo 32 pide al personal de orientación documentar y registrar los casos. El acta del comité no reemplaza el reporte. La lógica que pide la CNSC: la información de la escuela alimenta las decisiones de todo el sistema.",
     "Ley 1620 de 2013, arts. 8 (num. 5), 30 y 32 (num. 2).",
     "Sistema de Información Unificado: el Comité Nacional evalúa y hace seguimiento con sus reportes; el seguimiento de la ruta es reportar cada caso.",
     [(L1620, "5. Definir, vigilar, evaluar y realizar seguimiento a las acciones del Sistema Nacional de Convivencia Escolar y Formación para los Derechos Humanos, la Educación para la Sexualidad y la Prevención y Mitigación de la Violencia Escolar, a partir de los reportes del Sistema de Información Unificado del que trata el artículo 28 de la presente ley.", "Ley 1620, art. 8, num. 5"),
      (L1620, "El componente de seguimiento se centrará en el reporte oportuno de la información al Sistema de Información Unificado de Convivencia Escolar, del estado de cada uno de los casos de atención reportados.", "Ley 1620, art. 30"),
      (L1620, "2. Documentar y registrar en el Sistema de Información Unificado de Convivencia Escolar los casos de acoso o violencia escolar o vulneración de derechos sexuales y reproductivos.", "Ley 1620, art. 32, num. 2")],
     "Sistema de Información Unificado de Convivencia Escolar")

# ------------------------------------------------------------ K031 · adopción de la Ruta: recomendar frente a garantizar
caso("CK185", "«La ruta es solo una recomendación»",
     "En la revisión del manual de convivencia, el rector propone quitar el capítulo de la Ruta de Atención Integral y dejar solo "
     "el procedimiento propio del colegio: «La ley dice que el Comité Nacional formula recomendaciones sobre la ruta; si son "
     "recomendaciones, cada institución decide si las adopta». Le pide a usted su concepto antes de llevarlo al consejo directivo.")
item("CO219", "CK185", "GCO-CONV", 3,
     "Según el artículo 8 de la Ley 1620 de 2013, el concepto que usted le da al rector es que",
     [("la ruta es opcional para cada institución, porque al Comité Nacional solo le corresponde formular recomendaciones sobre su adecuado desarrollo.",
       "Es incorrecta. Lee solo el numeral 4, que habla de recomendaciones para mejorar la ruta, y olvida el numeral 6: el Comité Nacional debe garantizar que la ruta sea adoptada por los niveles, las instancias y las entidades del sistema, incluido el establecimiento educativo."),
      ("la ruta la adoptan los comités territoriales, y cada institución puede aplicar en su lugar el procedimiento de su propio manual.",
       "Es incorrecta. Los comités territoriales garantizan que la ruta se implemente en su jurisdicción, pero eso no exime a la institución. El artículo 29 dice que la ruta define los procesos y protocolos que deben seguir las entidades e instituciones del sistema."),
      ("las recomendaciones buscan mejorar la ruta, pero el Comité Nacional debe garantizar que la adopten todos los niveles e instancias del sistema.",
       "Es correcta. El artículo 8 distingue dos funciones: el numeral 4 formula recomendaciones para el mejoramiento de la ruta y el numeral 6 garantiza que la ruta sea adoptada por los niveles, las instancias y las entidades del sistema. Recomendar mejoras no vuelve opcional la ruta.")],
     "C",
     "El artículo 8 de la Ley 1620 le asigna al Comité Nacional dos funciones distintas sobre la ruta. El numeral 4 habla de «formular recomendaciones para garantizar el adecuado desarrollo, complementación y mejoramiento de la ruta». El numeral 6 ordena «garantizar que la Ruta de Atención Integral para la Convivencia Escolar sea adoptada por los niveles, las instancias y entidades» del sistema. El artículo 29 confirma que la ruta define los procesos y protocolos que deben seguir las instituciones. El ítem es de análisis porque el distractor se apoya en un numeral real: la palabra «recomendaciones» se refiere a mejorar la ruta, no a decidir si se adopta.",
     "Ley 1620 de 2013, art. 8, nums. 4 y 6; art. 29.",
     "Comité Nacional: recomienda cómo mejorar la ruta y garantiza que todos la adopten. La ruta no es opcional para la institución.",
     [(L1620, "6. Garantizar que la Ruta de Atención Integral para la Convivencia Escolar sea adoptada por los niveles, las instancias y entidades que forman parte de la estructura del Sistema y que asuman la responsabilidad de su puesta en marcha en el marco de sus funciones misionales.", "Ley 1620, art. 8, num. 6"),
      (L1620, "4. Formular recomendaciones para garantizar el adecuado desarrollo, complementación y mejoramiento de la ruta de atención integral en los establecimientos educativos en el marco del Sistema Nacional.", "Ley 1620, art. 8, num. 4"),
      (L1620, "La Ruta de Atención Integral para la Convivencia Escolar define los procesos y los protocolos que deberán seguir las entidades e instituciones que conforman el Sistema Nacional", "Ley 1620, art. 29")],
     "Ruta de Atención Integral para la Convivencia Escolar")

# ------------------------------------------------------------ K031 · educación socioemocional (ascenso 2024)
caso("CK186", "La invitación sobre educación socioemocional",
     "Tras varios episodios de ansiedad y crisis emocionales de estudiantes de décimo, llega una comunicación de la secretaría: el "
     "Comité Nacional de Convivencia Escolar está formulando, con las instituciones educativas, lineamientos de educación "
     "socioemocional, y las invita a compartir sus experiencias. El colegio tiene una docente orientadora y un proyecto de "
     "habilidades para la vida que funciona solo en dos grados.")
item("CO220", "CK186", "GCO-COMUN", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("organizar con la orientadora y el comité escolar la participación, sistematizar el proyecto y planear su ampliación con seguimiento.",
       "Es correcta (nivel avanzado). Vincula al colegio a la estrategia nacional que la ley construye en conjunto con las instituciones, aprovecha la experiencia propia y la proyecta al resto de grados con seguimiento, desde la función de promover la sana convivencia."),
      ("reenviar la comunicación a los docentes y esperar a que el Comité Nacional publique los lineamientos para empezar a aplicarlos.",
       "Es incorrecta (nivel mínimo). Informa, pero deja pasar la invitación a participar y aplaza toda acción hasta que lleguen los lineamientos, mientras los estudiantes de décimo siguen sin una respuesta institucional organizada."),
      ("pedir a la orientadora un informe del proyecto para la secretaría y el seguimiento individual de cada uno de los estudiantes en crisis.",
       "Es incorrecta (nivel satisfactorio). Responde a la invitación y atiende los casos urgentes, pero deja la tarea en una sola persona, sin el comité escolar ni un plan para extender la formación socioemocional a toda la institución.")],
     "A",
     "La Ley 2383 de 2024 adicionó al artículo 8 de la Ley 1620 la función del Comité Nacional de «coordinar nacionalmente, en conjunto con los centros y las instituciones educativas del país», lineamientos y estrategias de promoción y prevención en salud mental y de educación socioemocional, y su implementación. La expresión «en conjunto» indica que las instituciones participan en su construcción. El artículo 13 pide al comité escolar promover la vinculación del establecimiento a estrategias de convivencia, y la Resolución 3842 asigna al coordinador promover la sana convivencia. El nivel avanzado participa, sistematiza y planea con seguimiento; el satisfactorio responde de forma individual, y el mínimo solo reenvía y espera.",
     "Ley 1620 de 2013, art. 8, num. 11 (adicionado por la Ley 2383 de 2024) y art. 13, num. 3; Resolución 3842 de 2022, 1.3.1, función 5.",
     "Educación socioemocional: el Comité Nacional construye los lineamientos con las instituciones; el colegio participa y articula su propia experiencia.",
     [(L1620, "Coordinar nacionalmente, en conjunto con los centros y las instituciones educativas del país, la formulación de lineamientos pedagógicos, psicopedagógicas y diversas estrategias orientadas a la promoción y prevención en salud mental, y metodológicas relacionadas con la Educación Socioemocional en las instituciones educativas y su debida implementación y actualización.", "Ley 1620, art. 8, num. 11"),
      (L1620, "3. Promover la vinculación de los establecimientos educativos a estrategias, programas y actividades de convivencia y construcción de ciudadanía que se adelanten en la región y que respondan a las necesidades de su comunidad educativa.", "Ley 1620, art. 13, num. 3"),
      (R3842, "Promover y propiciar una sana convivencia y clima institucional, de acuerdo con las normas, deberes y derechos, estímulos y demás disposiciones establecidas en el Manual de Convivencia", "Resolución 3842, 1.3.1, función 5")],
     "Prevención y educación socioemocional", "ascenso 2024")

# ------------------------------------------------------------ GDI-ROL · sustentar proyectos ante el consejo académico
caso("CK187", "El club de robótica en el horario",
     "El docente de tecnología le presenta a usted un proyecto de robótica para sexto y séptimo que integra matemáticas y ciencias, "
     "y le pide que lo apruebe ya mismo e incluya dos horas semanales en el horario del próximo año, «porque usted es el que "
     "coordina lo académico». El proyecto está bien formulado y tiene objetivos de aprendizaje claros.")
item("CO221", "CK187", "GDI-ROL", 2,
     "Según la Resolución 3842 de 2022, la función que le corresponde ejercer como coordinador frente a este proyecto es",
     [("aprobarlo e incluirlo en el horario, porque al coordinador le corresponde coordinar la articulación del plan de estudios.",
       "Es incorrecta. Coordinar la articulación del plan de estudios es una función real del coordinador, pero no lo autoriza a aprobar solo un cambio que afecta el currículo y el horario. Esa decisión pasa por el consejo académico, que estudia el currículo y organiza el plan de estudios."),
      ("sustentarlo ante el consejo académico, porque es el órgano que estudia el currículo y organiza el plan de estudios.",
       "Es correcta. La Resolución 3842 le asigna al coordinador sustentar ante el consejo académico proyectos que coadyuven al aprendizaje significativo, y el Decreto 1075 le asigna a ese consejo estudiar el currículo y organizar el plan de estudios."),
      ("remitirlo al consejo directivo, porque es el órgano que toma las decisiones que afectan el funcionamiento de la institución.",
       "Es incorrecta. El consejo directivo sí toma decisiones de funcionamiento, pero salvo las que son competencia de otra instancia. Estudiar el currículo y organizar el plan de estudios corresponde al consejo académico, y es ante él que el coordinador sustenta proyectos.")],
     "B",
     "La Resolución 3842 incluye entre las funciones específicas del coordinador «sustentar ante el Consejo Académico proyectos que coadyuven al aprendizaje significativo de los estudiantes y mejoramiento de la calidad educativa». El artículo 2.3.3.1.5.7 del Decreto 1075 le asigna al consejo académico estudiar el currículo, propiciar su mejoramiento y organizar el plan de estudios. Un proyecto que pide horas en el horario modifica el plan de estudios: el coordinador lo respalda y lo lleva al órgano competente. Los distractores son tentadores porque nombran funciones reales, una del coordinador y otra del consejo directivo, pero ninguna le da la decisión sobre el currículo.",
     "Resolución 3842 de 2022, 1.3.1, función 2; Decreto 1075 de 2015, art. 2.3.3.1.5.7, literales b y c.",
     "Proyectos que tocan el currículo: el coordinador los sustenta ante el consejo académico; no los aprueba solo.",
     [(R3842, "Sustentar ante el Consejo Académico proyectos que coadyuven al aprendizaje significativo de los estudiantes y mejoramiento de la calidad educativa.", "Resolución 3842, 1.3.1, función 2"),
      (D1075, "b) Estudiar el currículo y propiciar su continuo mejoramiento, introduciendo las modificaciones y ajustes, de acuerdo con el procedimiento previsto en el presente Capítulo;", "Decreto 1075, art. 2.3.3.1.5.7, lit. b"),
      (D1075, "c) Organizar el plan de estudios y orientar su ejecución;", "Decreto 1075, art. 2.3.3.1.5.7, lit. c"),
      (R3842, "Coordinar la articulación del plan de estudios, de acuerdo con los referentes de calidad del Ministerio de Educación Nacional", "Resolución 3842, 1.3.1, función 7")],
     "Funciones del coordinador")

# ------------------------------------------------------------ GDI-GOB · el consejo directivo como instancia de conflictos
caso("CK188", "La queja que llegó directo al consejo",
     "Una madre de familia entrega al representante de los padres ante el consejo directivo una queja escrita: afirma que un "
     "docente ridiculizó a su hijo frente al curso. Pide que el consejo directivo resuelva el conflicto en su próxima sesión. Hasta "
     "ahora, la queja no se ha tramitado por ninguna otra vía del manual de convivencia. El rector le pide a usted su concepto.")
item("CO222", "CK188", "GDI-GOB", 3,
     "Según el Decreto 1075 de 2015, el concepto que usted da sobre el trámite de la queja es que",
     [("el consejo directivo debe resolverla en la próxima sesión, porque le corresponde asumir la defensa de los derechos de toda la comunidad.",
       "Es incorrecta. Asumir la defensa de los derechos es una función real del consejo directivo, pero en los conflictos entre docentes y alumnos el decreto lo pone como instancia después de agotar los procedimientos del manual, que en este caso ni siquiera han comenzado."),
      ("la queja debe tramitarse primero por los procedimientos del manual, y el consejo directivo actúa como instancia después de agotarlos.",
       "Es correcta. El decreto define al consejo directivo como instancia para resolver los conflictos entre docentes y alumnos después de haber agotado los procedimientos del manual de convivencia; la Ley 1620 asigna al comité escolar resolver esos conflictos."),
      ("la queja debe pasar al consejo académico, porque es el órgano que recibe y decide los reclamos de los estudiantes del colegio.",
       "Es incorrecta. El consejo académico recibe y decide los reclamos de los alumnos sobre la evaluación educativa, no las quejas por trato. Esta opción sería correcta si la madre reclamara por una calificación o por la promoción de su hijo.")],
     "B",
     "El artículo 2.3.3.1.5.6 del Decreto 1075 asigna al consejo directivo «servir de instancia para resolver los conflictos que se presenten entre docentes y administrativos con los alumnos» y precisa: «después de haber agotado los procedimientos previstos en el reglamento o manual de convivencia». En el caso no se ha agotado nada. La Ley 1620 asigna al comité escolar de convivencia identificar, documentar, analizar y resolver los conflictos entre docentes y estudiantes. El ítem es de análisis: los dos distractores citan funciones reales, la defensa de derechos del consejo directivo y los reclamos del consejo académico, pero el detalle decisivo es el orden de las instancias.",
     "Decreto 1075 de 2015, art. 2.3.3.1.5.6, literales b y e; art. 2.3.3.1.5.7, literal f; Ley 1620 de 2013, art. 13, num. 1.",
     "Conflicto docente-estudiante: primero el manual de convivencia (comité escolar); el consejo directivo es instancia después.",
     [(D1075, "b) Servir de instancia para resolver los conflictos que se presenten entre docentes y administrativos con los alumnos del establecimiento educativo y después de haber agotado los procedimientos previstos en el reglamento o manual de convivencia;", "Decreto 1075, art. 2.3.3.1.5.6, lit. b"),
      (D1075, "e) Asumir la defensa y garantía de los derechos de toda la comunidad educativa, cuando alguno de sus miembros se sienta lesionado;", "Decreto 1075, art. 2.3.3.1.5.6, lit. e"),
      (D1075, "f) Recibir y decidir los reclamos de los alumnos sobre la evaluación educativa, y", "Decreto 1075, art. 2.3.3.1.5.7, lit. f"),
      (L1620, "1. Identificar, documentar, analizar y resolver los conflictos que se presenten entre docentes y estudiantes, directivos y estudiantes, entre estudiantes y entre docentes.", "Ley 1620, art. 13, num. 1")],
     "Gobierno escolar")

# ------------------------------------------------------------ GDI-PEI · registro de avances del PEI ante la secretaría
caso("CK189", "El informe del PEI que pide la secretaría",
     "La secretaría de educación certificada envía una circular con la fecha en que cada institución debe presentar el informe de "
     "ajustes y avances de su PEI. El rector le comenta a usted que no piensa enviarlo: «El PEI es nuestro, lo construimos con la "
     "comunidad y lo adoptó el consejo directivo; la secretaría no tiene por qué revisarlo».")
item("CO223", "CK189", "GDI-PEI", 2,
     "Según el artículo 2.3.3.1.4.3 del Decreto 1075, lo que usted le explica al rector es que",
     [("solo deben presentar avances del PEI las instituciones que van a iniciar actividades y aún no tienen la licencia de funcionamiento.",
       "Es incorrecta. El decreto sí regula a las instituciones que van a iniciar actividades, pero en un inciso aparte. El primer inciso obliga a todas las instituciones, oficiales y privadas, a registrar los avances y a presentar informes periódicos."),
      ("debe enviarse el informe solo cuando el PEI cambie por completo, porque los ajustes menores dependen de la autonomía institucional.",
       "Es incorrecta. El decreto no distingue entre ajustes menores y reformas completas: habla de informes periódicos sobre los ajustes y avances, en las fechas que fije la secretaría. La autonomía para construir el PEI no elimina el deber de informar."),
      ("todas las instituciones deben registrar los avances del PEI y presentar informes periódicos en las fechas que fije la secretaría.",
       "Es correcta. El artículo obliga a todas las instituciones oficiales y privadas a registrar los avances del PEI y a presentar informes periódicos según las fechas de la secretaría, que los analiza para orientar las políticas y los programas de apoyo.")],
     "C",
     "El artículo 2.3.3.1.4.3 del Decreto 1075 establece que «todas las instituciones educativas oficiales y privadas deben registrar en las secretarías de educación» los avances del PEI y que, una vez registrados, «presentarán informes periódicos sobre los ajustes y avances obtenidos, según fechas establecidas por la secretaría». La secretaría no los usa para aprobar o desaprobar el PEI, sino para establecer las bases de las políticas y de los programas de apoyo, asesoría y seguimiento. La autonomía institucional permite construir el PEI con la comunidad; no exime de informarlo. Las instituciones que no lo hagan se exponen a las sanciones de las normas vigentes.",
     "Decreto 1075 de 2015, art. 2.3.3.1.4.3.",
     "PEI: lo construye y adopta la institución, pero todas deben registrar sus avances y presentar informes periódicos a la secretaría.",
     [(D1075, "Todas las instituciones educativas oficiales y privadas deben registrar en las secretarías de educación de las entidades territoriales certificadas en educación, los avances logrados en la construcción participativa del proyecto educativo institucional.", "Decreto 1075, art. 2.3.3.1.4.3"),
      (D1075, "Una vez registrados, las instituciones presentarán informes periódicos sobre los ajustes y avances obtenidos, según fechas establecidas por la secretaría de educación correspondiente.", "Decreto 1075, art. 2.3.3.1.4.3"),
      (D1075, "realizarán el análisis de éstos con el fin de establecer las bases para el desarrollo de las políticas educativas y los programas de apoyo, asesoría y seguimiento que se requieran.", "Decreto 1075, art. 2.3.3.1.4.3")],
     "Proyecto educativo institucional")

# ------------------------------------------------------------ GAF-FONDOS · equilibrio del presupuesto de gastos
caso("CK190", "Un presupuesto con un hueco",
     "En la preparación del presupuesto del Fondo de Servicios Educativos para el próximo año, el rector propone aprobar gastos "
     "por un valor mayor que los ingresos proyectados: «Lo que falte lo conseguimos después con donaciones o con un préstamo». "
     "Usted participa en la comisión que prepara la propuesta para el consejo directivo.")
item("CO224", "CK190", "GAF-FONDOS", 3,
     "Según el Decreto 1075 de 2015, la observación que usted hace a la propuesta es que",
     [("es viable si la diferencia se cubre con un préstamo registrado como ingreso operacional del Fondo en el presupuesto de ingresos.",
       "Es incorrecta. Intenta resolver el desequilibrio, pero con un mecanismo prohibido: el parágrafo 1 del artículo 2.3.1.6.3.8 dice que los ingresos operacionales del Fondo no pueden presupuestar recursos por concepto de créditos o préstamos."),
      ("no es viable, porque los gastos deben guardar estricto equilibrio con los ingresos y sus partidas son autorizaciones máximas.",
       "Es correcta. El artículo 2.3.1.6.3.9 exige que el presupuesto de gastos guarde estricto equilibrio con el presupuesto de ingresos y que las partidas aprobadas se entiendan como autorizaciones máximas de gasto. Las donaciones futuras no pueden anticiparse como gasto."),
      ("es viable si el consejo directivo la aprueba, porque a ese órgano le corresponde aprobar el presupuesto de ingresos y de gastos.",
       "Es incorrecta. Es cierto que el consejo directivo aprueba el presupuesto, pero su aprobación no puede desconocer la regla de equilibrio. Ningún órgano puede aprobar un presupuesto de gastos mayor que el de ingresos.")],
     "B",
     "El artículo 2.3.1.6.3.9 del Decreto 1075 dispone que «el presupuesto de gastos debe guardar estricto equilibrio con el presupuesto de ingresos y las partidas aprobadas deben entenderse como autorizaciones máximas de gasto». Un gasto mayor que los ingresos rompe esa regla, sin importar quién lo apruebe. La alternativa del préstamo tampoco sirve: el parágrafo 1 del artículo 2.3.1.6.3.8 prohíbe presupuestar créditos o préstamos como ingresos operacionales. El ítem es de análisis en dos pasos: identificar la regla del equilibrio y descartar las dos salidas que parecen legales. Lo que procede es ajustar los gastos a los ingresos proyectados.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.8 (parágrafo 1) y 2.3.1.6.3.9.",
     "Presupuesto del Fondo: gastos en estricto equilibrio con los ingresos; partidas = autorizaciones máximas; sin préstamos como ingreso operacional.",
     [(D1075, "El presupuesto de gastos debe guardar estricto equilibrio con el presupuesto de ingresos y las partidas aprobadas deben entenderse como autorizaciones máximas de gasto.", "Decreto 1075, art. 2.3.1.6.3.9"),
      (D1075, "PARÁGRAFO 1. Los ingresos operacionales del Fondo de Servicios Educativos no pueden presupuestar recursos por concepto de créditos o préstamos.", "Decreto 1075, art. 2.3.1.6.3.8, parágrafo 1")],
     "Fondo de Servicios Educativos")

# ------------------------------------------------------------ GAC-SEGUIM · seguimiento a la asistencia (ascenso 2024)
caso("CK191", "Los lunes vacíos de la sede Matepiña",
     "En la sede rural Matepiña, cada lunes falta cerca de la cuarta parte de los estudiantes. Los docentes llaman a algunos "
     "acudientes cuando se acuerdan, y en la sede principal se aplica un control distinto. Nadie ha preguntado por qué faltan. "
     "El consejo académico le encarga a usted proponer cómo abordar el ausentismo el próximo año.")
item("CO225", "CK191", "GAC-SEGUIM", 2,
     "La propuesta del coordinador que corresponde al nivel avanzado es",
     [("unificar en todas las sedes una planilla diaria de asistencia y enviar una citación escrita a los acudientes después de tres fallas.",
       "Es incorrecta (nivel satisfactorio). Ordena el control y lo hace igual en todas las sedes, lo que es un avance real, pero sigue sin indagar las causas del ausentismo y sin la participación de las familias y los estudiantes en la solución."),
      ("construir con padres, docentes y estudiantes una política de control, análisis y tratamiento de las causas, y revisarla según sus resultados.",
       "Es correcta (nivel avanzado). Corresponde a lo que la Guía 34 describe en los niveles más altos del componente: una política clara sobre las causas del ausentismo, con participación activa de padres, docentes y estudiantes, que se revisa periódicamente."),
      ("pedir a los docentes de la sede que sigan llamando a los acudientes y que reporten al final del periodo a los estudiantes con más fallas.",
       "Es incorrecta (nivel mínimo). Mantiene la estrategia esporádica que el caso ya muestra, sin causas, sin política común y con un reporte que llega tarde. Corresponde a la descripción de la Guía 34 para el nivel más bajo del componente.")],
     "B",
     "La Guía 34 describe el componente de seguimiento a la asistencia en niveles. En el más bajo, la institución tiene estrategias que «se aplican esporádicamente en algunas sedes, y sin indagar sus causas», que es lo que muestra el caso. Luego, cuenta con «una política clara para el control, análisis y tratamiento de las causas de ausentismo»; en apropiación, esa política «contempla la participación activa de padres, docentes y estudiantes», y en mejoramiento continuo se revisa según sus resultados. El nivel avanzado construye esa política con la comunidad y la revisa; el satisfactorio ordena el control pero no busca las causas, y el mínimo repite lo esporádico.",
     "Guía 34 (2008), anexo 1, gestión académica, seguimiento académico, componente seguimiento a la asistencia.",
     "Ausentismo: de estrategias esporádicas sin causas a una política de control, análisis y tratamiento de causas con padres, docentes y estudiantes.",
     [(G34, "La institución tiene algunas estrategias para controlar el ausentismo, pero éstas se aplican esporádicamente en algunas sedes, y sin indagar sus causas.", "Guía 34, anexo 1, seguimiento a la asistencia"),
      (G34, "La institución cuenta con una política clara para el control, análisis y tratamiento de las causas de ausentismo.", "Guía 34, anexo 1, seguimiento a la asistencia"),
      (G34, "La política institucional de control, análisis y tratamiento del ausentismo contempla la participación activa de padres, docentes y estudiantes.", "Guía 34, anexo 1, seguimiento a la asistencia"),
      (G34, "La institución revisa y evalúa periódicamente su política de control y tratamiento del ausentismo en función de los resultados de la misma, e implementa los ajustes pertinentes.", "Guía 34, anexo 1, seguimiento a la asistencia")],
     "Seguimiento académico", "ascenso 2024")

# ------------------------------------------------------------ GAC-SIEE · derechos y deberes para superar debilidades (ascenso 2024)
caso("CK192", "«Si no se esfuerza, es problema de él»",
     "Al cierre del tercer periodo, catorce estudiantes de octavo tienen desempeño bajo en dos o más áreas. En la reunión de "
     "docentes, varios dicen que ya explicaron los temas y que «si el estudiante no se esfuerza, es problema de él». Algunas "
     "familias no han vuelto a preguntar por el proceso de sus hijos desde la entrega de informes.")
item("CO226", "CK192", "GAC-SIEE", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("acordar con los docentes planes de apoyo con acompañamiento, fijar compromisos con cada estudiante y su familia, y hacerles seguimiento.",
       "Es correcta (nivel avanzado). Equilibra derechos y deberes: los docentes asesoran y acompañan, el estudiante asume compromisos para superar sus debilidades y la familia hace seguimiento permanente, con revisión durante el periodo y no solo al final."),
      ("enviar a las familias de los catorce estudiantes una comunicación escrita con los resultados y la advertencia de posible no promoción.",
       "Es incorrecta (nivel mínimo). Informa a las familias, lo que es necesario, pero no ofrece asesoría ni acompañamiento a los estudiantes ni acuerda compromisos. El estudiante recibe una advertencia, no apoyo para superar sus debilidades."),
      ("citar a cada estudiante con su acudiente para que firmen un compromiso de mejora académica y revisar su cumplimiento al final del año.",
       "Es incorrecta (nivel satisfactorio). Activa los deberes del estudiante y de la familia, pero olvida el derecho del estudiante a la asesoría y el acompañamiento de los docentes, y deja el seguimiento para cuando ya no hay tiempo de mejorar.")],
     "A",
     "El Decreto 1075 equilibra derechos y deberes en la evaluación. El estudiante tiene derecho a «recibir la asesoría y acompañamiento de los docentes para superar sus debilidades en el aprendizaje» y el deber de «cumplir con las recomendaciones y compromisos adquiridos para la superación de sus debilidades». Los padres deben «realizar seguimiento permanente al proceso evaluativo de sus hijos». La frase de los docentes en el caso olvida el derecho del estudiante. El nivel avanzado activa las tres partes con seguimiento oportuno; el satisfactorio exige compromisos sin acompañamiento docente, y el mínimo solo informa y advierte.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.12 (num. 4), 2.3.3.3.3.13 (num. 2) y 2.3.3.3.3.15 (num. 2).",
     "Superar debilidades: derecho del estudiante al acompañamiento docente + deber de cumplir compromisos + seguimiento permanente de la familia.",
     [(D1075, "4. Recibir la asesoría y acompañamiento de los docentes para superar sus debilidades en el aprendizaje.", "Decreto 1075, art. 2.3.3.3.3.12, num. 4"),
      (D1075, "2. Cumplir con las recomendaciones y compromisos adquiridos para la superación de sus debilidades.", "Decreto 1075, art. 2.3.3.3.3.13, num. 2"),
      (D1075, "2. Realizar seguimiento permanente al proceso evaluativo de sus hijos.", "Decreto 1075, art. 2.3.3.3.3.15, num. 2")],
     "Derechos y deberes en la evaluación", "ascenso 2024")

# ------------------------------------------------------------ PSI-LOGRO · orientación al logro
caso("CK193", "La meta de las guías de nivelación",
     "El plan de mejoramiento de su sede fijó una meta: que al terminar el año todos los estudiantes de tercero lean con fluidez "
     "un texto corto. En septiembre, el seguimiento muestra que solo la mitad lo logra; durante dos meses las lluvias cerraron la "
     "vía y hubo muchas inasistencias. Las docentes de tercero le preguntan a usted qué hacer con la meta.")
item("CO227", "CK193", "PSI-LOGRO", 2,
     "La actuación que mejor demuestra la competencia de orientación al logro es",
     [("bajar la meta a la mitad de los estudiantes, porque las lluvias fueron una causa externa que la sede no podía controlar.",
       "Es incorrecta. Reconoce una causa real, pero renuncia al resultado sin intentar recuperarlo, y la meta del plan de mejoramiento se ajusta a lo ya logrado. Ajustar una meta puede ser válido, pero solo después de analizar qué se puede hacer en el tiempo que queda."),
      ("mantener la meta, pedir a las docentes más horas de lectura y verificar en noviembre el avance, sin cambiar sus estrategias.",
       "Es incorrecta. Conserva la meta, pero insiste en lo mismo sin analizar por qué la mitad no avanza, y traslada toda la carga a las docentes. Orientarse al logro implica revisar las estrategias con base en el seguimiento, no solo aumentar el tiempo."),
      ("analizar con las docentes quiénes no avanzan, ajustar estrategias y tiempos, y fijar cortes mensuales para verificar el avance.",
       "Es correcta. Mantiene el foco en el resultado, usa la información del seguimiento para decidir, ajusta las estrategias con las docentes y define puntos de control para saber a tiempo si el plan funciona. Esa es la conducta de un directivo orientado al logro.")],
     "C",
     "La orientación al logro es una de las siete competencias comportamentales que la Resolución 3842 exige al directivo docente. En una prueba de juicio situacional se reconoce en la conducta que mantiene el foco en los resultados, usa la información del seguimiento para decidir y ajusta las estrategias para alcanzar las metas, sin renunciar a ellas ante el primer obstáculo ni insistir en lo que no funciona. En el caso, el directivo orientado al logro analiza con las docentes, cambia las estrategias y fija cortes para verificar. Bajar la meta renuncia al resultado, y sumar horas sin revisar estrategias confunde esfuerzo con logro.",
     "Resolución 3842 de 2022, 1.1.3 Competencias comportamentales.",
     "Orientación al logro: sostener la meta, analizar el seguimiento, ajustar estrategias y verificar con cortes periódicos.",
     [(R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3")],
     "Psicotécnica directiva")

orden = ["CO216", "CO217", "CO218", "CO219", "CO220", "CO221", "CO222", "CO223", "CO224", "CO225", "CO226", "CO227"]
items.sort(key=lambda it: orden.index(it["id"]))
lote = {"id": "coord-2026-12-23", "fecha": "2026-12-23", "cargo": "coordinador",
        "nota": "Lectura K031 (Ley 1620, arts. 7 y 8: conformación y funciones del Comité Nacional de Convivencia Escolar) con cinco ítems (GCO-CONV, GCO-COMUN). Rota GDI-ROL, GDI-GOB, GDI-PEI, GAF-FONDOS, GAC-SEGUIM, GAC-SIEE y PSI-LOGRO. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-23.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
