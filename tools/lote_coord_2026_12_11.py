# -*- coding: utf-8 -*-
"""Duodécimo lote de coordinación (2026-12-11). Cubre la lectura K025 (Decreto 1965 de 2013, arts. 10 a 13: actas del
Comité Nacional de Convivencia Escolar, confidencialidad de los datos, acciones o decisiones a partir del Sistema de
Información Unificado, conflictos de interés y constitución de los comités territoriales) con cuatro ítems NOR-SIST.
Rota además GDI-AREAS (Guía 34: servicios complementarios e inclusión), GDI-COMPET (Resolución 3842: currículo que atiende
la diversidad = gestión académica), GAC-SIEE (Decreto 1075: autoevaluación de los estudiantes y pruebas censales),
GAF-FONDOS (Decreto 1075: créditos y destinación específica), GCO-INCL (Decreto 1421: formación docente, manual y escuela
de familias), GAC-ACOMP (Decreto 1075: propósitos de la evaluación), GCO-COMUN (Decreto 1075: interlocución con las
familias en la entrega de informes) y PSI-LOGRO. Formatos: ingreso 2022 (3 opciones, una correcta) y ascenso 2024 (cada
opción es un nivel de desempeño; la correcta es la de nivel avanzado).
Genera data/lotes/coord-2026-12-11.json. Citas: texto literal de fuentes/."""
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


G34, D1075, R3842 = "guia34_mineducacion_2008", "decreto_1075_2015", "resolucion_3842_2022_ocr"
D1965, D1421 = "decreto_1965_2013", "decreto_1421_2017"

# ------------------------------------------------------------ K025 · Comité Nacional de Convivencia Escolar
caso("CK124", "Una sesión de estudio sobre el sistema nacional",
     "Usted prepara para el comité escolar de convivencia una sesión de estudio sobre cómo funciona el Sistema Nacional de Convivencia Escolar, "
     "para que sus integrantes entiendan de dónde vienen los lineamientos que reciben. Durante la sesión, dos docentes hacen preguntas sobre el "
     "Comité Nacional de Convivencia Escolar: cómo se documentan sus sesiones y qué reglas sigue con los datos personales que maneja.")
item("CO156", "CK124", "NOR-SIST", 2,
     "Una docente sostiene que las actas del Comité Nacional solo registran las decisiones aprobadas. Según el artículo 10 del Decreto 1965, usted aclara que el acta debe contener, además de los datos de la sesión y de los asistentes,",
     [("la síntesis de temas, acciones, recomendaciones y sentido de las votaciones, con firma del presidente y del secretario técnico.",
       "Es correcta. El artículo 10 exige, además de lugar, asistentes, quórum y medios de citación, la síntesis de temas, acciones, recomendaciones y sentido de las votaciones, y la firma del presidente y del secretario técnico tras su aprobación."),
      ("las decisiones adoptadas y la lista de los asistentes, con la firma de todos los integrantes presentes al levantar la sesión.",
       "Es incorrecta. Se queda corta en el contenido, porque omite la síntesis de los temas y el sentido de las votaciones, y cambia quién firma: no son todos los integrantes, sino el presidente y el secretario técnico."),
      ("la síntesis de los temas y las decisiones, firmada solo por el secretario técnico antes de someterla a aprobación de los asistentes.",
       "Es incorrecta. Acierta en la síntesis, pero la norma pide también la firma del presidente del comité, y ambas firmas se ponen una vez el acta haya sido aprobada por los asistentes, no antes.")],
     "A",
     "El artículo 10 del Decreto 1965 fija el contenido mínimo de las actas del Comité Nacional de Convivencia Escolar: lugar, fecha y hora; registro de asistentes con la entidad o sector que representan y verificación del quórum; medios usados para citar; síntesis de los temas tratados, de las acciones, medidas, recomendaciones, conceptos adoptados y sentido de las votaciones, y firma del presidente y del secretario técnico una vez aprobada por los asistentes. Un acta que solo registra decisiones no cumple ese mínimo. Los distractores cambian quién firma o en qué momento se firma.",
     "Decreto 1965 de 2013, art. 10, numerales 4 y 5.",
     "Acta del Comité Nacional: temas, acciones, recomendaciones y sentido de las votaciones; firman presidente y secretario técnico, después de aprobada.",
     [(D1965, "Síntesis de los temas tratados en la reunión, así como de las acciones, medidas recomendaciones, conceptos adoptados y sentido de las votaciones.", "Decreto 1965, art. 10, num. 4"),
      (D1965, "Firma del Presidente del Comité y del Secretario Técnico, una vez haya sido aprobada por los asistentes.", "Decreto 1965, art. 10, num. 5")],
     "Sistema Nacional de Convivencia Escolar")
