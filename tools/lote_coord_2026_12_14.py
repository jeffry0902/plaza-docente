# -*- coding: utf-8 -*-
"""Decimotercer lote de coordinación (2026-12-14). Cubre la lectura K026 (Guía 34: características de un establecimiento
que mejora continuamente —usa información para decidir, sabe que los cambios sostenibles requieren tiempo—, Cuadro No. 2
de características del rector y definición de la gestión directiva) con cinco ítems: GDI-MEJORA (2), GDI-AREAS, GAC-ACOMP
y PSI-LID. Rota además GDI-PEI (Decreto 1075: adopción del PEI), GDI-GOB (Decreto 1075: consejo de padres), GAC-SIEE
(Decreto 1075: graduación), GAF-FONDOS (Decreto 1075: adiciones presupuestales), GAF-TALENTO (Decreto 1278: permisos),
GCO-CONV (Ley 1620: espacio de conciliación del comité) y GCO-INCL (Decreto 1421: historia escolar en el traslado).
Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada opción es un nivel de desempeño; la correcta es la
de nivel avanzado).
Genera data/lotes/coord-2026-12-14.json. Citas: texto literal de fuentes/."""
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


G34, D1075, D1278 = "guia34_mineducacion_2008", "decreto_1075_2015", "decreto_1278_2002"
L1620, D1421, R3842 = "ley_1620_2013", "decreto_1421_2017", "resolucion_3842_2022_ocr"

# ------------------------------------------------------------ K026 · Guía 34, características institucionales
caso("CK134", "Un año sin resultados",
     "La institución termina el primer año de su plan de mejoramiento. La meta de comprensión lectora no se alcanzó: los resultados "
     "internos casi no cambiaron, aunque la meta de asistencia sí se cumplió. En la sesión del consejo directivo, un integrante afirma que "
     "«el plan fracasó» y propone desecharlo y formular uno completamente nuevo. El rector le pide a usted, como coordinador, presentar "
     "una propuesta sustentada en la Guía 34.")
item("CO168", "CK134", "GDI-MEJORA", 3,
     "De acuerdo con las características de un establecimiento que mejora continuamente según la Guía 34, la propuesta que usted presenta es",
     [("mantener el plan sin modificaciones durante dos años más, porque los procesos de mejoramiento tardan en mostrar sus resultados.",
       "Es incorrecta. Acierta en que el mejoramiento puede tardar dos o tres años, pero omite la otra mitad de la característica: el seguimiento sistemático sirve justamente para ajustar metas y acciones donde no se avanzó como se esperaba."),
      ("mantener el plan y hacer un seguimiento sistemático para identificar en qué no se avanzó y ajustar las metas y las acciones.",
       "Es correcta. Combina las dos ideas de la Guía 34: los cambios sostenibles requieren tiempo, por lo que no se desecha el plan al primer año, y el seguimiento sistemático permite ajustar las metas y acciones que no avanzaron."),
      ("formular un plan nuevo con otras metas de lectura, porque una meta que no se alcanzó en un año muestra que el plan no funcionó.",
       "Es incorrecta. Desconoce que los procesos de mejoramiento pueden necesitar por lo menos dos o tres años para evidenciar resultados. Desechar el plan al primer año impide consolidar lo que ya funciona, como la meta de asistencia.")],
     "B",
     "La Guía 34 describe al establecimiento que mejora continuamente como uno que «sabe que los cambios sostenibles requieren tiempo»: reconoce que los procesos de mejoramiento pueden necesitar, por lo menos, dos o tres años para evidenciar resultados. Pero esa paciencia no es pasividad: el mismo apartado exige un seguimiento sistemático para detectar en qué no se ha avanzado de la manera esperada y qué se debe hacer para ajustar las metas y acciones. Por eso la respuesta combina las dos ideas. La trampa más fuerte es la opción que solo toma el dato de los dos o tres años y congela el plan.",
     "Guía 34 MEN (2008), 1.8, «Sabe que los cambios sostenibles requieren tiempo».",
     "Mejoramiento: dos o tres años para ver resultados + seguimiento sistemático para ajustar metas y acciones. Ni desechar ni congelar.",
     [(G34, "Reconoce que los procesos de mejoramiento pueden necesitar, por lo menos, dos o tres años para evidenciar resultados.", "Guía 34, 1.8"),
      (G34, "Hace un seguimiento sistemático para detectar el estado de las cosas: en qué no se ha avanzado de la manera esperada y qué se debe hacer para ajustar las metas y acciones.", "Guía 34, 1.8")],
     "Gestión directiva")

