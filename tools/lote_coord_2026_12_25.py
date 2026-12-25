# -*- coding: utf-8 -*-
"""Decimoctavo lote de coordinación (2026-12-25). Cubre la lectura K034 (Guía 34, Cuadro No. 4 y principios de la
autoevaluación institucional: veracidad, corresponsabilidad, participación, continuidad, coherencia y legitimidad) con
cinco ítems (GDI-MEJORA). Rota GDI-ROL (Decreto 1278, art. 6, lectura K037), GAF-FONDOS, GAC-SEGUIM, GAC-ACOMP,
GCO-CONV, GCO-INCL y PSI-COMRI.
Formatos de concursos pasados:
- Ingreso 2022 (Universidad Libre): caso + enunciado + 3 opciones, una correcta.
- Ascenso 2024 (Universidad de Antioquia): cada opción es un nivel de desempeño; la correcta es la de nivel avanzado.
Genera data/lotes/coord-2026-12-25.json. Las citas son texto literal de fuentes/."""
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
L1620, D1421, D1278, GCNSC = "ley_1620_2013", "decreto_1421_2017", "decreto_1278_2002", "guia_orientacion_cnsc_2022"

# ------------------------------------------------------------ K034 · principios de la autoevaluación (GDI-MEJORA)
caso("CK194", "La autoevaluación que se repite",
     "En la primera semana de desarrollo institucional, el rector le pide a usted como coordinador organizar la autoevaluación del año. "
     "Al revisar la del año anterior, usted encuentra que todas las valoraciones se asignaron en una sola reunión de directivos, a partir de "
     "las impresiones de los asistentes y sin ningún documento de soporte. Los resultados quedaron archivados en rectoría y ningún otro "
     "estamento los conoce. Ahora, la secretaria del equipo propone cambiar el instrumento por uno distinto, como se ha hecho casi todos los "
     "años, y varios docentes comentan que la autoevaluación «es tarea de los directivos».")
item("CO228", "CK194", "GDI-MEJORA", 3,
     "Frente a las valoraciones del año anterior, asignadas a partir de impresiones y sin documentos de soporte, el principio de la Guía 34 que usted hace valer es el de",
     [("participación: ampliar la reunión a representantes de todos los estamentos, para que la valoración recoja más puntos de vista.",
       "Es incorrecta. La participación es un principio de la autoevaluación, pero no corrige la falla del caso: aunque opinen más personas, los juicios seguirían sin evidencias que los sustenten. Sería la respuesta si el problema fuera que solo participaron los directivos."),
      ("veracidad: sustentar cada juicio con evidencias como actas, informes, encuestas, datos estadísticos e indicadores.",
       "Es correcta. La Guía 34 define la veracidad como la honestidad, la coherencia y la responsabilidad en el manejo de la información, y por eso exige contar con evidencias que permitan examinar y sustentar los juicios sobre el estado del establecimiento."),
      ("continuidad: repetir el ejercicio cada año con la mejor información disponible, para que las valoraciones se vayan corrigiendo solas.",
       "Es incorrecta. La continuidad pide que la autoevaluación se haga periódicamente, pero repetir un ejercicio basado en impresiones no lo vuelve confiable. El defecto del caso está en la falta de evidencias, no en la frecuencia.")],
     "B",
     "La Guía 34 pide que quienes participan en la autoevaluación compartan seis principios: veracidad, corresponsabilidad, participación, continuidad, coherencia y legitimidad. El caso describe valoraciones hechas «a partir de impresiones» y «sin ningún documento de soporte»: esa es una falla de veracidad, porque la guía dice que «es necesario contar con evidencias» (documentos, informes, actas, encuestas, datos e indicadores) para sustentar los juicios. Las otras opciones nombran principios reales, pero corrigen otro problema. En la prueba, identifique primero la falla concreta del enunciado y luego el principio que la corrige.",
     "Guía 34 MEN (2008), Segunda parte, 2.1 Primera etapa: autoevaluación institucional (principios).",
     "Veracidad = juicios sustentados en evidencias: actas, informes, encuestas, datos e indicadores.",
     [(G34, "Veracidad: la honestidad, la coherencia y la responsabilidad en la recopilación, manejo y análisis de la información son fundamentales para garantizar la calidad de los resultados de la autoevaluación.", "Guía 34, 2.1 Primera etapa"),
      (G34, "es necesario contar con evidencias – documentos, informes, actas, resultados de encuestas y entrevistas, datos estadísticos e indicadores – que permitan examinar y sustentar los juicios", "Guía 34, 2.1 Primera etapa")],
     "Ruta de mejoramiento institucional")
