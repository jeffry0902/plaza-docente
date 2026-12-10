"""Lote 2026-12-10 (lecturas L147, L148, L149, L150; ficha F53 sobre L149; DIS-DISENO, DIS-CTS, DIS-COMP, DIS-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; L1620 = "ley_1620_2013"; D1965 = "decreto_1965_2013"; D1278 = "decreto_1278_2002"
L1098 = "ley_1098_2006"; G30 = "guia30_mineducacion_2008"; OC = "orientaciones_tecnologia_2022"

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


# ---------------- L147 · Ley 1620 de 2013, arts. 37 a 40 ----------------
U37 = "Ley 1620 de 2013, art. 37"; U38 = "Ley 1620 de 2013, art. 38"
T37 = "Respecto de las instituciones educativas de carácter privado las entidades territoriales certificadas en educación deberán adelantar el procedimiento administrativo sancionatorio de que tratan los artículos 47 al 50 de la Ley 1437 de 2011, cuando incumplan las disposiciones establecidas en la presente ley"
T38a = "En las instituciones educativas de carácter oficial, los docentes y directivos docentes en el marco de las funciones asignadas a su respectivo cargo, serán responsables por hacer efectiva la implementación del Sistema al interior de las mismas."
T38b = "La omisión o el incumplimiento de este deber constituyen una falta disciplinaria y dará lugar a las sanciones previstas por la ley para estos servidores."

caso("C467", "La queja contra el colegio privado",
     "Un grupo de padres de un colegio privado de Yopal presenta una queja ante la secretaría de educación de la entidad territorial certificada. Explican que el comité escolar de convivencia del colegio existe en el papel, pero no se ha reunido en todo el año, aunque se han presentado varias situaciones de acoso entre estudiantes de 7.°. Un funcionario nuevo de la secretaría pregunta cuál es el trámite que corresponde.")
item("caso", "Q593", "C467", "NOR-SIST", 2, "Procedimiento frente a instituciones privadas que incumplen la Ley 1620",
     "Según el artículo 37 de la Ley 1620 de 2013, frente a la queja la secretaría de educación debe",
     [("A", "remitir la queja al Comité Nacional de Convivencia Escolar, que es la instancia que vigila a los colegios privados.",
       "Es incorrecta. El Comité Nacional de Convivencia Escolar es una instancia del Sistema, pero el artículo 37 no le asigna esta tarea. La ley dice que son las entidades territoriales certificadas en educación las que adelantan el procedimiento frente a los colegios privados."),
      ("B", "trasladar la queja a la Procuraduría para que abra un proceso disciplinario contra el rector del colegio privado.",
       "Es incorrecta. Confunde el régimen de los colegios oficiales con el de los privados. La falta disciplinaria del artículo 38 se refiere a docentes y directivos oficiales; para las instituciones privadas, el artículo 37 ordena un procedimiento administrativo sancionatorio."),
      ("C", "adelantar el procedimiento administrativo sancionatorio, porque la inoperancia del comité es uno de los eventos de la ley.",
       "Es correcta. El artículo 37 dice que, respecto de las instituciones privadas, las entidades territoriales certificadas deberán adelantar el procedimiento administrativo sancionatorio de los artículos 47 al 50 de la Ley 1437 de 2011, y el numeral 3 menciona la inoperancia del Comité Escolar de Convivencia.")],
     "C",
     "El artículo 37 de la Ley 1620 de 2013 dice que, respecto de las instituciones educativas de carácter privado, las entidades territoriales certificadas en educación deberán adelantar el procedimiento administrativo sancionatorio de los artículos 47 al 50 de la Ley 1437 de 2011 cuando incumplan la ley, especialmente en tres eventos. El numeral 3 es justamente la inoperancia del Comité Escolar de Convivencia, que es lo que describen los padres: un comité que existe en el papel pero no funciona. El sujeto que actúa es la secretaría de la entidad certificada y el trámite es administrativo, no disciplinario. En la CNSC, distinga siempre si el colegio del caso es oficial o privado, porque la consecuencia cambia.",
     U37, "Colegio privado que incumple la Ley 1620: la entidad territorial certificada adelanta el procedimiento administrativo sancionatorio.",
     [(L1620, T37, U37), (L1620, "3. Inoperancia del Comité Escolar de Convivencia.", U37)])

caso("C468", "El manual de hace quince años",
     "En una visita de inspección, la secretaría de educación encuentra que un colegio privado de Yopal aplica correctamente la ruta de atención en los casos que se le presentan y que su comité de convivencia se reúne cada mes. Sin embargo, su manual de convivencia es de hace quince años y nunca se ajustó a la Ley 1620. El rector argumenta: «La ley solo sanciona a los colegios privados que no aplican la ruta o que no tienen comité funcionando; nosotros cumplimos ambas cosas».")
item("caso", "Q594", "C468", "NOR-SIST", 3, "Eventos de incumplimiento de la Ley 1620 en instituciones privadas",
     "Según el artículo 37 de la Ley 1620 de 2013, el argumento del rector es",
     [("A", "errado, porque la falta de ajuste del manual de convivencia también es uno de los eventos que señala la ley.",
       "Es correcta. El artículo 37 enumera, entre los eventos de incumplimiento, la falta de ajuste o implementación del Proyecto Educativo Institucional y del Manual de Convivencia de acuerdo con las orientaciones de la ley. El rector omite este tercer evento, que es el que se presenta en el caso."),
      ("B", "acertado, porque el ajuste del manual de convivencia es una recomendación de la ley y no un evento sancionable.",
       "Es incorrecta. Repite el error del rector. El ajuste del manual no es una simple recomendación: el numeral 2 del artículo 37 incluye la falta de ajuste o implementación del Manual de Convivencia entre los eventos que dan lugar al procedimiento sancionatorio."),
      ("C", "acertado, porque cumplir la ruta y tener el comité funcionando compensa la falta de ajuste del manual de convivencia.",
       "Es incorrecta. La ley no prevé compensaciones entre los eventos. Cumplir la ruta y tener el comité funcionando evita los numerales 1 y 3 del artículo 37, pero no subsana el numeral 2, que es la falta de ajuste del Manual de Convivencia.")],
     "A",
     "El artículo 37 de la Ley 1620 de 2013 dice que las entidades territoriales certificadas adelantarán el procedimiento administrativo sancionatorio contra las instituciones privadas que incumplan la ley, especialmente en tres eventos: la omisión, incumplimiento o aplicación indebida de la ruta; la falta de ajuste o implementación del PEI y del Manual de Convivencia; y la inoperancia del comité. El rector solo menciona dos de ellos. Además, la palabra «especialmente» indica que la lista destaca casos, pero no agota el incumplimiento de la ley. El manual de hace quince años, sin ajustar a la Ley 1620, encaja en el numeral 2. En la CNSC, cuando una opción cita parte de una lista, verifique si omite el elemento que decide el caso.",
     U37, "Eventos del art. 37 (colegios privados): ruta omitida o mal aplicada, PEI y manual sin ajustar, comité inoperante.",
     [(L1620, "2. Falta de ajuste o implementación del Proyecto Educativo Institucional y del Manual de Convivencia, de acuerdo con las orientaciones de la presente ley.", U37),
      (L1620, T37, U37)])

caso("C469", "«Eso le toca al orientador»",
     "Un docente de Tecnología de una institución oficial de Yopal descubre, mientras revisa el chat de un trabajo colaborativo de 9.°, que varios estudiantes envían de forma reiterada mensajes humillantes a una compañera. Decide no informar al comité escolar de convivencia ni activar la ruta. Cuando la coordinadora le pregunta por qué, responde: «Yo enseño tecnología; la convivencia le toca al orientador y al comité».")
item("caso", "Q595", "C469", "NOR-SIST", 2, "Responsabilidad de docentes oficiales en la implementación del Sistema",
     "Según el artículo 38 de la Ley 1620 de 2013, la respuesta del docente",
     [("A", "es aceptable, porque la ruta de atención la activan el orientador y el comité, y no cada docente de área.",
       "Es incorrecta. Es la excusa del docente. El artículo 38 hace responsables a los docentes y directivos oficiales, en el marco de las funciones de su cargo, de hacer efectiva la implementación del Sistema; conocer la situación y no informarla no se justifica por enseñar otra área."),
      ("B", "no es aceptable, porque la omisión de ese deber de los docentes oficiales constituye una falta disciplinaria.",
       "Es correcta. El artículo 38 dice que los docentes y directivos docentes oficiales serán responsables por hacer efectiva la implementación del Sistema al interior de la institución, y que la omisión o el incumplimiento de este deber constituyen una falta disciplinaria."),
      ("C", "no es aceptable, pero solo da lugar a una llamada de atención verbal del rector, porque el docente no es del comité.",
       "Es incorrecta. Acierta en que la respuesta no es aceptable, pero rebaja la consecuencia. El artículo 38 dice que la omisión constituye una falta disciplinaria y dará lugar a las sanciones previstas por la ley; no exige pertenecer al comité para que exista el deber.")],
     "B",
     "El artículo 38 de la Ley 1620 de 2013 dice que, en las instituciones oficiales, los docentes y directivos docentes, en el marco de las funciones asignadas a su respectivo cargo, serán responsables por hacer efectiva la implementación del Sistema al interior de las mismas. Luego agrega que la omisión o el incumplimiento de este deber constituyen una falta disciplinaria y dará lugar a las sanciones previstas por la ley para estos servidores. El deber no depende del área que se enseña ni de pertenecer al comité: el docente que conoce una situación de acoso debe informarla para que se active la ruta. En la CNSC, la respuesta «eso no me corresponde» casi nunca es la correcta frente a la convivencia.",
     U38, "Docentes y directivos oficiales: responsables de hacer efectivo el Sistema; omitirlo es falta disciplinaria.",
     [(L1620, T38a, U38), (L1620, T38b, U38)])

caso("C470", "Dos colegios, el mismo problema",
     "En una reunión de la mesa de convivencia de Yopal se comparan dos casos. En el colegio oficial «La Esperanza», el comité escolar de convivencia no se ha reunido en el año porque el rector y los docentes que lo integran nunca lo convocaron. En el colegio privado «Nuevo Horizonte» ocurre lo mismo. Un asistente propone aplicar a ambos exactamente la misma consecuencia.")
item("caso", "Q596", "C470", "NOR-SIST", 3, "Consecuencias diferenciadas en instituciones oficiales y privadas",
     "Según los artículos 37 y 38 de la Ley 1620 de 2013, la afirmación correcta sobre las consecuencias es que",
     [("A", "en ambos colegios procede el procedimiento administrativo sancionatorio contra la institución, a cargo de la secretaría de educación.",
       "Es incorrecta. Aplica a los dos colegios la regla del artículo 37, que solo se refiere a las instituciones de carácter privado. Para el colegio oficial, el artículo 38 dirige la consecuencia a los docentes y directivos, como falta disciplinaria."),
      ("B", "en ambos colegios los docentes y directivos que omitieron su deber incurren en falta disciplinaria como servidores públicos.",
       "Es incorrecta. Aplica a los dos colegios la regla del artículo 38, que se refiere a docentes y directivos de instituciones oficiales. Para el colegio privado, el artículo 37 prevé un procedimiento administrativo sancionatorio a cargo de la entidad territorial certificada."),
      ("C", "en el oficial, los docentes y directivos incurren en falta disciplinaria; en el privado, procede el procedimiento sancionatorio.",
       "Es correcta. El artículo 38 dice que en las instituciones oficiales la omisión de los docentes y directivos constituye falta disciplinaria. El artículo 37 dice que, frente a las instituciones privadas, la entidad territorial certificada adelanta el procedimiento administrativo sancionatorio, entre otros eventos, por inoperancia del comité.")],
     "C",
     "La Ley 1620 de 2013 trata de manera distinta a las instituciones oficiales y a las privadas. El artículo 37 dice que, respecto de las instituciones privadas, las entidades territoriales certificadas deberán adelantar el procedimiento administrativo sancionatorio de la Ley 1437 de 2011, por ejemplo cuando el comité es inoperante. El artículo 38 dice que, en las oficiales, los docentes y directivos docentes son responsables de hacer efectiva la implementación del Sistema, y que la omisión de este deber constituye falta disciplinaria. Las opciones A y B aplican una sola de las reglas a los dos colegios. En la CNSC, cuando un caso compara instituciones, revise si la norma distingue según su carácter oficial o privado.",
     "Ley 1620 de 2013, arts. 37 y 38", "Comité inoperante: colegio privado → procedimiento sancionatorio (art. 37); colegio oficial → falta disciplinaria de docentes y directivos (art. 38).",
     [(L1620, T37, U37), (L1620, T38b, U38)])

# ---------------- L148 · Decreto 1278 de 2002, arts. 26 a 29 ----------------
U26 = "Decreto 1278 de 2002, art. 26"; U28 = "Decreto 1278 de 2002, art. 28"; U29 = "Decreto 1278 de 2002, art. 29"

caso("C471", "El instrumento sorpresa",
     "Una docente de Tecnología de una institución oficial de Yopal, nombrada en propiedad bajo el Decreto 1278, recibe al final del año su evaluación de desempeño. Al leerla descubre que fue calificada con un formato y unos criterios que nunca le dieron a conocer, ni al comienzo ni durante el año. Ella quiere saber cuál de los principios de la evaluación se desconoció en su caso.")
item("caso", "Q597", "C471", "NOR-ESTATUTO", 2, "Principios de la evaluación docente",
     "Según el artículo 29 del Decreto 1278 de 2002, el principio que se desconoció es el de",
     [("A", "transparencia, porque los evaluados deben conocer ampliamente los instrumentos, criterios y procedimientos.",
       "Es correcta. El artículo 29 define la transparencia como el amplio conocimiento por parte de los docentes evaluados de los instrumentos, criterios y procedimientos de evaluación. Calificar con un formato y unos criterios que la docente nunca conoció desconoce exactamente ese principio."),
      ("B", "confiabilidad, porque los instrumentos deben ser válidos en función de los objetivos de la evaluación.",
       "Es incorrecta. La confiabilidad sí es un principio del artículo 29, pero se refiere a la validez de los instrumentos en función de los objetivos. El caso no cuestiona que el formato sea válido, sino que la docente nunca lo conoció."),
      ("C", "objetividad, porque las calificaciones asignadas deben prescindir de los criterios subjetivos del evaluador.",
       "Es incorrecta. La objetividad es la prescindencia de criterios subjetivos en las calificaciones. Sería la respuesta si el problema fuera que el evaluador calificó según su opinión personal, pero el caso describe criterios desconocidos por la evaluada.")],
     "A",
     "El artículo 29 del Decreto 1278 de 2002 enumera los principios a los que se sujetan las evaluaciones: objetividad, confiabilidad, universalidad, pertinencia, transparencia, participación y concurrencia. La transparencia es el amplio conocimiento por parte de los docentes evaluados de los instrumentos, criterios y procedimientos de evaluación. En el caso, la docente fue calificada con un formato y unos criterios que nunca conoció, y eso es lo que viola ese principio. La confiabilidad y la objetividad también son principios del artículo, pero se refieren a la validez del instrumento y a la ausencia de subjetividad. En la CNSC, relacione cada principio con su definición literal y busque la palabra del caso que la activa: aquí, «nunca le dieron a conocer».",
     U29, "Transparencia: el docente evaluado conoce ampliamente instrumentos, criterios y procedimientos de evaluación.",
     [(D1278, "Transparencia: amplio conocimiento por parte de los docentes evaluados de los instrumentos, criterios y procedimientos de evaluación.", U29),
      (D1278, "Confiabilidad: validez de los instrumentos en función de los objetivos de la evaluación.", U29)])

caso("C472", "«Aquí evalúo yo»",
     "En una institución oficial de Yopal, los padres de familia del consejo directivo y el personero estudiantil proponen que la evaluación anual de desempeño de los docentes recoja también aportes de las familias, de los estudiantes y de los colegas. El rector responde: «La evaluación del desempeño es un asunto entre el superior y el docente; nadie más tiene que participar en ella».")
item("caso", "Q598", "C472", "NOR-ESTATUTO", 2, "Principio de participación en la evaluación de desempeño",
     "Según el principio de participación del artículo 29 del Decreto 1278 de 2002, la respuesta del rector",
     [("A", "es correcta, porque la evaluación de desempeño la realizan exclusivamente el superior inmediato y el docente evaluado.",
       "Es incorrecta. Es la postura del rector y contradice el principio de participación. El artículo 29 dice que en el proceso de evaluación de desempeño participarán distintos actores, entre ellos los colegas, el consejo directivo, los padres de familia y los estudiantes."),
      ("B", "es incorrecta, porque en el proceso de evaluación participan actores como colegas, padres de familia y estudiantes.",
       "Es correcta. El principio de participación del artículo 29 dice que en el proceso de evaluación de desempeño participarán distintos actores, incluyendo las autoridades educativas, los superiores, los colegas, el consejo directivo, los padres de familia y los estudiantes."),
      ("C", "es incorrecta, porque la evaluación de desempeño debe ser hecha por los padres de familia y no por el rector.",
       "Es incorrecta. Acierta en que el rector se equivoca, pero cae en el extremo contrario. El principio de participación suma actores al proceso, entre ellos los superiores; no reemplaza al rector ni entrega la evaluación a los padres de familia.")],
     "B",
     "El artículo 29 del Decreto 1278 de 2002 incluye entre los principios de la evaluación el de participación: en el proceso de evaluación de desempeño participarán distintos actores, incluyendo las autoridades educativas, los superiores, los colegas, el consejo directivo, los padres de familia y los estudiantes. Por eso la propuesta del consejo directivo y del personero tiene fundamento, y la respuesta del rector desconoce ese principio. La opción C también dice que el rector se equivoca, pero propone sacarlo del proceso, cuando la norma suma actores y mantiene a los superiores. En la CNSC, los principios de participación casi siempre amplían quiénes intervienen; desconfíe de las opciones que excluyen a un actor que la norma nombra.",
     U29, "Participación: en la evaluación de desempeño intervienen autoridades, superiores, colegas, consejo directivo, padres y estudiantes.",
     [(D1278, "Participación: En el proceso de evaluación de desempeño participarán distintos actores incluyendo las autoridades educativas, los superiores, los colegas, el consejo directivo, los padres de familia y los estudiantes.", U29)])

caso("C473", "¿Con qué resultados se cruza?",
     "En una jornada pedagógica de una institución oficial de Yopal se explica la evaluación del Decreto 1278. Un docente de Tecnología pregunta si su evaluación tendrá alguna relación con lo que aprenden sus estudiantes. La coordinadora responde: «La de los docentes se relaciona con los resultados de la institución; la de los directivos, con los logros de los alumnos de cada curso».")
item("caso", "Q599", "C473", "NOR-ESTATUTO", 3, "Principio de concurrencia en la evaluación de docentes y directivos",
     "Según el principio de concurrencia del artículo 29 del Decreto 1278 de 2002, la respuesta de la coordinadora",
     [("A", "es correcta, porque los docentes responden por la institución y los directivos por los logros de los alumnos.",
       "Es incorrecta. Es la respuesta de la coordinadora, que invierte la regla. El principio de concurrencia dice que la evaluación de los educadores concurre con el resultado de logros de los alumnos, y la de los directivos con los resultados de la institución."),
      ("B", "es incorrecta, porque la evaluación del desempeño no se relaciona con los logros de los alumnos ni con la institución.",
       "Es incorrecta. Niega un principio expreso del artículo 29. La concurrencia vincula la evaluación de los educadores con el resultado de logros de los alumnos, y la de los directivos con los resultados de la institución; sí existe esa relación."),
      ("C", "es incorrecta, porque la de los docentes concurre con los logros de los alumnos y la de los directivos con la institución.",
       "Es correcta. El principio de concurrencia del artículo 29 dice que la evaluación del desempeño de los educadores concurrirá con el resultado de logros de los alumnos, y en el caso de los directivos concurrirá con los resultados de la institución. La coordinadora invirtió los dos términos.")],
     "C",
     "El artículo 29 del Decreto 1278 de 2002 incluye el principio de concurrencia: la evaluación del desempeño de los educadores concurrirá con el resultado de logros de los alumnos, y en el caso de los directivos concurrirá con los resultados de la institución. La coordinadora conocía los dos elementos, pero los asignó al revés, y por eso su respuesta es atractiva. La opción B, en cambio, niega que exista relación alguna. La respuesta al docente de Tecnología es que sí: su evaluación concurre con los logros de sus estudiantes. En la CNSC, las preguntas de principios suelen intercambiar los sujetos de una misma regla; verifique a quién se refiere cada parte de la frase.",
     U29, "Concurrencia: docentes ↔ logros de los alumnos; directivos ↔ resultados de la institución.",
     [(D1278, "Concurrencia: La evaluación del desempeño de los educadores concurrirá con el resultado de logros de los alumnos, y en el caso de los directivos concurrirá con los resultados de la institución.", U29)])

caso("C474", "«Solo sirve para sacarnos»",
     "En la sala de profesores de una institución oficial de Yopal, un docente nombrado bajo el Decreto 1278 comenta que la evaluación de desempeño «solo sirve para sacar docentes del servicio». La docente de Tecnología, que el año anterior obtuvo resultados bajos en el componente de actualización pedagógica, cuenta que, a partir de ese resultado, la institución le recomendó un curso sobre evaluación formativa en el área.")
item("caso", "Q600", "C474", "NOR-ESTATUTO", 3, "Objetivos de la evaluación docente",
     "Según el artículo 28 del Decreto 1278 de 2002, lo ocurrido con la docente de Tecnología corresponde al objetivo de",
     [("A", "medir la actualización pedagógica para detectar necesidades de capacitación y recomendar métodos de mejora.",
       "Es correcta. El artículo 28 incluye entre los objetivos de la evaluación medir la actualización pedagógica y los conocimientos específicos, con el fin de detectar necesidades de capacitación y recomendar métodos que mejoren el rendimiento. Es exactamente lo que pasó con el curso recomendado."),
      ("B", "establecer sobre bases objetivas qué docentes deben ascender, permanecer o ser separados del servicio.",
       "Es incorrecta. Es un objetivo real del artículo 28 y el que tiene en mente el docente del comentario. Pero en el caso de la docente el resultado no llevó a una decisión sobre su permanencia o ascenso, sino a detectar una necesidad de capacitación."),
      ("C", "estimular el buen desempeño en la función docente mediante el reconocimiento de estímulos o incentivos.",
       "Es incorrecta. También es un objetivo del artículo 28, pero se activa frente a un buen desempeño que se reconoce con estímulos o incentivos. La docente obtuvo resultados bajos y lo que recibió fue la recomendación de un curso para mejorar.")],
     "A",
     "El artículo 28 del Decreto 1278 de 2002 enumera cinco objetivos de la evaluación. Entre ellos están estimular el compromiso con el desarrollo profesional; conocer los méritos y comprobar la calidad de la actuación; medir la actualización pedagógica y los conocimientos específicos para detectar necesidades de capacitación y recomendar métodos que mejoren el rendimiento; estimular el buen desempeño con estímulos o incentivos; y establecer sobre bases objetivas quiénes permanecen, ascienden o son separados del servicio. El caso tiene dos pasos: el resultado bajo en actualización pedagógica y la recomendación de un curso. Eso corresponde al tercer objetivo. El comentario del colega reduce la evaluación a uno solo de los cinco. En la CNSC, la evaluación docente se presenta como herramienta de mejoramiento, no solo de retiro.",
     U28, "La evaluación también mide la actualización pedagógica para detectar necesidades de capacitación y recomendar mejoras.",
     [(D1278, "Medir la actualización pedagógica y los conocimientos específicos, con el fin de detectar necesidades de capacitación y recomendar métodos que mejoren el rendimiento en su desempeño.", U28),
      (D1278, "Establecer sobre bases objetivas cuáles docentes y directivos docentes deben permanecer en el mismo grado y nivel salarial o ser ascendidos, reubicados en el nivel salarial siguiente, o separados del servicio", U28)])

# ---------------- Ficha F53 · Decreto 1965, arts. 53 a 55 (L149) ----------------
U53 = "Decreto 1965 de 2013, art. 53"; U54 = "Decreto 1965 de 2013, art. 54"; U55 = "Decreto 1965 de 2013, art. 55"
T53a = "La Sociedad deberá contribuir al fortalecimiento de la formación para la ciudadanía y el ejercicio de los Derechos Humanos, sexuales y reproductivos de los estudiantes, y en la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia"
T53b = "las organizaciones de la sociedad civil, las asociaciones, las empresas, el comercio organizado, los gremios económicos y demás personas jurídicas, así como las personas naturales deberán cumplir con las obligaciones establecidas en el artículo 8 de la Ley 115 de 1994, en el artículo 40 de la Ley 1098 de 2006"
T54 = "Los miembros del Comité Nacional de Convivencia Escolar; de los Comités municipales, distritales y departamentales de Convivencia Escolar; y del Comité Escolar de Convivencia de los establecimientos educativos, no percibirán honorarios por su participación en el mismo."

ficha = {
    "id": "F53", "familia": "NOR-SIST",
    "titulo": "La sociedad y los comités (Decreto 1965, arts. 53 a 55)",
    "lectura": "Los últimos artículos del Decreto 1965 de 2013 cierran la reglamentación de la Ley 1620. El artículo 53 trata la participación de la sociedad: la sociedad deberá contribuir al fortalecimiento de la formación para la ciudadanía y el ejercicio de los derechos humanos, sexuales y reproductivos de los estudiantes, y a la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia. Por eso, las organizaciones de la sociedad civil, las asociaciones, las empresas, el comercio organizado, los gremios económicos, las demás personas jurídicas y las personas naturales deberán cumplir las obligaciones del artículo 8 de la Ley 115 de 1994 y del artículo 40 de la Ley 1098 de 2006. El artículo 54 dice que los miembros del Comité Nacional, de los comités municipales, distritales y departamentales y del comité escolar de convivencia no percibirán honorarios por su participación. El artículo 55 dice que el decreto rige a partir de su publicación y deroga las normas que le sean contrarias.",
    "puntos": [
        "La sociedad contribuye a la formación ciudadana, a los derechos humanos, sexuales y reproductivos y a prevenir la violencia escolar y el embarazo adolescente.",
        "Empresas, gremios, comercio, asociaciones y personas naturales cumplen las obligaciones del art. 8 de la Ley 115 y del art. 40 de la Ley 1098.",
        "Los miembros de los comités de convivencia (nacional, territoriales y escolar) no perciben honorarios.",
        "El decreto rige desde su publicación y deroga las normas contrarias.",
    ],
    "citas": [
        {"doc": D1965, "texto": T53a, "ubicacion": U53},
        {"doc": D1965, "texto": T54, "ubicacion": U54},
    ],
}

item("conocimiento", "K105", "F53", "NOR-SIST", 1, "Carácter honorario de la participación en los comités de convivencia",
     "Según el artículo 54 del Decreto 1965 de 2013, los miembros del comité escolar de convivencia de un establecimiento educativo",
     [("A", "reciben honorarios por cada sesión ordinaria, pagados con recursos del fondo de servicios educativos.",
       "Es incorrecta. El artículo 54 dice lo contrario: los miembros del comité escolar de convivencia no percibirán honorarios por su participación. Además, la norma no menciona el fondo de servicios educativos como fuente de ningún pago."),
      ("B", "reciben honorarios solo cuando el comité sesiona de manera extraordinaria para atender situaciones tipo III.",
       "Es incorrecta. Inventa una excepción que la norma no trae. El artículo 54 dice, sin distinguir entre sesiones ordinarias y extraordinarias, que los miembros de los comités de convivencia no percibirán honorarios por su participación."),
      ("C", "no perciben honorarios por su participación, como ocurre también en los comités nacional y territoriales.",
       "Es correcta. El artículo 54 dice que los miembros del Comité Nacional de Convivencia Escolar, de los comités municipales, distritales y departamentales y del comité escolar de convivencia de los establecimientos educativos no percibirán honorarios por su participación en el mismo.")],
     "C",
     "El artículo 54 del Decreto 1965 de 2013 se titula participación honoraria de los miembros de los comités nacional, territorial y escolar de convivencia. Dice que los miembros del Comité Nacional de Convivencia Escolar, de los comités municipales, distritales y departamentales y del comité escolar de convivencia de los establecimientos educativos no percibirán honorarios por su participación. La regla es la misma para los tres niveles del Sistema y no distingue entre sesiones ordinarias o extraordinarias. La opción B es atractiva porque menciona las situaciones tipo III, que sí existen en el Decreto, pero agrega una excepción inventada. En la CNSC, desconfíe de las opciones que agregan excepciones o condiciones que la cita no menciona.",
     U54, "Comités de convivencia (nacional, territoriales y escolar): participación sin honorarios.",
     [(D1965, T54, U54)])

item("conocimiento", "K106", "F53", "NOR-SIST", 1, "Participación de la sociedad en el Sistema de Convivencia Escolar",
     "Según el artículo 53 del Decreto 1965 de 2013, la sociedad deberá contribuir, entre otros fines, a",
     [("A", "la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia.",
       "Es correcta. El artículo 53 dice que la sociedad deberá contribuir al fortalecimiento de la formación para la ciudadanía y el ejercicio de los derechos humanos, sexuales y reproductivos de los estudiantes, y en la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia."),
      ("B", "la atención de las situaciones tipo III en reemplazo del comité escolar de convivencia.",
       "Es incorrecta. El artículo 53 habla de contribuir a la formación ciudadana y a la prevención y mitigación, no de reemplazar al comité escolar de convivencia en la atención de situaciones. La atención de las situaciones sigue los protocolos de la ruta con sus responsables."),
      ("C", "la financiación del salario de los orientadores escolares de cada institución.",
       "Es incorrecta. El artículo 53 no asigna a la sociedad la financiación de cargos de las instituciones educativas. Su contribución se refiere a la formación para la ciudadanía, a los derechos humanos, sexuales y reproductivos y a la prevención y mitigación de la violencia escolar.")],
     "A",
     "El artículo 53 del Decreto 1965 de 2013 regula la participación de la sociedad. Dice que la sociedad deberá contribuir al fortalecimiento de la formación para la ciudadanía y el ejercicio de los derechos humanos, sexuales y reproductivos de los estudiantes, y en la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia. Por eso las organizaciones de la sociedad civil, las empresas, el comercio, los gremios y las personas naturales deben cumplir las obligaciones del artículo 8 de la Ley 115 de 1994 y del artículo 40 de la Ley 1098 de 2006. La contribución de la sociedad acompaña al Sistema, pero no reemplaza a sus instancias ni financia cargos. En la CNSC, asocie la sociedad con la corresponsabilidad y la prevención.",
     U53, "La sociedad contribuye a la formación ciudadana y a prevenir la violencia escolar y el embarazo adolescente.",
     [(D1965, T53a, U53)])

caso("C475", "El acudiente que pide pago",
     "En una institución oficial de Yopal, el representante de los padres de familia en el comité escolar de convivencia asiste a varias sesiones extraordinarias por un caso de ciberacoso detectado en la clase de Tecnología. Al terminar el periodo, solicita por escrito al rector que se le reconozcan honorarios por cada sesión, «como se hace con cualquier asesor externo».")
item("caso", "Q601", "C475", "NOR-SIST", 2, "Carácter honorario de la participación en el comité escolar de convivencia",
     "Según el artículo 54 del Decreto 1965 de 2013, el rector debe responder que",
     [("A", "procede el pago, porque la participación de los padres en el comité es voluntaria y no hace parte de un cargo.",
       "Es incorrecta. Que la participación de los padres sea voluntaria no genera un derecho a honorarios. El artículo 54 dice que los miembros del comité escolar de convivencia no percibirán honorarios por su participación, sin distinguir entre padres, docentes o estudiantes."),
      ("B", "no procede el pago, porque los miembros del comité escolar de convivencia no perciben honorarios por participar.",
       "Es correcta. El artículo 54 dice que los miembros del comité escolar de convivencia de los establecimientos educativos no percibirán honorarios por su participación en el mismo. La regla cubre a todos sus integrantes, incluido el representante de los padres de familia."),
      ("C", "procede el pago solo de las sesiones extraordinarias, porque las ordinarias hacen parte de su deber como acudiente.",
       "Es incorrecta. Inventa una distinción que la norma no hace. El artículo 54 no diferencia entre sesiones ordinarias y extraordinarias: los miembros del comité escolar de convivencia no perciben honorarios por su participación en ninguna de ellas.")],
     "B",
     "El artículo 54 del Decreto 1965 de 2013 establece la participación honoraria en los comités de convivencia: los miembros del Comité Nacional, de los comités municipales, distritales y departamentales y del comité escolar de convivencia de los establecimientos educativos no percibirán honorarios por su participación en el mismo. El representante de los padres es miembro del comité escolar, así que la regla también lo cubre, aunque su participación sea voluntaria y las sesiones sean extraordinarias. Compararlo con un asesor externo no cambia su calidad de integrante. En la CNSC, cuando una norma fija una regla general para todos los miembros de una instancia, las opciones que crean excepciones por tipo de sesión o de integrante suelen ser distractores.",
     U54, "Ningún miembro del comité escolar de convivencia percibe honorarios por participar.",
     [(D1965, T54, U54)])

caso("C476", "La empresa vecina",
     "Junto a una institución educativa rural de Yopal funciona una empresa agroindustrial. La docente de Tecnología propone al gerente una alianza para que los ingenieros de la empresa acompañen un proyecto de aula sobre prevención del embarazo adolescente y del ciberacoso, en el que los estudiantes crean campañas digitales. El gerente responde: «Con gusto donamos refrigerios, pero la convivencia y la educación sexual de los estudiantes son un asunto exclusivo del colegio y de las familias».")
item("caso", "Q602", "C476", "NOR-SIST", 2, "Corresponsabilidad de la sociedad y las empresas",
     "Según el artículo 53 del Decreto 1965 de 2013, la afirmación del gerente",
     [("A", "es acertada, porque el Sistema asigna la prevención de la violencia escolar solo al colegio y a las familias.",
       "Es incorrecta. Es la idea del gerente. El artículo 53 dice que la sociedad deberá contribuir a la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia, y menciona de manera expresa a las empresas entre quienes deben cumplir esas obligaciones."),
      ("B", "es acertada, porque las empresas privadas solo participan en el Sistema por medio de donaciones voluntarias.",
       "Es incorrecta. La norma no reduce la participación de las empresas a donaciones. El artículo 53 dice que las empresas deberán cumplir las obligaciones del artículo 8 de la Ley 115 de 1994 y del artículo 40 de la Ley 1098 de 2006."),
      ("C", "es errada, porque las empresas también deben contribuir a prevenir la violencia escolar y el embarazo adolescente.",
       "Es correcta. El artículo 53 dice que la sociedad deberá contribuir a la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia, y que las empresas, entre otros actores, deberán cumplir las obligaciones del artículo 8 de la Ley 115 y del artículo 40 de la Ley 1098.")],
     "C",
     "El artículo 53 del Decreto 1965 de 2013 dice que la sociedad deberá contribuir al fortalecimiento de la formación para la ciudadanía y el ejercicio de los derechos humanos, sexuales y reproductivos de los estudiantes, y a la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia. Agrega que las organizaciones de la sociedad civil, las asociaciones, las empresas, el comercio organizado, los gremios económicos y las personas naturales deberán cumplir las obligaciones del artículo 8 de la Ley 115 de 1994 y del artículo 40 de la Ley 1098 de 2006. Por eso la convivencia no es un asunto exclusivo del colegio y las familias. En la CNSC, recuerde el principio de corresponsabilidad: familia, escuela, sociedad y Estado comparten la tarea.",
     U53, "Empresas, gremios y demás actores sociales deben contribuir a prevenir la violencia escolar y el embarazo adolescente.",
     [(D1965, T53a, U53), (D1965, T53b, U53)])

# ---------------- L150 · Ley 1098 de 2006, arts. 30 a 32 ----------------
U30 = "Ley 1098 de 2006, art. 30"; U32 = "Ley 1098 de 2006, art. 32"
T30 = "Los niños, las niñas y los adolescentes tienen derecho al descanso, esparcimiento, al juego y demás actividades recreativas propias de su ciclo vital y a participar en la vida cultural y las artes."

caso("C477", "Sin recreo hasta terminar",
     "En una sede de primaria de Yopal, el docente de Tecnología de 4.° establece una regla: los niños que no terminen la práctica de digitación en la sala de informática se quedan allí durante el descanso hasta completarla. Una madre se queja ante la coordinación. El docente se defiende: «Es una medida pedagógica, no un castigo, y además los niños están bajo mi cuidado».")
item("caso", "Q603", "C477", "NOR-DERECHOS", 2, "Derecho al descanso, al esparcimiento y al juego",
     "Según el artículo 30 de la Ley 1098 de 2006, la regla del docente",
     [("A", "es válida, porque los niños permanecen en la sala bajo el cuidado del docente durante todo el tiempo de descanso.",
       "Es incorrecta. Que los niños estén bajo cuidado no resuelve el problema. El artículo 30 reconoce a los niños el derecho al descanso, al esparcimiento y al juego; la regla les quita ese tiempo para completar una tarea de clase."),
      ("B", "es válida, siempre que el docente informe a los padres y registre la medida en el observador del estudiante.",
       "Es incorrecta. Agrega un trámite que no corrige el fondo. Informar a los padres y registrar la medida no convierte en válida una regla que priva a los niños del descanso y del juego, que el artículo 30 reconoce como derechos."),
      ("C", "no es válida, porque los niños tienen derecho al descanso, al esparcimiento y al juego propios de su ciclo vital.",
       "Es correcta. El artículo 30 dice que los niños, las niñas y los adolescentes tienen derecho al descanso, esparcimiento, al juego y demás actividades recreativas propias de su ciclo vital. El docente debe buscar otra estrategia para que terminen la práctica sin quitarles el descanso.")],
     "C",
     "El artículo 30 de la Ley 1098 de 2006 dice que los niños, las niñas y los adolescentes tienen derecho al descanso, esparcimiento, al juego y demás actividades recreativas propias de su ciclo vital y a participar en la vida cultural y las artes. Quitar el descanso para terminar una práctica de clase limita ese derecho, aunque el docente lo llame medida pedagógica y los niños estén bajo su cuidado. Registrar la medida o avisar a los padres tampoco la vuelve válida. Lo pertinente es ajustar la práctica: dar más tiempo dentro de la clase, flexibilizar la tarea o acompañar a quienes van más lento. En la CNSC, ninguna estrategia pedagógica justifica restringir un derecho de los niños.",
     U30, "El descanso, el esparcimiento y el juego son derechos: no se quitan para terminar tareas.",
     [(L1098, T30, U30)])

caso("C478", "El artefacto de la abuela",
     "Para la feria de tecnología de una institución de Yopal, un estudiante de 6.° de la comunidad indígena sáliba propone presentar un instrumento tradicional que su abuela usa para procesar la yuca, y explicar cómo funciona y qué significa para su pueblo. El docente organizador le dice que no, porque «la feria es para tecnología moderna y lo tradicional va en la clase de Sociales».")
item("caso", "Q604", "C478", "NOR-DERECHOS", 2, "Reconocimiento y fomento de la cultura a la que pertenece el estudiante",
     "Según el artículo 30 de la Ley 1098 de 2006, la decisión del docente",
     [("A", "desconoce el derecho del estudiante a que se le reconozca, respete y fomente la vivencia de su cultura.",
       "Es correcta. El artículo 30 dice que los niños, niñas y adolescentes tienen derecho a que se les reconozca, respete y fomente el conocimiento y la vivencia de la cultura a la que pertenezcan. Rechazar el aporte del estudiante por ser tradicional va en contra de ese derecho."),
      ("B", "respeta el derecho del estudiante, porque le ofrece otro espacio de la institución para presentar su cultura.",
       "Es incorrecta. Remitir la propuesta a otra asignatura no reconoce ni fomenta la cultura del estudiante en el espacio donde él quiso participar. El artículo 30 pide reconocer, respetar y fomentar esa cultura, no apartarla de la feria de tecnología."),
      ("C", "es pertinente, porque la feria de tecnología debe centrarse en los artefactos de la tecnología digital actual.",
       "Es incorrecta. Además de desconocer el artículo 30, limita la tecnología a lo digital y moderno. Un instrumento para procesar la yuca es un artefacto tecnológico de su cultura, y el estudiante tiene derecho a que se reconozca y fomente ese conocimiento.")],
     "A",
     "El artículo 30 de la Ley 1098 de 2006, además del derecho al juego y a la vida cultural, dice que los niños, las niñas y los adolescentes tienen derecho a que se les reconozca, respete y fomente el conocimiento y la vivencia de la cultura a la que pertenezcan. El estudiante sáliba propone mostrar un artefacto de su pueblo y explicar su funcionamiento y su significado, lo que además es contenido propio del área: la tecnología no se reduce a lo digital ni a lo moderno. Enviar la propuesta a otra asignatura parece una alternativa amable, pero no fomenta la cultura del estudiante en el espacio donde quiso participar. En la CNSC, ante la diversidad cultural, la respuesta correcta reconoce e incluye, no separa.",
     U30, "Derecho a que se reconozca, respete y fomente la cultura a la que pertenece el estudiante.",
     [(L1098, "Igualmente, tienen derecho a que se les reconozca, respete, y fomente el conocimiento y la vivencia de la cultura a la que pertenezcan.", U30)])

caso("C479", "La junta del club de robótica",
     "Los estudiantes de 10.° y 11.° de una institución de Yopal quieren constituir formalmente un club de robótica, con estatutos propios y una junta directiva elegida entre ellos. El coordinador les dice que pueden reunirse en el club, pero que la junta directiva debe estar integrada solo por docentes, porque «los menores de edad no pueden ocupar cargos directivos en una asociación».")
item("caso", "Q605", "C479", "NOR-DERECHOS", 3, "Derecho de asociación y de formar parte de órganos directivos",
     "Según el artículo 32 de la Ley 1098 de 2006, lo dicho por el coordinador es",
     [("A", "acertado, porque el derecho de asociación de los adolescentes se limita a pertenecer a grupos que dirigen los adultos.",
       "Es incorrecta. Reduce el derecho a la simple pertenencia. El artículo 32 dice que el derecho de asociación comprende especialmente el de formar parte de asociaciones, inclusive de sus órganos directivos, y el de promover y constituir asociaciones de niños, niñas y adolescentes."),
      ("B", "errado, porque el derecho de asociación incluye formar parte de los órganos directivos y constituir asociaciones propias.",
       "Es correcta. El artículo 32 dice que el derecho de asociación comprende especialmente el de formar parte de asociaciones, inclusive de sus órganos directivos, y el de promover y constituir asociaciones conformadas por niños, niñas y adolescentes, como el club que proponen."),
      ("C", "errado, porque los adolescentes pueden asociarse sin ninguna limitación y sin que la institución intervenga en el club de robótica.",
       "Es incorrecta. Acierta en que el coordinador se equivoca, pero exagera el derecho. El artículo 32 reconoce la asociación sin más limitación que las que imponen la ley, las buenas costumbres, la salubridad física o mental y el bienestar del menor; sí hay límites.")],
     "B",
     "El artículo 32 de la Ley 1098 de 2006 reconoce a los niños, las niñas y los adolescentes el derecho de reunión y asociación con fines sociales, culturales, deportivos, recreativos, religiosos, políticos o de cualquier otra índole. Dice que comprende especialmente el de formar parte de asociaciones, inclusive de sus órganos directivos, y el de promover y constituir asociaciones conformadas por niños, niñas y adolescentes. Por eso el coordinador se equivoca al reservar la junta a los docentes. La opción C también lo contradice, pero afirma que el derecho no tiene límites, cuando la ley señala los que imponen la ley, las buenas costumbres, la salubridad y el bienestar del menor. En la CNSC, la respuesta correcta reconoce el derecho con sus límites legales.",
     U32, "Asociación: los estudiantes pueden formar parte de órganos directivos y constituir sus propias asociaciones, con los límites de ley.",
     [(L1098, "Este derecho comprende especialmente el de formar parte de asociaciones, inclusive de sus órganos directivos, y el de promover y constituir asociaciones conformadas por niños, las niñas y los adolescentes.", U32),
      (L1098, "sin más limitación que las que imponen la ley, las buenas costumbres, la salubridad física o mental y el bienestar del menor.", U32)])

caso("C480", "La autorización que quieren retirar",
     "Un niño de 9 años de una sede de Yopal se inscribe en el semillero de programación con Scratch, con autorización escrita de sus padres. Un mes después, los padres le dicen al docente que retiran la autorización «porque sí», sin dar ninguna razón, aunque el niño asiste con gusto y no ha tenido problemas. El docente quiere orientar a la familia con lo que dice el Código de Infancia y Adolescencia.")
item("caso", "Q606", "C480", "NOR-DERECHOS", 3, "Autorización de los padres para la actividad asociativa de los impúberes",
     "Según el artículo 32 de la Ley 1098 de 2006, sobre la autorización de los padres el docente puede explicarles que",
     [("A", "el niño no necesitaba autorización para participar, porque el derecho de asociación es propio de cada niño.",
       "Es incorrecta. El derecho de asociación es del niño, pero el artículo 32 dice que los impúberes deberán contar con la autorización de sus padres o representantes legales para participar en estas actividades. Un niño de 9 años sí necesitaba esa autorización."),
      ("B", "la autorización era necesaria, y los padres pueden retirarla en cualquier momento sin tener que dar ninguna razón.",
       "Es incorrecta. Acierta en que la autorización era necesaria, pero desconoce el límite que fija la ley. El artículo 32 dice que los padres solo podrán revocar esta autorización por justa causa; retirarla «porque sí» no cumple esa condición."),
      ("C", "la autorización era necesaria, y según la ley los padres solo pueden revocarla cuando exista una justa causa.",
       "Es correcta. El artículo 32 dice que los impúberes deberán contar con la autorización de sus padres para participar en actividades asociativas, que esta se extiende a todos los actos propios de esa actividad y que los padres solo podrán revocarla por justa causa.")],
     "C",
     "El artículo 32 de la Ley 1098 de 2006 trae dos reglas para los impúberes, como un niño de 9 años. La primera: deberán contar con la autorización de sus padres o representantes legales para participar en actividades asociativas, y esa autorización se extiende a todos los actos propios de la actividad. La segunda: los padres solo podrán revocar esta autorización por justa causa. El caso exige los dos pasos: la autorización era necesaria, y retirarla «porque sí», sin ninguna razón, no se ajusta a la ley. Por eso la opción B, que acierta en el primer paso, falla en el segundo. El docente puede orientar a la familia y dialogar con ella sobre sus motivos. En la CNSC, lea la norma hasta el final: la última frase suele decidir el caso.",
     U32, "Impúberes: necesitan autorización de los padres para asociarse; los padres solo la revocan por justa causa.",
     [(L1098, "Los impúberes deberán contar con la autorización de sus padres o representantes legales para participar en estas actividades.", U32),
      (L1098, "Los padres solo podrán revocar esta autorización por justa causa.", U32)])

# ---------------- Casos DIS · Guía 30 y Orientaciones Curriculares ----------------
U_SP67 = "Guía 30 MEN (2008), Sexto a Séptimo, Solución de problemas con tecnología, p. 21"
U_TS67 = "Guía 30 MEN (2008), Sexto a Séptimo, Tecnología y sociedad, p. 21"
U_AU67 = "Guía 30 MEN (2008), Sexto a Séptimo, Apropiación y uso de la tecnología, p. 20"
U_OC = "Orientaciones Curriculares T&I (2022), 3.2.1 Dimensión cognitiva, formas de pensamiento"

caso("C481", "Agua para la huerta",
     "En una sede rural de Yopal, los estudiantes de 7.° ya identificaron el problema: en verano la huerta escolar se seca porque el agua del aljibe se saca a mano. Investigaron tres alternativas: una motobomba de gasolina, una bomba eléctrica con panel solar y una bomba manual de palanca. La docente quiere que ahora decidan cuál conviene, comparándolas según lo que gasta cada una, su precio, el riesgo de usarlas y el agua que bombean por hora.")
item("caso", "Q607", "C481", "DIS-DISENO", 3, "Seleccionar una alternativa tecnológica con criterios de eficiencia, seguridad, consumo y costo",
     "De los siguientes desempeños de la Guía 30 para 6.° y 7.°, el que corresponde al momento que plantea la docente es",
     [("A", "«Identifico y formulo problemas propios del entorno que son susceptibles de ser resueltos a través de soluciones tecnológicas».",
       "Es incorrecta. Es un desempeño real del mismo componente y grupo de grados, pero corresponde a la etapa que los estudiantes ya cumplieron: identificar que la huerta se seca porque el agua se saca a mano. El momento actual es elegir entre alternativas."),
      ("B", "«Frente a una necesidad o problema, selecciono una alternativa tecnológica apropiada. Al hacerlo utilizo criterios adecuados».",
       "Es correcta. La Guía 30 completa el desempeño con los criterios: eficiencia, seguridad, consumo y costo. Son exactamente los que pide la docente: el agua que bombea cada una, el riesgo de usarlas, lo que gasta y su precio."),
      ("C", "«Adelanto procesos sencillos de innovación en mi entorno como solución a deficiencias detectadas en productos, procesos y sistemas».",
       "Es incorrecta. Es un desempeño real del mismo componente, pero supone mejorar un producto o proceso que ya existe y tiene deficiencias. La docente no pide innovar sobre una bomba, sino comparar tres alternativas ya investigadas con criterios y elegir la más apropiada.")],
     "B",
     "La Guía 30 incluye, para 6.° y 7.° en Solución de problemas con tecnología, el desempeño «Frente a una necesidad o problema, selecciono una alternativa tecnológica apropiada. Al hacerlo utilizo criterios adecuados como eficiencia, seguridad, consumo y costo». El caso tiene dos condiciones: el problema ya fue identificado y hay tres alternativas investigadas; y la docente nombra los cuatro criterios con otras palabras (agua por hora, riesgo, gasto y precio). Por eso la opción A describe una etapa anterior, y la C, una tarea distinta: innovar sobre un producto existente. En la CNSC, ubique primero en qué momento del proceso de diseño está el caso y luego busque el desempeño que corresponde a ese momento.",
     U_SP67, "Solución de problemas (6.°-7.°): seleccionar una alternativa con criterios de eficiencia, seguridad, consumo y costo.",
     [(G30, "Frente a una necesidad o problema, selecciono una alternativa tecnológica apropiada. Al hacerlo utilizo criterios adecuados como eficiencia, seguridad, consumo y costo.", U_SP67),
      (G30, "Identifico y formulo problemas propios del entorno que son susceptibles de ser resueltos a través de soluciones tecnológicas.", U_SP67)])

caso("C482", "El programa «crackeado»",
     "Para un proyecto de diseño gráfico, varios estudiantes de 7.° de una institución de Yopal instalaron en los computadores de la sala copias sin licencia de un programa comercial, que descargaron de una página que ofrece «activadores». La docente no quiere limitarse a desinstalarlas: se propone que los estudiantes actúen conforme a la ley en el uso del software y que lo promuevan entre sus compañeros.")
item("caso", "Q608", "C482", "DIS-CTS", 2, "Asumir y promover comportamientos legales en el uso de los recursos tecnológicos",
     "De los siguientes desempeños de la Guía 30 para 6.° y 7.° en Tecnología y sociedad, el que corresponde al propósito de la docente es",
     [("A", "«Evalúo los costos y beneficios antes de adquirir y utilizar artefactos y productos tecnológicos».",
       "Es incorrecta. Es un desempeño real del mismo componente, y la decisión de no pagar una licencia puede parecer un asunto de costos. Pero el propósito de la docente no es comparar costos y beneficios, sino que los estudiantes actúen conforme a la ley y lo promuevan."),
      ("B", "«Reconozco y divulgo los derechos de las comunidades para acceder a bienes y servicios».",
       "Es incorrecta. También es un desempeño de 6.° y 7.° en Tecnología y sociedad, pero se refiere al acceso de las comunidades a bienes y servicios, como los recursos energéticos e hídricos. No trata del uso legal del software."),
      ("C", "«Asumo y promuevo comportamientos legales relacionados con el uso de los recursos tecnológicos».",
       "Es correcta. El propósito tiene dos partes: que los estudiantes actúen conforme a la ley en el uso del software y que lo promuevan entre sus compañeros. El desempeño de la Guía 30 contiene ambas: asumir y promover comportamientos legales en el uso de los recursos tecnológicos.")],
     "C",
     "La Guía 30 incluye, para 6.° y 7.° en Tecnología y sociedad, el desempeño «Asumo y promuevo comportamientos legales relacionados con el uso de los recursos tecnológicos». Instalar copias sin licencia con «activadores» es un comportamiento ilegal frente al software, y la docente quiere que los estudiantes asuman el comportamiento contrario y lo promuevan. El mismo componente incluye evaluar costos y beneficios antes de adquirir productos tecnológicos, que es atractivo porque las licencias cuestan, y reconocer los derechos de las comunidades a bienes y servicios. Ninguno de los dos responde al propósito legal. En el aula, la docente puede presentar alternativas legales, como el software libre o las licencias educativas. En la CNSC, empareje los verbos del propósito con los del desempeño.",
     U_TS67, "Tecnología y sociedad (6.°-7.°): asumir y promover comportamientos legales en el uso de los recursos tecnológicos.",
     [(G30, "Asumo y promuevo comportamientos legales relacionados con el uso de los recursos tecnológicos.", U_TS67),
      (G30, "Evalúo los costos y beneficios antes de  adquirir y utilizar artefactos y productos tecnológicos.", U_TS67)])

caso("C483", "El plano del comedero",
     "Un grupo de 6.° de una institución de Yopal recibe el plano de un comedero para aves que diseñó otro grupo. En esta sesión no van a construir nada: el docente les pide leer el plano, identificar las vistas, las medidas y los materiales indicados, y explicar con sus palabras cómo quedará el objeto terminado. En su planeación, el docente debe registrar el componente y el desempeño de la Guía 30 que trabaja la sesión.")
item("caso", "Q609", "C483", "DIS-COMP", 2, "Ubicar una actividad en el componente y el desempeño del grupo de grados",
     "Según la Guía 30, para 6.° y 7.°, la sesión corresponde mejor al componente",
     [("A", "Solución de problemas con tecnología, con el desempeño en el que el estudiante interpreta gráficos, bocetos y planos.",
       "Es correcta. La Guía 30 incluye para 6.° y 7.°, en Solución de problemas con tecnología, el desempeño «Interpreto gráficos, bocetos y planos en diferentes actividades». Leer las vistas, medidas y materiales del plano y explicar cómo quedará el objeto es interpretarlo."),
      ("B", "Apropiación y uso de la tecnología, con el desempeño en el que el estudiante construye modelos y maquetas de forma segura.",
       "Es incorrecta. El desempeño existe para 6.° y 7.°: utilizar herramientas y equipos de manera segura para construir modelos, maquetas y prototipos. Pero el caso aclara que en esta sesión no se construye nada; solo se lee e interpreta el plano."),
      ("C", "Solución de problemas con tecnología, con el desempeño en el que el estudiante hace representaciones tridimensionales de sus ideas.",
       "Es incorrecta. Es el mismo componente y el desempeño también existe, pero se refiere a que el estudiante represente sus propias ideas y diseños. En la sesión los estudiantes no representan ideas propias: leen un plano que hizo otro grupo.")],
     "A",
     "La Guía 30 incluye, para 6.° y 7.° en Solución de problemas con tecnología, el desempeño «Interpreto gráficos, bocetos y planos en diferentes actividades», y en el mismo componente, «Realizo representaciones gráficas tridimensionales de mis ideas y diseños». La diferencia está en quién produce el dibujo: en la sesión los estudiantes leen un plano ajeno, no representan sus propias ideas. La construcción del comedero correspondería a otro desempeño, en Apropiación y uso, pero el caso aclara que en esa sesión no se construye. En la CNSC, ubique la actividad por lo que hacen los estudiantes en ese momento y fíjese en los detalles que descartan opciones, como «no van a construir nada».",
     U_SP67, "Solución de problemas (6.°-7.°): interpretar gráficos, bocetos y planos; representar las propias ideas es otro desempeño.",
     [(G30, "Interpreto gráficos, bocetos y planos en diferentes actividades.", U_SP67),
      (G30, "Realizo representaciones gráficas tridimensionales de mis ideas y diseños.", U_SP67),
      (G30, "Utilizo herramientas y equipos de manera segura para construir modelos, maquetas y prototipos.", U_AU67)])

caso("C484", "El trapiche por partes",
     "En una institución de Yopal, la docente de Tecnología lleva a sus estudiantes de 7.° a observar un trapiche manual de caña. Les pide identificar qué entra al trapiche, qué partes lo transforman y qué sale de él; luego, cómo se relaciona cada pieza (la palanca, los rodillos, la canaleta) con el funcionamiento del trapiche completo. No se usa computador ni se escribe ningún programa.")
item("caso", "Q610", "C484", "DIS-SIST", 3, "Reconocer la forma de pensamiento que se desarrolla al analizar un sistema",
     "Según las Orientaciones Curriculares de Tecnología e Informática (2022), la actividad desarrolla principalmente el pensamiento",
     [("A", "computacional, porque descompone el trapiche en partes más pequeñas para resolver el problema de su funcionamiento.",
       "Es incorrecta. La descomposición es una técnica del pensamiento computacional, y por eso la opción es atractiva. Pero las Orientaciones lo definen para resolver problemas mediante sistemas informáticos y computacionales, diseñando algoritmos, y la actividad no usa computador ni programa."),
      ("B", "de diseño, porque los estudiantes se ponen en el lugar del usuario del trapiche y proponen ideas para mejorarlo.",
       "Es incorrecta. El pensamiento de diseño trabaja con técnicas como empatizar, definir, idear, prototipar y evaluar soluciones. En la actividad los estudiantes no proponen ni prototipan mejoras: analizan cómo funciona un trapiche que ya existe."),
      ("C", "sistémico, porque analiza el trapiche como entradas, procesos y salidas, y las relaciones entre sus partes y el todo.",
       "Es correcta. Las Orientaciones explican que el pensamiento sistémico analiza la realidad tecnológica como un sistema de entradas, procesos de transformación y salidas, y reconoce las interacciones entre la totalidad y las partes aisladas, como en el ejemplo de la bicicleta.")],
     "C",
     "Las Orientaciones Curriculares de Tecnología e Informática (2022) describen varias formas de pensamiento del área. El pensamiento sistémico reconoce, comprende y analiza las partes de un todo y sus relaciones, y analiza la realidad tecnológica como un sistema de entradas, procesos de transformación y salidas, reconociendo las interacciones entre la totalidad y las partes aisladas; el documento pone el ejemplo de la bicicleta. La actividad del trapiche sigue ese mismo esquema. El pensamiento computacional también descompone, pero para resolver problemas mediante sistemas informáticos con algoritmos, y el de diseño se orienta a idear y prototipar soluciones. En la CNSC, identifique para qué se descompone: entender un sistema, programar o diseñar.",
     U_OC, "Pensamiento sistémico: entradas, procesos de transformación, salidas y relaciones entre partes y todo.",
     [(OC, "Se entiende que el pensamiento sistémico analiza la realidad tecnológica como un sistema de entradas (los pedales), procesos de transformación (la cadena y los piñones) y salidas (el desplazamiento del ciclista y la cicla)", U_OC),
      (OC, "mejoran la creatividad humana a la hora de resolver problemas mediante sistemas informáticos y computacionales", U_OC)])

lote = {"id": "2026-12-10", "fecha": "2026-12-10", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-10.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