caso("CK135", "Decidir con datos",
     "El equipo directivo debe definir en qué concentrar las jornadas pedagógicas del segundo semestre. Cada docente propone un tema según "
     "su impresión: unos dicen que el problema es la indisciplina, otros que los estudiantes faltan mucho y otros que no alcanza el tiempo de clase. "
     "La institución no tiene consolidados la asistencia, sus causas ni el tiempo efectivo de clase. El rector le encarga a usted organizar la decisión.")
item("CO169", "CK135", "GDI-MEJORA", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("aplicar una encuesta a los docentes sobre el problema que consideran más grave y priorizar el tema que obtenga más votos en la encuesta.",
       "Es incorrecta (nivel mínimo). Consulta al equipo, pero decide con percepciones y no con datos. La Guía 34 pide que las decisiones sean consistentes con los problemas que se pretende resolver, y una votación de impresiones no lo garantiza."),
      ("revisar las notas del primer semestre por área y decidir la jornada según las áreas con más estudiantes reprobados en el semestre.",
       "Es incorrecta (nivel satisfactorio). Usa un dato real, pero solo uno: deja por fuera la asistencia y sus causas, el uso del tiempo escolar y el manejo de la convivencia, que son justo las hipótesis que plantean los docentes."),
      ("consolidar registros de asistencia y sus causas, resultados, tiempo efectivo y convivencia, y analizarlos con el equipo para decidir.",
       "Es correcta (nivel avanzado). Responde a la Guía 34: dispone de registros actualizados sobre asistencia y causas de ausentismo, resultados, uso efectivo del tiempo y convivencia, y los usa para que la decisión sea consistente con el problema.")],
     "C",
     "La Guía 34 señala que un establecimiento que mejora continuamente «utiliza información para tomar decisiones»: usa datos para que las decisiones sean consistentes con los problemas que pretende resolver y dispone de registros actualizados sobre la asistencia y las causas de ausentismo, los resultados académicos, el uso efectivo del tiempo escolar y el manejo de los problemas de convivencia, entre otros. En el caso, las tres hipótesis de los docentes coinciden con esos registros, que no están consolidados. El nivel avanzado construye esa información y la analiza con el equipo; el satisfactorio usa un solo dato y el mínimo decide por votación de impresiones.",
     "Guía 34 MEN (2008), 1.8, «Utiliza información para tomar decisiones».",
     "Decidir con datos: asistencia y causas de ausentismo, resultados, uso del tiempo escolar y convivencia, con registros actualizados.",
     [(G34, "Usa datos e información para que las decisiones sean consistentes con los problemas que pretende resolver.", "Guía 34, 1.8"),
      (G34, "Dispone de registros actualizados sobre aspectos como la asistencia y las causas de ausentismo de los estudiantes, los resultados académicos de los alumnos, el uso efectivo del tiempo escolar", "Guía 34, 1.8")],
     "Gestión directiva", "ascenso 2024")

caso("CK136", "Un hallazgo sin casilla",
     "En la autoevaluación institucional, las encuestas muestran que la mayoría de docentes y estudiantes no conoce la misión ni la visión, "
     "que no hay un horizonte compartido sobre hacia dónde va la institución y que no existen acuerdos de trabajo con la alcaldía ni con las "
     "empresas del sector. Al consolidar los resultados, el equipo de gestión no se pone de acuerdo sobre el área en la que debe registrar el hallazgo.")
item("CO170", "CK136", "GDI-AREAS", 2,
     "Según la definición de las áreas de gestión de la Guía 34, usted le explica al equipo que el hallazgo corresponde a la gestión",
     [("directiva, porque se centra en el direccionamiento estratégico, la cultura, el clima, el gobierno escolar y las relaciones con el entorno.",
       "Es correcta. La Guía 34 define la gestión directiva como la manera en que el establecimiento es orientado, centrada en el direccionamiento estratégico, la cultura, el clima, el gobierno escolar y las relaciones con el entorno."),
      ("de la comunidad, porque se ocupa de la relación de la institución con la alcaldía, las empresas y los demás actores externos del sector.",
       "Es incorrecta. La gestión de la comunidad atiende la participación, la convivencia, la inclusión y la proyección a la comunidad. El hallazgo trata del horizonte institucional y de las alianzas con el entorno, que la Guía 34 pone en la gestión directiva."),
      ("académica, porque el desconocimiento de la misión y de la visión afecta directamente lo que los docentes enseñan en cada aula.",
       "Es incorrecta. Aunque el horizonte institucional orienta la enseñanza, la gestión académica se ocupa del diseño pedagógico, las prácticas de aula y el seguimiento académico. La misión, la visión y las relaciones con el entorno son de la gestión directiva.")],
     "A",
     "La Guía 34 define la gestión directiva como «la manera como el establecimiento educativo es orientado» y precisa que se centra en el direccionamiento estratégico, la cultura institucional, el clima y el gobierno escolar, además de las relaciones con el entorno. El hallazgo reúne dos de esos elementos: el desconocimiento de la misión y la visión (direccionamiento estratégico) y la ausencia de acuerdos con la alcaldía y las empresas (relaciones con el entorno). El distractor más atractivo es la gestión de la comunidad, porque menciona actores externos, pero las alianzas con el entorno son parte de la gestión directiva.",
     "Guía 34 MEN (2008), 1.10, áreas de gestión.",
     "Gestión directiva = direccionamiento estratégico, cultura, clima, gobierno escolar y relaciones con el entorno.",
     [(G34, "Gestión directiva: se refiere a la manera como el establecimiento educativo es orientado.", "Guía 34, 1.10"),
      (G34, "Esta área se centra en el direccionamiento estratégico, la cultura institucional, el clima y el gobierno escolar, además de las relaciones con el entorno.", "Guía 34, 1.10")],
     "Áreas de gestión")