item("CO157", "CK124", "NOR-SIST", 2,
     "Otro docente cree que el Comité Nacional revisa los casos que los comités escolares no logran resolver. Según el artículo 11 del Decreto 1965, usted le explica que ese comité",
     [("armoniza políticas y emite lineamientos de convivencia a partir de las estadísticas e indicadores del sistema de información.",
       "Es correcta. El artículo 11 dice que el Comité Nacional armoniza y articula políticas, estrategias y programas y emite lineamientos, a partir de las estadísticas e indicadores del Sistema de Información Unificado de Convivencia Escolar."),
      ("recibe en segunda instancia los casos que no resuelven los comités escolares y emite recomendaciones a cada establecimiento educativo.",
       "Es incorrecta. El Comité Nacional no es una instancia de apelación de casos particulares: trabaja en el nivel de políticas y lineamientos. Los casos que superan al comité escolar siguen la ruta hacia las entidades competentes."),
      ("aprueba los manuales de convivencia de los establecimientos y verifica que incluyan los protocolos de la ruta de atención integral.",
       "Es incorrecta. Ninguna instancia del sistema nacional aprueba los manuales de convivencia: en cada establecimiento los adopta el consejo directivo. El Comité Nacional emite lineamientos generales, no revisa manuales uno a uno.")],
     "A",
     "El artículo 11 del Decreto 1965 define qué hace el Comité Nacional de Convivencia Escolar: armoniza y articula las políticas, estrategias y programas, y emite los lineamientos sobre formación para la ciudadanía, ejercicio de los derechos humanos, sexuales y reproductivos, y prevención y mitigación de la violencia escolar y del embarazo en la adolescencia. Lo hace a partir de las estadísticas e indicadores del Sistema de Información Unificado de Convivencia Escolar. Es una instancia de política pública, no de atención de casos. Por eso importa que el comité escolar registre bien sus casos: esos datos alimentan los lineamientos nacionales.",
     "Decreto 1965 de 2013, art. 11.",
     "Comité Nacional = políticas y lineamientos con base en los datos del sistema de información; no atiende casos ni aprueba manuales.",
     [(D1965, "El Comité Nacional de Convivencia Escolar armonizará y articulará las políticas, estrategias y programas y emitirá los lineamientos", "Decreto 1965, art. 11"),
      (D1965, "a partir de las estadísticas e indicadores que arroje el Sistema de Información Unificado de Convivencia Escolar", "Decreto 1965, art. 11")],
     "Sistema Nacional de Convivencia Escolar")

caso("CK125", "Preguntas al final de la sesión",
     "Al final de la sesión de estudio sobre el Sistema Nacional de Convivencia Escolar, el representante de los docentes en el comité escolar "
     "plantea dos preguntas: qué normas debe seguir el Comité Nacional para proteger los datos personales que se tratan en sus actuaciones, y si "
     "son ciertas dos afirmaciones que leyó en un resumen que circula entre los docentes del municipio.")
item("CO158", "CK125", "NOR-SIST", 2,
     "Sobre la protección de los datos personales que trata el Comité Nacional, el parágrafo del artículo 10 del Decreto 1965 remite a",
     [("la Ley 1437 de 2011, porque regula las actuaciones de los servidores públicos que integran el comité y el manejo de sus expedientes.",
       "Es incorrecta. La Ley 1437 de 2011 aparece en el artículo 12 del mismo decreto, pero para tramitar conflictos de interés, impedimentos y recusaciones; no es la norma que el parágrafo cita para la confidencialidad de los datos."),
      ("la Ley 1620 de 2013 y al manual de convivencia de cada establecimiento, porque allí se definen las reglas de manejo de la información.",
       "Es incorrecta. El manual de convivencia rige dentro de cada establecimiento y no orienta las actuaciones del Comité Nacional. El parágrafo enumera otro marco: Constitución, tratados internacionales y leyes específicas de protección de datos."),
      ("la Constitución, los tratados internacionales, la Ley 1098 de 2006, la Ley Estatutaria 1581 de 2012 y el Decreto 1377 de 2013.",
       "Es correcta. El parágrafo del artículo 10 obliga al Comité Nacional a garantizar la intimidad y la confidencialidad de los datos personales conforme a la Constitución, los tratados, la Ley 1098, la Ley 1581 y el Decreto 1377.")],
     "C",
     "El parágrafo del artículo 10 del Decreto 1965 ordena al Comité Nacional de Convivencia Escolar garantizar el derecho a la intimidad y a la confidencialidad de los datos personales que trate en sus actuaciones, conforme a la Constitución Política, los tratados internacionales, la Ley 1098 de 2006 (Código de la Infancia y la Adolescencia), la Ley Estatutaria 1581 de 2012 y el Decreto 1377 de 2013. El distractor más fuerte es la Ley 1437, que el mismo capítulo menciona, pero para otro asunto: los conflictos de interés y las causales de impedimento de los integrantes que son servidores públicos.",
     "Decreto 1965 de 2013, art. 10, parágrafo.",
     "Datos personales: Constitución, tratados, Ley 1098, Ley 1581 y Decreto 1377. Ley 1437 = impedimentos y recusaciones.",
     [(D1965, "deberá garantizar el derecho a la intimidad y a la confidencialidad de los datos personales que sean tratados en el marco de las actuaciones que éste adelante", "Decreto 1965, art. 10, parágrafo"),
      (D1965, "en la Ley 1098 de 2006, en la Ley Estatutaria 1581 de 2012, en el Decreto 1377 de 2013 y demás normas aplicables a la materia.", "Decreto 1965, art. 10, parágrafo")],
     "Sistema Nacional de Convivencia Escolar")