item("CO229", "CK194", "GDI-MEJORA", 2,
     "Sobre la propuesta de cambiar otra vez el instrumento de autoevaluación, la advertencia que corresponde según los principios de la Guía 34 es que",
     [("conviene usar metodologías, referentes e instrumentos comparables y conocidos por todos, para poder establecer los cambios de un año a otro.",
       "Es correcta. Es el principio de coherencia: para establecer los cambios generados por la autoevaluación y por el plan de mejoramiento, la Guía 34 pide metodologías, referentes e instrumentos comparables, conocidos por todos los participantes."),
      ("cambiar el instrumento cada año es recomendable, porque evita que los participantes se acostumbren y respondan las preguntas de memoria.",
       "Es incorrecta. Suena razonable, pero va contra el principio de coherencia: si el instrumento cambia cada año, los resultados no son comparables y la institución no puede saber si mejoró o empeoró frente al año anterior."),
      ("el instrumento debe ser el que envíe la secretaría de educación, porque los establecimientos no pueden diseñar ni escoger instrumentos propios.",
       "Es incorrecta. La Guía 34 dice que cada establecimiento podrá emplear los instrumentos que considere más pertinentes. El problema no es quién elige el instrumento, sino que cambiarlo constantemente impide comparar los resultados.")],
     "A",
     "El principio de coherencia de la Guía 34 dice que, para establecer los cambios generados a partir de la autoevaluación y de los planes de mejoramiento, es fundamental usar «metodologías, referentes e instrumentos comparables» que conozcan todos los participantes. La guía da libertad al establecimiento para escoger sus instrumentos, pero esa libertad no justifica cambiarlos cada año: sin instrumentos comparables no hay forma de medir el avance. La CNSC suele poner como distractor una idea razonable («evitar respuestas de memoria») que contradice el principio, y otra que niega la autonomía del establecimiento.",
     "Guía 34 MEN (2008), Segunda parte, 2.1 Primera etapa: principio de coherencia.",
     "Coherencia = instrumentos comparables y conocidos por todos; sin ellos no se puede medir el avance.",
     [(G34, "Coherencia: para que se puedan establecer los cambios generados a partir de los resultados de la autoevaluación y de la implementación de los planes de mejoramiento, es fundamental que se utilicen metodologías, referentes e instrumentos comparables que deben ser conocidos por todos los participantes.", "Guía 34, 2.1 Primera etapa"),
      (G34, "cada establecimiento educativo podrá emplear los instrumentos que considere más pertinentes para su situación específica", "Guía 34, 2.1 Primera etapa")],
     "Ruta de mejoramiento institucional")
item("CO230", "CK194", "GDI-MEJORA", 3,
     "Sobre los resultados de la autoevaluación anterior, que solo conocen los directivos, la decisión que usted propone al rector es",
     [("entregarlos únicamente al consejo directivo, porque es la instancia que aprueba el plan de mejoramiento y representa a los estamentos.",
       "Es incorrecta. El consejo directivo debe conocerlos, pero la Guía 34 pide que los conozcan y compartan todos los estamentos. Representar no reemplaza el conocimiento directo que genera el compromiso de cada integrante con las acciones."),
      ("divulgarlos a la comunidad solo al cierre del año, cuando se haga la evaluación del plan de mejoramiento y haya resultados finales.",
       "Es incorrecta. Comunicar los resultados de la evaluación del plan es un paso de la tercera etapa, pero no reemplaza la divulgación de la autoevaluación: esperar al cierre del año impide que la comunidad se comprometa desde el inicio."),
      ("darlos a conocer a todos los estamentos de la comunidad, para que cada integrante se comprometa con las acciones de mejoramiento.",
       "Es correcta. Es el principio de legitimidad: los resultados de la autoevaluación deben ser conocidos y compartidos por todos los estamentos, para que cada integrante se comprometa con la realización de las acciones de mejoramiento.")],
     "C",
     "La Guía 34 llama legitimidad al principio según el cual «los resultados de la autoevaluación deben ser conocidos y compartidos por todos los estamentos de la comunidad educativa», con un propósito: que cada integrante se comprometa con las acciones de mejoramiento. Resultados guardados en rectoría no generan ese compromiso. El Cuadro No. 4 también muestra que la divulgación es parte de la ruta: el plan de mejoramiento se divulga a la comunidad, y en la tercera etapa se comunican los resultados de su evaluación. Los distractores restringen el público (solo el consejo directivo) o aplazan la comunicación hasta el cierre.",
     "Guía 34 MEN (2008), Cuadro No. 4 y 2.1 Primera etapa: principio de legitimidad.",
     "Legitimidad = resultados conocidos y compartidos por todos los estamentos, para lograr compromiso.",
     [(G34, "Legitimidad: los resultados de la autoevaluación deben ser conocidos y compartidos por todos los estamentos de la comunidad educativa para que cada integrante se comprometa con la realización de las acciones de mejoramiento.", "Guía 34, 2.1 Primera etapa"),
      (G34, "Divulgación del plan de mejoramiento a la comunidad educativa", "Guía 34, Cuadro No. 4")],
     "Ruta de mejoramiento institucional")