caso("CK137", "La retroalimentación que esperaba a noviembre",
     "En marzo, durante el acompañamiento de aula, usted observa que una docente de ciencias evalúa solo con exámenes escritos al final "
     "de cada unidad, sin devolver comentarios a los estudiantes. Usted tomó nota y pensaba conversarlo con ella al cerrar el año, en la "
     "evaluación anual de desempeño. Varios estudiantes del curso ya muestran bajo rendimiento en el primer periodo.")
item("CO171", "CK137", "GAC-ACOMP", 2,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("reunirse con la docente en estos días, retroalimentar lo observado con ejemplos de evaluación formativa y acordar otro acompañamiento.",
       "Es correcta (nivel avanzado). Da una retroalimentación pertinente y oportuna, ahora y no en noviembre, centrada en la práctica evaluativa observada, y prevé un nuevo acompañamiento para verificar que la docente pueda superar la dificultad."),
      ("enviarle esta semana un correo con las observaciones de la clase y un documento sobre evaluación formativa para que lo lea por su cuenta.",
       "Es incorrecta (nivel satisfactorio). Es oportuna porque no espera a fin de año, pero se queda en una comunicación de una vía: no hay diálogo sobre la práctica ni un seguimiento acordado que permita ver si la dificultad se supera."),
      ("registrar las observaciones de la clase en el formato del docente y tratarlas con ella en la evaluación anual de desempeño de noviembre.",
       "Es incorrecta (nivel mínimo). Deja evidencia, pero la retroalimentación llega cuando ya no sirve: los estudiantes del curso habrán pasado todo el año con una evaluación que no les devuelve información para mejorar.")],
     "A",
     "Entre las características del directivo de un establecimiento en mejoramiento continuo, el Cuadro No. 2 de la Guía 34 señala que evalúa periódicamente el desempeño de docentes, directivos y personal administrativo, y les da retroalimentación pertinente y oportuna para que puedan superar sus dificultades. La palabra clave del caso es «oportuna»: la dificultad se vio en marzo y ya afecta a los estudiantes. El nivel avanzado retroalimenta ahora, en diálogo y con un seguimiento acordado; el satisfactorio es oportuno pero de una sola vía, y el mínimo aplaza la retroalimentación a la evaluación anual.",
     "Guía 34 MEN (2008), Cuadro No. 2, Características del rector o director.",
     "Retroalimentación al docente: periódica, pertinente y oportuna, en diálogo y con seguimiento. No esperar a la evaluación anual.",
     [(G34, "Evalúa periódicamente el desempeño de docentes, directivos y personal administrativo, y les da retroalimentación pertinente y oportuna para que puedan superar sus dificultades.", "Guía 34, Cuadro No. 2")],
     "Acompañamiento pedagógico", "ascenso 2024")

caso("CK145", "El ausentismo que «no depende de nosotros»",
     "En la reunión de seguimiento, los docentes de la sede rural explican que el ausentismo de sus estudiantes se debe a la distancia, al "
     "trabajo en las fincas y a la falta de transporte, y concluyen que «eso no depende de nosotros». El rector le pide a usted, como coordinador "
     "de la sede, liderar una respuesta del equipo.")