item("CO159", "CK125", "NOR-SIST", 3,
     "El resumen afirma: (1) los comités municipales de convivencia escolar los constituyen los consejos territoriales de política social; (2) los impedimentos de un integrante del Comité Nacional que sea servidor público se tramitan según la Ley 1437 de 2011. Usted concluye que",
     [("solo la primera es correcta, porque los impedimentos de los integrantes del Comité Nacional se resuelven por votación del propio comité.",
       "Es incorrecta. La primera afirmación sí es correcta, pero la segunda también: el artículo 12 no deja los impedimentos a una votación del comité, sino que remite expresamente a los artículos 11 y 12 de la Ley 1437 de 2011."),
      ("ambas son correctas: el artículo 13 asigna esa tarea a los consejos territoriales y el artículo 12 remite a la Ley 1437 de 2011.",
       "Es correcta. El artículo 13 hace responsables a los consejos territoriales de política social de constituir los comités territoriales, y el artículo 12 ordena tramitar los conflictos de interés según los artículos 11 y 12 de la Ley 1437."),
      ("solo la segunda es correcta, porque los comités municipales los constituye la secretaría de educación de la entidad territorial certificada.",
       "Es incorrecta. Acierta con la Ley 1437, pero se equivoca en la primera: la constitución de los comités municipales, distritales y departamentales es responsabilidad de los consejos territoriales de política social, no de la secretaría de educación.")],
     "B",
     "El ítem exige verificar dos afirmaciones en artículos distintos. El artículo 13 del Decreto 1965 dice que es responsabilidad de los consejos territoriales de política social, creados por el Decreto 1137 de 1999, constituir los comités municipales, distritales y departamentales de convivencia escolar. El artículo 12 establece que los conflictos de interés y las causales de impedimento o recusación de los integrantes que sean servidores públicos se tramitan conforme a los artículos 11 y 12 de la Ley 1437 de 2011. La trampa típica es atribuir la conformación a la secretaría de educación, que integra esos comités pero no los constituye.",
     "Decreto 1965 de 2013, arts. 12 y 13.",
     "Comités territoriales: los constituyen los consejos territoriales de política social. Impedimentos: Ley 1437, arts. 11 y 12.",
     [(D1965, "Será responsabilidad de los consejos territoriales de Política Social, creados mediante el Decreto 1137 de 1999", "Decreto 1965, art. 13"),
      (D1965, "respecto de los integrantes que ostenten la calidad de servidores públicos, los mismos se tramitarán conforme a lo establecido en el artículo 11 y 12 de la Ley 1437 de 2011.", "Decreto 1965, art. 12")],
     "Sistema Nacional de Convivencia Escolar")

# ------------------------------------------------------------ GDI-AREAS · servicios complementarios e inclusión
caso("CK126", "Transporte, restaurante y recién llegados",
     "En la autoevaluación institucional, el equipo de gestión registra dos hallazgos. Hallazgo 1: la ruta de transporte escolar y el restaurante "
     "funcionan con horarios que no coinciden con la jornada, y varios estudiantes llegan tarde o se quedan sin almorzar. Hallazgo 2: los estudiantes "
     "de una comunidad indígena que llegaron este año no reciben una atención pertinente a sus necesidades y expectativas, ni acompañamiento a sus proyectos de vida.")
