"""Lote 2026-12-08 (lecturas L139, L140, L141, L142; ficha F51 sobre L142; DIS-CTS, DIS-DISENO, DIS-COMP)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D1278 = "decreto_1278_2002"; L1620 = "ley_1620_2013"; L1098 = "ley_1098_2006"; D1965 = "decreto_1965_2013"
G30 = "guia30_mineducacion_2008"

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


# ---------------- L139 · Decreto 1278 de 2002, arts. 23 a 25 ----------------
U23 = "Decreto 1278 de 2002, art. 23"; U24 = "Decreto 1278 de 2002, art. 24, par."; U25 = "Decreto 1278 de 2002, art. 25"

caso("C431", "La bolsa se agotó",
     "Una docente de Tecnología e Informática de Yopal, inscrita en el grado 2, nivel salarial A, presenta la evaluación de competencias que convocó la Secretaría de Educación y obtiene el puntaje exigido. Semanas después, la Secretaría le informa que la disponibilidad presupuestal fijada en la convocatoria ya se cubrió con los docentes que obtuvieron mayor puntaje y que, por ahora, ella no será reubicada. Un compañero le asegura que, si superó el puntaje, la reubicación es automática y la Secretaría está obligada a hacerla.")
item("caso", "Q557", "C431", "NOR-ESTATUTO", 3, "Condiciones del ascenso y la reubicación salarial",
     "Según el artículo 23 del Decreto 1278 de 2002, la afirmación del compañero",
     [("A", "es correcta, porque la reubicación procede siempre que el docente obtenga el puntaje fijado en el artículo 36.",
       "Es incorrecta. Es una verdad a medias: obtener el puntaje del artículo 36 sí es condición para la reubicación, pero el mismo artículo 23 añade un límite presupuestal. No podrán realizarse ascensos ni reubicaciones que superen la disponibilidad fijada en la convocatoria."),
      ("B", "es incorrecta, porque no pueden hacerse reubicaciones que superen la disponibilidad fijada en la convocatoria.",
       "Es correcta. El artículo 23 dice que la convocatoria establecerá el monto de la disponibilidad presupuestal para ascenso y reubicación, y que no podrán realizarse ascensos y reubicación que superen dicha disponibilidad. Superar el puntaje no basta si el presupuesto ya se cubrió."),
      ("C", "es incorrecta, porque la reubicación depende de la evaluación anual de desempeño y no de la de competencias.",
       "Es incorrecta. Confunde las dos evaluaciones del estatuto. El artículo 23 liga el ascenso y la reubicación en un nivel salarial superior a la evaluación de competencias que convoca la entidad territorial, no a la evaluación anual de desempeño.")],
     "B",
     "El caso combina dos condiciones del artículo 23 del Decreto 1278 de 2002. La primera: los ascensos y la reubicación en un nivel salarial superior proceden cuando la entidad territorial convoca a evaluación de competencias y el docente obtiene el puntaje del artículo 36. La segunda: la convocatoria fija el monto de la disponibilidad presupuestal y no podrán realizarse ascensos y reubicación que superen dicha disponibilidad. La docente cumple la primera, pero la segunda limita el número de reubicaciones. Por eso la reubicación no es automática. En la CNSC, cuando una opción dice «siempre», verifique si la norma trae una segunda condición que la limita.",
     U23, "Ascenso y reubicación: puntaje del art. 36 en la evaluación de competencias, dentro de la disponibilidad presupuestal de la convocatoria.",
     [(D1278, "Los ascensos en el Escalafón y la reubicación en un nivel salarial superior procederán cuando la entidad territorial certificada convoque a evaluación de competencias y se obtenga el puntaje establecido en el artículo 36 de este decreto.", U23),
      (D1278, "No podrán realizarse ascensos y reubicación que superen dicha disponibilidad.", U23)])

caso("C432", "El recurso que no cabe",
     "Un docente del Decreto 1278 obtiene calificación no satisfactoria en su evaluación anual de desempeño. El nominador expide un acto motivado que lo excluye del Escalafón Docente y lo retira del servicio. El docente le pide a la docente de Tecnología, que estudia para el concurso, que le ayude a redactar un recurso de reposición y en subsidio de apelación contra ese acto, porque considera que «toda decisión de la administración se puede recurrir».")
item("caso", "Q558", "C432", "NOR-ESTATUTO", 2, "Exclusión del escalafón por evaluación de desempeño no satisfactoria",
     "Según el parágrafo del artículo 24 del Decreto 1278 de 2002, el acto con el que el nominador excluye y retira al docente",
     [("A", "admite recurso de reposición, porque toda decisión que afecte la carrera docente debe poder discutirse.",
       "Es incorrecta. Parte de una regla general que el decreto exceptúa para este caso. El parágrafo del artículo 24 dice expresamente que el acto motivado de exclusión por evaluación no satisfactoria no será susceptible de los recursos de la vía gubernativa."),
      ("B", "debe expedirlo la comisión de personal, porque la exclusión del escalafón no le corresponde al nominador.",
       "Es incorrecta. Inventa una instancia que la norma no nombra. El parágrafo del artículo 24 dice que la exclusión por evaluación no satisfactoria se efectuará por el nominador, mediante acto motivado; no la atribuye a una comisión de personal."),
      ("C", "no admite los recursos de la vía gubernativa, porque la norma lo considera un acto de ejecución.",
       "Es correcta. El parágrafo del artículo 24 dice que la exclusión por evaluación no satisfactoria trae como consecuencia el retiro del servicio, se efectúa por el nominador mediante acto motivado y no es susceptible de los recursos de la vía gubernativa, por tratarse de un acto de ejecución.")],
     "C",
     "El artículo 24 del Decreto 1278 de 2002 fija dos causales de exclusión del Escalafón: las causales genéricas de retiro del servicio y la evaluación de desempeño no satisfactoria. Su parágrafo regula la segunda: la exclusión trae como consecuencia el retiro del servicio, la efectúa el nominador mediante acto motivado y ese acto no es susceptible de los recursos de la vía gubernativa, por tratarse de un acto de ejecución. Por eso el recurso de reposición que quiere redactar el docente no procede. En la CNSC, memorice la secuencia completa: evaluación no satisfactoria, exclusión y retiro, acto motivado del nominador, sin recursos.",
     U24, "Exclusión por evaluación no satisfactoria: retiro del servicio, acto motivado del nominador, sin recursos de la vía gubernativa.",
     [(D1278, "La exclusión del Escalafón Docente por evaluación no satisfactoria trae como consecuencia el retiro del servicio, y se efectuará por el nominador mediante acto motivado, el cual no será susceptible de los recursos de la vía gubernativa, por tratarse de un acto de ejecución.", U24)])

caso("C433", "Volver después del fallo",
     "Un docente de Yopal, inscrito en el grado 2, nivel salarial C, fue destituido y excluido del Escalafón Docente por un fallo disciplinario. La decisión no fijó ningún término de inhabilidad. Dos años después de la ejecutoria del acto de destitución, quiere inscribirse en el nuevo concurso de la CNSC y comenta: «Como el fallo no me puso inhabilidad, puedo concursar ya, y si gano, vuelvo al nivel C que tenía».")
item("caso", "Q559", "C433", "NOR-ESTATUTO", 3, "Reingreso al servicio después de una destitución",
     "Según el artículo 25 del Decreto 1278 de 2002, lo que corresponde a este docente es",
     [("A", "esperar al menos tres años desde la ejecutoria y, si vuelve a ingresar, iniciar en el nivel salarial A del grado.",
       "Es correcta. Sin término de inhabilidad, el artículo 25 exige un tiempo no menor a tres años desde la ejecutoria del acto de destitución, y quien reingresa vuelve a concurso y a período de prueba, iniciando de nuevo en el Nivel Salarial A del grado que le corresponda."),
      ("B", "concursar de inmediato, porque no tiene inhabilidad y, si vuelve a ingresar, conservar el nivel salarial C que tenía.",
       "Es incorrecta. Falla en las dos condiciones. La ausencia de inhabilidad no elimina la espera: la norma fija en ese caso un tiempo no menor a tres años. Además, quien reingresa no conserva su nivel anterior, sino que inicia de nuevo en el Nivel Salarial A."),
      ("C", "esperar al menos tres años desde la ejecutoria y, si vuelve a ingresar, conservar el nivel salarial C que tenía.",
       "Es incorrecta. Acierta en el plazo, pero no en la consecuencia del reingreso. El artículo 25 dice que el docente debe volver a concurso y a período de prueba y que será inscrito iniciando de nuevo en el Nivel Salarial A del correspondiente grado.")],
     "A",
     "Las opciones A y C coinciden en el plazo; la diferencia está en el nivel salarial. El artículo 25 del Decreto 1278 de 2002 dice que el docente destituido y excluido del Escalafón por orden judicial o fallo disciplinario solo podrá reingresar una vez transcurrido el tiempo de inhabilidad impuesto o, si no se fijó término, en un tiempo no menor a los tres años contados desde la ejecutoria del acto de destitución. Además, deberá volver a concurso y a período de prueba, y será inscrito iniciando de nuevo en el Nivel Salarial A del correspondiente grado. En la CNSC, en las preguntas de reingreso revise siempre dos cosas: cuándo puede volver y en qué nivel vuelve.",
     U25, "Destituido sin inhabilidad fijada: mínimo 3 años desde la ejecutoria, nuevo concurso y período de prueba, inicia en Nivel Salarial A.",
     [(D1278, "o en un tiempo no menor a los tres (3) años, contados desde la ejecutoria del acto de destitución, en caso de que no se haya fijado término de inhabilidad", U25),
      (D1278, "iniciando de nuevo en el Nivel Salarial A del correspondiente grado.", U25)])

caso("C434", "La coordinadora en período de prueba",
     "Una docente de Tecnología e Informática, vinculada al servicio estatal desde hace seis años e inscrita en el Escalafón en el grado 2, nivel salarial B, gana el concurso para coordinadora de una institución de Yopal. Al terminar el período de prueba en el cargo directivo, su evaluación no es satisfactoria. El rector comenta que será retirada del servicio; una compañera cree que volverá al aula, pero empezando otra vez en el nivel A.")
item("caso", "Q560", "C434", "NOR-ESTATUTO", 3, "Directivo docente que no supera el período de prueba",
     "Según el artículo 25 del Decreto 1278 de 2002, la situación de la coordinadora se resuelve así:",
     [("A", "es retirada del servicio, porque no superar el período de prueba en un cargo directivo la excluye del escalafón.",
       "Es incorrecta. Esa consecuencia existe, pero solo para quien no estaba vinculado a la docencia estatal antes de ocupar el cargo directivo. La coordinadora sí venía vinculada e inscrita en el Escalafón, de modo que la norma la regresa a una vacante de docente."),
      ("B", "regresa a una vacante de docente, conservando el grado y el nivel salarial que tenía antes del cargo directivo.",
       "Es correcta. El artículo 25 dice que el directivo docente que no supere el período de prueba será regresado a una vacante de docente si venía vinculado al servicio estatal e inscrito en el Escalafón, conservando el grado y el nivel que tenía."),
      ("C", "regresa a una vacante de docente, pero inicia de nuevo en el nivel salarial A del grado que le corresponde.",
       "Es incorrecta. Mezcla dos reglas del mismo artículo. Iniciar en el Nivel Salarial A aplica a quien reingresa tras ser excluido del Escalafón; el directivo que venía vinculado e inscrito regresa a la docencia conservando el grado y el nivel que tenía.")],
     "B",
     "El artículo 25 del Decreto 1278 de 2002 resuelve qué pasa con el directivo docente que no supera el período de prueba, que obtiene calificación no satisfactoria o que no desea continuar en el cargo. Si venía vinculado al servicio estatal y estaba inscrito en el Escalafón, será regresado a una vacante de docente, conservando el grado y el nivel que tenía, y el tiempo como directivo cuenta para la evaluación de competencias. Si no estaba vinculado antes, será excluido del Escalafón y retirado. La coordinadora venía vinculada e inscrita, así que vuelve al aula en el grado 2, nivel B. En la CNSC, identifique primero la situación previa de la persona: de ella depende la consecuencia.",
     U25, "Directivo que no supera el período de prueba: si venía vinculado e inscrito, vuelve a docente conservando grado y nivel.",
     [(D1278, "será regresado a una vacante de docente si venía vinculado al servicio estatal y se encontraba inscrito en el Escalafón Docente, conservando el grado y el nivel que tenía.", U25),
      (D1278, "Si no estaba vinculado a la docencia estatal antes de ocupar el cargo directivo, será excluido del Escalafón Docente y retirado del servicio.", U25)])

# ---------------- L140 · Ley 1620 de 2013, arts. 31 y 32 ----------------
U31 = "Ley 1620 de 2013, art. 31"; U32 = "Ley 1620 de 2013, art. 32"

caso("C435", "La señora de la tienda escolar",
     "La encargada de la tienda escolar de una institución de Yopal, contratista externa que no es docente ni madre de familia del colegio, ve durante varias semanas que un grupo de 7.° le quita la merienda a un niño y lo empuja en la fila. Se lo cuenta al coordinador, quien le responde: «Le agradezco, pero la ruta solo se activa si el aviso lo da la víctima, un docente o los padres; usted no hace parte de la comunidad educativa».")
item("caso", "Q561", "C435", "NOR-CONV-RUTA", 2, "Quién puede poner en conocimiento una situación para activar la ruta",
     "Según el artículo 31 de la Ley 1620 de 2013, la respuesta del coordinador",
     [("A", "es incorrecta, porque la ruta se activa también cuando cualquier persona pone los hechos en conocimiento.",
       "Es correcta. El artículo 31 dice que el componente de atención será activado por la puesta en conocimiento de la víctima, estudiantes, docentes, directivos, padres o acudientes, de oficio por el comité o por cualquier persona que conozca de situaciones que afecten la convivencia escolar."),
      ("B", "es correcta, porque solo los miembros de la comunidad educativa pueden poner en conocimiento estos hechos.",
       "Es incorrecta. Restringe una lista que la ley deja abierta. Además de los miembros de la comunidad educativa, el artículo 31 incluye a cualquier persona que conozca de situaciones que afecten la convivencia escolar, como la encargada de la tienda."),
      ("C", "es incorrecta, porque la encargada debe poner los hechos directamente en conocimiento de la Policía.",
       "Es incorrecta. Acierta en que la respuesta del coordinador es errada, pero da la razón equivocada. Una situación reiterada de quitar la merienda y empujar se atiende en el colegio: el artículo 31 dice que se remite al comité para su atención según el manual de convivencia.")],
     "A",
     "El artículo 31 de la Ley 1620 de 2013 dice que la Ruta de Atención Integral inicia con la identificación de situaciones que afectan la convivencia, que se remiten al comité escolar de convivencia. Y precisa quién puede activar el componente de atención: la víctima, estudiantes, docentes, directivos docentes, padres de familia o acudientes, el comité de oficio o cualquier persona que conozca de situaciones que afecten la convivencia escolar. La lista no exige pertenecer a la comunidad educativa. Por eso el aviso de la encargada de la tienda es válido y el coordinador debe darle trámite. En la CNSC, desconfíe de las respuestas que ponen requisitos para recibir un aviso de violencia escolar.",
     U31, "Activar la ruta: víctima, estudiantes, docentes, directivos, padres, el comité de oficio o cualquier persona que conozca la situación.",
     [(L1620, "El componente de atención de la ruta será activado por el Comité de Convivencia Escolar por la puesta en conocimiento por parte de la víctima", U31),
      (L1620, "o por cualquier persona que conozca de situaciones que afecten la convivencia escolar", U31)])

caso("C436", "Solo a una familia",
     "La docente de Tecnología de 9.° descubre que tres estudiantes crearon un grupo de mensajería en el que publican fotos editadas de una compañera para burlarse de ella. El comité escolar de convivencia inicia la atención del caso. En la reunión, el director de grupo propone: «Informemos solo a los padres de la niña; si llamamos a las familias de los otros tres, los vamos a estigmatizar».")
item("caso", "Q562", "C436", "NOR-CONV-RUTA", 2, "Postulados mínimos de los protocolos de la ruta: conocimiento a las familias",
     "Según los postulados mínimos que el artículo 31 de la Ley 1620 de 2013 fija para los protocolos de la ruta, el conocimiento de los hechos debe darse",
     [("A", "solo a los padres o acudientes de la víctima, porque son ellos quienes deciden si el proceso continúa.",
       "Es incorrecta. Deja por fuera a una de las dos familias que nombra la norma. El postulado 2 del artículo 31 incluye a los padres o acudientes de las víctimas y también a los de los generadores de los hechos violentos."),
      ("B", "solo a los padres o acudientes de los generadores, porque son ellos quienes responden por sus hijos.",
       "Es incorrecta. Es el error inverso al de la opción A. La norma no escoge una de las dos familias: el postulado 2 ordena dar conocimiento de los hechos a los padres o acudientes de las víctimas y de los generadores."),
      ("C", "a los padres o acudientes de la víctima y a los de quienes generaron los hechos violentos.",
       "Es correcta. El postulado 2 del artículo 31 dice que los protocolos deben considerar como mínimo el conocimiento de los hechos a los padres de familia o acudientes de las víctimas y de los generadores de los hechos violentos.")],
     "C",
     "El artículo 31 de la Ley 1620 de 2013 enumera los postulados que, como mínimo, deben considerar los protocolos de la ruta. El segundo es el conocimiento de los hechos a los padres de familia o acudientes de las víctimas y de los generadores de los hechos violentos. La preocupación del director de grupo por no estigmatizar es legítima, pero se atiende con el modo de comunicar, no omitiendo a una de las familias. Informar a ambas permite la corresponsabilidad y garantiza el debido proceso de los tres estudiantes. En la CNSC, ante una situación de violencia escolar, la respuesta correcta suele involucrar a las familias de todas las partes.",
     U31, "Protocolos de la ruta: se informa a los padres o acudientes de las víctimas y de los generadores de los hechos.",
     [(L1620, "El conocimiento de los hechos a los padres de familia o acudientes de las víctimas y de los generadores de los hechos violentos.", U31)])

caso("C437", "¿Quién lleva el caso afuera?",
     "Una estudiante de 6.° le cuenta a la docente de Tecnología una situación que podría constituir vulneración de sus derechos sexuales y reproductivos. La docente pone el caso en conocimiento del comité escolar de convivencia, que concluye que no puede resolverse por las vías del manual de convivencia y que requiere la intervención de otras entidades. En la reunión hay tres propuestas: que la docente vaya esa misma tarde a la Comisaría de Familia, que el rector traslade el caso conforme a lo decidido por el comité, o que el comité en pleno firme un oficio y lo envíe a la entidad.")
item("caso", "Q563", "C437", "NOR-SIST", 3, "Traslado de situaciones que superan el manual de convivencia",
     "Según el numeral 4 del artículo 31 de la Ley 1620 de 2013, la situación debe ser trasladada a la entidad que corresponda por",
     [("A", "la docente que recibió el relato, porque fue la primera persona en conocer los hechos de la estudiante.",
       "Es incorrecta. La docente cumplió su papel al poner el caso en conocimiento del comité. Para el traslado a otras entidades, el numeral 4 del artículo 31 no la designa a ella, sino al rector de la institución, de conformidad con las decisiones del comité."),
      ("B", "el rector de la institución, de conformidad con las decisiones del comité escolar de convivencia.",
       "Es correcta. El numeral 4 dice que las situaciones que no puedan ser resueltas por las vías del manual de convivencia serán trasladadas por el rector, de conformidad con las decisiones del comité, al ICBF, la Comisaría de Familia, la Personería o la Policía de Infancia y Adolescencia."),
      ("C", "el comité escolar de convivencia en pleno, mediante un oficio que firmen todos sus integrantes.",
       "Es incorrecta. Es el distractor más cercano, porque el comité sí decide. Pero la norma distingue entre quien decide y quien traslada: el comité toma la decisión y el rector es quien traslada la situación a la entidad que corresponda.")],
     "B",
     "Las opciones B y C reconocen el papel del comité; la diferencia está en quién hace el traslado. El numeral 4 del artículo 31 de la Ley 1620 de 2013 dice que, una vez agotada la instancia del colegio, las situaciones de alto riesgo de violencia escolar o vulneración de derechos sexuales y reproductivos que no puedan ser resueltas por las vías del manual de convivencia serán trasladadas por el rector de la institución, de conformidad con las decisiones del comité escolar de convivencia, al ICBF, la Comisaría de Familia, la Personería o la Policía de Infancia y Adolescencia, según corresponda. En la CNSC, separe siempre quién decide (el comité) de quién traslada (el rector).",
     "Ley 1620 de 2013, art. 31, num. 4", "Casos que superan el manual: los traslada el rector, según lo que decida el comité, a la entidad que corresponda.",
     [(L1620, "serán trasladadas por el rector de la institución, de conformidad con las decisiones del Comité Escolar de Convivencia, al ICBF, la Comisaria de Familia, la Personería Municipal o Distrital o a la Policía de Infancia y Adolescencia, según corresponda.", "Ley 1620 de 2013, art. 31, num. 4")])

caso("C438", "El practicante de psicología",
     "Una institución de Yopal que no tiene orientador escolar firma una alianza con una universidad, y llega un estudiante de último semestre de psicología a apoyar la orientación escolar para la convivencia. El primer día, el rector le entrega una lista de tareas posibles y le pide que escoja la que corresponde a su papel en relación con la ruta de atención integral.")
item("caso", "Q564", "C438", "NOR-SIST", 2, "Funciones del personal de orientación escolar para la convivencia",
     "Según el artículo 32 de la Ley 1620 de 2013, de las siguientes tareas, la que corresponde al personal que apoya la orientación escolar para la convivencia es",
     [("A", "documentar y registrar en el Sistema de Información Unificado los casos de acoso o violencia escolar.",
       "Es correcta. El numeral 2 del artículo 32 dice que el personal que realiza o apoya la orientación escolar para la convivencia deberá documentar y registrar en el Sistema de Información Unificado de Convivencia Escolar los casos de acoso o violencia escolar."),
      ("B", "decidir las sanciones de los estudiantes que participaron en situaciones tipo II según el manual.",
       "Es incorrecta. Ninguna de las funciones del artículo 32 consiste en sancionar. El personal de orientación apoya la identificación de riesgos, el registro, la remisión y el acompañamiento; las medidas se aplican por las instancias que fija el manual de convivencia."),
      ("C", "aprobar las reformas al manual de convivencia que le presente el comité escolar de convivencia.",
       "Es incorrecta. Es una verdad a medias. El numeral 7 dice que el personal de orientación participa en la construcción, redacción, socialización e implementación del manual de convivencia, pero participar no es aprobar las reformas.")],
     "A",
     "El artículo 32 de la Ley 1620 de 2013 prevé que la orientación escolar para la convivencia podrá implementarse mediante alianzas con instituciones de educación superior, con estudiantes de último semestre de psicología y programas afines, como en el caso. Luego enumera las funciones de ese personal frente a la ruta: identificar factores de riesgo con la dirección, documentar y registrar los casos en el Sistema de Información Unificado, acompañar, actuar como enlace en la remisión, participar en los planes de intervención y en la construcción del manual, entre otras. Sancionar o aprobar no está entre ellas. En la CNSC, distinga entre participar o apoyar, que es lo propio de la orientación, y decidir, que corresponde a otras instancias.",
     U32, "Orientación escolar para la convivencia: identifica riesgos, documenta y registra casos, acompaña y apoya la remisión; no sanciona.",
     [(L1620, "Documentar y registrar en el Sistema de Información Unificado de Convivencia Escolar los casos de acoso o violencia escolar o vulneración de derechos sexuales y reproductivos.", "Ley 1620 de 2013, art. 32, num. 2"),
      (L1620, "La mencionada orientación escolar para la convivencia podrá implementarse mediante alianzas estratégicas con las instituciones de educación superior", U32)])

# ---------------- L141 · Ley 1098 de 2006, arts. 27 a 29 ----------------
U27 = "Ley 1098 de 2006, art. 27"; U28 = "Ley 1098 de 2006, art. 28"; U29 = "Ley 1098 de 2006, art. 29"

caso("C439", "Primero el pago",
     "Durante el descanso, un estudiante de 7.° de una institución de Yopal se cae de la baranda y se fractura un brazo. El coordinador y la docente de Tecnología lo llevan a una clínica privada cercana. En la admisión les informan que el niño no figura como beneficiario en el régimen contributivo ni en el subsidiado y que, antes de atenderlo, la familia debe firmar un pagaré por el valor del servicio.")
item("caso", "Q565", "C439", "NOR-DERECHOS", 2, "Derecho a la salud de los niños no afiliados",
     "Según el artículo 27 de la Ley 1098 de 2006, lo que procede es que la clínica",
     [("A", "lo atienda solo cuando la familia firme el pagaré, porque el niño no está afiliado a ningún régimen.",
       "Es incorrecta. Condiciona la atención a un requisito que la norma no permite. El artículo 27 dice que ninguna clínica, pública o privada, podrá abstenerse de atender a un niño que requiera atención, y que el costo de los no afiliados está a cargo de la Nación."),
      ("B", "lo remita al hospital público, porque solo las entidades públicas atienden a quienes no están afiliados.",
       "Es incorrecta. Introduce una distinción que la ley descarta de forma expresa. El artículo 27 dice que ningún hospital, clínica o centro de salud, «sean públicas o privadas», podrá abstenerse de atender a un niño que requiera atención en salud."),
      ("C", "lo atienda sin condicionar el servicio, porque el costo de esa atención estará a cargo de la Nación.",
       "Es correcta. El artículo 27 dice que ninguna entidad de salud, pública o privada, podrá abstenerse de atender a un niño que requiera atención, y que el costo de los servicios de los niños que no figuren en el régimen contributivo o subsidiado estará a cargo de la Nación.")],
     "C",
     "El artículo 27 de la Ley 1098 de 2006 reconoce el derecho de los niños, niñas y adolescentes a la salud integral y dice que ningún hospital, clínica, centro de salud o entidad prestadora, sea pública o privada, podrá abstenerse de atender a un niño que requiera atención en salud. Para los que no figuran como beneficiarios en el régimen contributivo o en el subsidiado, el costo de tales servicios estará a cargo de la Nación. Por eso la clínica privada no puede exigir el pagaré como condición para atender. La misma norma prevé multa para quienes omitan la atención médica de niños. En la CNSC, la falta de afiliación nunca justifica negar la atención en salud a un niño.",
     U27, "Salud: ninguna entidad, pública o privada, puede abstenerse de atender a un niño; si no está afiliado, el costo lo asume la Nación.",
     [(L1098, "Ningún hospital, clínica, centro de salud y demás entidades dedicadas a la prestación del servicio de salud, sean públicas o privadas, podrán abstenerse de atender a un niño, niña que requiera de atención en salud.", U27),
      (L1098, "En relación con los niños, niñas y adolescentes que no figuren como beneficiarios en el régimen contributivo o en el régimen subsidiado, el costo de tales servicios estará a cargo de la Nación.", U27)])

caso("C440", "La infografía de la salud",
     "En un proyecto transversal entre Tecnología e Informática y Educación Física, los estudiantes de 8.° diseñan en el computador una infografía sobre el derecho a la salud. Uno de los equipos escribe en el título: «Salud: no estar enfermo». La docente les pide comparar su definición con la que trae el artículo 27 de la Ley 1098 de 2006 antes de imprimir.")
item("caso", "Q566", "C440", "LC-LIT", 1, "Identificar una definición literal en un texto normativo",
     "De acuerdo con el texto literal del artículo 27 de la Ley 1098 de 2006, la infografía debe corregirse porque la salud es",
     [("A", "la garantía de que el niño esté afiliado a un régimen de salud contributivo o subsidiado.",
       "Es incorrecta. El artículo 27 menciona los regímenes contributivo y subsidiado, pero para decir quién paga la atención de los niños no afiliados. La afiliación no forma parte de la definición de salud que trae la norma."),
      ("B", "un estado de bienestar físico, síquico y fisiológico y no solo la ausencia de enfermedad.",
       "Es correcta. Es la definición literal del artículo 27: «La salud es un estado de bienestar físico, síquico y fisiológico y no solo la ausencia de enfermedad». Por eso el título del equipo, que reduce la salud a no estar enfermo, es incompleto."),
      ("C", "la prestación oportuna de los servicios médicos cuando el niño presenta una enfermedad.",
       "Es incorrecta. Se parece a la noción de salud integral del parágrafo 1, que habla de la garantía de todos los servicios para conservar o recuperar la salud, pero no es la definición de salud. Además, limita la salud a la enfermedad, igual que el título.")],
     "B",
     "Es una pregunta de ubicación de un dato. El artículo 27 de la Ley 1098 de 2006 define la salud como «un estado de bienestar físico, síquico y fisiológico y no solo la ausencia de enfermedad». El título del equipo dice justo lo que la norma descarta: que la salud sea solo no estar enfermo. Las otras opciones toman elementos reales del mismo artículo, la afiliación a los regímenes y la salud integral del parágrafo 1, pero ninguna es la definición de salud. En las preguntas de lectura literal de la CNSC, los distractores suelen ser frases verdaderas del mismo texto que responden a otra pregunta.",
     U27, "Salud (Ley 1098, art. 27): bienestar físico, síquico y fisiológico, no solo ausencia de enfermedad.",
     [(L1098, "La salud es un estado de bienestar físico, síquico y fisiológico y no solo la ausencia de enfermedad.", U27)])

caso("C441", "Llegó a mitad de año",
     "En mayo llega a una institución oficial de Yopal un niño de 9 años con su familia, que acaba de trasladarse desde otro municipio. La secretaria le dice a la madre que no puede recibirlo porque «la matrícula ya cerró y el niño ni siquiera tiene uniforme», y le recomienda esperar al próximo año. La docente de Tecnología, que presencia la conversación, consulta el artículo 28 de la Ley 1098 de 2006.")
item("caso", "Q567", "C441", "NOR-DERECHOS", 2, "Derecho a la educación y deber de recibir a los niños",
     "Según el artículo 28 de la Ley 1098 de 2006, abstenerse de recibir al niño en el establecimiento público",
     [("A", "puede acarrear multa de hasta 20 salarios mínimos, porque el niño tiene derecho a una educación de calidad.",
       "Es correcta. El artículo 28 reconoce el derecho de los niños a una educación de calidad y dice que incurrirá en multa hasta de 20 salarios mínimos quien se abstenga de recibir a un niño en los establecimientos públicos de educación."),
      ("B", "es válido mientras no se abra el siguiente período, porque la obligación del Estado inicia con la matrícula.",
       "Es incorrecta. Supedita un derecho a un trámite administrativo. El artículo 28 no condiciona la obligación de recibir al niño a las fechas de matrícula ni al uniforme, y sanciona con multa a quien se abstenga de recibirlo en un establecimiento público."),
      ("C", "solo se sanciona si el niño está en preescolar, porque la ley obliga al Estado únicamente en ese nivel.",
       "Es incorrecta. Lee a medias la norma. El artículo 28 dice que la educación será obligatoria por parte del Estado en un año de preescolar y nueve de educación básica; un niño de 9 años está en la básica, que también es obligatoria.")],
     "A",
     "El artículo 28 de la Ley 1098 de 2006 dice que los niños, las niñas y los adolescentes tienen derecho a una educación de calidad, obligatoria por parte del Estado en un año de preescolar y nueve de educación básica, y gratuita en las instituciones estatales en los términos de la Constitución. Además, establece que incurrirá en multa hasta de 20 salarios mínimos quien se abstenga de recibir a un niño en los establecimientos públicos de educación. El cierre de la matrícula y la falta de uniforme no justifican dejar al niño por fuera hasta el próximo año. En la CNSC, los trámites del colegio nunca prevalecen sobre el derecho del niño a ingresar a la educación.",
     U28, "Educación: obligatoria en un año de preescolar y nueve de básica; multa hasta de 20 salarios mínimos a quien no reciba a un niño en un colegio público.",
     [(L1098, "Incurrirá en multa hasta de 20 salarios mínimos quienes se abstengan de recibir a un niño en lo establecimientos públicos de educación.", U28),
      (L1098, "Esta será obligatoria por parte del Estado en un año de preescolar y nueve de educación básica.", U28)])

caso("C442", "La infografía para el hogar comunitario",
     "En una sede rural de Yopal, la docente de Tecnología e Informática y sus estudiantes de 10.° diseñan una infografía sobre los derechos de la primera infancia para entregarla a las madres comunitarias de la vereda, que atienden a niños de 0 a 6 años. Antes de imprimirla, revisan con el artículo 29 de la Ley 1098 de 2006 el recuadro titulado «Derechos impostergables», donde los equipos propusieron tres listados distintos.")
item("caso", "Q568", "C442", "NOR-DERECHOS", 3, "Derechos impostergables de la primera infancia",
     "Según el artículo 29 de la Ley 1098 de 2006, el listado que corresponde exactamente a los derechos impostergables de la primera infancia es",
     [("A", "la atención en salud y nutrición, el esquema completo de vacunación, la recreación dirigida y la educación inicial.",
       "Es incorrecta. Coincide en tres de los cuatro derechos, pero cambia uno. El artículo 29 no menciona la recreación dirigida en ese listado: el derecho que falta es la protección contra los peligros físicos."),
      ("B", "la atención en salud y nutrición, el registro civil al nacer, la protección contra peligros físicos y la educación inicial.",
       "Es incorrecta. Es el distractor más cercano, porque el registro civil sí aparece en el artículo 29: la norma dice que deberá garantizarse en el primer mes de vida. Pero no está en el listado de impostergables, que incluye el esquema completo de vacunación."),
      ("C", "la atención en salud y nutrición, el esquema completo de vacunación, la protección contra peligros físicos y la educación inicial.",
       "Es correcta. El artículo 29 dice: «Son derechos impostergables de la primera infancia, la atención en salud y nutrición, el esquema completo de vacunación, la protección contra los peligros físicos y la educación inicial». El listado coincide exactamente.")],
     "C",
     "Los tres listados comparten la salud y la nutrición; la diferencia está en un solo elemento. El artículo 29 de la Ley 1098 de 2006 define la primera infancia como la etapa que va de los cero a los seis años y dice que son derechos impostergables la atención en salud y nutrición, el esquema completo de vacunación, la protección contra los peligros físicos y la educación inicial. El mismo artículo ordena garantizar el registro civil en el primer mes de vida, pero no lo incluye en el listado de impostergables; por eso la opción B es tan atractiva. En la CNSC, cuando las opciones son listados, compárelos elemento por elemento con la cita.",
     U29, "Primera infancia (0 a 6 años), derechos impostergables: salud y nutrición, vacunación completa, protección contra peligros físicos y educación inicial.",
     [(L1098, "Son derechos impostergables de la primera infancia, la atención en salud y nutrición, el esquema completo de vacunación, la protección contra los peligros físicos y la educación inicial.", U29),
      (L1098, "En el primer mes de vida deberá garantizarse el registro civil de todos los niños y las niñas.", U29)])

# ---------------- L142 · Decreto 1965 de 2013, arts. 46 a 49 (casos) ----------------
U46 = "Decreto 1965 de 2013, art. 46"; U48 = "Decreto 1965 de 2013, art. 48"; U49 = "Decreto 1965 de 2013, art. 49"

caso("C443", "La queja de la madre",
     "La madre de un estudiante de 8.° de una institución oficial de Yopal considera que el colegio manejó como una situación tipo I, con una conversación en el salón, el ciberacoso repetido que sufre su hijo en un grupo de mensajería, y que el comité no adoptó ninguna medida. Le pregunta a la docente de Tecnología, directora de grupo, ante quién puede informar o quejarse fuera del colegio.")
item("caso", "Q569", "C443", "NOR-SIST", 2, "Informes o quejas por la aplicación equivocada de los protocolos",
     "Según el artículo 46 del Decreto 1965 de 2013, la madre puede informar o presentar queja ante",
     [("A", "el Comité Nacional de Convivencia Escolar, porque es la instancia que orienta las políticas del Sistema.",
       "Es incorrecta. El Comité Nacional cumple funciones de política dentro del Sistema, pero el artículo 46 no lo designa para recibir las quejas por la actuación de un colegio. La norma señala a la Secretaría de Educación a la que pertenece el establecimiento."),
      ("B", "el Comité Municipal de Convivencia Escolar, porque es la instancia que revisa las decisiones del colegio.",
       "Es incorrecta. El comité municipal es una instancia del Sistema, pero el artículo 46 no le asigna recibir estas quejas ni revisar las decisiones del colegio. La queja se presenta ante la Secretaría de Educación a la que pertenece el establecimiento."),
      ("C", "la Secretaría de Educación a la que pertenece el colegio, por haberse aplicado el protocolo equivocado.",
       "Es correcta. El artículo 46 dice que se puede informar o presentar queja ante la Secretaría de Educación a la que pertenezca el establecimiento cuando las autoridades no adopten las medidas necesarias o apliquen el protocolo equivocado frente a una situación.")],
     "C",
     "El artículo 46 del Decreto 1965 de 2013 abre una vía externa cuando el colegio falla en la ruta. Permite informar o presentar queja ante la Secretaría de Educación municipal, distrital o departamental a la que pertenezca el establecimiento, en los casos en que las autoridades educativas no adelanten las acciones pertinentes, no adopten las medidas necesarias, adopten medidas desproporcionadas o apliquen el protocolo equivocado. Eso es lo que denuncia la madre: un caso que ella considera tipo II tratado como tipo I y sin medidas. Recibida la queja, la Secretaría adelanta las acciones e informa a las autoridades necesarias. En la CNSC, ante un protocolo mal aplicado, la queja va a la Secretaría de Educación.",
     U46, "Protocolo equivocado o medidas omitidas o desproporcionadas: queja ante la Secretaría de Educación a la que pertenece el colegio.",
     [(D1965, "pueden informar o presentar queja ante la Secretaría de Educación municipal, distrital o departamental, a la que pertenezca el establecimiento educativo donde se generó la situación", U46),
      (D1965, "o apliquen el protocolo equivocado respecto de situaciones que afecten la convivencia escolar", U46)])

caso("C444", "Dos estrategias para el foro",
     "Una institución de Yopal desarrolló dos estrategias con impacto positivo en la convivencia: un programa de ciudadanía digital liderado por el área de Tecnología e Informática y un programa de mediación escolar del área de Ciencias Sociales. El rector quiere postular las dos ante la Secretaría de Educación para tener más opciones de ser reconocidos en el Foro Educativo Nacional.")
item("caso", "Q570", "C444", "NOR-SIST", 3, "Participación en el reconocimiento a estrategias de convivencia",
     "Según el artículo 49 del Decreto 1965 de 2013, el procedimiento correcto es que la institución",
     [("A", "postule una única estrategia ante la Secretaría, que preselecciona cinco para el foro territorial.",
       "Es correcta. El artículo 49 dice que los establecimientos deberán postularse, cada uno con una única estrategia, ante las secretarías de educación, que preseleccionarán cinco estrategias para los Foros Educativos departamentales, distritales o municipales."),
      ("B", "postule sus dos estrategias ante la Secretaría, que preselecciona cinco para el foro territorial.",
       "Es incorrecta. Acierta en la preselección de cinco estrategias para el foro territorial, pero no en la postulación. El artículo 49 dice que cada establecimiento se postula con una única estrategia, así que el colegio debe escoger una de las dos."),
      ("C", "postule una única estrategia ante la Secretaría, que la remite de forma directa al foro nacional.",
       "Es incorrecta. Acierta en la única estrategia, pero se salta una etapa. Las preseleccionadas participan primero en los foros territoriales, y allí se selecciona una estrategia que será presentada al Ministerio para el Foro Educativo Nacional.")],
     "A",
     "El caso exige revisar dos condiciones del artículo 49 del Decreto 1965 de 2013. Primera: los establecimientos educativos deberán postularse, cada uno con una única estrategia, ante las secretarías de educación. Segunda: las secretarías preseleccionan cinco estrategias que participan en los Foros Educativos departamentales, distritales o municipales, y en ese marco se selecciona una que será presentada al Ministerio para ser reconocida en el Foro Educativo Nacional. La opción B falla en la primera condición y la C en la segunda. El rector debe escoger una sola de sus dos estrategias. En la CNSC, en las preguntas de procedimiento, verifique cada etapa en el orden que fija la norma.",
     U49, "Reconocimiento: una única estrategia por colegio → la Secretaría preselecciona cinco → foro territorial → una va al Foro Educativo Nacional.",
     [(D1965, "Los establecimientos educativos deberán postularse, cada uno con una única estrategia, ante las secretarías de educación, quienes preseleccionarán cinco estrategias que participarán en los Foros Educativos departamentales, distritales o municipales", U49),
      (D1965, "se seleccionará una estrategia que será presentada al Ministerio de Educación Nacional para ser reconocida en el marco del Foro Educativo Nacional.", U49)])

# ---------------- Ficha F51 · Decreto 1965, arts. 46 a 49 (L142) ----------------
ficha = {
    "id": "F51", "familia": "NOR-SIST",
    "titulo": "Quejas, seguimiento y reconocimientos (Decreto 1965, arts. 46 a 49)",
    "lectura": "Los artículos 46 a 49 del Decreto 1965 de 2013 cierran la parte operativa de la ruta. El artículo 46 permite que cualquiera de las partes involucradas, los padres o acudientes o cualquier otra persona informe o presente queja ante la Secretaría de Educación a la que pertenezca el establecimiento, cuando las autoridades educativas no adelanten las acciones pertinentes, no adopten las medidas necesarias, adopten medidas desproporcionadas o apliquen el protocolo equivocado. El artículo 47 dice que el componente de seguimiento se centra en el registro y seguimiento de las situaciones tipo II y III en el Sistema de Información Unificado de Convivencia Escolar, sin perjuicio del seguimiento que hacen los comités a sus acciones de promoción, prevención y atención. Los artículos 48 y 49 regulan el reconocimiento: el Ministerio selecciona cada año las cinco mejores estrategias de mejoramiento para presentarlas en el Foro Educativo Nacional; cada establecimiento se postula con una única estrategia ante la secretaría, que preselecciona cinco para el foro territorial, donde se escoge una para el Ministerio.",
    "puntos": [
        "Queja ante la Secretaría de Educación: la puede presentar cualquier persona, no solo las partes o sus familias.",
        "Motivos: no actuar, no adoptar medidas, medidas desproporcionadas o protocolo equivocado.",
        "Seguimiento: registro de las situaciones tipo II y III en el Sistema de Información Unificado.",
        "El Ministerio selecciona cada año las cinco mejores estrategias para el Foro Educativo Nacional.",
        "Cada colegio se postula con una única estrategia; la secretaría preselecciona cinco para el foro territorial.",
    ],
    "citas": [
        {"doc": D1965, "texto": "Cualquiera de las partes involucradas en una situación que afecte la convivencia escolar, o los padres o madres de familia o acudientes, o cualquier otra persona, pueden informar o presentar queja ante la Secretaría de Educación municipal, distrital o departamental", "ubicacion": U46},
        {"doc": D1965, "texto": "El componente de seguimiento se centrará en el registro y seguimiento de las situaciones de tipo II y III de que trata el artículo 40 del presente Decreto a través del Sistema de Información Unificado de Convivencia Escolar.", "ubicacion": "Decreto 1965 de 2013, art. 47"},
        {"doc": D1965, "texto": "El Ministerio de Educación Nacional seleccionará anualmente las cinco mejores estrategias de mejoramiento orientadas a cualificar la convivencia escolar", "ubicacion": U48},
    ],
}

item("conocimiento", "K101", "F51", "NOR-SIST", 2, "Quién puede presentar queja ante la Secretaría de Educación",
     "Según el artículo 46 del Decreto 1965 de 2013, pueden informar o presentar queja ante la Secretaría de Educación cuando las autoridades educativas no adelantan las acciones pertinentes",
     [("A", "solo los padres, madres o acudientes del estudiante afectado por la situación presentada.",
       "Es incorrecta. Los padres, madres o acudientes sí pueden presentar la queja, pero no son los únicos. El artículo 46 incluye también a cualquiera de las partes involucradas y a cualquier otra persona; la palabra «solo» restringe lo que la norma deja abierto."),
      ("B", "las partes involucradas, los padres, madres o acudientes, o cualquier otra persona.",
       "Es correcta. El artículo 46 dice que cualquiera de las partes involucradas en una situación que afecte la convivencia escolar, o los padres o madres de familia o acudientes, o cualquier otra persona, pueden informar o presentar queja ante la Secretaría de Educación."),
      ("C", "solo los integrantes del comité escolar de convivencia que no estén de acuerdo con la decisión.",
       "Es incorrecta. El artículo 46 no reserva la queja a los integrantes del comité. Al contrario, la abre a cualquiera de las partes, a los padres o acudientes y a cualquier otra persona, precisamente para controlar las actuaciones del colegio y de su comité.")],
     "B",
     "El artículo 46 del Decreto 1965 de 2013 regula los informes o quejas por fallas en la atención de la convivencia escolar. Dice que cualquiera de las partes involucradas en una situación que afecte la convivencia escolar, o los padres o madres de familia o acudientes, o cualquier otra persona, pueden informar o presentar queja ante la Secretaría de Educación municipal, distrital o departamental a la que pertenezca el establecimiento. Los motivos son que las autoridades no adelanten las acciones pertinentes, no adopten las medidas necesarias, adopten medidas desproporcionadas o apliquen el protocolo equivocado. En la CNSC, recuerde que la legitimación es amplia: cualquier persona puede informar.",
     U46, "Queja ante la Secretaría de Educación: partes involucradas, padres o acudientes, o cualquier otra persona.",
     [(D1965, "Cualquiera de las partes involucradas en una situación que afecte la convivencia escolar, o los padres o madres de familia o acudientes, o cualquier otra persona, pueden informar o presentar queja ante la Secretaría de Educación municipal, distrital o departamental", U46)])

item("conocimiento", "K102", "F51", "NOR-SIST", 1, "Reconocimiento anual a las estrategias de convivencia",
     "Según el artículo 48 del Decreto 1965 de 2013, para que presenten su experiencia en el Foro Educativo Nacional, el Ministerio de Educación selecciona anualmente",
     [("A", "las cinco mejores estrategias de mejoramiento orientadas a cualificar la convivencia escolar.",
       "Es correcta. El artículo 48 dice que el Ministerio de Educación Nacional seleccionará anualmente las cinco mejores estrategias de mejoramiento orientadas a cualificar la convivencia escolar, la educación para los derechos humanos y la sexualidad y la prevención de la violencia escolar."),
      ("B", "las diez mejores estrategias de mejoramiento orientadas a cualificar la convivencia escolar.",
       "Es incorrecta. Cambia el número que fija la norma. El artículo 48 dice cinco, no diez. En las preguntas de dato de la CNSC, los distractores suelen conservar toda la frase y alterar solo la cifra, como ocurre aquí."),
      ("C", "la mejor estrategia de cada departamento orientada a cualificar la convivencia escolar.",
       "Es incorrecta. Se confunde con el artículo 49, según el cual en cada foro territorial se selecciona una estrategia que se presenta al Ministerio. Pero lo que el Ministerio selecciona cada año, según el artículo 48, son las cinco mejores estrategias.")],
     "A",
     "El artículo 48 del Decreto 1965 de 2013 dice que el Ministerio de Educación Nacional seleccionará anualmente las cinco mejores estrategias de mejoramiento orientadas a cualificar la convivencia escolar, la educación para los derechos humanos, la educación para la sexualidad y la prevención y mitigación de la violencia escolar, para que presenten su experiencia, a manera de reconocimiento, en el Foro Educativo Nacional. El artículo 49 describe el camino previo: cada colegio se postula con una sola estrategia, la secretaría preselecciona cinco y en el foro territorial se escoge una para el Ministerio. En la CNSC, no confunda la cifra del Ministerio con la de cada etapa territorial.",
     U48, "El Ministerio selecciona cada año las cinco mejores estrategias de convivencia para el Foro Educativo Nacional.",
     [(D1965, "El Ministerio de Educación Nacional seleccionará anualmente las cinco mejores estrategias de mejoramiento orientadas a cualificar la convivencia escolar", U48)])

# ---------------- DIS · Guía 30 (Tecnología y sociedad; Solución de problemas) ----------------
U_TS1011 = "Guía 30 MEN (2008), 10.° y 11.°, Tecnología y sociedad, p. 25"
U_45 = "Guía 30 MEN (2008), 4.° y 5.°, p. 19"

caso("C445", "Cámaras en la entrada",
     "El consejo directivo de una institución de Yopal estudia instalar en la portería un sistema de cámaras con reconocimiento facial para registrar la asistencia de los estudiantes. Algunas familias se preocupan por el manejo de las imágenes de sus hijos; otras celebran que se acaben las planillas en papel. La docente de Tecnología de 11.° quiere aprovechar la discusión para trabajar el componente Tecnología y sociedad.")
item("caso", "Q571", "C445", "DIS-CTS", 3, "Tomar decisiones sobre implicaciones sociales y ambientales y comunicar sus criterios",
     "Según los desempeños de la Guía 30 para 10.° y 11.° en ese componente, la actividad más pertinente es la que pide a los estudiantes",
     [("A", "explicar con un esquema cómo el sistema de cámaras reconoce los rostros y registra la asistencia.",
       "Es incorrecta. Explicar el funcionamiento del sistema es útil, pero se relaciona con la naturaleza y la apropiación de la tecnología. No lleva a los estudiantes a tomar una decisión sobre las implicaciones sociales del proyecto, que es lo propio de Tecnología y sociedad."),
      ("B", "tomar una decisión sobre las cámaras y comunicar los criterios o las razones que los llevaron a ella.",
       "Es correcta. La Guía 30 incluye para 10.° y 11.° el desempeño «Tomo decisiones relacionadas con las implicaciones sociales y ambientales de la tecnología y comunico los criterios básicos que utilicé o las razones que me condujeron a tomarlas». La actividad pide ambas cosas."),
      ("C", "votar a favor o en contra de las cámaras y publicar en el periódico escolar el resultado obtenido.",
       "Es incorrecta. Es el distractor más cercano, porque también lleva a decidir. Pero un voto con su resultado no exige comunicar los criterios ni las razones de la decisión, que es la segunda parte del desempeño y la que muestra el análisis de las implicaciones.")],
     "B",
     "Las opciones B y C llevan a los estudiantes a decidir; la diferencia está en lo que comunican. La Guía 30 incluye, para 10.° y 11.° en Tecnología y sociedad, el desempeño «Tomo decisiones relacionadas con las implicaciones sociales y ambientales de la tecnología y comunico los criterios básicos que utilicé o las razones que me condujeron a tomarlas». Una votación sin argumentos deja la decisión sin criterios visibles; en cambio, la opción B obliga a examinar implicaciones como el manejo de las imágenes y a justificar la postura. Explicar el sistema, en la opción A, corresponde a otros componentes. En la CNSC, cuando un desempeño tiene dos partes, la opción correcta debe cumplir las dos.",
     U_TS1011, "Tecnología y sociedad (10.°-11.°): tomar decisiones sobre implicaciones sociales y ambientales y comunicar los criterios usados.",
     [(G30, "Tomo decisiones relacionadas con las implicaciones sociales y ambientales de la tecnología y comunico los criterios básicos que utilicé o las razones que me condujeron a tomarlas.", U_TS1011)])

caso("C446", "El punto digital que cerró",
     "En una vereda de Yopal funcionaba un punto de acceso gratuito a internet que usaban los jóvenes para hacer tareas y los adultos para hacer trámites. Hace un año lo cerraron y, desde entonces, varios estudiantes de 10.° de la sede rural se atrasan con sus trabajos. La docente de Tecnología e Informática quiere convertir la situación en un proyecto de aula del componente Tecnología y sociedad.")
item("caso", "Q572", "C446", "DIS-CTS", 2, "Indagar problemas causados por el retiro de servicios tecnológicos y proponer soluciones sostenibles",
     "Según los desempeños de la Guía 30 para 10.° y 11.° en ese componente, la propuesta más pertinente es que los estudiantes",
     [("A", "elaboren un manual de uso de internet para los vecinos de la vereda que todavía tienen conexión.",
       "Es incorrecta. Un manual de uso se relaciona más con la apropiación de la tecnología y atiende solo a quienes ya tienen conexión. No indaga los efectos del cierre en la comunidad ni busca, con ella, soluciones sostenibles al problema."),
      ("B", "instalen por su cuenta un enrutador en la sede para compartir la señal del colegio con la vereda.",
       "Es incorrecta. Propone una acción, pero sin indagar el problema con la comunidad y sin un contexto participativo. El desempeño pide identificar e indagar los problemas y proponer acciones sostenibles construidas con la participación de los afectados."),
      ("C", "indaguen con la comunidad los efectos del cierre y propongan con ella acciones que puedan sostenerse.",
       "Es correcta. La Guía 30 incluye para 10.° y 11.° el desempeño de identificar e indagar los problemas que afectan a la comunidad por la implementación o el retiro de bienes y servicios tecnológicos, y proponer acciones sostenibles dentro de un contexto participativo.")],
     "C",
     "La Guía 30 incluye, para 10.° y 11.° en Tecnología y sociedad, el desempeño «Identifico e indago sobre los problemas que afectan directamente a mi comunidad, como consecuencia de la implementación o el retiro de bienes y servicios tecnológicos. Propongo acciones encaminadas a buscar soluciones sostenibles dentro un contexto participativo». El cierre del punto digital es justamente el retiro de un servicio tecnológico que afecta a la vereda. La opción C cumple las tres claves del desempeño: indagar el problema, proponer soluciones sostenibles y hacerlo con la comunidad. La opción B actúa sin indagar ni concertar. En la CNSC, en este componente gana la opción que analiza el efecto social y construye la solución con los afectados.",
     U_TS1011, "Tecnología y sociedad (10.°-11.°): indagar problemas por la implementación o el retiro de servicios tecnológicos y proponer soluciones sostenibles y participativas.",
     [(G30, "Identifico e indago sobre los problemas que afectan directamente a mi comunidad, como consecuencia de la implementación o el retiro de bienes y servicios tecnológicos.", U_TS1011),
      (G30, "Propongo acciones encaminadas a buscar soluciones sostenibles dentro un contexto participativo.", U_TS1011)])

caso("C447", "La biblioteca demasiado alta",
     "Los estudiantes de 5.° de una sede de Yopal diseñan y construyen con cartón reciclado una biblioteca para el salón de transición. Cuando la instalan, descubren que los niños de 5 años no alcanzan los dos estantes superiores y que, para sacar un cuento, tienen que subirse a una silla. La docente quiere aprovechar el error del primer prototipo para trabajar un desempeño concreto de la Guía 30 antes de construir el segundo.")
item("caso", "Q573", "C447", "DIS-DISENO", 2, "Relacionar las dimensiones de los artefactos con las de sus usuarios",
     "De los siguientes desempeños de la Guía 30 para 4.° y 5.°, el que mejor responde al error del primer prototipo es",
     [("A", "«Establezco relaciones de proporción entre las dimensiones de los artefactos y de los usuarios».",
       "Es correcta. El error del prototipo es de proporción: la altura de la biblioteca no corresponde a la estatura de los niños que la van a usar. El desempeño de la Guía 30 para 4.° y 5.° trabaja precisamente la relación entre las dimensiones del artefacto y las de sus usuarios."),
      ("B", "«Describo con esquemas, dibujos y textos, instrucciones de ensamble de artefactos».",
       "Es incorrecta. Describir instrucciones de ensamble es un desempeño real del mismo grupo de grados, útil para documentar la construcción. Pero el problema no está en cómo se ensambló la biblioteca, sino en que sus medidas no corresponden a los usuarios."),
      ("C", "«Identifico fallas sencillas en un artefacto o proceso y actúo en forma segura frente a ellas».",
       "Es incorrecta. Es el distractor más atractivo, porque el prototipo «falla». Pero no hay un mal funcionamiento que detectar: la biblioteca está bien construida y cumple su función mecánica; el error es de diseño, porque no se tuvieron en cuenta las dimensiones de los usuarios.")],
     "A",
     "La Guía 30 incluye, para 4.° y 5.° en Solución de problemas con tecnología, el desempeño «Establezco relaciones de proporción entre las dimensiones de los artefactos y de los usuarios». El primer prototipo está bien construido, pero se diseñó sin tener en cuenta la estatura de los niños de transición, que son sus usuarios. Por eso, antes del segundo prototipo, lo pertinente es que los estudiantes midan a los usuarios y relacionen esas medidas con la altura de los estantes. Las otras dos opciones son desempeños reales del mismo grupo de grados, pero responden a otro problema. En la CNSC, identifique primero cuál es el error del caso y luego busque el desempeño que lo trabaja.",
     U_45, "Diseño (4.°-5.°): relacionar las dimensiones del artefacto con las de sus usuarios.",
     [(G30, "Establezco relaciones de proporción entre las dimensiones de los artefactos y de los usuarios.", U_45)])

caso("C448", "El humo de la ladrillera",
     "Un docente de 4.° de una sede de Yopal planea una actividad en la que los estudiantes recorren su barrio y registran en una tabla las situaciones en las que el horno de una ladrillera cercana y el tráfico de motos producen humo y ruido que afectan a los vecinos. En el formato de planeación escribe: «Componente: Solución de problemas con tecnología». Al revisar la planeación, la coordinadora le dice que la actividad está mal ubicada.")
item("caso", "Q574", "C448", "DIS-COMP", 3, "Ubicar una actividad en el componente y la competencia del grupo de grados",
     "Según la Guía 30, para 4.° y 5.°, la actividad corresponde mejor al componente",
     [("A", "Solución de problemas con tecnología, cuya competencia es comparar ventajas y desventajas de artefactos y procesos.",
       "Es incorrecta. Es la ubicación que hizo el docente. La competencia de ese componente para 4.° y 5.° es identificar y comparar ventajas y desventajas de artefactos y procesos en la solución de problemas, pero la actividad no compara soluciones: registra efectos sobre los vecinos."),
      ("B", "Apropiación y uso de la tecnología, cuya competencia es reconocer el funcionamiento de productos y usarlos con seguridad.",
       "Es incorrecta. La competencia de Apropiación y uso para 4.° y 5.° es reconocer características del funcionamiento de productos tecnológicos del entorno y utilizarlos en forma segura. La actividad no estudia cómo funcionan el horno o las motos, sino sus efectos."),
      ("C", "Tecnología y sociedad, cuya competencia es identificar situaciones con efectos sociales y ambientales de la tecnología.",
       "Es correcta. La competencia de Tecnología y sociedad para 4.° y 5.° es «Identifico y menciono situaciones en las que se evidencian los efectos sociales y ambientales, producto de la utilización de procesos y artefactos de la tecnología». La actividad registra justamente esos efectos.")],
     "C",
     "La Guía 30 formula, para cada grupo de grados, una competencia por componente. Para 4.° y 5.°, en Tecnología y sociedad, la competencia es «Identifico y menciono situaciones en las que se evidencian los efectos sociales y ambientales, producto de la utilización de procesos y artefactos de la tecnología». La actividad del caso hace exactamente eso: registra el humo y el ruido que producen un proceso (el horno de la ladrillera) y un artefacto (las motos) y su efecto en los vecinos. No compara soluciones, que sería Solución de problemas, ni estudia el funcionamiento, que sería Apropiación y uso. En la CNSC, ubique una actividad por lo que hacen los estudiantes, no por el tema.",
     U_45, "Tecnología y sociedad (4.°-5.°): identificar y mencionar situaciones con efectos sociales y ambientales de procesos y artefactos.",
     [(G30, "Identifico y menciono situaciones en las que se evidencian los efectos sociales y ambientales, producto de la utilización de procesos y artefactos de la tecnología.", U_45),
      (G30, "Identifico y comparo ventajas y desventajas en la utilización de artefactos y procesos tecnológicos en la solución de problemas de la vida cotidiana.", U_45)])

lote = {"id": "2026-12-08", "fecha": "2026-12-08", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-08.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")

# ---- Verificación ciega: Q573 (C447) con un distractor defendible → cuarentena ----
CUAR = {"Q573"}
q_items = [i for i in items if i["id"] in CUAR]
q_casos = [c for c in casos if c["id"] in {i["caso"] for i in q_items}]
lote["items"] = [i for i in items if i["id"] not in CUAR]
lote["casos"] = [c for c in casos if c not in q_casos]
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-08.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for i in q_items: i["motivo_cuarentena"] = "Verificación ciega: el distractor C (detectar fallas y actuar con seguridad) también resulta defendible."
json.dump({"id": "2026-12-08", "fecha": "2026-12-08", "casos": q_casos, "fichas": [], "items": q_items},
          open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-08.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("publicados:", len(lote["items"]), "· cuarentena:", len(q_items))