item("CO231", "CK194", "GDI-MEJORA", 3,
     "Frente a los docentes que dicen que la autoevaluación «es tarea de los directivos», la actuación del coordinador que corresponde al nivel avanzado es",
     [("asumir con el rector el diligenciamiento completo del instrumento, para no recargar a los docentes y entregar a tiempo los resultados.",
       "Es incorrecta (nivel inferior). Confirma la idea equivocada de los docentes y deja la autoevaluación en manos de los directivos, sin participación de los estamentos ni corresponsabilidad. Cumple el plazo, pero renuncia al sentido del proceso."),
      ("invitar a los docentes que quieran participar a sumarse al equipo, sin asignar tareas a quienes prefieren no hacerlo por su carga de trabajo.",
       "Es incorrecta (nivel satisfactorio). Abre la participación, pero la deja a la voluntad de cada uno y no organiza el trabajo. La corresponsabilidad exige un esfuerzo conjunto y organizado, con funciones asignadas en el ámbito de cada participante."),
      ("explicarles la corresponsabilidad y organizar con el rector equipos por área de gestión, con representantes de los estamentos y tareas definidas.",
       "Es correcta (nivel avanzado). Corrige la idea con el principio de corresponsabilidad, respeta que el rector lidera y asigna funciones, y organiza la participación activa de los estamentos, como corresponde al coordinador que participa y apoya la autoevaluación anual.")],
     "C",
     "La Guía 34 dice que la autoevaluación «no es un fin en sí mismo» y que el mejoramiento exige «el esfuerzo conjunto y organizado de todos en el ámbito de acción que les corresponde» (corresponsabilidad). También dice que la lidera el rector, quien asigna funciones y tareas, con la activa participación de representantes de todos los estamentos. La Resolución 3842 le asigna al coordinador participar y apoyar ese proceso anual. El nivel avanzado explica el principio y organiza equipos con tareas bajo el liderazgo del rector; el satisfactorio invita sin organizar, y el inferior hace el trabajo solo con el rector.",
     "Guía 34 MEN (2008), 2.1 Primera etapa (corresponsabilidad y liderazgo del rector); Resolución 3842 de 2022, 1.3.1, función 12.",
     "Autoevaluación: la lidera el rector, participan todos los estamentos con tareas asignadas; el coordinador participa y apoya.",
     [(G34, "Corresponsabilidad: dado que la autoevaluación no es un fin en sí mismo, es necesario que los participantes comprendan que ésta y el mejoramiento institucional exigen el esfuerzo conjunto y organizado de todos en el ámbito de acción que les corresponde.", "Guía 34, 2.1 Primera etapa"),
      (G34, "La autoevaluación debe ser liderada por el rector o director, quien dirige el proceso, coordina los recursos y los equipos, asigna funciones y tareas,", "Guía 34, 2.1 Primera etapa"),
      (G34, "Se recomienda organizar cuatro equipos (de cinco o seis participantes), cada uno dedicado a la evaluación de una de las áreas de gestión.", "Guía 34, Etapa 1, paso 2"),
      (R3842, "Participar y apoyar el proceso anual de autoevaluación institucional y el desarrollo del Plan de Mejoramiento Institucional.", "Resolución 3842, 1.3.1, función 12")],
     "Ruta de mejoramiento institucional", "ascenso 2024")

caso("CK195", "¿Cuándo autoevaluarse?",
     "El plan de mejoramiento de su institución se formuló a tres años y va en su segundo año. En el consejo directivo, el rector propone "
     "no volver a hacer la autoevaluación hasta que termine el plan, para «no desgastar a la comunidad», y hacerla entonces en noviembre, "
     "cuando ya se tengan todas las notas del año. Le pide a usted como coordinador un concepto técnico con base en la Guía 34.")