item("CO179", "CK145", "PSI-LID", 2,
     "La actuación que mejor demuestra la competencia de liderazgo es",
     [("esperar la respuesta de la secretaría de educación sobre el transporte, porque las causas principales del ausentismo están fuera del alcance de la sede.",
       "Es incorrecta. Reconoce que hay causas externas, pero se queda en la impotencia: renuncia a actuar sobre lo que sí está al alcance del equipo mientras llega una solución que no depende de la institución."),
      ("organizar con el equipo acciones sobre lo que la sede sí controla, como el seguimiento diario de la asistencia y el contacto con las familias.",
       "Es correcta. Dirige los esfuerzos a los aspectos en los que la sede puede incidir y lo hace con el equipo, lo que crea capacidad en los docentes para afrontar la dificultad, como describe la Guía 34 del directivo que lidera."),
      ("asumir personalmente el contacto con todas las familias de los estudiantes ausentes, para no recargar a los docentes con más tareas.",
       "Es incorrecta. Actúa sobre algo que la sede controla, pero concentra la tarea en el coordinador: no crea capacidad en el equipo y la estrategia desaparece si el coordinador se ausenta o cambia de sede.")],
     "B",
     "El liderazgo es una de las competencias comportamentales que la Resolución 3842 exige al directivo docente. El Cuadro No. 2 de la Guía 34 lo concreta en dos rasgos: el directivo dirige sus esfuerzos a los aspectos en los que puede incidir y no se siente impotente ante los problemas que no puede solucionar, y crea capacidad en todos sus colaboradores para afrontar las dificultades. En el caso, el transporte no depende de la sede, pero el seguimiento de la asistencia y el contacto con las familias sí. La respuesta que mejor demuestra liderazgo actúa allí y lo hace con el equipo, no en solitario.",
     "Guía 34 MEN (2008), 1.8 y Cuadro No. 2.",
     "Liderazgo: actuar sobre lo que sí se puede incidir y crear capacidad en el equipo; ni impotencia ni hacerlo todo solo.",
     [(G34, "Dirige sus esfuerzos a los aspectos en los que puede incidir. No se siente impotente ante los problemas que no puede solucionar.", "Guía 34, Cuadro No. 2"),
      (G34, "Crea capacidad en todos sus colaboradores para afrontar las dificultades.", "Guía 34, 1.8"),
      (R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3")],
     "Psicotécnica directiva")

# ------------------------------------------------------------ GDI-PEI · adopción del PEI
caso("CK138", "Un componente nuevo del PEI",
     "La institución quiere incorporar a su PEI las estrategias para articularse con las expresiones culturales locales, como el joropo y "
     "las fiestas de la región. El rector le propone a usted redactar el texto con los docentes de artes y sociales durante esta semana y "
     "llevarlo al consejo directivo el viernes para que lo adopte de una vez.")
item("CO172", "CK138", "GDI-PEI", 2,
     "Según el artículo 2.3.3.1.4.2 del Decreto 1075, usted le explica al rector que el procedimiento que corresponde es",
     [("que el consejo académico formule la propuesta con los docentes de las áreas, y el consejo directivo la adopte y la remita a la secretaría.",
       "Es incorrecta. Restringe la formulación a los docentes y agrega un trámite ante la secretaría que el artículo no contempla. La formulación y deliberación la convoca el consejo directivo con todos los estamentos de la comunidad."),
      ("que el rector y el equipo directivo redacten la propuesta, la consulten con la asamblea de padres y el consejo directivo la adopte.",
       "Es incorrecta. Una consulta a los padres no reemplaza la deliberación de todos los estamentos en forma equitativa, y omite la revisión del consejo directivo en consulta con el consejo académico antes de adoptar el componente."),
      ("que el consejo directivo convoque a todos los estamentos a deliberar, y luego revise la propuesta con el consejo académico y la adopte.",
       "Es correcta. Sigue las etapas del artículo: formulación y deliberación con participación equitativa de los estamentos, convocada por el consejo directivo, y adopción por este en consulta con el consejo académico, con su divulgación.")],
     "C",
     "El artículo 2.3.3.1.4.2 del Decreto 1075 establece que la adopción del PEI se hace mediante un proceso de participación de los estamentos de la comunidad educativa. Primero, la formulación y deliberación: el consejo directivo convoca grupos en los que participen en forma equitativa miembros de los diversos estamentos. Después, la adopción: el consejo directivo, en consulta con el consejo académico, revisa la propuesta, la integra en un todo coherente, la adopta y la divulga. Además, el consejo directivo señala las fechas límites dejando suficiente tiempo para la deliberación. Redactar en una semana con dos áreas y adoptar el viernes se salta la deliberación.",
     "Decreto 1075 de 2015, art. 2.3.3.1.4.2, numerales 1, 2 y 4.",
     "Adopción del PEI: deliberación de todos los estamentos (convoca el consejo directivo) → revisión con el consejo académico → adopción y divulgación.",
     [(D1075, "Con tal fin el Consejo Directivo convocará diferentes grupos donde participen en forma equitativa miembros de los diversos estamentos de la comunidad educativa, para que deliberen sobre las iniciativas que les sean presentadas.", "Decreto 1075, art. 2.3.3.1.4.2, num. 1"),
      (D1075, "la propuesta será sometida a la consideración del Consejo Directivo que en consulta con el Consejo Académico procederá a revisarla", "Decreto 1075, art. 2.3.3.1.4.2, num. 2")],
     "PEI y autonomía institucional")

# ------------------------------------------------------------ GDI-GOB · consejo de padres
caso("CK139", "El primer consejo de padres",
     "Es la tercera semana del año escolar y usted organiza con el rector la instalación del consejo de padres de familia. El rector propone "
     "que usted presida las sesiones «para orientarlas» y que se cobre una cuota voluntaria de afiliación para financiar sus actividades. "
     "Un padre pregunta, además, quién elige al padre de familia que participará en la comisión de evaluación y promoción.")
item("CO173", "CK139", "GDI-GOB", 3,
     "De acuerdo con los artículos 2.3.4.6 y 2.3.4.7 del Decreto 1075, la orientación correcta es que",
     [("las sesiones las preside un padre elegido por ellos, no se fijan cuotas de afiliación y el consejo elige al padre de la comisión.",
       "Es correcta. El artículo 2.3.4.6 dice que las sesiones las preside un padre elegido por ellos mismos y prohíbe cuotas de afiliación o contribución de cualquier especie; el 2.3.4.7 le asigna al consejo elegir al padre de la comisión."),
      ("las sesiones las preside el rector o su delegado, no se fijan cuotas de afiliación y el consejo elige al padre de la comisión.",
       "Es incorrecta. Acierta en las cuotas y en la elección del padre de la comisión, pero el consejo de padres no lo preside el rector ni el coordinador: lo preside un padre de familia elegido por los mismos integrantes."),
      ("las sesiones las preside un padre elegido por ellos, la cuota voluntaria se aprueba en asamblea y la asociación elige al de la comisión.",
       "Es incorrecta. Acierta en quién preside, pero la norma prohíbe cuotas de afiliación o contribución económica de ninguna especie, aunque se llamen voluntarias, y la elección del padre de la comisión es función del consejo de padres.")],
     "A",
     "El ítem exige verificar tres afirmaciones en dos artículos del Decreto 1075. El artículo 2.3.4.6 establece que para pertenecer al consejo de padres no se podrán establecer cuotas de afiliación o contribución económica de ninguna especie y que sus sesiones son presididas por un padre de familia elegido por ellos mismos. El artículo 2.3.4.7, literal i, asigna al consejo de padres la función de elegir al padre de familia que participará en la comisión de evaluación y promoción. Cada distractor acierta en dos elementos y falla en uno: el rector convoca las sesiones, pero no las preside, y la asociación de padres es una entidad distinta.",
     "Decreto 1075 de 2015, arts. 2.3.4.6 y 2.3.4.7, literal i.",
     "Consejo de padres: lo preside un padre elegido por ellos, sin cuotas de ninguna especie; elige al padre de la comisión de evaluación y promoción.",
     [(D1075, "para pertenecer a él no se podrán establecer cuotas de afiliación o contribución económica de ninguna especie.", "Decreto 1075, art. 2.3.4.6"),
      (D1075, "Las sesiones del consejo de padres serán presididas por un padre de familia, elegido por", "Decreto 1075, art. 2.3.4.6"),
      (D1075, "i) Elegir al padre de familia que participará en la comisión de evaluación y promoción;", "Decreto 1075, art. 2.3.4.7, lit. i")],
     "Gobierno escolar y participación")

# ------------------------------------------------------------ GAC-SIEE · graduación
caso("CK140", "El título de una estudiante de once",
     "Una estudiante de grado once terminó el año con un área sin aprobar según los criterios de promoción del SIEE, que hace parte del PEI. "
     "Su familia pide que se le otorgue el título de bachiller con los demás, porque obtuvo uno de los mejores puntajes del curso en la prueba "
     "Saber 11. El rector le pide a usted el concepto antes de la ceremonia.")
item("CO174", "CK140", "GAC-SIEE", 2,
     "Según el Decreto 1075, el concepto que usted da es que la estudiante",
     [("obtiene el título, porque el puntaje de la prueba Saber 11 acredita las competencias de la educación media aunque falte un área.",
       "Es incorrecta. La prueba de Estado es externa y no reemplaza los requisitos de promoción que el establecimiento adoptó en su PEI. El título se otorga cuando se cumplen todos esos requisitos, sin excepciones por puntaje."),
      ("obtiene el título cuando cumpla todos los requisitos de promoción adoptados por el establecimiento en su proyecto educativo.",
       "Es correcta. El artículo 2.3.3.3.3.18 dice que quienes culminen la media obtienen el título cuando hayan cumplido con todos los requisitos de promoción adoptados por el establecimiento en su PEI, que incluye el SIEE."),
      ("obtiene el título si la comisión de evaluación y promoción lo aprueba, porque esa instancia puede eximirla del área que no aprobó.",
       "Es incorrecta. La norma no prevé que una instancia institucional exima a una estudiante de los criterios de promoción del SIEE: el título exige cumplir todos los requisitos de promoción adoptados en el PEI.")],
     "B",
     "El artículo 2.3.3.3.3.18 del Decreto 1075 (antes artículo 18 del Decreto 1290) establece que los estudiantes que culminen la educación media obtendrán el título de bachiller académico o técnico cuando hayan cumplido con todos los requisitos de promoción adoptados por el establecimiento en su PEI. A su vez, el SIEE, que hace parte del PEI, debe contener los criterios de evaluación y promoción. Por eso la decisión depende de esos criterios institucionales, no del puntaje en una prueba externa ni de una excepción de la comisión. La palabra clave es «todos»: un área sin aprobar según el SIEE impide el título mientras no se supere.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.4 y 2.3.3.3.3.18.",
     "Título de bachiller = cumplir todos los requisitos de promoción adoptados en el PEI (SIEE). Saber 11 no los reemplaza.",
     [(D1075, "Los estudiantes que culminen la educación media obtendrán el título de Bachiller Académico o Técnico, cuando hayan cumplido con todos los requisitos de promoción adoptados por el establecimiento educativo en su proyecto educativo institucional", "Decreto 1075, art. 2.3.3.3.3.18"),
      (D1075, "1. Los criterios de evaluación y promoción.", "Decreto 1075, art. 2.3.3.3.3.4")],
     "Evaluación y promoción")

# ------------------------------------------------------------ GAF-FONDOS · adición presupuestal
caso("CK141", "El premio del concurso",
     "En agosto, un proyecto de los estudiantes ganó un concurso departamental y el premio en dinero fue consignado en la cuenta del Fondo de "
     "Servicios Educativos. Ese ingreso no estaba previsto en el presupuesto de la vigencia. El rector le comenta a usted que, como ordenador del "
     "gasto, lo incorporará con una resolución rectoral para comprar materiales para el proyecto ganador.")
item("CO175", "CK141", "GAF-FONDOS", 3,
     "Según el artículo 2.3.1.6.3.12 del Decreto 1075, lo que usted le advierte al rector es que ese ingreso",
     [("debe adicionarse mediante acuerdo del consejo directivo, que indique su origen y su distribución, sin aprobación de la entidad territorial.",
       "Es incorrecta. Acierta en el acuerdo del consejo directivo y en su contenido, pero omite una condición expresa del artículo: la adición se hace previa aprobación de la entidad territorial, según el reglamento que esta expida."),
      ("debe adicionarse mediante acuerdo del consejo directivo, previa aprobación de la entidad territorial, que indique origen y distribución.",
       "Es correcta. Reúne lo que exige el artículo 2.3.1.6.3.12: todo ingreso no previsto se adiciona por acuerdo del consejo directivo, previa aprobación de la entidad territorial, y el acuerdo especifica el origen y la distribución del recurso."),
      ("puede adicionarse por resolución rectoral, previa aprobación de la entidad territorial, porque el rector es el ordenador del gasto del Fondo.",
       "Es incorrecta. Ser ordenador del gasto no le permite al rector modificar el presupuesto por su cuenta: la adición de un ingreso no previsto requiere un acuerdo del consejo directivo, además de la aprobación previa de la entidad territorial.")],
     "B",
     "El artículo 2.3.1.6.3.12 del Decreto 1075 dice que todo nuevo ingreso que se perciba y que no esté previsto en el presupuesto del Fondo de Servicios Educativos será objeto de una adición presupuestal mediante acuerdo del consejo directivo, previa aprobación de la entidad territorial, de conformidad con el reglamento que esta expida. El acuerdo debe especificar el origen de los recursos y su distribución en el presupuesto de gastos. Son dos condiciones que se suman: el acuerdo del consejo directivo y la aprobación previa de la entidad territorial. Cada distractor conserva una y omite la otra; ser ordenador del gasto no habilita al rector para adicionar por resolución.",
     "Decreto 1075 de 2015, art. 2.3.1.6.3.12.",
     "Ingreso no previsto → adición por acuerdo del consejo directivo + aprobación previa de la entidad territorial + origen y distribución.",
     [(D1075, "Todo nuevo ingreso que se perciba y que no esté previsto en el presupuesto del Fondo de Servicios Educativos, será objeto de una adición presupuestal mediante acuerdo del consejo directivo, previa aprobación de la entidad territorial", "Decreto 1075, art. 2.3.1.6.3.12"),
      (D1075, "En este acuerdo se deberá especificar el origen de los recursos y la distribución del nuevo ingreso en el presupuesto de gastos o apropiaciones.", "Decreto 1075, art. 2.3.1.6.3.12")],
     "Gestión financiera")

# ------------------------------------------------------------ GAF-TALENTO · permisos
caso("CK142", "Dos días de permiso",
     "Un docente de matemáticas se le acerca en el pasillo y le pide a usted, de palabra, permiso para ausentarse el jueves y el viernes "
     "por una diligencia familiar justificada. Usted piensa concederlo de inmediato y pedirle a la secretaría de educación un docente en "
     "encargo para que cubra esos dos días.")
item("CO176", "CK142", "GAF-TALENTO", 2,
     "De acuerdo con el artículo 57 del Decreto 1278, lo que corresponde es que",
     [("el coordinador conceda el permiso de palabra, por tratarse de menos de tres días, y solicite a la secretaría un docente en encargo.",
       "Es incorrecta. Conceder o negar el permiso no es función del coordinador sino del rector, el permiso siempre se tramita por escrito y, como no genera vacante, no hay lugar a encargo ni a nombramiento provisional."),
      ("el rector conceda el permiso de palabra, por tratarse de menos de tres días, y la institución reorganice las clases de esos dos días.",
       "Es incorrecta. Acierta en que decide el rector y en que no se pide reemplazo, pero la norma exige que el permiso se solicite y se conceda siempre por escrito, sin importar que dure pocos días."),
      ("el docente lo solicite por escrito al rector, que lo concede o lo niega por escrito, y no se pida encargo porque no se genera vacante.",
       "Es correcta. El artículo 57 asigna al rector conceder o negar el permiso, exige que se solicite y se conceda por escrito, y aclara que el permiso no genera vacante, por lo que no hay lugar a encargo ni provisional.")],
     "C",
     "El artículo 57 del Decreto 1278 reconoce a docentes y directivos docentes el derecho a permiso remunerado por causa justificada hasta por tres días hábiles consecutivos en un mes. Fija además tres reglas de trámite: corresponde al rector conceder o negar los permisos; el permiso debe solicitarse y concederse siempre por escrito, y no genera vacante transitoria ni definitiva, por lo que no hay lugar a encargo ni a nombramiento provisional durante su duración. El coordinador puede apoyar la reorganización de las clases, pero no concede el permiso ni pide un reemplazo. El distractor más cercano acierta en el rector, pero acepta un permiso de palabra.",
     "Decreto 1278 de 2002, art. 57.",
     "Permiso: hasta 3 días hábiles al mes; lo concede o niega el rector; siempre por escrito; no genera vacante, no hay encargo.",
     [(D1278, "Corresponde al rector o director rural de la institución conceder o negar los permisos", "Decreto 1278, art. 57"),
      (D1278, "El permiso deberá solicitarse y concederse siempre por escrito.", "Decreto 1278, art. 57"),
      (D1278, "no habrá lugar a encargo ni a nombramiento provisional por el lapso de su duración.", "Decreto 1278, art. 57, parágrafo")],
     "Talento humano")

# ------------------------------------------------------------ GCO-CONV · espacio de conciliación
caso("CK143", "La conciliación que pide una madre",
     "La madre de un estudiante de noveno le escribe a usted, como integrante del comité escolar de convivencia: su hijo se siente humillado "
     "por un comentario que le hizo un docente frente al curso, y el docente, a su vez, dice que el estudiante le faltó al respeto. La relación "
     "en clase se ha deteriorado y la madre pide que el comité intervenga para resolver el conflicto.")
item("CO177", "CK143", "GCO-CONV", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("llamar ese mismo día al docente y al estudiante a la coordinación y mediar personalmente entre ellos, sin involucrar al comité ni a la familia.",
       "Es incorrecta (nivel mínimo). Busca resolver rápido, pero desatiende la solicitud de la madre, deja al estudiante sin acompañamiento frente a un adulto con el que está en conflicto y no deja registro ni seguimiento del acuerdo."),
      ("llevar la solicitud al comité para que convoque un espacio de conciliación, con el estudiante acompañado, y registrar y seguir los acuerdos.",
       "Es correcta (nivel avanzado). La Ley 1620 faculta al comité para convocar un espacio de conciliación a solicitud de cualquier miembro de la comunidad, con el estudiante acompañado por su familia, acudiente o un compañero."),
      ("llevar la solicitud al comité para que convoque un espacio de conciliación entre el docente y el estudiante, y que este asista solo.",
       "Es incorrecta (nivel satisfactorio). Activa la instancia correcta, pero omite una garantía expresa de la norma: en la conciliación el estudiante debe estar acompañado por el padre, la madre, el acudiente o un compañero.")],
     "B",
     "El artículo 13 de la Ley 1620, numeral 4, establece como función del comité escolar de convivencia convocar a un espacio de conciliación para la resolución de situaciones conflictivas que afecten la convivencia, por solicitud de cualquiera de los miembros de la comunidad educativa, y precisa que el estudiante estará acompañado por el padre, la madre, el acudiente o un compañero. La solicitud de la madre activa esa función. El nivel avanzado lleva el caso al comité, garantiza el acompañamiento y deja registro y seguimiento; el satisfactorio olvida el acompañamiento, y el mínimo resuelve en privado sin garantías.",
     "Ley 1620 de 2013, art. 13, numeral 4.",
     "Conciliación en el comité: a solicitud de cualquier miembro; el estudiante siempre acompañado (familia, acudiente o compañero).",
     [(L1620, "Convocar a un espacio de conciliación para la resolución de situaciones conflictivas que afecten la convivencia escolar, por solicitud de cualquiera de los miembros de la comunidad educativa", "Ley 1620, art. 13, num. 4"),
      (L1620, "El estudiante estará acompañado por el padre, madre de familia, acudiente o un compañero del establecimiento educativo.", "Ley 1620, art. 13, num. 4")],
     "Clima y convivencia", "ascenso 2024")

# ------------------------------------------------------------ GCO-INCL · historia escolar en el traslado
caso("CK144", "Un traslado a mitad de año",
     "Un estudiante con discapacidad que tiene PIAR se traslada en junio a una institución de Aguazul. Para «agilizar», un docente propone "
     "enviar por WhatsApp, al grupo de docentes del nuevo colegio, la foto del diagnóstico médico y el PIAR. La madre, por su parte, pregunta "
     "qué documentos de su hijo se van a entregar y a quién.")
item("CO178", "CK144", "GCO-INCL", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("entregar a la madre la historia escolar completa para que ella la lleve al nuevo colegio, y archivar en la institución el boletín final.",
       "Es incorrecta (nivel satisfactorio). Protege la información al no difundirla, pero en un traslado la historia escolar se entrega al establecimiento receptor, no a la familia, y la institución debe conservar copia de la historia completa."),
      ("compartir con los docentes del nuevo colegio el PIAR y el diagnóstico por WhatsApp, para que preparen los ajustes antes de su llegada.",
       "Es incorrecta (nivel mínimo). Busca la continuidad de los apoyos, pero difunde por un canal informal información confidencial, como el diagnóstico médico, y no entrega formalmente la historia escolar al directivo de la institución receptora."),
      ("enviar la historia escolar al establecimiento receptor por el canal institucional, con reserva de su información, y conservar una copia.",
       "Es correcta (nivel avanzado). Cumple el Decreto 1421: la historia escolar es confidencial, se entrega al otro establecimiento en caso de traslado para que se tenga en cuenta en su ingreso, y la institución conserva una copia.")],
     "C",
     "El artículo 2.3.3.5.2.3.8 del Decreto 1075, incorporado por el Decreto 1421, ordena elaborar la historia escolar de cada estudiante con discapacidad, con el diagnóstico, los PIAR, los informes de seguimiento y anuales y las actas de acuerdo. Esa información tiene carácter confidencial y solo se entrega a otro establecimiento en caso de traslado, o a la familia en caso de retiro. El parágrafo agrega que el establecimiento debe conservar una copia. El nivel avanzado cumple las tres condiciones; el satisfactorio confunde traslado con retiro, y el mínimo expone datos de salud por un canal informal.",
     "Decreto 1421 de 2017 (art. 2.3.3.5.2.3.8 del Decreto 1075).",
     "Historia escolar: confidencial; en traslado va al establecimiento receptor (en retiro, a la familia); siempre se conserva copia.",
     [(D1421, "Esta información tiene carácter confidencial y solamente será entregada a otro establecimiento educativo en caso de traslado", "Decreto 1421, art. 2.3.3.5.2.3.8"),
      (D1421, "Los establecimientos educativos deberán conservar una copia de la historia escolar de los estudiantes cuando estos sean trasladados a otro establecimiento", "Decreto 1421, art. 2.3.3.5.2.3.8, parágrafo")],
     "Inclusión y equidad", "ascenso 2024")

orden = ["CO168", "CO169", "CO170", "CO171", "CO172", "CO173", "CO174", "CO175", "CO176", "CO177", "CO178", "CO179"]
items.sort(key=lambda it: orden.index(it["id"]))
lote = {"id": "coord-2026-12-14", "fecha": "2026-12-14", "cargo": "coordinador",
        "nota": "Lectura K026 (Guía 34: establecimiento que mejora continuamente, Cuadro No. 2 del rector y gestión directiva) con cinco ítems: GDI-MEJORA (2), GDI-AREAS, GAC-ACOMP y PSI-LID. Rota GDI-PEI, GDI-GOB, GAC-SIEE, GAF-FONDOS, GAF-TALENTO, GCO-CONV y GCO-INCL. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-14.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