item("CO160", "CK126", "GDI-AREAS", 3,
     "Según el Cuadro No. 3 de la Guía 34, los hallazgos 1 y 2 se ubican, respectivamente, en los procesos de",
     [("proyección a la comunidad (gestión de la comunidad) y de inclusión (gestión de la comunidad).",
       "Es incorrecta. Acierta con el hallazgo 2, pero proyección a la comunidad agrupa la escuela de padres, la oferta de servicios a la comunidad y el servicio social; el transporte y el restaurante son servicios complementarios de la gestión administrativa."),
      ("administración de servicios complementarios (gestión administrativa) y de diseño pedagógico (gestión académica).",
       "Es incorrecta. Acierta con el hallazgo 1, pero la atención pertinente a grupos étnicos y a sus proyectos de vida no es un asunto del diseño curricular: la Guía 34 la ubica en el proceso de inclusión de la gestión de la comunidad."),
      ("administración de servicios complementarios (gestión administrativa) y de inclusión (gestión de la comunidad).",
       "Es correcta. El Cuadro No. 3 pone transporte, restaurante, cafetería y salud en servicios complementarios de la gestión administrativa, y la atención a grupos étnicos, sus expectativas y proyectos de vida en inclusión, de la comunidad.")],
     "C",
     "Para clasificar un hallazgo, busque en el Cuadro No. 3 de la Guía 34 el componente que lo nombra. Los servicios de transporte, restaurante, cafetería y salud son componentes del proceso de administración de servicios complementarios, en la gestión administrativa y financiera. La atención educativa a personas de grupos étnicos, las necesidades y expectativas de los estudiantes y los proyectos de vida son componentes del proceso de inclusión, en la gestión de la comunidad. Los distractores usan procesos cercanos: proyección a la comunidad suena a servicios, y diseño pedagógico suena a atención pertinente.",
     "Guía 34 MEN (2008), Cuadro No. 3.",
     "Transporte y restaurante → servicios complementarios (administrativa). Grupos étnicos y proyectos de vida → inclusión (comunidad).",
     [(G34, "Servicios de transporte, restaurante, cafetería y salud", "Guía 34, Cuadro No. 3, Administración de servicios complementarios"),
      (G34, "Atención educativa a grupos poblacionales con necesidades especiales y a personas pertenecientes a grupos étnicos, necesidades y expectativas de los estudiantes, proyectos de vida.", "Guía 34, Cuadro No. 3, Inclusión")],
     "Áreas de gestión de la Guía 34")

# ------------------------------------------------------------ GDI-COMPET · currículo que atiende la diversidad
caso("CK127", "¿Dónde va el currículo flexible?",
     "Para su evaluación anual de desempeño, usted presenta como evidencia que lideró con los docentes el rediseño del plan de estudios de la básica "
     "secundaria para que atienda la diversidad de los estudiantes con una perspectiva de inclusión. Un compañero coordinador le sugiere ubicar esa "
     "evidencia en gestión comunitaria, porque en la Guía 34 la inclusión es un proceso del área de la comunidad.")
item("CO161", "CK127", "GDI-COMPET", 3,
     "Según la Resolución 3842, esa evidencia corresponde al área de",
     [("gestión comunitaria, porque busca que todos los estudiantes, sin importar su situación, reciban una atención pertinente.",
       "Es incorrecta. Mezcla dos documentos: esa idea viene del proceso de inclusión de la Guía 34. En la Resolución 3842, la gestión comunitaria se refiere al clima institucional, la colaboración y las relaciones con el entorno."),
      ("gestión académica, porque implica diseñar, planear, implementar y evaluar un currículo que atienda la diversidad.",
       "Es correcta. La Resolución 3842 define la gestión académica como la capacidad para diseñar, planear, implementar y evaluar un currículo que promueva el aprendizaje y atienda la diversidad con una perspectiva de inclusión."),
      ("gestión directiva, porque orienta el establecimiento según el PEI y guía a la comunidad hacia las metas institucionales.",
       "Es incorrecta. Todo cambio curricular se enmarca en el PEI, pero la Resolución 3842 reserva para la gestión directiva la orientación general del establecimiento; diseñar un currículo inclusivo está nombrado en la gestión académica.")],
     "B",
     "La pregunta dice «según la Resolución 3842», y esa norma define cada área de gestión del directivo docente. La gestión académica comprende competencias para organizar procesos de enseñanza-aprendizaje e implica la capacidad para diseñar, planear, implementar y evaluar un currículo que promueva el aprendizaje en las aulas y atienda la diversidad con una perspectiva de inclusión. La gestión comunitaria, en cambio, se refiere al clima institucional, la colaboración y las relaciones con el entorno. La trampa es trasladar la clasificación de procesos de la Guía 34, donde inclusión es de la comunidad, a las competencias de la Resolución 3842.",
     "Resolución 3842 de 2022, 1.1.2 Competencias funcionales.",
     "Resolución 3842: currículo que atiende la diversidad con perspectiva de inclusión = gestión académica.",
     [(R3842, "Implica la capacidad para diseñar, planear, implementar y evaluar un currículo que promueva el aprendizaje en las aulas y que atienda la diversidad con una perspectiva de inclusión.", "Resolución 3842, 1.1.2, Gestión Académica"),
      (R3842, "Comprende competencias para generar un clima institucional adecuado, fomentar relaciones de colaboración y compromiso colectivo", "Resolución 3842, 1.1.2, Gestión Comunitaria")],
     "Competencias del directivo docente")