item("CO232", "CK195", "GDI-MEJORA", 3,
     "Según la Guía 34, el concepto que usted le da al rector es que la autoevaluación",
     [("se haga una sola vez al terminar el plan, en noviembre, porque solo entonces hay información completa para valorar sus resultados finales.",
       "Es incorrecta. Espera al final del plan y pierde la función que la Guía 34 le asigna durante su aplicación: establecer qué tanto se ha avanzado y qué ajustes se requieren. Además, la guía recomienda hacerla al comienzo del año, no al cierre."),
      ("se haga periódicamente, de preferencia al comienzo del año escolar, porque también sirve para ver avances y ajustes durante el plan.",
       "Es correcta. La Guía 34 dice que la autoevaluación cumple una función esencial durante la aplicación del plan, y el principio de continuidad pide adelantarla periódicamente, preferiblemente al comienzo del año escolar, con la mejor información disponible."),
      ("se haga al cierre de cada periodo académico, con el instrumento completo, para que el plan se ajuste cuatro veces en el año.",
       "Es incorrecta. Acierta en que la autoevaluación acompaña el plan, pero propone una periodicidad que la guía no establece. La guía habla de un ejercicio periódico, preferiblemente al comienzo del año escolar, no de repetirlo en cada periodo.")],
     "B",
     "La Guía 34 da dos razones contra la propuesta del rector. Primera: la autoevaluación «cumple una función esencial durante la aplicación del plan de mejoramiento», porque permite establecer qué tanto se ha avanzado, cuáles son los resultados y qué ajustes se requieren. Segunda: el principio de continuidad dice que es un ejercicio que debe adelantarse periódicamente, «preferiblemente al comienzo del año escolar», sobre la mejor información disponible. Por eso no se espera al fin del plan ni se hace en noviembre. La opción de cada periodo es una exageración: la guía no fija esa frecuencia.",
     "Guía 34 MEN (2008), 2.1 Primera etapa: función de la autoevaluación y principio de continuidad.",
     "Autoevaluación: periódica, preferiblemente al comienzo del año escolar; también sirve durante el plan para ver avances y ajustes.",
     [(G34, "la autoevaluación cumple una función esencial durante la aplicación del plan de mejoramiento, ya que a través de ésta se podrá establecer qué tanto se ha avanzado, cuáles son los resultados y qué ajustes se requieren.", "Guía 34, 2.1 Primera etapa"),
      (G34, "es un ejercicio que debe adelantarse periódicamente (preferiblemente al comienzo del año escolar), siempre sobre la base de la mejor información disponible.", "Guía 34, 2.1 Primera etapa")],
     "Ruta de mejoramiento institucional")

# ------------------------------------------------------------ GDI-ROL · Decreto 1278, art. 6 (lectura K037)
caso("CK196", "¿Qué hace un coordinador?",
     "Usted acaba de posesionarse como coordinador en una institución que llevaba dos años sin ese cargo. En la reunión de bienvenida, un "
     "docente afirma que el coordinador «es solo el de la disciplina» y que no debe intervenir en asuntos académicos. Otra docente responde "
     "que, por el contrario, el coordinador es quien dirige la institución en ausencia del rector y responde por todo el personal. El rector "
     "le pide a usted aclarar el punto con la norma del estatuto docente.")
item("CO233", "CK196", "GDI-ROL", 2,
     "Según el artículo 6 del Decreto 1278 de 2002, lo que usted aclara es que el coordinador",
     [("tiene la responsabilidad de dirigir técnica y administrativamente la institución y responde directamente por el personal a su cargo.",
       "Es incorrecta. El artículo 6 asigna esa responsabilidad al rector y al director rural, que dirigen técnica, pedagógica y administrativamente el establecimiento y tienen responsabilidad directa sobre el personal. Confunde al coordinador con el rector."),
      ("se ocupa solo de la disciplina de los alumnos, mientras el rector asume en forma directa todos los asuntos académicos y curriculares.",
       "Es incorrecta. El artículo 6 incluye la disciplina, pero no la deja como única función: el coordinador también colabora en funciones académicas o curriculares no lectivas. Recorta una parte de la norma y la presenta como completa."),
      ("auxilia y colabora con el rector en las labores de su cargo y en funciones de disciplina o académicas y curriculares no lectivas.",
       "Es correcta. Es casi literal el artículo 6 del Decreto 1278: el coordinador auxilia y colabora con el rector en las labores propias de su cargo y en las funciones de disciplina de los alumnos o en funciones académicas o curriculares no lectivas.")],
     "C",
     "El artículo 6 del Decreto 1278 define a los directivos docentes como quienes desempeñan actividades de dirección, planeación, coordinación, administración, orientación y programación, y los hace responsables del funcionamiento de la organización escolar. Luego distingue: el rector y el director rural dirigen técnica, pedagógica y administrativamente el establecimiento y responden directamente por el personal; el coordinador «auxilia y colabora con el rector» en las labores propias de su cargo y en funciones de disciplina o académicas o curriculares no lectivas. Los dos docentes del caso se equivocan en direcciones opuestas: uno reduce el cargo a la disciplina y la otra lo confunde con el de rector.",
     "Decreto 1278 de 2002, art. 6.",
     "Coordinador (Decreto 1278, art. 6): auxilia y colabora con el rector; disciplina y funciones académicas o curriculares no lectivas.",
     [(D1278, "El coordinador auxilia y colabora con el rector en las labores propias de su cargo y en las funciones de disciplina de los alumnos o en funciones académicas o curriculares no lectivas.", "Decreto 1278, art. 6"),
      (D1278, "El rector y el director rural tienen la responsabilidad de dirigir técnica, pedagógica y administrativamente la labor de un establecimiento educativo.", "Decreto 1278, art. 6")],
     "Funciones del coordinador")

# ------------------------------------------------------------ GAF-FONDOS · informes del rector (lectura K033)
caso("CK197", "Los informes que no llegan",
     "Es julio y la representante de los docentes ante el consejo directivo le cuenta a usted que, desde que se aprobó el presupuesto, el "
     "consejo no ha recibido ningún informe sobre cómo se están ejecutando los recursos del Fondo de Servicios Educativos. Le pregunta si "
     "el rector está obligado a presentarlos y con qué frecuencia, porque quiere plantearlo en la próxima sesión.")
