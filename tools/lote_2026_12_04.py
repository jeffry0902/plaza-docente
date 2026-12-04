"""Lote 2026-12-04 (lecturas L117, L118, L119, L120, L121 y adelanto de L122; ficha F47)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L1620 = "ley_1620_2013"; OC = "orientaciones_tecnologia_2022"; D1421 = "decreto_1421_2017"
OCN = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"

casos, items = [], []


def caso(cid, titulo, texto):
    casos.append({"id": cid, "titulo": titulo, "texto": texto})


def item(tipo, iid, ref, familia, dif, comp, enun, ops, clave, expl, fuente, consejo, citas):
    it = {"tipo": tipo, "id": iid}
    it["caso" if tipo == "caso" else "ficha"] = ref
    it.update({"familia": familia, "dificultad": dif, "competencia": comp, "enunciado": enun,
               "opciones": [{"l": l, "t": t, "j": j} for l, t, j in ops], "clave": clave,
               "explicacion": expl, "fuente": fuente, "consejo": consejo,
               "citas": [{"doc": d, "texto": t, "ubicacion": u} for d, t, u in citas]})
    items.append(it)


# ---------------- L117 · Ley 1098 de 2006, arts. 17 a 20 ----------------
caso("C359", "El letrero frente al curso",
     "En una clase de 7.°, un docente obliga a un estudiante que no entregó su tarea a permanecer de pie frente al grupo durante toda la hora con un letrero que dice «no cumplo». Mientras tanto, hace comentarios burlones sobre él y el grupo se ríe. No hay ningún contacto físico. La docente de Tecnología e Informática, que pasa por el salón, se pregunta cómo valorar esa conducta según el Código de Infancia y Adolescencia.")
item("caso", "Q485", "C359", "NOR-DERECHOS", 2, "Definición de maltrato infantil en el Código de Infancia y Adolescencia",
     "Según el artículo 18 de la Ley 1098 de 2006, la conducta del docente",
     [("A", "es una medida disciplinaria admisible, porque no hubo contacto físico ni una lesión visible en el estudiante.",
       "Es incorrecta. El Código no limita el maltrato a lo físico: incluye el castigo, la humillación y el abuso psicológico. Que no haya golpes ni lesiones visibles no convierte la humillación pública en una medida disciplinaria válida."),
      ("B", "constituye maltrato infantil, porque el Código incluye el castigo y la humillación por parte de cualquier persona.",
       "Es correcta. El artículo 18 define el maltrato infantil como toda forma de perjuicio, castigo, humillación o abuso físico o psicológico por parte de los padres, representantes legales o cualquier otra persona, y protege expresamente frente al grupo escolar."),
      ("C", "solo sería maltrato si viniera de un familiar, porque el artículo se refiere a los padres y a los cuidadores del niño.",
       "Es incorrecta. El artículo menciona a los padres y cuidadores, pero también a los miembros del grupo familiar, escolar y comunitario, y cierra la definición con «cualquier otra persona». Un docente está claramente incluido.")],
     "B",
     "La palabra clave es «humillación». El artículo 18 de la Ley 1098 reconoce el derecho a la integridad personal y define el maltrato infantil como toda forma de perjuicio, castigo, humillación o abuso físico o psicológico, descuido u omisión, por parte de los padres, representantes legales o cualquier otra persona. Además, protege a niñas, niños y adolescentes frente a los miembros de su grupo escolar. Exponer a un estudiante frente al curso con un letrero y burlas es una humillación, aunque no haya contacto físico. En la CNSC, desconfíe de las opciones que reducen el maltrato a lo físico o a la familia.",
     "Ley 1098 de 2006, art. 18", "Maltrato infantil = también castigo y humillación psicológica, venga de quien venga (incluido el colegio).",
     [(L1098, "se entiende por maltrato infantil toda forma de perjuicio, castigo, humillación o abuso físico o psicológico", "Ley 1098 de 2006, art. 18"),
      (L1098, "de los miembros de su grupo familiar, escolar y comunitario", "Ley 1098 de 2006, art. 18")])

caso("C360", "El ayudante del taller",
     "Un estudiante de 14 años, de 9.°, falta con frecuencia a clase. La docente de Tecnología e Informática se entera de que trabaja muchas horas en un taller de soldadura y pintura de motos, donde manipula solventes sin protección. La familia dice que el muchacho «aprende un oficio» y que el dinero ayuda en la casa. Un colega opina que esa experiencia es valiosa para el área de tecnología.")
item("caso", "Q486", "C360", "NOR-DERECHOS", 2, "Derechos de protección frente al trabajo que afecta la salud y la educación",
     "A la luz del artículo 20 de la Ley 1098 de 2006, esta situación debe entenderse como",
     [("A", "una experiencia formativa para el área, porque el estudiante aplica en el taller saberes tecnológicos reales.",
       "Es incorrecta. Es la opinión del colega. Aprender un oficio puede ser valioso, pero aquí el trabajo le impide asistir a clase y lo expone a solventes sin protección, que es justo el tipo de trabajo del que la ley lo protege."),
      ("B", "un asunto privado de la familia, porque la decisión sobre los ingresos del hogar corresponde a los padres.",
       "Es incorrecta. Los ingresos del hogar son una decisión familiar, pero los derechos de protección del artículo 20 prevalecen. La ley protege al adolescente incluso frente a la explotación económica por parte de sus propios padres."),
      ("C", "una situación de la que el estudiante debe ser protegido, porque el trabajo afecta su salud y su derecho a la educación.",
       "Es correcta. El numeral 12 del artículo 20 protege a niñas, niños y adolescentes contra el trabajo que por su naturaleza o condiciones puede afectar la salud, la integridad y la seguridad o impedir el derecho a la educación.")],
     "C",
     "El caso reúne las dos condiciones del numeral 12 del artículo 20 de la Ley 1098: el trabajo, por las condiciones en que se lleva a cabo, puede afectar la salud y la seguridad del adolescente (solventes sin protección) y le impide ejercer su derecho a la educación (falta con frecuencia). Por eso no es solo una experiencia formativa ni un asunto privado de la familia, sino una situación frente a la cual el estudiante debe ser protegido. En la CNSC, cuando el bienestar o la educación del menor están en juego, prevalecen sus derechos sobre las razones económicas o la tradición del oficio.",
     "Ley 1098 de 2006, art. 20, num. 12", "Trabajo que afecta salud, seguridad o impide estudiar → derecho de protección (art. 20, num. 12).",
     [(L1098, "12. El trabajo que por su naturaleza o por las condiciones en que se lleva a cabo es probable que pueda afectar la salud, la integridad y la seguridad o impedir el derecho a la educación.", "Ley 1098 de 2006, art. 20, num. 12"),
      (L1098, "2. La explotación económica por parte de sus padres, representantes legales, quienes vivan con ellos, o cualquier otra persona.", "Ley 1098 de 2006, art. 20, num. 2")])

caso("C361", "El regreso de Julián",
     "Julián, de 16 años, cometió una infracción a la ley penal y cumplió la medida que le impusieron. Ahora regresa a la institución para terminar 10.°. En una reunión, algunos padres de familia piden que no se le permita volver «para proteger a los demás». La docente de Tecnología e Informática, directora de grupo, revisa el Código de Infancia y Adolescencia antes de intervenir.")
item("caso", "Q487", "C361", "NOR-DERECHOS", 1, "Derecho a la rehabilitación y la resocialización",
     "De las siguientes afirmaciones, la que se desprende del artículo 19 de la Ley 1098 de 2006 es que Julián",
     [("A", "tiene derecho a la rehabilitación y la resocialización, mediante planes y programas que garantiza el Estado.",
       "Es correcta. El artículo 19 dice que los adolescentes que hayan cometido una infracción a la ley tienen derecho a la rehabilitación y resocialización, mediante planes y programas garantizados por el Estado. Volver a estudiar hace parte de ese proceso."),
      ("B", "perdió sus derechos de protección como adolescente, porque la infracción lo excluye del amparo del Código entero.",
       "Es incorrecta. El Código no excluye a quien cometió una infracción; al contrario, le reconoce un derecho específico a la rehabilitación y la resocialización. Sus demás derechos como adolescente se mantienen."),
      ("C", "solo puede volver si la mayoría de las familias lo acepta, porque prima el interés del grupo sobre el suyo.",
       "Es incorrecta. Los derechos de un adolescente no dependen de una votación de otras familias. La ley le reconoce el derecho a la resocialización, y la institución debe gestionar la convivencia sin excluirlo por la presión del grupo.")],
     "A",
     "El artículo 19 de la Ley 1098 es breve y directo: los niños, las niñas y los adolescentes que hayan cometido una infracción a la ley tienen derecho a la rehabilitación y resocialización, mediante planes y programas garantizados por el Estado e implementados por las instituciones y organizaciones que este determine. Por eso la infracción no le quita sus derechos ni lo deja a merced de la opinión de otras familias. La escuela, como parte de su entorno, contribuye a su resocialización. En la CNSC, la respuesta correcta suele reconocer derechos y descartar la exclusión como medida de protección para el grupo.",
     "Ley 1098 de 2006, art. 19", "Adolescente que cometió una infracción → derecho a la rehabilitación y resocialización.",
     [(L1098, "Los niños, las niñas y los adolescentes que hayan cometido una infracción a la ley tienen derecho a la rehabilitación y resocialización, mediante planes y programas garantizados por el Estado", "Ley 1098 de 2006, art. 19")])

caso("C362", "Las tabletas del patrocinador",
     "Para la feria tecnológica de la institución, una empresa de bebidas alcohólicas ofrece donar diez tabletas para la sala de informática. A cambio, pide que estudiantes de 10.°, con camisetas de la marca, entreguen muestras y volantes de su nueva cerveza a los visitantes adultos. El rector aclara que los estudiantes no beberán el producto y pide opinión al equipo docente.")
item("caso", "Q488", "C362", "NOR-DERECHOS", 3, "Protección frente a la utilización en la promoción y distribución de alcohol",
     "Según el artículo 20 de la Ley 1098 de 2006, frente a la propuesta lo procedente es",
     [("A", "aceptarla con autorización escrita de los padres, porque así se cumple con la corresponsabilidad de la familia.",
       "Es incorrecta. La autorización de los padres no convierte en legítima una actividad de la que la ley protege a los adolescentes. La corresponsabilidad sirve para garantizar sus derechos, no para habilitar su utilización en la promoción de alcohol."),
      ("B", "rechazarla, porque los estudiantes serían utilizados en actividades de promoción y distribución de bebidas alcohólicas.",
       "Es correcta. El numeral 3 del artículo 20 protege no solo contra el consumo, sino también contra la utilización o la oferta de menores en actividades de promoción, producción, distribución y comercialización. Entregar muestras de cerveza es exactamente eso."),
      ("C", "aceptarla siempre que no consuman la bebida, porque el Código solo protege a los menores del consumo de alcohol.",
       "Es incorrecta. Es una verdad a medias: el Código sí protege contra el consumo, pero el mismo numeral añade la utilización de menores en actividades de promoción y distribución. Que no beban no elimina la vulneración.")],
     "B",
     "El caso tiene una trampa: el rector aclara que los estudiantes no beberán, y eso hace pensar que no hay problema. Pero el numeral 3 del artículo 20 de la Ley 1098 protege a niñas, niños y adolescentes contra el consumo de sustancias psicoactivas o alcohólicas y también contra la utilización, el reclutamiento o la oferta de menores en actividades de promoción, producción, recolección, tráfico, distribución y comercialización. Repartir muestras con la marca es promoción y distribución. Ni la donación de tabletas ni la firma de los padres cambian esa protección. En la CNSC, lea completa la norma: a veces la segunda mitad del numeral decide la respuesta.",
     "Ley 1098 de 2006, art. 20, num. 3", "Art. 20, num. 3: protección contra el consumo Y contra su utilización en promoción o distribución.",
     [(L1098, "3. El consumo de tabaco, sustancias psicoactivas, estupefacientes o alcohólicas y la utilización, el reclutamiento o la oferta de menores en actividades de promoción, producción, recolección, tráfico, distribución y comercialización.", "Ley 1098 de 2006, art. 20, num. 3")])

# ---------------- L118 · Orientaciones 2022, estrategias y evaluación (Parte 46) ----------------
caso("C363", "La app de la tienda escolar",
     "Estudiantes de 11.° desarrollan una aplicación para que la tienda escolar registre pedidos y existencias. Trabajan con una metodología de desarrollo por etapas y gestionan el proyecto con un tablero de tareas. La docente de Tecnología e Informática revisa la estrategia «Modelos de diseño o metodologías de desarrollo de software educativo, o de gestión de proyectos» de las Orientaciones Curriculares para definir qué evaluar.")
item("caso", "Q489", "C363", "DIS-DIDAC", 2, "Evaluación de la estrategia de metodologías de desarrollo de software",
     "Según las Orientaciones Curriculares (2022), uno de los aspectos que la evaluación de esta estrategia debe evidenciar es",
     [("A", "la retroalimentación frecuente durante el juego, de manera que el equipo vea su propio avance real.",
       "Es incorrecta. Esa indicación aparece en el documento, pero para la estrategia de gamificación, donde la evaluación está ligada a la retroalimentación frecuente durante el juego. No es uno de los aspectos listados para las metodologías de desarrollo."),
      ("B", "el diseño de la narración del proyecto mediante un guion y un storyboard de la aplicación.",
       "Es incorrecta. El guion y el storyboard corresponden a la estrategia de storytelling, en la que se retroalimenta la experiencia del diseño de la narración. Para las metodologías de desarrollo el documento señala otros aspectos."),
      ("C", "la propuesta de licenciamiento de la aplicación en términos de costos, tiempo y compatibilidad.",
       "Es correcta. Entre los aspectos que debe evidenciar la evaluación de esta estrategia, el documento incluye la propuesta de licenciamiento en términos de costos, tiempo y compatibilidad, junto con el modelo elegido, la gestión y el algoritmo.")],
     "C",
     "Las tres opciones salen de la misma sección de las Orientaciones Curriculares, pero de estrategias distintas. Para los modelos de diseño o metodologías de desarrollo de software, el documento dice que la evaluación deberá evidenciar la selección y uso de un modelo o metodología, que responda a la necesidad que generó el sistema, la propuesta de licenciamiento en términos de costos, tiempo y compatibilidad, el proceso de gestión, la toma de decisiones y la elaboración del algoritmo computacional. La retroalimentación durante el juego es de la gamificación y el storyboard es del storytelling. En la CNSC, asocie cada estrategia con sus propios criterios de evaluación.",
     f"{OCN}, 5.2.2", "Metodologías de desarrollo → modelo elegido, necesidad, licenciamiento, gestión, decisiones, algoritmo.",
     [(OC, "La propuesta de licenciamiento, en términos de costos, tiempo, compatibilidad.", f"{OCN}, 5.2.2"),
      (OC, "La selección y uso de un modelo o metodología de desarrollo y/o de gestión.", f"{OCN}, 5.2.2")])

caso("C364", "Solo cuenta el día de la feria",
     "En 8.°, los estudiantes desarrollan durante seis semanas un proyecto tecnológico: un sistema de riego para la huerta escolar. Cada equipo pasa por fases de indagación, diseño, construcción y prueba, y sus integrantes asumen roles distintos. El docente de Tecnología e Informática anuncia que la nota del proyecto saldrá únicamente de cómo funcione el prototipo el día de la feria.")
item("caso", "Q490", "C364", "PED-ENSENAR", 2, "Evaluación en el aprendizaje basado en proyectos",
     "Según las Orientaciones Curriculares (2022), para evaluar esta estrategia el docente debería",
     [("A", "evaluar tanto el proceso como el producto, el desarrollo de las fases y los roles asumidos.",
       "Es correcta. Para el aprendizaje basado en problemas, retos o proyectos tecnológicos, el documento pide evaluar tanto el proceso como el producto, el desarrollo de las fases seguidas y los roles asumidos. El docente está dejando por fuera casi todo eso."),
      ("B", "evaluar solo el producto final, porque en un proyecto el aprendizaje se demuestra en la solución.",
       "Es incorrecta. Es lo que propone el docente. El producto es importante y sí se evalúa, pero las Orientaciones piden valorar también el proceso, las fases y los roles. Calificar solo la feria ignora seis semanas de aprendizaje."),
      ("C", "evaluar solo el proceso seguido, porque en un proyecto el producto final no debe recibir nota.",
       "Es incorrecta. Es el error opuesto al del docente. El documento no excluye el producto: pide evaluar tanto el proceso como el producto de las soluciones implementadas, así que ninguno de los dos se deja por fuera.")],
     "A",
     "La clave está en la palabra «tanto». Las Orientaciones Curriculares dicen que el aprendizaje basado en problemas, en retos o en proyectos tecnológicos se realiza a partir de un proyecto en el que se genera un producto, presentación o ejecución que desencadena un aprendizaje, y piden tener en cuenta evaluar tanto el proceso como el producto de las soluciones implementadas, el desarrollo de las fases seguidas en la experiencia de aprendizaje y los roles asumidos. Las opciones B y C se quedan con una sola mitad. En la CNSC, desconfíe de las opciones que evalúan un proyecto por un solo momento o un solo aspecto.",
     f"{OCN}, 5.2.2", "ABP/proyectos: evaluar proceso Y producto, fases seguidas y roles asumidos.",
     [(OC, "Evaluar tanto el proceso como el producto de las soluciones implementadas.", f"{OCN}, 5.2.2"),
      (OC, "El desarrollo de las fases seguidas en la experiencia de aprendizaje.", f"{OCN}, 5.2.2")])

caso("C365", "La tabla de puntos",
     "En 6.°, la docente de Tecnología e Informática usa una plataforma gamificada con puntos, insignias y niveles para trabajar algoritmos. Los estudiantes están muy motivados. Al cerrar el periodo, propone que la nota de cada estudiante sea su posición en la tabla de puntos acumulados, sin otra revisión durante el juego. Un colega le sugiere revisar lo que dicen las Orientaciones Curriculares sobre la gamificación.")
item("caso", "Q491", "C365", "PED-EVAL", 3, "Evaluación en la estrategia de gamificación",
     "De acuerdo con las Orientaciones Curriculares (2022), el ajuste más pertinente a su propuesta es",
     [("A", "mantener la nota por puntos acumulados, porque la gamificación brinda beneficios motivacionales y de cooperación.",
       "Es incorrecta. Es cierto que el documento reconoce beneficios motivacionales y de cooperación, pero eso no responde a cómo evaluar. La evaluación no puede reducirse a una tabla de puntos sin retroalimentación ni referencia a las competencias."),
      ("B", "definir la evaluación a partir de las competencias esperadas y retroalimentar con frecuencia durante el juego.",
       "Es correcta. El documento dice que en la gamificación la evaluación está ligada a la retroalimentación frecuente durante el juego, para que se vea el avance, y que debe definirse a partir de las competencias que se esperan observar."),
      ("C", "reemplazar el juego por una prueba escrita final, porque la gamificación no permite evaluar las competencias.",
       "Es incorrecta. Las Orientaciones presentan la gamificación como una estrategia que apoya la evaluación del área. El problema no es el juego, sino que la docente no lo conecta con las competencias ni retroalimenta durante el proceso.")],
     "B",
     "La opción A es atractiva porque usa un dato verdadero del documento: la gamificación brinda beneficios motivacionales, lúdicos y de cooperación. Pero la pregunta es cómo evaluar. Las Orientaciones Curriculares dicen que la evaluación en la gamificación está ligada a la retroalimentación frecuente durante el juego de manera que se vea el avance, y que debe definirse a partir de las competencias que se esperan observar y evidenciar en las y los estudiantes. Convertir la posición en la tabla en nota no cumple ninguna de las dos condiciones. En la CNSC, una estrategia motivadora no reemplaza la evaluación formativa referida a competencias.",
     f"{OCN}, 5.2.2, Tabla 8", "Gamificación: retroalimentación frecuente durante el juego + evaluación definida desde las competencias.",
     [(OC, "La evaluación está ligada a la retroalimentación frecuente durante el juego de manera que se vea el avance; debe definirse a partir de las competencias que se esperan observar y evidenciar en las y los estudiantes.", f"{OCN}, 5.2.2, Tabla 8")])

caso("C366", "El orden de la tabla",
     "Al revisar el plan de área de 6.° y 7.°, el coordinador le pide a la docente de Tecnología e Informática que trabaje las evidencias de aprendizaje en el mismo orden en que aparecen en la tabla de las Orientaciones Curriculares y que, en cada periodo, desarrolle los cuatro componentes por separado. La docente quiere organizarlas según un proyecto sobre el manejo de residuos del barrio.")
item("caso", "Q492", "C366", "DIS-COMP", 3, "Uso flexible de las evidencias de aprendizaje y los componentes",
     "Según las Orientaciones Curriculares (2022), la docente puede",
     [("A", "seguir el orden de la tabla en cada periodo, porque esa secuencia garantiza la progresión entre los grados.",
       "Es incorrecta. Es lo que pide el coordinador. El documento dice expresamente que las evidencias de aprendizaje no tienen un orden secuencial para su selección y desarrollo, así que el orden de la tabla no es obligatorio."),
      ("B", "trabajar todas las evidencias en cada grado, porque cada tabla fija lo que se evalúa en un solo año escolar.",
       "Es incorrecta. Las evidencias están propuestas para los dos o tres grados escolares que conforman el conjunto de cada tabla, no para un solo año. Por eso la docente puede decidir cuáles va a considerar para su curso."),
      ("C", "elegir las evidencias según su propósito e integrar los componentes, porque no tienen un orden secuencial.",
       "Es correcta. El documento dice que las evidencias no tienen un orden secuencial, que el docente puede decidir cuáles va a considerar según su interés y propósito de aprendizaje, y que lo mismo ocurre con los componentes, que puede integrar.")],
     "C",
     "El caso combina dos decisiones: el orden de las evidencias y la forma de trabajar los componentes. Las Orientaciones Curriculares responden ambas: las evidencias de aprendizaje están propuestas para los dos o tres grados de cada conjunto, no tienen un orden secuencial para su selección y desarrollo, y el docente puede decidir cuáles va a considerar según su interés y propósito de aprendizaje. Lo mismo ocurre con los componentes, que puede integrar a la clase según los temas o las capacidades que quiere potenciar. El documento lo llama una propuesta flexible y adaptable. En la CNSC, recuerde que los referentes orientan, pero no imponen una secuencia rígida.",
     f"{OCN}, 5.2.2", "Evidencias de aprendizaje: sin orden secuencial; el docente elige y puede integrar componentes.",
     [(OC, "estos no tienen un orden secuencial para su selección y desarrollo, de tal forma que el docente puede decidir cuáles va a considerar para su curso, según su interés y propósito de aprendizaje", f"{OCN}, 5.2.2"),
      (OC, "Lo mismo ocurre con los componentes, los cuales puede integrar a la clase en relación con los temas de estudio que va a tratar", f"{OCN}, 5.2.2")])

# ---------------- L119 · Decreto 1421 de 2017, arts. 3 a 5 ----------------
caso("C367", "La promoción de Samuel",
     "Samuel, estudiante de 5.° con discapacidad intelectual, tiene un PIAR con flexibilización curricular. En la comisión de evaluación y promoción, una docente sostiene que debe ser promovido automáticamente «por su condición». Otro docente responde que debe alcanzar exactamente los mismos desempeños que el resto del grupo, sin tener en cuenta su PIAR. La docente de Tecnología e Informática revisa el Decreto 1421 de 2017.")
item("caso", "Q493", "C367", "PED-INCL", 3, "Promoción de estudiantes con discapacidad",
     "Según el Decreto 1421 de 2017, la decisión sobre la promoción de Samuel debe",
     [("A", "regirse por las mismas disposiciones de promoción, teniendo en cuenta su flexibilización curricular y su trayectoria.",
       "Es correcta. El decreto dice que la promoción de estudiantes con discapacidad está regida por las mismas disposiciones, y que tendrá en cuenta la flexibilización curricular basada en la valoración pedagógica, su trayectoria, su proyecto de vida y las competencias desarrolladas."),
      ("B", "darse de manera automática al grado siguiente, porque su discapacidad lo exime de los criterios del sistema.",
       "Es incorrecta. Es la postura de la primera docente. El decreto no establece una promoción automática: dice que se rige por las mismas disposiciones que para los demás estudiantes, aunque teniendo en cuenta la flexibilización curricular."),
      ("C", "exigir los mismos desempeños del resto del grupo, porque la promoción se rige por las mismas disposiciones.",
       "Es incorrecta. Es la postura del segundo docente y es una verdad a medias. Las disposiciones son las mismas, pero el decreto exige tener en cuenta la flexibilización curricular, la valoración pedagógica, la trayectoria y el riesgo de deserción.")],
     "A",
     "Las dos posturas del caso fallan por extremos. El Decreto 1421 modificó el artículo 2.3.3.3.3.6 del Decreto 1075: la promoción de estudiantes con discapacidad en la educación básica y media está regida por las mismas disposiciones de la sección, y tendrá en cuenta la flexibilización curricular que realice el establecimiento con base en los resultados de la valoración pedagógica, su trayectoria educativa, proyecto de vida, las competencias desarrolladas, las situaciones de repitencia y el riesgo de deserción escolar. No hay promoción automática ni se ignora el PIAR. En la CNSC, la opción correcta en inclusión suele combinar las mismas reglas con los ajustes del caso.",
     "Decreto 1421 de 2017, art. 3 (modifica el art. 2.3.3.3.3.6 del Decreto 1075 de 2015)", "Promoción con discapacidad: mismas disposiciones + flexibilización curricular, trayectoria, proyecto de vida.",
     [(D1421, "La promoción de estudiantes con discapacidad en la educación básica y media está regida por las mismas disposiciones establecidas en la presente sección, la cual tendrá en cuenta la flexibilización curricular que realice el establecimiento educativo con base en los resultados de la valoración pedagógica de estos estudiantes", "Decreto 1421 de 2017, art. 3 (art. 2.3.3.3.3.6 del Decreto 1075 de 2015)"),
      (D1421, "su trayectoria educativa, proyecto de vida, las competencias desarrolladas", "Decreto 1421 de 2017, art. 3 (art. 2.3.3.3.3.6 del Decreto 1075 de 2015)")])

caso("C368", "Sin asignaturas a cargo",
     "En una institución de Yopal, una docente no tiene asignaturas a cargo. Durante la jornada escolar desarrolla proyectos pedagógicos de orientación y convivencia escolar y proyectos de lectura y escritura con el bibliobanco de textos y la biblioteca, en los horarios que definió el rector. Una compañera nueva le pregunta qué tipo de cargo docente ocupa.")
item("caso", "Q494", "C368", "NOR-ESTATUTO", 2, "Tipos de cargos docentes",
     "Según el artículo 2.4.6.3.3 del Decreto 1075 de 2015, modificado por el Decreto 1421 de 2017, ella ejerce un cargo de",
     [("A", "docente de aula, porque desarrolla actividades curriculares complementarias que le asigna el rector.",
       "Es incorrecta. Los docentes de aula también tienen actividades complementarias, pero se definen por tener asignación académica a través de asignaturas en las áreas del plan de estudios. Ella no tiene asignaturas a cargo."),
      ("B", "docente líder de apoyo, porque desarrolla su actividad a través de proyectos pedagógicos y de apoyo.",
       "Es correcta. El decreto define a los docentes líderes de apoyo como quienes desarrollan su actividad académica a través de proyectos pedagógicos y otras actividades de apoyo, como la orientación y convivencia escolar y el uso del bibliobanco y las bibliotecas."),
      ("C", "docente de apoyo pedagógico, porque acompaña a los estudiantes con proyectos de lectura y de convivencia.",
       "Es incorrecta. El de apoyo pedagógico es un tipo de cargo distinto. Las actividades que describe el caso, orientación y convivencia y proyectos de lectura con el bibliobanco, aparecen literalmente en la definición de docente líder de apoyo.")],
     "B",
     "El decreto distingue tres tipos de cargos docentes: docentes de aula, docentes líderes de apoyo y docentes de apoyo pedagógico. Los de aula tienen asignación académica a través de asignaturas. Los líderes de apoyo desarrollan su actividad académica a través de proyectos pedagógicos y otras actividades de apoyo para la formación integral, relacionadas con la orientación y convivencia escolar, el uso pedagógico del bibliobanco de textos y las bibliotecas para proyectos de oralidad, escritura y lectura, entre otras. El caso describe justamente eso, en la jornada escolar y con horarios definidos por el rector. En la CNSC, identifique el cargo por la forma en que se desarrolla la actividad académica.",
     "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 2", "Aula = asignaturas; líder de apoyo = proyectos pedagógicos (convivencia, lectura, bibliobanco…).",
     [(D1421, "Docentes líderes de apoyo: Son los docentes que desarrollan su actividad académica a través de proyectos pedagógicos y otras actividades de apoyo para la formación integral de los estudiantes, relacionadas con la orientación y convivencia escolar", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 2"),
      (D1421, "Los cargos docentes son de tres tipos: docentes de aula, docentes líderes de apoyo y docentes de apoyo pedagógico", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015)")])

caso("C369", "El club de robótica",
     "El rector le asigna a la docente de aula de Tecnología e Informática, en el marco del proyecto educativo institucional, coordinar el club de robótica como actividad curricular complementaria. Un compañero le dice que no tiene por qué aceptarlo, porque los docentes de aula «solo dictan sus asignaturas» y esas actividades son de otro tipo de cargo.")
item("caso", "Q495", "C369", "NOR-ESTATUTO", 3, "Responsabilidades del docente de aula",
     "Según el artículo 2.4.6.3.3 del Decreto 1075 de 2015, modificado por el Decreto 1421 de 2017, a la docente",
     [("A", "solo le corresponde su asignación académica, porque las actividades de apoyo son propias de los líderes de apoyo.",
       "Es incorrecta. Es lo que dice el compañero. Los líderes de apoyo trabajan con proyectos pedagógicos, pero eso no excluye que los docentes de aula también tengan actividades complementarias: el decreto se las asigna expresamente."),
      ("B", "le corresponde asumirla solo si se descuenta de sus clases, porque su jornada se limita a la asignación académica.",
       "Es incorrecta. El decreto no condiciona estas actividades a descontar horas de clase. Dice que los docentes de aula, además de su asignación académica, son responsables de las demás actividades curriculares complementarias que les asigne el rector."),
      ("C", "también le corresponden las actividades curriculares complementarias que le asigne el rector en el marco del PEI.",
       "Es correcta. El decreto dice que los docentes de aula desarrollan su asignación académica en las áreas del plan de estudios y que igualmente son responsables de las demás actividades curriculares complementarias que les asigne el rector en el marco del PEI.")],
     "C",
     "El distractor fuerte es la opción A, porque usa una distinción real del decreto entre docentes de aula y líderes de apoyo. Pero el numeral 1 del artículo 2.4.6.3.3 dice que los docentes de aula son los que tienen asignación académica a través de asignaturas y actividades curriculares en las áreas del plan de estudios, e igualmente son responsables de las demás actividades curriculares complementarias que les sean asignadas por el rector o director rural, en el marco del proyecto educativo institucional. Coordinar el club de robótica asignado por el rector cabe ahí. En la CNSC, la respuesta correcta suele reconocer las responsabilidades institucionales que acompañan el cargo.",
     "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 1", "Docente de aula: asignación académica + actividades curriculares complementarias asignadas por el rector en el marco del PEI.",
     [(D1421, "Igualmente son responsables de las demás actividades curriculares complementarias que le sean asignadas por el rector o director rural, en el marco del proyecto educativo institucional del establecimiento educativo.", "Decreto 1421 de 2017, art. 5 (art. 2.4.6.3.3 del Decreto 1075 de 2015), num. 1")])

# ---------------- L120 · Orientaciones 2022, rol de los actores (Parte 47) ----------------
caso("C370", "Más horas para el examen",
     "Para mejorar los resultados de las pruebas de Estado, el rector propone que en 10.° y 11.° Tecnología e Informática deje de ser un área del plan de estudios y pase a ser una electiva que cada estudiante pueda tomar o no. Las horas liberadas se dedicarían a preparación para el examen. La docente del área prepara su argumento con las Orientaciones Curriculares.")
item("caso", "Q496", "C370", "PED-CURR", 2, "Carácter obligatorio y fundamental del área",
     "Según las Orientaciones Curriculares (2022), la propuesta del rector",
     [("A", "no procede, porque el área es obligatoria, básica y fundamental según los artículos 23 y 31 de la Ley 115.",
       "Es correcta. El documento dice que un factor decisivo de la calidad es el reconocimiento e implementación del área como obligatoria, básica y fundamental, exigida en los artículos 23 y 31 de la Ley General de Educación, que incluyen la media."),
      ("B", "procede en la media, porque la autonomía institucional permite definir qué áreas son optativas en esos grados.",
       "Es incorrecta. Los establecimientos sí tienen autonomía, y el documento la menciona, pero esa autonomía se ejerce dentro de la ley. El área está exigida como obligatoria y fundamental, así que no puede volverse optativa."),
      ("C", "procede si la aprueba el consejo directivo, porque las áreas fundamentales de cada nivel se definen en el PEI.",
       "Es incorrecta. El consejo directivo adopta decisiones del PEI, pero no puede cambiar lo que la ley define como área obligatoria y fundamental. Las áreas obligatorias vienen de los artículos 23 y 31 de la Ley 115.")],
     "A",
     "El distractor B es atractivo porque las Orientaciones Curriculares sí hablan de la autonomía institucional. Pero el mismo párrafo dice que los establecimientos, en el marco de esa autonomía, fomentan una educación de alta calidad, y que un factor decisivo de dicha calidad es el reconocimiento e implementación del Área de Tecnología e Informática como obligatoria, básica y fundamental, exigida en los artículos 23 y 31 de la Ley 115. El artículo 31 se refiere a la media académica, así que el argumento vale para 10.° y 11.°. En la CNSC, la autonomía institucional nunca permite desconocer las áreas obligatorias de la ley.",
     f"{OCN}, 6.1", "T&I es área obligatoria, básica y fundamental (Ley 115, arts. 23 y 31); la autonomía no la vuelve optativa.",
     [(OC, "Un factor decisivo de dicha calidad lo constituye el reconocimiento e implementación del Área de Tecnología e Informática como obligatoria, básica y fundamental exigida en los artículos 23 y 31 de la misma Ley.", f"{OCN}, 6.1")])

caso("C371", "El perfil que busca el concurso",
     "En el grupo de estudio para el concurso docente, un ingeniero de sistemas sostiene que el docente de Tecnología e Informática debe ser, ante todo, un experto técnico, y que la pedagogía «es un complemento que se aprende en la práctica». Una licenciada responde que lo técnico es secundario y que basta con dominar la didáctica general. Deciden revisar cómo definen el rol del docente del área las Orientaciones Curriculares.")
item("caso", "Q497", "C371", "DIS-DIDAC", 3, "Rol del docente del área de Tecnología e Informática",
     "Según las Orientaciones Curriculares (2022), el docente del área es",
     [("A", "un experto en uno o varios campos técnicos, al que la pedagogía del área le sirve como complemento.",
       "Es incorrecta. Es la postura del ingeniero e invierte el orden del documento. Las Orientaciones definen al docente primero como experto en la pedagogía de la tecnología y sus didácticas, y además como experto en uno o varios campos."),
      ("B", "un experto en la pedagogía de la tecnología y sus didácticas, y además en uno o varios de sus campos.",
       "Es correcta. El documento dice que el docente de T&I es un experto en la pedagogía de la tecnología y en el uso de las didácticas generales, específicas y emergentes, y es además un experto en uno o varios campos de la tecnología y la informática."),
      ("C", "un experto en la didáctica general de la escuela, al que el dominio técnico del área le resulta secundario.",
       "Es incorrecta. Es la postura de la licenciada. El documento no reduce el rol a la didáctica general: pide didácticas específicas y emergentes del área y, además, experticia en uno o varios campos de la tecnología y la informática.")],
     "B",
     "Las dos posturas del caso toman solo una parte del perfil. Las Orientaciones Curriculares dicen que el docente del área de T&I es un experto en la pedagogía de la tecnología, el uso de las didácticas generales, específicas y emergentes que hacen posible la enseñanza de las competencias del área, y es además un experto en uno o varios de los campos en que la tecnología y la informática se manifiestan. Es decir, primero la pedagogía y las didácticas propias del área, y además el dominio de los campos. En la CNSC, un perfil técnico sin pedagogía o una pedagogía sin área específica es una respuesta incompleta.",
     f"{OCN}, 6.2", "Docente de T&I: experto en pedagogía de la tecnología y sus didácticas + experto en uno o varios campos.",
     [(OC, "El docente del área de T&I es un experto en la pedagogía de la tecnología, el uso de las didácticas generales, específicas y emergentes que hacen posible la enseñanza de las competencias del área; es además, un experto en uno o varios de los campos en que la tecnología y la informática se manifiestan.", f"{OCN}, 6.2")])

caso("C372", "«Yo no sé de computadores»",
     "En la entrega de informes de 7.°, una madre le dice a la docente de Tecnología e Informática: «Yo no sé nada de computadores, así que en esta materia no puedo ayudar a mi hijo en nada; eso es cosa de ustedes». La docente quiere explicarle cuál es el papel de la familia en el área, según las Orientaciones Curriculares.")
item("caso", "Q498", "C372", "PED-CURR", 2, "Rol de la familia en el área de Tecnología e Informática",
     "De acuerdo con las Orientaciones Curriculares (2022), la docente debería explicarle que",
     [("A", "su papel es enseñarle en casa los contenidos técnicos que la clase no alcanza a cubrir durante el periodo.",
       "Es incorrecta. Asigna a la familia una tarea que el documento le atribuye al establecimiento: son el EE y sus docentes quienes aseguran el desarrollo de competencias y el aprendizaje de conocimientos disciplinares."),
      ("B", "su papel es mínimo en esta área, porque las competencias tecnológicas se desarrollan solo en el colegio.",
       "Es incorrecta. Aunque el colegio asegura las competencias del área, el documento no deja a la familia por fuera: habla de complementariedad y ofrece recomendaciones para el acompañamiento de padres y cuidadores en las actividades del área."),
      ("C", "su papel es complementario, porque la familia privilegia la protección, el cuidado y el desarrollo emocional.",
       "Es correcta. El documento dice que la familia privilegia la protección, el cuidado y el desarrollo emocional, mientras el establecimiento y sus docentes aseguran las competencias y los conocimientos disciplinares; de ahí su complementariedad.")],
     "C",
     "La madre cree que, si no domina lo técnico, no tiene nada que aportar. Las Orientaciones Curriculares responden con la idea de complementariedad: mientras la familia privilegia la protección, el cuidado y el desarrollo emocional, el establecimiento educativo y sus docentes aseguran el desarrollo de competencias de formación y el aprendizaje de conocimientos disciplinares necesarios para el desempeño en sociedad. Por eso el documento incluye recomendaciones para que padres y cuidadores acompañen las actividades del área. Ni se le exige enseñar contenidos ni se la excluye. En la CNSC, la alianza familia-escuela se presenta como complementaria, con funciones distintas para cada una.",
     f"{OCN}, 6.3", "Familia: protección, cuidado y desarrollo emocional; escuela: competencias y conocimientos → complementariedad.",
     [(OC, "Mientras la familia privilegia la protección, el cuidado y el desarrollo emocional, el EE y sus docentes aseguran el desarrollo de competencias de formación y el aprendizaje de conocimientos disciplinares necesarios para el desempeño en sociedad, de ahí su complementariedad.", f"{OCN}, 6.3")])

caso("C373", "La guía de los veinte pasos",
     "En 7.°, el docente de Tecnología e Informática entrega una guía con veinte pasos detallados para construir una lámpara con materiales reciclados: qué material usar, qué medidas cortar y en qué orden ensamblar. Los estudiantes no identifican ningún problema ni proponen alternativas; solo deben seguir las instrucciones. Al final, todas las lámparas son iguales.")
item("caso", "Q499", "C373", "PED-ENSENAR", 1, "Rol del estudiante en el área",
     "Según las Orientaciones Curriculares (2022), esta clase desconoce principalmente el rol de los estudiantes como",
     [("A", "personas críticas y propositivas que exploran su entorno, identifican problemas y proponen soluciones.",
       "Es correcta. El documento dice que niñas, niños y adolescentes son responsables de su aprendizaje como personas críticas, reflexivas, creativas y propositivas, que exploran su entorno, identifican problemas y proponen alternativas de solución."),
      ("B", "receptores cuidadosos que siguen con precisión las instrucciones que el docente experto ha preparado antes.",
       "Es incorrecta. Describe lo que la clase sí promueve, y es justo lo contrario del rol que plantean las Orientaciones. El documento les asigna a las y los estudiantes un rol protagónico, no de simples ejecutores de instrucciones."),
      ("C", "usuarios responsables que aplican las normas de seguridad al manipular herramientas y materiales.",
       "Es incorrecta. La seguridad es importante en el área, pero no es lo que el caso deja de lado: el problema es que los estudiantes no exploran, no identifican problemas ni proponen alternativas, que es el rol que describe el documento.")],
     "A",
     "Las Orientaciones Curriculares dicen que niñas, niños y adolescentes son responsables de su aprendizaje en tanto son personas críticas, reflexivas, creativas y propositivas, y que en el Área de Tecnología e Informática pueden explorar su entorno, identificar problemas, necesidades y deseos de orden tecnológico e informático y proponer alternativas de solución. Por eso asumen un rol protagónico. Una guía cerrada de veinte pasos, con resultados idénticos, deja a los estudiantes como ejecutores y les quita ese protagonismo. En la CNSC, prefiera las opciones que ponen al estudiante a identificar problemas y proponer soluciones, no solo a seguir instrucciones.",
     f"{OCN}, 6.4", "Estudiante en T&I: protagonista crítico y propositivo que identifica problemas y propone soluciones.",
     [(OC, "entendemos que niñas, niños y adolescentes son responsables de su aprendizaje en tanto son personas críticas, reflexivas, creativas y propositivas", f"{OCN}, 6.4"),
      (OC, "donde pueden explorar su entorno, identificar problemas, necesidades y deseos de orden tecnológico e informático y proponer alternativas de solución", f"{OCN}, 6.4")])

# ---------------- L121 · Ley 1620 de 2013, art. 23 (caso) ----------------
caso("C374", "El chat de los profesores",
     "Un estudiante de 9.° fue atendido en una IPS por las lesiones que le causó una agresión escolar, y la IPS reportó el caso como lo establece la Ley 1620. Al día siguiente, un docente comparte en el grupo de WhatsApp de profesores el nombre del estudiante, el diagnóstico médico y fotos de las lesiones, «para que todos estemos atentos». La docente de Tecnología e Informática se pregunta qué debía hacerse con esa información.")
item("caso", "Q500", "C374", "NOR-SIST", 3, "Intimidad y confidencialidad en el reporte de casos",
     "Según el artículo 23 de la Ley 1620 de 2013, lo procedente frente a la información del caso es",
     [("A", "difundirla entre los docentes, porque el caso ya fue reportado al Sistema Unificado de Información.",
       "Es incorrecta. Que la IPS haya reportado el caso al Sistema Unificado de Información no autoriza a difundir los datos. El mismo artículo exige a las IPS, EPS y a las instituciones educativas garantizar la intimidad y la confidencialidad."),
      ("B", "garantizar la intimidad y la confidencialidad del estudiante, deber que también tienen las instituciones educativas.",
       "Es correcta. El artículo 23 dice que las IPS, EPS y las IE garantizarán el derecho a la intimidad y la confidencialidad de las personas involucradas. Compartir el nombre, el diagnóstico y las fotos en un chat vulnera ese deber."),
      ("C", "pedir a la IPS la historia clínica completa, porque la institución forma parte del equipo que hace el reporte.",
       "Es incorrecta. El reporte lo hacen las instituciones prestadoras y las entidades promotoras de salud. La institución educativa no adquiere por eso acceso a la historia clínica; su deber es proteger la intimidad del estudiante.")],
     "B",
     "La trampa es pensar que, como el caso ya fue reportado, la información deja de ser reservada. El artículo 23 de la Ley 1620 dice que el sector salud debe reportar, a través de las IPS y las EPS, al Sistema Unificado de Información los casos de maltrato, violencia escolar o vulneración de derechos sexuales y reproductivos que atienda, y cierra con una garantía: las IPS, EPS y las IE garantizarán el derecho a la intimidad y la confidencialidad de las personas involucradas. La institución educativa está nombrada expresamente. En la CNSC, toda opción que exponga datos de un estudiante, aunque sea con buena intención, suele ser incorrecta.",
     "Ley 1620 de 2013, art. 23, num. 3", "Reporte de casos: IPS, EPS e instituciones educativas garantizan intimidad y confidencialidad.",
     [(L1620, "Las IPS, EPS y las IE garantizarán el derecho a la intimidad y la confidencialidad de las personas involucradas.", "Ley 1620 de 2013, art. 23, num. 3"),
      (L1620, "Reportar, a través de las instituciones prestadoras de salud y las entidades promotoras de salud, al Sistema Unificado de Información de que trata el artículo 28 de esta ley", "Ley 1620 de 2013, art. 23, num. 3")])

# ---------------- L122 (adelanto) · Orientaciones 2022, sector rural e indicadores ----------------
caso("C375", "Dos computadores en la vereda",
     "En una sede rural de Yopal, donde las familias viven de la ganadería y de cultivos de arroz, el docente de Tecnología e Informática planea todo el año solo con ofimática en los dos computadores disponibles. Una colega le propone incluir también el estudio de las herramientas y técnicas que la comunidad usa en sus labores, y aplicar la informática al registro de la producción de las fincas.")
item("caso", "Q501", "C375", "DIS-DIDAC", 3, "Enfoque territorial del área en el sector rural",
     "Según las Orientaciones Curriculares (2022), la propuesta más pertinente para esta sede es",
     [("A", "concentrarse en la ofimática con los computadores, porque el cierre de la brecha digital es la prioridad rural.",
       "Es incorrecta. El cierre de la brecha digital sí es un propósito del documento, pero no el único. Las Orientaciones piden además estudiar la tecnología local y ancestral, así que limitar el año a la ofimática deja por fuera una parte esencial."),
      ("B", "concentrarse en la tecnología ancestral de la vereda, porque el enfoque territorial deja la informática en segundo lugar.",
       "Es incorrecta. Es el error opuesto. El enfoque territorial no relega la informática: el documento pide implementar su uso en el progreso del sistema productivo agrícola y ganadero, junto con el estudio de la tecnología local."),
      ("C", "combinar el estudio de la tecnología local y ancestral con el uso de la informática en el sistema productivo.",
       "Es correcta. El documento dice que el área en el sector rural debe favorecer tanto el estudio de la tecnología local y ancestral usada en labores cotidianas como implementar el uso de la informática en el progreso de su sistema productivo.")],
     "C",
     "La palabra clave es «tanto… como». Las Orientaciones Curriculares dicen que el Área de Tecnología e Informática en el sector rural debe asegurar un enfoque territorial, multicultural y diverso, para que el cierre de la brecha social, económica y digital sea una realidad, y que debe favorecer tanto el estudio de la tecnología local y ancestral usado en labores cotidianas, preservando la memoria histórica de la comunidad, como implementar el uso de la informática en el progreso de su sistema productivo agrícola y ganadero. Cada opción incorrecta se queda con una sola mitad. En la CNSC, la respuesta correcta en contextos rurales integra lo local con lo informático.",
     f"{OCN}, 6.7", "Sector rural: tecnología local y ancestral + informática para el sistema productivo.",
     [(OC, "debe favorecer tanto el estudio de la tecnología local y ancestral usado en labores cotidianas y preservando la memoria histórica de la comunidad, como implementar el uso la informática en el progreso de su sistema productivo agrícolas, ganaderos, industriales y científicos", f"{OCN}, 6.7")])

caso("C376", "¿Quién nos forma en las Orientaciones?",
     "Varios docentes de Tecnología e Informática de Yopal quieren formación para aplicar las Orientaciones Curriculares de 2022 en sus instituciones. Uno opina que cada docente debe estudiarlas por su cuenta, porque «ninguna entidad tiene que ver con eso». Otro propone pedir que la formación sobre el documento quede en el instrumento de formación docente de la entidad territorial.")
item("caso", "Q502", "C376", "PED-CURR", 2, "Indicadores de implementación de las Orientaciones Curriculares",
     "Según las Orientaciones Curriculares (2022), la formación sobre el documento debe quedar incluida en",
     [("A", "los Planes Territoriales de Formación Docente, que deben incluir las Secretarías de Educación.",
       "Es correcta. El documento dice que las Secretarías de Educación incluirán en sus Planes Territoriales de Formación Docente acciones de formación, capacitación, innovación y divulgación de las orientaciones para directivos docentes y docentes del área."),
      ("B", "los programas de certificación de las universidades, que deben acreditar a los docentes del área.",
       "Es incorrecta. El documento hace recomendaciones a las instituciones de educación superior para actualizar licenciaturas y posgrados, pero no les asigna certificar a los docentes en servicio. El indicador recae en las Secretarías."),
      ("C", "el plan de estudios de cada institución, que debe aprobar el consejo académico cada año.",
       "Es incorrecta. El plan de estudios organiza la enseñanza para los estudiantes, no la formación de los docentes. Según el documento, la formación sobre las Orientaciones debe quedar en los planes territoriales de la Secretaría de Educación.")],
     "A",
     "El primer docente se equivoca al decir que ninguna entidad tiene un papel. Entre los indicadores para el seguimiento y la evaluación de la implementación, las Orientaciones Curriculares dicen que las Secretarías de Educación incluirán en sus Planes Territoriales de Formación Docente (PTFD) acciones de formación, capacitación, innovación y divulgación de estas orientaciones a directivos docentes y docentes del área, para asegurar su conocimiento y la actualización curricular en cada establecimiento. Las universidades reciben otras recomendaciones y el plan de estudios es para los estudiantes. En la CNSC, asocie la formación de docentes en servicio con la entidad territorial y su plan de formación.",
     f"{OCN}, 6.9", "Formación en las Orientaciones → Secretarías de Educación, en sus Planes Territoriales de Formación Docente.",
     [(OC, "Las Secretarías de Educación incluirán en sus Planes Territoriales de Formación Docente (PTFD), acciones de formación, capacitación, innovación y divulgación de éstas orientaciones curriculares a directivos docentes y docentes del área", f"{OCN}, 6.9")])

# ---------------- Ficha F47 · Ley 1620, art. 23 (L121) ----------------
ficha = {
    "id": "F47", "familia": "NOR-SIST",
    "titulo": "El sector salud en el Sistema de Convivencia Escolar (Ley 1620, art. 23)",
    "lectura": "El artículo 23 de la Ley 1620 de 2013 explica qué le corresponde al Ministerio de Salud y Protección Social dentro del Sistema Nacional de Convivencia Escolar, como coordinador del Sistema General de Seguridad Social en Salud. Primero, garantizar que las entidades prestadoras de salud, en el marco de la ruta de atención integral, sean el enlace con el personal especializado de los establecimientos educativos. Esos equipos, conformados por la EPS y el establecimiento educativo, acompañan a los estudiantes que han sido víctimas y también a sus victimarios, y hacen trabajo social con sus familias. Segundo, ejecutar con las secretarías de educación certificadas acciones de promoción de salud sexual y reproductiva y de prevención de embarazos e infecciones de transmisión sexual, a través de los proyectos de los establecimientos. Tercero, reportar, por medio de las IPS y las EPS, al Sistema Unificado de Información los casos de maltrato, violencia escolar o vulneración de derechos sexuales y reproductivos que atiendan. Todo esto con una garantía: las IPS, EPS y las instituciones educativas protegen la intimidad y la confidencialidad de las personas involucradas. En la prueba, recuerde que el sector salud acompaña y reporta, pero no sanciona ni reemplaza a la escuela.",
    "puntos": [
        "Las entidades de salud son el enlace con el personal especializado de los colegios, dentro de la ruta.",
        "Los equipos EPS + colegio acompañan a víctimas y a victimarios, y hacen trabajo social con las familias.",
        "Salud y secretarías ejecutan acciones de salud sexual y reproductiva a través de los proyectos escolares.",
        "IPS y EPS reportan los casos atendidos al Sistema Unificado de Información.",
        "IPS, EPS e instituciones educativas garantizan intimidad y confidencialidad.",
    ],
    "citas": [
        {"doc": L1620, "texto": "Garantizar que las entidades prestadoras de salud, en el marco de la ruta de atención integral, sean el enlace con el personal especializado de los establecimientos educativos", "ubicacion": "Ley 1620 de 2013, art. 23, num. 1"},
        {"doc": L1620, "texto": "Estos equipos conformados por la EPS y el establecimiento educativo acompañarán aquellos estudiantes que han sido víctimas así como a sus victimarios y harán trabajo social con sus respectivas familias.", "ubicacion": "Ley 1620 de 2013, art. 23, num. 1"},
        {"doc": L1620, "texto": "Las IPS, EPS y las IE garantizarán el derecho a la intimidad y la confidencialidad de las personas involucradas.", "ubicacion": "Ley 1620 de 2013, art. 23, num. 3"},
    ],
}

item("conocimiento", "K093", "F47", "NOR-SIST", 1, "Papel de las entidades de salud en la ruta de atención integral",
     "Según el artículo 23 de la Ley 1620 de 2013, en el marco de la ruta de atención integral las entidades prestadoras de salud deben ser",
     [("A", "la instancia que define las sanciones de los estudiantes agresores en los casos que atienden.",
       "Es incorrecta. La ley no le asigna al sector salud la función de sancionar. Las sanciones se tramitan en la institución, según el manual de convivencia y el debido proceso; la salud acompaña y reporta."),
      ("B", "el enlace con el personal especializado de los establecimientos educativos en la atención.",
       "Es correcta. El numeral 1 del artículo 23 dice que el Ministerio de Salud debe garantizar que las entidades prestadoras de salud, en el marco de la ruta de atención integral, sean el enlace con el personal especializado de los establecimientos educativos."),
      ("C", "la autoridad que reemplaza al comité escolar de convivencia cuando el caso resulta grave.",
       "Es incorrecta. Las entidades de salud no reemplazan al comité escolar de convivencia. Su papel es servir de enlace y conformar equipos con el establecimiento para acompañar a los estudiantes y a sus familias.")],
     "B",
     "El artículo 23 de la Ley 1620 de 2013 describe las responsabilidades del Ministerio de Salud y Protección Social en el sistema de convivencia escolar. La primera es garantizar que las entidades prestadoras de salud, en el marco de la ruta de atención integral, sean el enlace con el personal especializado de los establecimientos educativos. Es una función de articulación y acompañamiento, no de sanción ni de reemplazo de las instancias escolares, como el comité de convivencia. En la CNSC, recuerde qué hace cada actor del sistema: la escuela atiende y aplica su manual, y el sector salud se articula con ella y acompaña.",
     "Ley 1620 de 2013, art. 23, num. 1", "Entidades de salud en la ruta = enlace con el personal especializado de los colegios.",
     [(L1620, "Garantizar que las entidades prestadoras de salud, en el marco de la ruta de atención integral, sean el enlace con el personal especializado de los establecimientos educativos", "Ley 1620 de 2013, art. 23, num. 1")])

item("conocimiento", "K094", "F47", "NOR-SIST", 2, "Acompañamiento de los equipos de salud y de la institución",
     "Según el artículo 23 de la Ley 1620 de 2013, los equipos conformados por la EPS y el establecimiento educativo acompañarán",
     [("A", "solo a los estudiantes víctimas, porque los victimarios quedan bajo la competencia de otras autoridades.",
       "Es incorrecta. La ley no limita el acompañamiento a las víctimas. Dice expresamente que estos equipos acompañarán a los estudiantes que han sido víctimas así como a sus victimarios, y que harán trabajo social con las familias."),
      ("B", "solo a las familias de las víctimas, mediante visitas domiciliarias que ordena el rector de la institución.",
       "Es incorrecta. El artículo no habla de visitas ordenadas por el rector ni limita el trabajo a las familias de las víctimas. El acompañamiento es para víctimas y victimarios, con trabajo social con sus respectivas familias."),
      ("C", "a los estudiantes víctimas y a sus victimarios, y harán trabajo social con sus respectivas familias.",
       "Es correcta. Es lo que dice el numeral 1 del artículo 23: estos equipos conformados por la EPS y el establecimiento educativo acompañarán a los estudiantes que han sido víctimas así como a sus victimarios y harán trabajo social con sus familias.")],
     "C",
     "El numeral 1 del artículo 23 de la Ley 1620 dice que los equipos conformados por la EPS y el establecimiento educativo acompañarán a aquellos estudiantes que han sido víctimas así como a sus victimarios, y harán trabajo social con sus respectivas familias, de conformidad con la reglamentación de los Ministerios de Salud y de Educación. El enfoque es formativo y de restablecimiento: también quien agrede es un estudiante que necesita acompañamiento. Por eso las opciones que dejan por fuera a los victimarios o reducen el trabajo a una sola familia son incorrectas. En la CNSC, el sistema de convivencia acompaña a todas las partes, no solo a la víctima.",
     "Ley 1620 de 2013, art. 23, num. 1", "Equipos EPS + colegio: acompañan a víctimas Y victimarios, y trabajan con sus familias.",
     [(L1620, "Estos equipos conformados por la EPS y el establecimiento educativo acompañarán aquellos estudiantes que han sido víctimas así como a sus victimarios y harán trabajo social con sus respectivas familias.", "Ley 1620 de 2013, art. 23, num. 1")])

lote = {"id": "2026-12-04", "fecha": "2026-12-04", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-04.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