# ------------------------------------------------------------ GAC-SIEE · autoevaluación y pruebas censales
caso("CK128", "Un SIEE casi completo",
     "En el consejo académico se revisa el borrador del nuevo SIEE. Incluye los criterios de evaluación y promoción, la escala de valoración con su "
     "equivalencia nacional, las estrategias de valoración integral y las acciones de seguimiento, pero no dice nada sobre la autoevaluación de los "
     "estudiantes. En la misma sesión, un docente propone que a la prueba Saber de noveno, que el ICFES aplica de manera censal, solo se presenten los "
     "estudiantes con mejores notas, para subir el promedio institucional.")
item("CO162", "CK128", "GAC-SIEE", 3,
     "De acuerdo con el Decreto 1075, lo que usted orienta como coordinador es",
     [("aprobar el SIEE como está, porque ya tiene criterios y escala, y presentar a la prueba a todos los matriculados en noveno.",
       "Es incorrecta. Acierta con la prueba, pero el SIEE no está completo: el Decreto 1075 exige que contenga, entre otros, los procesos de autoevaluación de los estudiantes, y el borrador los omite."),
      ("completar el SIEE con los procesos de autoevaluación de los estudiantes e inscribir en la prueba solo a quienes estén preparados.",
       "Es incorrecta. Acierta con el SIEE, pero la norma obliga al establecimiento a presentar a las pruebas censales a la totalidad de los matriculados en los grados evaluados; seleccionar a los mejores la incumple."),
      ("completar el SIEE con los procesos de autoevaluación de los estudiantes y presentar a la prueba a todos los matriculados en noveno.",
       "Es correcta. Atiende las dos normas: el SIEE debe contener los procesos de autoevaluación de los estudiantes, y el establecimiento debe presentar a las pruebas censales del ICFES a todos los matriculados en los grados evaluados.")],
     "C",
     "El ítem combina dos artículos del Decreto 1075. El 2.3.3.3.3.4 enumera lo que debe contener el SIEE: criterios de evaluación y promoción; escala con su equivalencia nacional; estrategias de valoración integral; acciones de seguimiento, y procesos de autoevaluación de los estudiantes. Al borrador le falta el último. El 2.3.3.3.3.11, numeral 9, obliga al establecimiento a presentar a las pruebas censales del ICFES a la totalidad de los estudiantes matriculados en los grados evaluados. Cada distractor acierta en una mitad: así construye la CNSC los ítems de dos condiciones.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.4 y 2.3.3.3.3.11, numeral 9.",
     "SIEE: cinco contenidos mínimos, incluida la autoevaluación de los estudiantes. Pruebas censales: todos los matriculados del grado.",
     [(D1075, "5. Los procesos de autoevaluación de los estudiantes.", "Decreto 1075, art. 2.3.3.3.3.4"),
      (D1075, "Presentar a las pruebas censales del ICFES la totalidad de los estudiantes que se encuentren matriculados en los grados evaluados", "Decreto 1075, art. 2.3.3.3.3.11, num. 9")],
     "Sistema institucional de evaluación")

# ------------------------------------------------------------ GAF-FONDOS · créditos y destinación específica
caso("CK129", "El préstamo y el giro para la biblioteca",
     "El rector quiere dotar el laboratorio de ciencias el próximo año y le pide a usted apoyar la preparación del proyecto de presupuesto del Fondo de "
     "Servicios Educativos. Su idea es incluir como ingreso operacional un préstamo que ofrece una cooperativa. Además, la alcaldía giró al Fondo recursos "
     "con destinación específica para la dotación de la biblioteca, y el rector piensa usar una parte en el laboratorio porque «la biblioteca ya tiene libros».")