item("CO234", "CK197", "GAF-FONDOS", 2,
     "Según el artículo 2.3.1.6.3.6 del Decreto 1075, lo que usted le explica es que el rector",
     [("debe elaborar el flujo de caja estimado mes a mes y presentar al consejo directivo informes de ejecución por lo menos cada trimestre.",
       "Es correcta. El numeral 2 del artículo 2.3.1.6.3.6 obliga al rector a elaborar el flujo de caja anual estimado mes a mes y a presentar los informes de ejecución por lo menos trimestralmente al consejo directivo."),
      ("solo debe rendir el informe de ejecución al final de la vigencia fiscal, ante las autoridades educativas de la entidad territorial certificada.",
       "Es incorrecta. El informe al final de la vigencia ante la entidad territorial sí existe (numeral 8), pero es adicional: no reemplaza los informes periódicos al consejo directivo, que deben presentarse por lo menos cada trimestre."),
      ("debe presentar los informes de ejecución al consejo académico cada semestre, porque allí se priorizan los proyectos de inversión.",
       "Es incorrecta. El consejo académico no tiene funciones sobre el Fondo de Servicios Educativos y la periodicidad tampoco es semestral. Los informes se presentan al consejo directivo, que aprueba el presupuesto, por lo menos trimestralmente.")],
     "A",
     "El artículo 2.3.1.6.3.6 del Decreto 1075 (Decreto 4791 de 2008) enumera las responsabilidades del rector frente al Fondo de Servicios Educativos. El numeral 2 le exige elaborar el flujo de caja anual estimado mes a mes y presentar los informes de ejecución «por lo menos trimestralmente al consejo directivo». Además, el numeral 8 le pide presentar al final de cada vigencia el informe de ejecución a las autoridades de la entidad territorial. La representante tiene razón: el consejo directivo, que aprueba el presupuesto, debe recibir informes trimestrales. Retenga la instancia (consejo directivo) y la frecuencia mínima (trimestral).",
     "Decreto 1075 de 2015, art. 2.3.1.6.3.6, numerales 2 y 8.",
     "Fondo de Servicios Educativos: flujo de caja mes a mes e informes de ejecución al consejo directivo por lo menos cada trimestre.",
     [(D1075, "2. Elaborar el flujo de caja anual del Fondo de Servicios Educativos estimado mes a mes, hacer los ajustes correspondientes y presentar los informes de ejecución por lo menos trimestralmente al consejo directivo.", "Decreto 1075, art. 2.3.1.6.3.6, num. 2"),
      (D1075, "8. Presentar, al final de cada vigencia fiscal a las autoridades educativas de la respectiva entidad territorial certificada, el informe de ejecución presupuestal", "Decreto 1075, art. 2.3.1.6.3.6, num. 8")],
     "Fondo de Servicios Educativos")

# ------------------------------------------------------------ GAC-SEGUIM · comisiones de seguimiento
caso("CK198", "La comisión de evaluación",
     "En la primera reunión del consejo académico, un docente con muchos años en la institución afirma que la norma obliga a conformar "
     "una comisión de evaluación y promoción por cada grado, presidida por el rector. Otro docente le responde que esas comisiones "
     "desaparecieron con el Decreto 1290 y que ya no se pueden crear. El rector le pide a usted, como coordinador, aclarar qué dice la "
     "norma vigente compilada en el Decreto 1075.")
item("CO235", "CK198", "GAC-SEGUIM", 3,
     "Según el artículo 2.3.3.3.3.11 del Decreto 1075, lo que usted aclara es que",
     [("la norma obliga a conformar una comisión de evaluación y promoción por cada grado, presidida por el rector o por su delegado.",
       "Es incorrecta. La norma vigente no impone una comisión por grado ni dice quién la preside. Deja a criterio del establecimiento crear comisiones u otras instancias de seguimiento, si lo considera pertinente."),
      ("el establecimiento puede crear comisiones u otras instancias de seguimiento a la evaluación y promoción, si lo considera pertinente.",
       "Es correcta. El numeral 5 del artículo 2.3.3.3.3.11 dice que el establecimiento debe crear comisiones u otras instancias para el seguimiento de la evaluación y promoción, si lo considera pertinente. Es una decisión institucional, ni prohibida ni obligatoria."),
      ("las comisiones ya no existen y el seguimiento a la evaluación y a la promoción de los estudiantes le corresponde solo al consejo directivo.",
       "Es incorrecta. La norma no prohíbe las comisiones; las permite si el establecimiento lo considera pertinente. El consejo directivo sí decide las reclamaciones sobre evaluación o promoción, pero eso no lo convierte en el único responsable del seguimiento.")],
     "B",
     "Este es un error frecuente entre docentes formados con normas anteriores. El artículo 2.3.3.3.3.11 del Decreto 1075 (Decreto 1290 de 2009, art. 11) dice que el establecimiento debe «crear comisiones u otras instancias para realizar el seguimiento de los procesos de evaluación y promoción de los estudiantes, si lo considera pertinente». La clave está en la última frase: no son obligatorias ni están prohibidas. El mismo artículo pide analizar periódicamente los informes de evaluación para identificar prácticas que afecten el desempeño. Los dos docentes del caso convierten una facultad en una obligación o en una prohibición.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.11, numerales 5 y 8 (Decreto 1290 de 2009, art. 11).",
     "Comisiones de evaluación y promoción: el establecimiento las crea si lo considera pertinente (ni obligatorias ni prohibidas).",
     [(D1075, "5. Crear comisiones u otras instancias para realizar el seguimiento de los procesos de evaluación y promoción de los estudiantes, si lo considera pertinente.", "Decreto 1075, art. 2.3.3.3.3.11, num. 5"),
      (D1075, "7. A través de consejo directivo servir de instancia para decidir sobre reclamaciones que presenten los estudiantes o sus padres de familia en relación con la evaluación o promoción.", "Decreto 1075, art. 2.3.3.3.3.11, num. 7")],
     "Seguimiento académico")

# ------------------------------------------------------------ GAC-ACOMP · análisis de informes con el área (ascenso 2024)
caso("CK199", "Ciencias naturales en sexto",
     "Al cerrar el primer periodo, los informes muestran que casi la mitad de los estudiantes de sexto perdió ciencias naturales, y que la "
     "mayoría de esas pérdidas se concentra en dos de los cuatro grupos. En la reunión del área, los docentes atribuyen los resultados a "
     "que los estudiantes «llegan sin bases de primaria» y proponen aplicar un examen de recuperación al final del periodo siguiente.")
item("CO236", "CK199", "GAC-ACOMP", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("orientar en la reunión del área el análisis de los informes por grupo, identificar prácticas que puedan explicar la diferencia y acordar ajustes con seguimiento.",
       "Es correcta (nivel avanzado). Usa los informes para identificar prácticas escolares que puedan afectar el desempeño, como pide el Decreto 1075, y orienta la reunión de área hacia la coherencia de las prácticas, con acuerdos y seguimiento."),
      ("aprobar el examen de recuperación propuesto por el área y pedir a los docentes de sexto talleres de refuerzo para los estudiantes que perdieron.",
       "Es incorrecta (nivel satisfactorio). Ofrece apoyo a los estudiantes, pero acepta la explicación del área sin analizar los informes. La diferencia entre grupos sugiere revisar las prácticas, y esta opción no lo hace."),
      ("informar al rector sobre los dos grupos con más pérdidas y solicitarle un llamado de atención escrito para los docentes que los tienen a cargo.",
       "Es incorrecta (nivel inferior). Convierte el seguimiento académico en un asunto disciplinario sin analizar causas ni acompañar. El análisis de informes busca mejorar las prácticas, no señalar responsables.")],
     "A",
     "El artículo 2.3.3.3.3.11 del Decreto 1075 pide al establecimiento «analizar periódicamente los informes de evaluación con el fin de identificar prácticas escolares que puedan estar afectando el desempeño de los estudiantes». La Resolución 3842 le asigna al coordinador orientar las reuniones de área para promover la coherencia de las prácticas pedagógicas. En el caso, la concentración de pérdidas en dos grupos es una señal de que la explicación «llegan sin bases» no alcanza. El nivel avanzado analiza con el área, acuerda ajustes y hace seguimiento; el satisfactorio apoya a los estudiantes sin revisar prácticas, y el inferior señala a los docentes.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.11, num. 8; Resolución 3842 de 2022, 1.3.1, función 10.",
     "Malos resultados concentrados: analizar informes con el área, revisar prácticas, acordar ajustes y hacer seguimiento.",
     [(D1075, "8. Analizar periódicamente los informes de evaluación con el fin de identificar prácticas escolares que puedan estar afectando el desempeño de los estudiantes, e introducir las modificaciones que sean necesarias para mejorar.", "Decreto 1075, art. 2.3.3.3.3.11, num. 8"),
      (R3842, "Orientar las reuniones de área, de ciclos y de otros equipos pedagógicos escolares, para promover la coherencia de las prácticas pedagógicas", "Resolución 3842, 1.3.1, función 10")],
     "Acompañamiento pedagógico", "ascenso 2024")

# ------------------------------------------------------------ GCO-CONV · funciones pedagógicas del comité
caso("CK200", "La cancha del descanso",
     "En el comité escolar de convivencia se analiza que, desde hace un mes, en cada descanso hay discusiones y empujones entre grupos de "
     "sexto y séptimo por el uso de la cancha. No ha habido lesiones ni daño a la salud. La orientadora propone una estrategia en la que "
     "educación física, ética y ciencias sociales trabajen juntas con los estudiantes acuerdos de uso del espacio. Un docente integrante "
     "opina que eso no le corresponde al comité.")