item("CO163", "CK129", "GAF-FONDOS", 3,
     "Según el Decreto 1075, lo que usted le advierte al rector es que",
     [("el préstamo puede presupuestarse si lo aprueba el consejo directivo, y los recursos girados pueden trasladarse con su acuerdo.",
       "Es incorrecta. El consejo directivo aprueba el presupuesto y sus traslados, pero no puede autorizar lo que la norma prohíbe: los ingresos operacionales no incluyen préstamos, y la destinación específica no se cambia por acuerdo."),
      ("el préstamo no puede presupuestarse como ingreso operacional, y los recursos girados solo pueden usarse para la biblioteca.",
       "Es correcta. El Decreto 1075 prohíbe presupuestar créditos o préstamos como ingresos operacionales del Fondo y ordena usar los ingresos con destinación específica únicamente para lo que aprobó quien asignó el recurso."),
      ("el préstamo no puede presupuestarse como ingreso operacional, pero los recursos girados pueden trasladarse con aval del consejo.",
       "Es incorrecta. Acierta con el préstamo, pero el traslado presupuestal que aprueba el consejo directivo no sirve para los ingresos con destinación específica: estos solo pueden usarse para lo que aprobó la alcaldía, que asignó el recurso.")],
     "B",
     "Dos reglas del Decreto 1075 resuelven el caso. Por el parágrafo 1 del artículo 2.3.1.6.3.8, los ingresos operacionales del Fondo de Servicios Educativos no pueden presupuestar recursos por concepto de créditos o préstamos. Por el parágrafo 2 del artículo 2.3.1.6.3.10, los ingresos obtenidos con destinación específica deben utilizarse únicamente para lo que fueron aprobados por quien asignó el recurso. El distractor más atractivo es el aval del consejo directivo: el consejo aprueba adiciones y traslados, pero no puede cambiar la destinación que fijó quien giró la plata.",
     "Decreto 1075 de 2015, arts. 2.3.1.6.3.8, parágrafo 1, y 2.3.1.6.3.10, parágrafo 2.",
     "Fondo: nada de préstamos como ingreso operacional; la destinación específica no la cambia el consejo directivo.",
     [(D1075, "Los ingresos operacionales del Fondo de Servicios Educativos no pueden presupuestar recursos por concepto de créditos o préstamos.", "Decreto 1075, art. 2.3.1.6.3.8, parágrafo 1"),
      (D1075, "Los ingresos obtenidos con destinación específica deben utilizarse únicamente para lo que fueron aprobados por quien asignó el recurso.", "Decreto 1075, art. 2.3.1.6.3.10, parágrafo 2")],
     "Fondo de Servicios Educativos")

# ------------------------------------------------------------ GCO-INCL · formación, manual y escuela de familias (ascenso 2024)
caso("CK130", "Después de las burlas",
     "Samuel, estudiante de séptimo con discapacidad motriz, fue objeto de burlas por su forma de caminar. La situación ya se atendió con el protocolo "
     "del manual y el comité escolar de convivencia hizo seguimiento. Sin embargo, en la reunión de área dos docentes dicen que no saben cómo incluirlo "
     "en las actividades, y en la entrega de informes varias familias preguntan por qué él está en el mismo salón que sus hijos.")