item("CO237", "CK200", "GCO-CONV", 2,
     "Según el artículo 13 de la Ley 1620 de 2013, lo que usted como integrante del comité sostiene es que",
     [("la propuesta debe ir solo al consejo académico, porque el comité se limita a atender los casos que le llegan a través de la Ruta de Atención.",
       "Es incorrecta. El consejo académico organiza el plan de estudios, pero la Ley 1620 también le asigna al comité proponer, analizar y viabilizar estrategias pedagógicas que articulen áreas. El comité no se limita a atender casos."),
      ("el comité debe activar la Ruta de Atención Integral y remitir las disputas por la cancha a otras autoridades del Sistema.",
       "Es incorrecta. Activar la Ruta ante otras autoridades procede cuando la situación trasciende el ámbito escolar o reviste las características de una conducta punible. Las discusiones por la cancha, sin lesiones, se atienden dentro del establecimiento."),
      ("el comité puede proponer, analizar y viabilizar estrategias pedagógicas que articulen áreas para mejorar las formas de relacionarse.",
       "Es correcta. El numeral 8 del artículo 13 de la Ley 1620 le asigna al comité proponer, analizar y viabilizar estrategias pedagógicas que articulen diferentes áreas para determinar más y mejores maneras de relacionarse.")],
     "C",
     "El comité escolar de convivencia no solo atiende casos. Entre sus funciones (Ley 1620, art. 13) está liderar estrategias para promover la convivencia y «proponer, analizar y viabilizar estrategias pedagógicas que permitan la flexibilización del modelo pedagógico y la articulación de diferentes áreas de estudio». La propuesta de la orientadora encaja en esa función. Activar la Ruta ante otras autoridades (numeral 5) se reserva para situaciones que no puede resolver el comité porque trascienden el ámbito escolar o constituyen una posible conducta punible. La CNSC suele contrastar la función preventiva y pedagógica del comité con la idea de que solo sanciona o remite.",
     "Ley 1620 de 2013, art. 13, numerales 5, 6 y 8.",
     "El comité de convivencia también propone estrategias pedagógicas que articulan áreas; activar la Ruta es para lo que trasciende la escuela.",
     [(L1620, "8. Proponer, analizar y viabilizar estrategias pedagógicas que permitan la flexibilización del modelo pedagógico y la articulación de diferentes áreas de estudio que lean el contexto educativo y su pertinencia en la comunidad para determinar más y mejores maneras de relacionarse en la construcción de la ciudadanía.", "Ley 1620, art. 13, num. 8"),
      (L1620, "6. Liderar el desarrollo de estrategias e instrumentos destinados a promover y evaluar la convivencia escolar", "Ley 1620, art. 13, num. 6"),
      (L1620, "porque trascienden del ámbito escolar, y revistan las características de la comisión de una conducta punible", "Ley 1620, art. 13, num. 5")],
     "Comité escolar de convivencia")

# ------------------------------------------------------------ GCO-INCL · SIEE con enfoque inclusivo (ascenso 2024)
caso("CK201", "Un solo examen para todos",
     "Al revisar las quejas del periodo, usted encuentra que tres estudiantes con discapacidad, de grados distintos y con PIAR elaborados, "
     "presentaron las mismas evaluaciones escritas que sus compañeros, sin ninguno de los ajustes previstos en sus PIAR. Los docentes "
     "explican que el SIEE de la institución fija «un mismo criterio para todos» y que cambiar las pruebas sería injusto con los demás. "
     "El SIEE no menciona la educación inclusiva.")