item("CO164", "CK130", "GCO-INCL", 3,
     "La actuación del coordinador que corresponde al nivel avanzado es",
     [("proponer formación docente interna en educación inclusiva y pedir a la orientadora una charla sobre el respeto para el grupo de séptimo.",
       "Es incorrecta (nivel satisfactorio). Responde bien a los docentes con formación interna, pero se limita al grupo afectado: no ajusta el manual para prevenir la discriminación ni trabaja con las familias que cuestionan la inclusión."),
      ("proponer formación docente interna en educación inclusiva, ajustar el manual con estrategias de prevención y concientizar a las familias.",
       "Es correcta (nivel avanzado). Actúa en los tres frentes del caso, como pide el Decreto 1421: formación docente con enfoque inclusivo, manual con estrategias de promoción y prevención, y jornadas de concientización con las familias."),
      ("pedir a la familia de Samuel un diagnóstico actualizado y solicitar a la secretaría un docente de apoyo que lo atienda por aparte.",
       "Es incorrecta (nivel inferior). Traslada la responsabilidad a la familia y a un apoyo externo, y atenderlo por aparte va en contra de la educación inclusiva; deja intactas la práctica de los docentes y la actitud de las familias.")],
     "B",
     "El artículo 2.3.3.5.2.3.1 del Decreto 1075 (Decreto 1421) enumera responsabilidades del establecimiento que responden a este caso: adelantar procesos de formación docente internos con enfoque de educación inclusiva; ajustar el manual de convivencia e incorporar estrategias de promoción y prevención para prevenir la exclusión o discriminación por discapacidad, y adelantar con las familias, en la escuela de familias, jornadas de concientización sobre el derecho a la educación de las personas con discapacidad. El nivel avanzado actúa institucionalmente en los tres frentes; el satisfactorio atiende solo una parte; el inferior individualiza el problema y segrega.",
     "Decreto 1421 de 2017 (Decreto 1075, art. 2.3.3.5.2.3.1, literal c, numerales 10, 12 y 13).",
     "Inclusión institucional: formación docente interna + manual que previene la discriminación + concientización en la escuela de familias.",
     [(D1421, "Adelantar procesos de formación docente internos con enfoque de educación inclusiva.", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. c, num. 12"),
      (D1421, "con miras a fomentar la convivencia y prevenir cualquier caso de exclusión o discriminación en razón a la discapacidad de los estudiantes.", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. c, num. 10"),
      (D1421, "en el marco de la escuela de familias, jornadas de concientización sobre el derecho a la educación de las personas con discapacidad", "Decreto 1421, art. 2.3.3.5.2.3.1, lit. c, num. 13")],
     "Educación inclusiva", "ascenso 2024")

# ------------------------------------------------------------ GAC-ACOMP · propósitos de la evaluación (ascenso 2024)
caso("CK131", "Los que terminan primero",
     "En la clase de matemáticas de sexto, un grupo de estudiantes termina las guías en diez minutos y se pone a conversar, mientras otros no logran avanzar. "
     "El docente le explica a usted que solo evalúa con el taller del final de cada tema y que organiza refuerzos para quienes lo pierden. "
     "Le pide orientación porque los más rápidos se aburren y distraen al grupo.")
item("CO165", "CK131", "GAC-ACOMP", 2,
     "La orientación del coordinador que corresponde al nivel avanzado es",
     [("acordar con el docente refuerzos para quienes pierden el taller y revisar con él en un mes si mejoraron sus resultados.",
       "Es incorrecta (nivel satisfactorio). Hace acuerdos y seguimiento, pero sigue mirando solo a quienes pierden; deja sin respuesta a los estudiantes con desempeños superiores, que son justamente la consulta del docente."),
      ("revisar con el docente evidencias de los ritmos de aprendizaje y acordar apoyos para quienes avanzan y quienes no, con seguimiento.",
       "Es correcta (nivel avanzado). Usa la evaluación para identificar ritmos y estilos, y acuerda estrategias tanto para quienes presentan debilidades como para quienes tienen desempeños superiores, con seguimiento, como pide el Decreto 1075."),
      ("sugerir al docente que proponga la promoción anticipada de quienes terminan primero, para que no se aburran en sexto.",
       "Es incorrecta (nivel mínimo). Busca una salida administrativa a un asunto de aula: terminar rápido una guía no prueba un desempeño superior en todo el grado, y no se revisa cómo el docente evalúa ni cómo diferencia.")],
     "B",
     "El artículo 2.3.3.3.3.3 del Decreto 1075 fija los propósitos de la evaluación institucional. Entre ellos están identificar las características personales, intereses, ritmos de desarrollo y estilos de aprendizaje del estudiante para valorar sus avances, y suministrar información para implementar estrategias pedagógicas que apoyen a los estudiantes que presenten debilidades y desempeños superiores. Un taller final solo para calificar no cumple esos propósitos. El acompañamiento avanzado revisa evidencias con el docente, diferencia los apoyos para ambos grupos y hace seguimiento; el satisfactorio olvida a los de desempeño superior.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.3, numerales 1 y 3; Resolución 3842 de 2022, 1.3.1.",
     "Evaluar también sirve para apoyar a quienes van adelante, no solo a quienes pierden.",
     [(D1075, "1. Identificar las características personales, intereses, ritmos de desarrollo y estilos de aprendizaje del estudiante para valorar sus avances.", "Decreto 1075, art. 2.3.3.3.3.3"),
      (D1075, "implementar estrategias pedagógicas para apoyar a los estudiantes que presenten debilidades y desempeños superiores en su proceso formativo.", "Decreto 1075, art. 2.3.3.3.3.3"),
      (R3842, "Orientar y acompañar la implementación del modelo pedagógico, didáctico y curricular definido en el Proyecto Educativo Institucional", "Resolución 3842, 1.3.1")],
     "Acompañamiento pedagógico", "ascenso 2024")

# ------------------------------------------------------------ GCO-COMUN · entrega de informes (ascenso 2024)
caso("CK132", "Tres minutos por familia",
     "La entrega de informes del primer periodo se organizó como una fila: cada familia recibió el boletín en tres minutos y se fue. En las encuestas, "
     "muchas familias dicen que no entienden las valoraciones, que no saben qué apoyos recibirán sus hijos y que nadie les pidió nada. "
     "El rector le encarga a usted rediseñar la entrega del segundo periodo.")
item("CO166", "CK132", "GCO-COMUN", 2,
     "La propuesta del coordinador que corresponde al nivel avanzado es",
     [("enviar el boletín por WhatsApp con un video que explique la escala y abrir un correo para que las familias envíen sus dudas.",
       "Es incorrecta (nivel mínimo). Mejora la información, pero la comunicación es de una sola vía: no presenta a cada familia el plan de apoyo de su hijo ni construye compromisos con ella, que es lo que reclaman las encuestas."),
      ("organizar encuentros por grupo con los docentes para explicar la escala de valoración y presentar los resultados generales del curso.",
       "Es incorrecta (nivel satisfactorio). Abre un espacio de encuentro y resuelve la duda sobre la escala, pero se queda en lo general: no presenta el plan de apoyo de cada estudiante ni acuerda compromisos con su familia."),
      ("organizar encuentros por grupo con los docentes para presentar los informes, explicar el plan de apoyo y acordar compromisos con cada familia.",
       "Es correcta (nivel avanzado). Convierte la entrega en interlocución: presenta los informes periódicos, explica el plan de actividades de apoyo y acuerda compromisos con todos los involucrados, como manda el Decreto 1075.")],
     "C",
     "El artículo 2.3.3.3.3.11 del Decreto 1075, numeral 4, obliga al establecimiento a promover y mantener la interlocución con los padres de familia y el estudiante para presentar los informes periódicos de evaluación, el plan de actividades de apoyo para superar las debilidades y acordar compromisos por parte de todos los involucrados. A su vez, los padres tienen el deber de analizar esos informes. Por eso la entrega no puede ser una fila: el nivel avanzado responde a las tres quejas del caso (entender, conocer los apoyos, comprometerse); el satisfactorio solo a la primera, y el mínimo informa en una sola vía.",
     "Decreto 1075 de 2015, arts. 2.3.3.3.3.11, numeral 4, y 2.3.3.3.3.15.",
     "Entrega de informes = interlocución: informe + plan de apoyo + compromisos de todos.",
     [(D1075, "Promover y mantener la interlocución con los padres de familia y el estudiante, con el fin de presentar los informes periódicos de evaluación,", "Decreto 1075, art. 2.3.3.3.3.11, num. 4"),
      (D1075, "el plan de actividades de apoyo para la superación de las debilidades, y acordar los compromisos por parte de todos los involucrados.", "Decreto 1075, art. 2.3.3.3.3.11, num. 4"),
      (D1075, "3. Analizar los informes periódicos de evaluación.", "Decreto 1075, art. 2.3.3.3.3.15")],
     "Relación con las familias", "ascenso 2024")

# ------------------------------------------------------------ PSI-LOGRO · la meta de lectura
caso("CK133", "La meta de lectura",
     "El consejo académico le encarga a usted proponer la meta institucional de comprensión lectora para el próximo año. En la prueba interna del año "
     "pasado, el 38 % de los estudiantes de quinto quedó en el nivel insuficiente, y la meta anterior, «mejorar la lectura», se dio por cumplida sin que "
     "nadie supiera cuánto se había avanzado.")
item("CO167", "CK133", "PSI-LOGRO", 2,
     "La propuesta que mejor demuestra la competencia de orientación al logro es",
     [("fijar como meta que ningún estudiante quede en insuficiente, porque una meta máxima compromete a todos con la excelencia.",
       "Es incorrecta. Parte de la línea base y es exigente, pero no es alcanzable en un año ni fija plazos o revisiones; una meta imposible desmotiva al equipo y vuelve a impedir saber cuánto se avanzó."),
      ("mantener la meta de «mejorar la lectura», porque deja a cada docente libre de definir cómo y cuánto avanzar con su grupo.",
       "Es incorrecta. Respeta la autonomía de los docentes, pero repite el error del caso: una meta sin indicador ni línea base no permite verificar el logro ni ajustar las estrategias a tiempo."),
      ("fijar una meta medible a partir de la línea base, con plazos, responsables y revisiones periódicas con los docentes.",
       "Es correcta. Muestra orientación al logro: parte de un dato real, define un resultado verificable y alcanzable, asigna responsables y prevé revisiones periódicas para corregir el rumbo con el equipo docente.")],
     "C",
     "La orientación al logro es una de las siete competencias comportamentales que la Resolución 3842 exige al directivo docente. En una prueba de juicio situacional se reconoce en la conducta que convierte una intención en un resultado verificable: parte de una línea base, fija una meta medible y alcanzable, define plazos y responsables y revisa el avance para ajustar. El caso muestra el problema de una meta vaga: nadie supo si se cumplió. Las opciones incorrectas son tentadoras porque suenan a exigencia o a autonomía, pero ninguna permite medir el avance ni corregir a tiempo.",
     "Resolución 3842 de 2022, 1.1.3 Competencias comportamentales.",
     "Orientación al logro: línea base → meta medible y alcanzable → plazos y responsables → revisión periódica.",
     [(R3842, "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro.", "Resolución 3842, 1.1.3")],
     "Psicotécnica directiva")

lote = {"id": "coord-2026-12-11", "fecha": "2026-12-11", "cargo": "coordinador",
        "nota": "Lectura K025 (Decreto 1965, arts. 10 a 13: actas y datos del Comité Nacional, acciones a partir del sistema de información, impedimentos y comités territoriales) con cuatro ítems NOR-SIST. Rota GDI-AREAS, GDI-COMPET, GAC-SIEE, GAF-FONDOS, GCO-INCL, GAC-ACOMP, GCO-COMUN y PSI-LOGRO. Formatos ingreso 2022 y ascenso 2024 (la correcta es la de nivel avanzado).",
        "casos": casos, "fichas": [], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "coord-2026-12-11.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