item("CO238", "CK201", "GCO-INCL", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("pedir a cada docente que, en adelante, aplique en las evaluaciones de estos tres estudiantes los ajustes previstos en sus PIAR.",
       "Es incorrecta (nivel satisfactorio). Resuelve el caso de los tres estudiantes, lo cual es necesario, pero deja intacto un SIEE que no tiene enfoque inclusivo. La causa institucional se mantiene y el problema puede repetirse con otros estudiantes."),
      ("liderar con el consejo académico la revisión del SIEE con enfoque inclusivo y de diseño universal, y hacer seguimiento a los ajustes de los PIAR.",
       "Es correcta (nivel avanzado). Atiende la causa institucional, porque el Decreto 1421 obliga a revisar el SIEE con enfoque inclusivo y diseño universal, y asegura con docentes y directivos el seguimiento a los aprendizajes de estos estudiantes."),
      ("mantener las mismas evaluaciones para todos los estudiantes, porque el SIEE vigente fue aprobado y aplica un único criterio de equidad.",
       "Es incorrecta (nivel inferior). Confunde equidad con trato idéntico y desconoce los ajustes razonables definidos en los PIAR. El SIEE vigente debe revisarse con enfoque inclusivo; no puede usarse para negar los apoyos.")],
     "B",
     "El Decreto 1421 de 2017 (art. 2.3.3.5.2.3.1, literal c) obliga a los establecimientos a «revisar el sistema institucional de evaluación de los aprendizajes, con enfoque de educación inclusiva y diseño universal de los aprendizajes», y a hacer seguimiento al desarrollo y los aprendizajes de los estudiantes con discapacidad con la participación de docentes de aula, docentes de apoyo y directivos. En el caso, la falla se repite en tres grados por una misma causa: el SIEE. El nivel avanzado corrige esa causa y acompaña el seguimiento; el satisfactorio arregla solo los tres casos, y el inferior usa el SIEE para negar los ajustes.",
     "Decreto 1421 de 2017, art. 2.3.3.5.2.3.1, literal c, numerales 8 y 11.",
     "Si la falla viene del SIEE, el nivel avanzado revisa el SIEE con enfoque inclusivo y DUA, y hace seguimiento a los PIAR.",
     [(D1421, "11. Revisar el sistema institucional de evaluación de los aprendizajes, con enfoque de educación inclusiva y diseño universal de los aprendizajes.", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. c, num. 11"),
      (D1421, "8. Hacer seguimiento al desarrollo y los aprendizajes de los estudiantes con discapacidad de acuerdo con lo establecido en su sistema institucional de evaluación de los aprendizajes, con la participación de los docentes de aula, docentes de apoyo y directivos docentes", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. c, num. 8")],
     "Educación inclusiva", "ascenso 2024")

# ------------------------------------------------------------ PSI-COMRI · comunicación y relaciones interpersonales
caso("CK202", "El cambio de horario",
     "A mitad de semestre, por un ajuste en la planta, se modificó el horario de la jornada de la tarde. En la sala de profesores, un "
     "docente le reclama a usted en voz alta, delante de varios colegas, que el cambio lo perjudica y que «nadie le preguntó nada». "
     "Usted participó en la elaboración del nuevo horario, que ya fue aprobado por el rector.")
item("CO239", "CK202", "PSI-COMRI", 2,
     "La actuación que mejor demuestra la competencia de comunicación y relaciones interpersonales es",
     [("contestarle en ese mismo momento, ante los colegas, que el horario ya fue aprobado por el rector y que todos los docentes deben cumplirlo por igual.",
       "Es incorrecta. Da una respuesta cierta, pero cierra la conversación sin escuchar y frente a los colegas, lo que tensiona la relación. No hay escucha ni preguntas que permitan entender qué le afecta al docente."),
      ("enviarle más tarde un mensaje escrito con los criterios del cambio, para evitar una discusión que afecte el clima de la sala.",
       "Es incorrecta. Explica los criterios, pero evita la conversación y deja sin escuchar el reclamo del docente. La comunicación escrita sirve como complemento, no para eludir el diálogo cuando hay un malestar personal."),
      ("invitarlo a conversar en privado, escuchar sus razones, preguntarle qué le afecta y explicarle con claridad los criterios del cambio.",
       "Es correcta. Escucha con atención, hace preguntas que aclaran la situación y expresa argumentos de forma clara y respetuosa, en un espacio adecuado. Así se mantienen las relaciones cordiales y basadas en la confianza.")],
     "C",
     "La guía de orientación de la CNSC describe la competencia de comunicación y relaciones interpersonales como la habilidad para intercambiar ideas «con efectividad y empatía», favoreciendo relaciones «cordiales, asertivas y basadas en la confianza». Se manifiesta cuando el directivo escucha con atención, comprende los puntos de vista de los demás, hace preguntas claras que aclaran la situación y expresa sus argumentos de forma clara y respetuosa. La opción correcta reúne esas conductas y elige un espacio privado. Responder con autoridad frente a todos o evitar la conversación con un mensaje son las dos trampas típicas.",
     "Guía de orientación al aspirante CNSC (2022), competencia «Comunicación y relaciones interpersonales».",
     "Comunicación: escuchar, preguntar para aclarar y explicar con respeto; ni imponer en público ni evadir.",
     [(GCNSC, "escucha con atención y comprende puntos de vista de los demás, demostrando tolerancia frente a diferentes opiniones; realiza preguntas claras, concretas y que permiten aclarar una idea o situación", "Guía de orientación CNSC 2022, comunicación y relaciones interpersonales"),
      (GCNSC, "favoreciendo las relaciones interpersonales cordiales, asertivas y basadas en la confianza", "Guía de orientación CNSC 2022, comunicación y relaciones interpersonales")],
     "Psicotécnica directiva")

orden = [f"CO{n}" for n in range(228, 240)]
items.sort(key=lambda it: orden.index(it["id"]))
lote = {"id": "coord-2026-12-25", "fecha": "2026-12-25", "cargo": "coordinador",
        "nota": "Lectura K034 (Guía 34, Cuadro No. 4 y principios de la autoevaluación institucional) con cinco ítems (GDI-MEJORA). Rota GDI-ROL (Decreto 1278, art. 6), GAF-FONDOS, GAC-SEGUIM, GAC-ACOMP, GCO-CONV, GCO-INCL y PSI-COMRI. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-25.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
