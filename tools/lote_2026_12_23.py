"""Lote 2026-12-23 (lecturas L194, L200, L201, L202, L203; ficha F66 sobre L201; DIS-COMP, DIS-DIDAC, NOR-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1965 = "decreto_1965_2013"
G30 = "guia30_mineducacion_2008"; OC = "orientaciones_tecnologia_2022"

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


# ---------------- L194 · Ley 1098 de 2006, art. 75 ----------------
U75 = "Ley 1098 de 2006, art. 75"; U75p = "Ley 1098 de 2006, art. 75, parágrafo 1"
T75 = "Todos los documentos y actuaciones administrativas o judiciales propios del proceso de adopción, serán reservados por el término de veinte (20) años a partir de la ejecutoria de la sentencia judicial."
T75p = "El adoptado, no obstante, podrá acudir ante el Tribunal Superior correspondiente, mediante apoderado o asistido por el defensor de familia, según el caso, para solicitar que se ordene el levantamiento de la reserva y el acceso a la información."

caso("C703", "Reglas de acceso para un archivo reservado",
     "En 11.° de una institución oficial de Yopal, la docente de Tecnología propone diseñar las reglas de acceso de un sistema de archivo digital para expedientes de adopción, como ejercicio de protección de datos. Antes de programar los permisos, los estudiantes deben fijar cuánto tiempo dura la reserva según el Código de la Infancia y la Adolescencia. Un equipo propone que los expedientes se abran al público cuando el adoptado cumpla dieciocho años; otro, que nunca puedan consultarse.")
item("caso", "Q829", "C703", "NOR-DERECHOS", 2, "Reserva de los documentos del proceso de adopción",
     "Según el artículo 75 de la Ley 1098 de 2006, los documentos y actuaciones del proceso de adopción",
     [("A", "son reservados por veinte años contados desde la ejecutoria de la sentencia judicial de adopción.",
       "Es correcta. El artículo 75 dispone que todos los documentos y actuaciones administrativas o judiciales del proceso de adopción serán reservados por el término de veinte años a partir de la ejecutoria de la sentencia judicial; esa es la regla que debe programarse."),
      ("B", "son reservados hasta que el adoptado cumpla la mayoría de edad, y desde entonces son públicos.",
       "Es incorrecta. Es la propuesta del primer equipo. La mayoría de edad aparece en el artículo 75 solo para indicar que el adoptivo mayor de edad puede pedir copia; el término de la reserva es de veinte años desde la ejecutoria de la sentencia."),
      ("C", "son reservados en forma indefinida, de modo que nadie puede obtener copia de ellos en ningún caso.",
       "Es incorrecta. Es la propuesta del segundo equipo. El artículo 75 fija un término de veinte años y, aun durante la reserva, permite expedir copia a quienes enumera, como los adoptantes o el adoptivo mayor de edad; además, el adoptado puede pedir levantarla.")],
     "A",
     "El artículo 75 de la Ley 1098 de 2006 regula la reserva de la adopción: todos los documentos y actuaciones administrativas o judiciales propios del proceso serán reservados por el término de veinte años a partir de la ejecutoria de la sentencia judicial. Durante ese tiempo solo pueden expedirse copias a quienes la norma enumera, como los adoptantes, el adoptivo que haya llegado a la mayoría de edad o ciertas autoridades para investigaciones. El parágrafo 1 añade que el adoptado puede acudir ante el Tribunal Superior para pedir el levantamiento de la reserva. Para el ejercicio de 11.°, la regla de acceso se programa con ese término. En la CNSC, fíjese en desde cuándo se cuenta un plazo.",
     U75, "Reserva de la adopción: veinte años desde la ejecutoria de la sentencia; el adoptado puede pedir levantarla.",
     [(L1098, T75, U75), (L1098, T75p, U75p)])

# ---------------- L200 · Ley 115 de 1994, arts. 149 a 151 ----------------
U149 = "Ley 115 de 1994, art. 149"; U150 = "Ley 115 de 1994, art. 150"; U151 = "Ley 115 de 1994, art. 151"
T149 = "El Ministerio de Educación Nacional tendrá un representante de su libre nombramiento y remoción ante cada uno de los departamentos, y ante el Distrito Capital de Santafé de Bogotá, que lo representará ante las juntas departamentales y distritales de educación."
T150 = "Las asambleas departamentales y los concejos distritales y municipales, respectivamente, regulan la educación dentro de su jurisdicción, en los términos de la Ley 60 de 1993 y la presente ley."
T150b = "Los gobernadores y los alcaldes ejercerán, en relación con la educación, las facultades que la Constitución Política y las leyes les otorgan."
T151i = "Prestar asistencia técnica a los municipios que la soliciten, para mejorar la prestación del servicio educativo;"
T151d = "Fomentar la investigación, innovación y desarrollo de currículos, métodos y medios pedagógicos;"
T151a = "Velar por la calidad y cobertura de la educación en su respectivo territorio;"

caso("C704", "El acuerdo del concejo",
     "En una clase de 10.° sobre participación ciudadana digital, los estudiantes siguen por transmisión en línea una sesión del concejo municipal de Yopal en la que se debate un proyecto de acuerdo sobre la educación en el municipio. Un estudiante comenta que el concejo «no tiene nada que decir en educación, porque eso lo regula solo el Ministerio». Otro cree que la regulación corresponde a cada consejo directivo. La docente de Tecnología propone revisar la Ley General de Educación.")
item("caso", "Q830", "C704", "NOR-SERV", 2, "Competencia de asambleas y concejos en educación",
     "Según el artículo 150 de la Ley 115 de 1994, dentro de su jurisdicción la educación la regulan",
     [("A", "los consejos directivos de las instituciones, en ejercicio de la autonomía escolar que les da la ley.",
       "Es incorrecta. Es la idea del segundo estudiante. Los consejos directivos toman decisiones en su institución, pero el artículo 150 asigna la regulación de la educación dentro de cada jurisdicción a las asambleas departamentales y a los concejos distritales y municipales."),
      ("B", "las asambleas departamentales y los concejos distritales y municipales, en los términos de la ley.",
       "Es correcta. El artículo 150 dispone que las asambleas departamentales y los concejos distritales y municipales, respectivamente, regulan la educación dentro de su jurisdicción, en los términos de la Ley 60 de 1993 y de la propia Ley 115; por eso el concejo sí puede debatir."),
      ("C", "el Ministerio de Educación Nacional de forma exclusiva, y los concejos solo ejecutan sus decretos.",
       "Es incorrecta. Es la postura del primer estudiante. El Ministerio tiene sus propias funciones, pero el artículo 150 reconoce que las asambleas y los concejos regulan la educación dentro de su jurisdicción, en los términos de la Ley 60 de 1993 y la Ley 115.")],
     "B",
     "El artículo 150 de la Ley 115 de 1994 abre el capítulo de las entidades territoriales. Dispone que las asambleas departamentales y los concejos distritales y municipales, respectivamente, regulan la educación dentro de su jurisdicción, en los términos de la Ley 60 de 1993 y de la Ley 115, y que los gobernadores y alcaldes ejercen en relación con la educación las facultades que la Constitución y las leyes les otorgan. Por eso, el concejo de Yopal sí tiene competencia para debatir acuerdos sobre educación en el municipio. La autonomía escolar de los consejos directivos opera dentro de la institución. En la CNSC, distinga la regulación territorial de las decisiones institucionales.",
     U150, "Asambleas y concejos regulan la educación en su jurisdicción, en los términos de la Ley 60 y la Ley 115.",
     [(L115, T150, U150), (L115, T150b, U150)])

caso("C705", "El municipio que pide apoyo",
     "Una docente de Tecnología trabaja en un municipio pequeño de Casanare. El alcalde quiere mejorar la prestación del servicio educativo y solicita por escrito a la secretaría de educación departamental asistencia técnica para organizar un plan de conectividad escolar. Un funcionario responde que la secretaría solo asesora a los municipios que el Ministerio le indique, y otro opina que lo correcto es que el departamento asuma directamente la administración de los colegios del municipio.")
item("caso", "Q831", "C705", "NOR-SERV", 2, "Asistencia técnica de las secretarías departamentales a los municipios",
     "Según el artículo 151 de la Ley 115 de 1994, frente a la solicitud del alcalde, la secretaría departamental",
     [("A", "presta asistencia técnica solo a los municipios que el Ministerio de Educación le haya indicado.",
       "Es incorrecta. Es la respuesta del primer funcionario. El literal i) del artículo 151 no condiciona la asistencia técnica a una indicación del Ministerio: la vincula a la solicitud del municipio, para mejorar la prestación del servicio educativo."),
      ("B", "asume directamente la administración de los colegios del municipio para mejorar el servicio.",
       "Es incorrecta. Es la idea del segundo funcionario. El artículo 151 no prevé que, ante una solicitud de apoyo, la secretaría departamental reemplace al municipio; lo que establece es prestarle asistencia técnica para mejorar la prestación del servicio educativo."),
      ("C", "presta asistencia técnica a los municipios que la soliciten, para mejorar la prestación del servicio.",
       "Es correcta. El literal i) del artículo 151 asigna a las secretarías departamentales y distritales la función de prestar asistencia técnica a los municipios que la soliciten, para mejorar la prestación del servicio educativo, que es lo que pide el alcalde.")],
     "C",
     "El artículo 151 de la Ley 115 de 1994 enumera las funciones de las secretarías de educación departamentales y distritales, que se ejercen en coordinación con las autoridades nacionales y según las políticas y metas del servicio educativo. Entre ellas están velar por la calidad y cobertura de la educación en su territorio y, en el literal i), prestar asistencia técnica a los municipios que la soliciten, para mejorar la prestación del servicio educativo. La condición que fija la norma es la solicitud del municipio, no una lista del Ministerio, y la función es apoyar, no reemplazar al municipio. En la CNSC, lea con cuidado la condición que acompaña cada función de una entidad.",
     U151, "Secretaría departamental: presta asistencia técnica a los municipios que la soliciten.",
     [(L115, T151i, U151), (L115, T151a, U151)])

caso("C706", "Una propuesta de currículo de robótica",
     "Un grupo de docentes de Tecnología de varias instituciones de un departamento diseñó una propuesta de currículo de robótica educativa con materiales reciclados y quiere que se difunda y se investigue su efecto en otros colegios. En una reunión, uno sugiere llevarla al consejo académico de su colegio; otro, a la Junta Nacional de Educación. La coordinadora les recuerda que buscan apoyo en el nivel departamental y les pide revisar qué entidad tiene esa función según la Ley General de Educación.")
item("caso", "Q832", "C706", "NOR-SERV", 3, "Fomento de la innovación curricular en el nivel departamental",
     "Según la Ley 115 de 1994, en el nivel departamental, fomentar la investigación, innovación y desarrollo de currículos le corresponde",
     [("A", "a la secretaría de educación departamental, que fomenta la innovación en currículos y medios pedagógicos.",
       "Es correcta. El literal d) del artículo 151 asigna a las secretarías de educación departamentales y distritales la función de fomentar la investigación, innovación y desarrollo de currículos, métodos y medios pedagógicos, que es el apoyo departamental que buscan."),
      ("B", "al consejo académico de cada institución, que estudia el currículo y propicia su mejoramiento continuo.",
       "Es incorrecta. Es una instancia válida dentro de cada colegio, pero el caso pide apoyo en el nivel departamental. Para ese ámbito, el artículo 151 ubica el fomento de la innovación curricular en las secretarías de educación departamentales y distritales."),
      ("C", "a la Junta Nacional de Educación, que actúa como consultora para el diseño de las políticas educativas.",
       "Es incorrecta. La JUNE es un órgano consultor del Ministerio para la planeación y el diseño de políticas del Estado, en el nivel nacional. En el nivel departamental, el artículo 151 asigna a las secretarías fomentar la innovación en currículos.")],
     "A",
     "El artículo 151 de la Ley 115 de 1994 asigna a las secretarías de educación departamentales y distritales, dentro de su jurisdicción, funciones como velar por la calidad y cobertura, establecer políticas y planes de educación según los criterios del Ministerio y, en el literal d), fomentar la investigación, innovación y desarrollo de currículos, métodos y medios pedagógicos. La propuesta de robótica de los docentes encaja allí si buscan apoyo departamental. El consejo académico actúa dentro de cada institución y la JUNE asesora al Ministerio en el nivel nacional. La clave está en el nivel que señala el caso. En la CNSC, identifique primero el ámbito (institucional, territorial o nacional) y después la entidad.",
     U151, "Secretarías departamentales y distritales: fomentan la investigación e innovación en currículos y medios pedagógicos.",
     [(L115, T151d, U151)])

caso("C707", "El organigrama del sector",
     "En 9.°, la docente de Tecnología pide construir con una herramienta digital el organigrama de las autoridades educativas según la Ley 115 de 1994. Al llegar al nivel departamental, los estudiantes discuten quién representa al Ministerio de Educación ante las juntas departamentales de educación: un equipo escribe «el gobernador» y otro «el secretario de educación elegido por la asamblea».")
item("caso", "Q833", "C707", "NOR-SERV", 1, "Representante del Ministerio ante los departamentos",
     "Según el artículo 149 de la Ley 115 de 1994, ante las juntas departamentales de educación el Ministerio está representado por",
     [("A", "el gobernador del departamento, que actúa como delegado permanente del ministro de educación.",
       "Es incorrecta. Es la idea del primer equipo. El artículo 150 indica que los gobernadores ejercen las facultades que la Constitución y las leyes les otorgan en educación, pero el artículo 149 no los nombra representantes del Ministerio ante las juntas."),
      ("B", "el secretario de educación del departamento, elegido para ese fin por la asamblea departamental.",
       "Es incorrecta. Es la idea del segundo equipo. El artículo 149 no asigna esa representación al secretario de educación ni prevé su elección por la asamblea; dispone que el Ministerio tendrá un representante de su libre nombramiento y remoción ante cada departamento."),
      ("C", "un representante de su libre nombramiento y remoción, que tiene el Ministerio ante cada departamento.",
       "Es correcta. El artículo 149 dispone que el Ministerio de Educación Nacional tendrá un representante de su libre nombramiento y remoción ante cada uno de los departamentos, que lo representará ante las juntas departamentales y distritales de educación.")],
     "C",
     "El artículo 149 de la Ley 115 de 1994 crea la figura del representante del Ministro de Educación Nacional: el Ministerio tendrá un representante de su libre nombramiento y remoción ante cada uno de los departamentos y ante el Distrito Capital, que lo representará ante las juntas departamentales y distritales de educación. Además, ejercerá la coordinación ordenada por el artículo 148 y las demás funciones que le asigne el Ministro. No es el gobernador ni el secretario de educación, que son autoridades territoriales con sus propias funciones. Para el organigrama, esta figura conecta el nivel nacional con el departamental. En la CNSC, no confunda a las autoridades territoriales con los representantes del nivel nacional.",
     U149, "Representante del Ministro: de libre nombramiento y remoción, ante cada departamento y sus juntas de educación.",
     [(L115, T149, U149)])

# ---------------- L201 · Ley 1098 de 2006, arts. 83 a 86 ----------------
U83 = "Ley 1098 de 2006, art. 83"; U84 = "Ley 1098 de 2006, art. 84"; U85 = "Ley 1098 de 2006, art. 85"; U86 = "Ley 1098 de 2006, art. 86"
T83 = "Son entidades distritales o municipales o intermunicipales de carácter administrativo e interdisciplinario, que forman parte del Sistema Nacional de Bienestar Familiar, cuya misión es prevenir, garantizar, restablecer y reparar los derechos de los miembros de la familia conculcados por situaciones de violencia intrafamiliar y las demás establecidas por la ley."
T84a = "Todos los municipios contarán al menos con una Comisaría de Familia según la densidad de la población y las necesidades del servicio. Su creación, composición y organización corresponde a los Concejos Municipales."
T84b = "Las Comisarías de Familia estarán conformadas como mínimo por un abogado, quien asumirá la función de Comisario, un psicólogo, un trabajador social, un médico, un secretario, en los municipios de mediana y mayor densidad de población."
T84c = "En los municipios en donde no fuere posible garantizar el equipo mencionado en el inciso anterior, la Comisaría estará apoyada por los profesionales que trabajen directa o indirectamente con la infancia y la familia, como los profesores y psicopedagogos de los colegios, los médicos y enfermeras del hospital y los funcionarios del Instituto Colombiano de Bienestar Familiar."
T85 = "Para ser comisario de Familia se requieren las mismas calidades que para ser defensor de familia."
T86_4 = "Recibir denuncias y tomar las medidas de protección en casos de violencia intrafamiliar."
T86_1 = "Garantizar, proteger, restablecer y reparar los derechos de los miembros de la familia conculcados por situaciones de violencia intrafamiliar."

caso("C708", "La comisaría que pide ayuda",
     "En un municipio pequeño de Casanare, la Comisaría de Familia no ha podido conformar el equipo completo de profesionales. La comisaria solicita a la institución educativa que la psicopedagoga y algunos profesores apoyen la orientación de varias familias. La docente de Tecnología, que dirige un grupo de 6.°, escucha a un colega decir que «la ley no contempla que los colegios apoyen a la comisaría» y a otro sugerir que la comisaría deje de atender hasta tener el equipo completo.")
item("caso", "Q834", "C708", "NOR-DERECHOS", 3, "Apoyo a las Comisarías de Familia sin equipo completo",
     "Según el artículo 84 de la Ley 1098 de 2006, en un municipio donde no es posible garantizar el equipo de la Comisaría,",
     [("A", "la Comisaría suspende la atención mientras el concejo municipal completa el equipo profesional mínimo.",
       "Es incorrecta. Es la sugerencia del segundo colega. El artículo 84 no prevé suspender el servicio cuando falta el equipo; para esos municipios dispone que la Comisaría estará apoyada por otros profesionales que trabajen con la infancia y la familia."),
      ("B", "la Comisaría recibe apoyo de profesionales que trabajan con la infancia, como profesores y psicopedagogos.",
       "Es correcta. El artículo 84 dispone que, donde no sea posible garantizar el equipo, la Comisaría estará apoyada por los profesionales que trabajen directa o indirectamente con la infancia y la familia, como los profesores y psicopedagogos de los colegios."),
      ("C", "la Comisaría recibe apoyo solo de los funcionarios del ICBF, porque los colegios no forman parte del sistema.",
       "Es incorrecta. Es una verdad a medias: el artículo 84 sí menciona a los funcionarios del ICBF, pero no de forma exclusiva. La misma norma nombra a los profesores y psicopedagogos de los colegios y a los médicos y enfermeras del hospital.")],
     "B",
     "El artículo 84 de la Ley 1098 de 2006 dispone que todos los municipios contarán al menos con una Comisaría de Familia, cuya creación, composición y organización corresponde a los concejos municipales. En los municipios de mediana y mayor densidad, la Comisaría debe tener como mínimo un abogado que ejerce como comisario, un psicólogo, un trabajador social, un médico y un secretario. Donde no sea posible garantizar ese equipo, la Comisaría estará apoyada por profesionales que trabajen directa o indirectamente con la infancia y la familia, como los profesores y psicopedagogos de los colegios, los médicos y enfermeras del hospital y los funcionarios del ICBF. En la CNSC, recuerde que la escuela es corresponsable en la protección.",
     U84, "Comisaría sin equipo completo: la apoyan profesores y psicopedagogos, personal del hospital y funcionarios del ICBF.",
     [(L1098, T84c, U84), (L1098, T84b, U84)])

caso("C709", "Lo que contó Samuel",
     "Durante una actividad de 8.° sobre redes de apoyo, Samuel le cuenta a la docente de Tecnología que anoche su padre golpeó a su madre en la casa y que tiene miedo de volver. La docente informa de inmediato a la rectora para activar la ruta. En la reunión, alguien afirma que es el comité escolar de convivencia el que debe recibir la denuncia y dictar las medidas de protección para la familia; otra persona cree que eso le corresponde a la Policía de Infancia y Adolescencia.")
item("caso", "Q835", "C709", "NOR-DERECHOS", 2, "Funciones del comisario de familia en violencia intrafamiliar",
     "Según el artículo 86 de la Ley 1098 de 2006, recibir denuncias y tomar medidas de protección en casos de violencia intrafamiliar corresponde",
     [("A", "al comisario de familia, que garantiza y restablece los derechos vulnerados por la violencia intrafamiliar.",
       "Es correcta. El artículo 86 asigna al comisario de familia recibir denuncias y tomar las medidas de protección en casos de violencia intrafamiliar, así como garantizar, proteger, restablecer y reparar los derechos de los miembros de la familia afectados por ella."),
      ("B", "al comité escolar de convivencia, que adopta las medidas de protección para la familia del estudiante afectado.",
       "Es incorrecta. El comité escolar de convivencia participa en la ruta de atención dentro del colegio, pero el artículo 86 asigna a una autoridad administrativa, el comisario de familia, recibir denuncias y tomar medidas de protección ante la violencia intrafamiliar."),
      ("C", "a la Policía de Infancia y Adolescencia, que impone por su cuenta las medidas de protección para el grupo familiar.",
       "Es incorrecta. La Policía de Infancia y Adolescencia apoya a defensores y comisarios en acciones de protección, pero el artículo 86 ubica en el comisario de familia la función de recibir denuncias y tomar medidas de protección en casos de violencia intrafamiliar.")],
     "A",
     "El artículo 83 de la Ley 1098 de 2006 define las Comisarías de Familia como entidades distritales, municipales o intermunicipales, de carácter administrativo e interdisciplinario, cuya misión es prevenir, garantizar, restablecer y reparar los derechos de los miembros de la familia conculcados por situaciones de violencia intrafamiliar. El artículo 86 concreta sus funciones: entre ellas, recibir denuncias y tomar las medidas de protección en casos de violencia intrafamiliar. La docente hizo bien en informar para activar la ruta, pero la autoridad que adopta las medidas de protección es el comisario de familia. En la CNSC, asocie la violencia intrafamiliar con la Comisaría de Familia y no confunda instancias escolares con autoridades administrativas.",
     U86, "Violencia intrafamiliar: el comisario de familia recibe denuncias y toma medidas de protección.",
     [(L1098, T86_4, U86), (L1098, T86_1, U86), (L1098, T83, U83)])

ficha = {
    "id": "F66", "familia": "NOR-DERECHOS",
    "titulo": "Las Comisarías de Familia: quién las crea, quiénes las integran y qué hacen (Ley 1098, arts. 83 a 86)",
    "lectura": "El artículo 83 del Código de la Infancia y la Adolescencia define las Comisarías de Familia como entidades distritales, municipales o intermunicipales, de carácter administrativo e interdisciplinario, que forman parte del Sistema Nacional de Bienestar Familiar. Su misión es prevenir, garantizar, restablecer y reparar los derechos de los miembros de la familia conculcados por situaciones de violencia intrafamiliar y las demás que establezca la ley; el ICBF les dicta la línea técnica. El artículo 84 ordena que todos los municipios cuenten al menos con una Comisaría y que su creación, composición y organización corresponda a los concejos municipales. En los municipios de mediana y mayor densidad, la Comisaría tiene como mínimo un abogado, que asume como comisario, un psicólogo, un trabajador social, un médico y un secretario, con apoyo permanente de la Policía. Donde no sea posible ese equipo, la apoyan profesores y psicopedagogos de los colegios, médicos y enfermeras del hospital y funcionarios del ICBF. El artículo 85 exige al comisario las mismas calidades que al defensor de familia, y el artículo 86 enumera sus funciones, como recibir denuncias y tomar medidas de protección en casos de violencia intrafamiliar.",
    "puntos": [
        "Misión: prevenir, garantizar, restablecer y reparar derechos de la familia afectados por violencia intrafamiliar.",
        "Las crean, componen y organizan los concejos municipales; todo municipio tiene al menos una.",
        "Equipo mínimo (municipios medianos y grandes): abogado-comisario, psicólogo, trabajador social, médico y secretario.",
        "El comisario requiere las mismas calidades que el defensor de familia."
    ],
    "citas": [
        {"doc": L1098, "texto": T83, "ubicacion": U83},
        {"doc": L1098, "texto": T84a, "ubicacion": U84},
        {"doc": L1098, "texto": T84b, "ubicacion": U84},
        {"doc": L1098, "texto": T85, "ubicacion": U85}
    ]
}

item("conocimiento", "K131", "F66", "NOR-DERECHOS", 1, "Equipo mínimo de las Comisarías de Familia",
     "Según el artículo 84 de la Ley 1098 de 2006, en los municipios de mediana y mayor densidad la Comisaría de Familia está conformada como mínimo por",
     [("A", "un abogado que asume como comisario, un psicólogo, un trabajador social, un médico y un secretario.",
       "Es correcta. El artículo 84 dispone que las Comisarías estarán conformadas como mínimo por un abogado, quien asumirá la función de comisario, un psicólogo, un trabajador social, un médico y un secretario, en los municipios de mediana y mayor densidad de población."),
      ("B", "un psicólogo que asume como comisario, un trabajador social, un nutricionista y un agente de policía.",
       "Es incorrecta. Mezcla elementos de otras normas: el nutricionista integra los equipos de las Defensorías de Familia y la Policía apoya a la Comisaría sin integrarla. Según el artículo 84, quien asume como comisario es un abogado."),
      ("C", "un abogado que asume como comisario, un docente, un orientador escolar, un médico y un secretario.",
       "Es incorrecta. Docentes y psicopedagogos aparecen en el artículo 84 solo como apoyo cuando no es posible garantizar el equipo. El equipo mínimo que fija la norma incluye un psicólogo y un trabajador social, no un docente ni un orientador.")],
     "A",
     "El artículo 84 de la Ley 1098 de 2006 fija la conformación mínima de las Comisarías de Familia en los municipios de mediana y mayor densidad de población: un abogado, que asume la función de comisario, un psicólogo, un trabajador social, un médico y un secretario, con el apoyo permanente de la Policía Nacional. En los municipios donde no sea posible garantizar ese equipo, la Comisaría se apoya en profesionales que trabajan con la infancia y la familia, como profesores y psicopedagogos de los colegios. No confunda este equipo con el de las Defensorías de Familia, que incluye un nutricionista. En la CNSC, compare los equipos de cada autoridad y quién la dirige.",
     U84, "Comisaría (municipios medianos y grandes): abogado-comisario, psicólogo, trabajador social, médico y secretario.",
     [(L1098, T84b, U84)])

item("conocimiento", "K132", "F66", "NOR-DERECHOS", 2, "Creación de las Comisarías de Familia y calidades del comisario",
     "Según los artículos 84 y 85 de la Ley 1098 de 2006, sobre las Comisarías de Familia es cierto que",
     [("A", "las crea el ICBF en cada municipio, y el comisario debe reunir las calidades que fije cada concejo.",
       "Es incorrecta. Invierte los papeles. El ICBF dicta la línea técnica a las Comisarías, pero el artículo 84 asigna su creación a los concejos municipales; y el artículo 85 exige al comisario las mismas calidades que al defensor de familia."),
      ("B", "las crean los concejos municipales, y el comisario reúne las mismas calidades del defensor de familia.",
       "Es correcta. El artículo 84 dispone que la creación, composición y organización de las Comisarías corresponde a los concejos municipales, y el artículo 85 establece que para ser comisario se requieren las mismas calidades que para ser defensor de familia."),
      ("C", "las crean los concejos municipales, y el comisario puede ser cualquier profesional del área social.",
       "Es incorrecta. Acierta en la primera parte, pues el artículo 84 asigna la creación a los concejos municipales, pero falla en la segunda: el artículo 85 exige al comisario las mismas calidades que al defensor de familia, no cualquier profesión social.")],
     "B",
     "El artículo 84 de la Ley 1098 de 2006 ordena que todos los municipios cuenten al menos con una Comisaría de Familia, según la densidad de población y las necesidades del servicio, y que su creación, composición y organización corresponda a los concejos municipales. El artículo 85 dispone que para ser comisario de familia se requieren las mismas calidades que para ser defensor de familia; por eso, quien asume como comisario es un abogado. El ICBF, como coordinador del Sistema Nacional de Bienestar Familiar, dicta la línea técnica a las Comisarías, pero no las crea. En la CNSC, cuando una opción tenga dos partes, verifique que ambas coincidan con la norma.",
     U85, "Comisarías: las crean los concejos municipales; el comisario tiene las calidades del defensor de familia.",
     [(L1098, T84a, U84), (L1098, T85, U85)])

# ---------------- L202 · Ley 115 de 1994, arts. 152 a 156 ----------------
U152 = "Ley 115 de 1994, art. 152"; U153 = "Ley 115 de 1994, art. 153"; U154 = "Ley 115 de 1994, art. 154"
U155 = "Ley 115 de 1994, art. 155"; U156 = "Ley 115 de 1994, art. 156"
T152 = "En los municipios donde no exista secretaría de educación municipal, estas funciones serán ejercidas por el alcalde, asesorado por el Director del Núcleo respectivo."
T153 = "Administrar la educación en los municipios es organizar, ejecutar, vigilar y evaluar el servicio educativo; nombrar, remover, trasladar, sancionar, estimular, dar licencias y permisos a los docentes, directivos docentes y personal administrativo;"
T154a = "El Núcleo de Desarrollo Educativo es la unidad operativa del servicio educativo y está integrado por las instituciones y programas de educación formal, no formal e informal,"
T154b = "Los núcleos de desarrollo educativo de distintos municipios podrán integrarse para una mejor coordinación y racionalización de procesos y recursos."
T155 = "Créase la Junta Nacional de Educación, JUNE, que funcionará como órgano científico, con el carácter de consultor permanente del Ministerio de Educación Nacional, para la planeación y diseño de las políticas educativas del Estado."
T156 = "El Ministro de Educación Nacional, quien la preside;"

caso("C710", "Un municipio sin secretaría",
     "En un municipio de Casanare que no tiene secretaría de educación municipal, la docente de Tecnología de la única institución oficial quiere presentar un proyecto de aula digital ante la autoridad municipal que ejerce las funciones educativas. Un compañero le dice que debe radicarlo ante el concejo municipal, que «hace las veces de secretaría»; otra docente cree que debe entregarlo al rector, porque en ese municipio él asume esas funciones.")
item("caso", "Q836", "C710", "NOR-SERV", 2, "Funciones educativas en municipios sin secretaría de educación",
     "Según el artículo 152 de la Ley 115 de 1994, en los municipios donde no existe secretaría de educación municipal, sus funciones las ejerce",
     [("A", "el rector de la institución oficial más grande, asesorado por el consejo directivo del colegio.",
       "Es incorrecta. Es la idea de la segunda docente. El rector dirige su institución, pero el artículo 152 no le traslada las funciones de la secretaría municipal; dispone que en esos municipios las ejerce el alcalde, asesorado por el Director del Núcleo."),
      ("B", "el concejo municipal en pleno, asesorado por la junta municipal de educación del respectivo municipio.",
       "Es incorrecta. Es la idea del compañero. El concejo regula la educación dentro de su jurisdicción, pero el artículo 152 asigna las funciones de la secretaría inexistente al alcalde, con la asesoría del Director del Núcleo, no al concejo."),
      ("C", "el alcalde del municipio, asesorado por el Director del Núcleo de desarrollo educativo respectivo.",
       "Es correcta. El artículo 152 dispone que en los municipios donde no exista secretaría de educación municipal, estas funciones serán ejercidas por el alcalde, asesorado por el Director del Núcleo respectivo; ante él debe presentarse el proyecto.")],
     "C",
     "El artículo 152 de la Ley 115 de 1994 dispone que las secretarías de educación municipales ejercen las funciones necesarias para cumplir las competencias que les atribuyen la Ley 60 de 1993, la Ley 115 y las que les delegue el departamento. Para los municipios donde no exista secretaría de educación municipal, la norma prevé que esas funciones sean ejercidas por el alcalde, asesorado por el Director del Núcleo respectivo. Por eso, la docente debe dirigirse al alcalde. El concejo regula la educación, según el artículo 150, pero no reemplaza a la secretaría, y el rector dirige solo su institución. En la CNSC, ubique a quién asigna la ley una función cuando falta la entidad habitual.",
     U152, "Municipio sin secretaría de educación: las funciones las ejerce el alcalde, asesorado por el Director del Núcleo.",
     [(L115, T152, U152)])

caso("C711", "¿Quién da el traslado?",
     "Una docente de Tecnología nombrada en una institución oficial de Yopal quiere solicitar un traslado a otra sede y, más adelante, una licencia. En la sala de profesores, un colega asegura que esas decisiones las toma el consejo directivo del colegio; otro dice que corresponden al núcleo de desarrollo educativo, «que es la unidad operativa». Ella decide revisar qué incluye la administración municipal de la educación según la Ley General de Educación.")
item("caso", "Q837", "C711", "NOR-SERV", 3, "Alcance de la administración municipal de la educación",
     "Según el artículo 153 de la Ley 115 de 1994, trasladar a los docentes y darles licencias y permisos",
     [("A", "forma parte de administrar la educación en el municipio, junto con nombrar, remover y sancionar.",
       "Es correcta. El artículo 153 define administrar la educación en los municipios como organizar, ejecutar, vigilar y evaluar el servicio, y nombrar, remover, trasladar, sancionar, estimular, dar licencias y permisos a docentes, directivos y personal administrativo."),
      ("B", "es una función del consejo directivo, porque toma las decisiones que afectan el funcionamiento del colegio.",
       "Es incorrecta. Es la postura del primer colega. El consejo directivo toma decisiones institucionales que no sean competencia de otra autoridad, y el artículo 153 ubica el traslado y las licencias de los docentes en la administración municipal de la educación."),
      ("C", "es una función del núcleo de desarrollo educativo, porque es la unidad operativa del servicio educativo.",
       "Es incorrecta. Es una verdad a medias: el artículo 154 sí define el núcleo como unidad operativa, pero lo relaciona con la planificación, la investigación y el desarrollo pedagógico. Trasladar y dar licencias forma parte de la administración municipal, según el artículo 153.")],
     "A",
     "El artículo 153 de la Ley 115 de 1994 define qué es administrar la educación en los municipios: organizar, ejecutar, vigilar y evaluar el servicio educativo; nombrar, remover, trasladar, sancionar, estimular, dar licencias y permisos a los docentes, directivos docentes y personal administrativo; y orientar, asesorar y dirigir la educación en el municipio, de acuerdo con la Ley 115, el Estatuto Docente y la Ley 60 de 1993. Por eso, el traslado y la licencia que pide la docente no los decide el consejo directivo ni el núcleo de desarrollo educativo. Los dos distractores mencionan instancias reales con otras funciones. En la CNSC, separe la administración del personal de las decisiones institucionales y pedagógicas.",
     U153, "Administrar la educación municipal incluye nombrar, trasladar, sancionar y dar licencias y permisos a docentes.",
     [(L115, T153, U153), (L115, T154a, U154)])

caso("C712", "Un laboratorio para dos municipios",
     "Los núcleos de desarrollo educativo de dos municipios vecinos de Casanare quieren integrarse para compartir un laboratorio móvil de robótica y coordinar la formación de los docentes de Tecnología. En una reunión, un funcionario sostiene que eso no es posible, porque cada núcleo pertenece exclusivamente a un municipio; otro afirma que solo podrían hacerlo si el Ministerio fusiona los dos municipios. La docente de Tecnología consulta la Ley General de Educación.")
item("caso", "Q838", "C712", "NOR-SERV", 2, "Integración de núcleos de desarrollo educativo",
     "Según el artículo 154 de la Ley 115 de 1994, frente a la propuesta de integrar los dos núcleos",
     [("A", "no procede, porque cada núcleo es la unidad operativa de un único municipio y no puede integrarse.",
       "Es incorrecta. Es la postura del primer funcionario. El artículo 154 sí define el núcleo como unidad operativa del servicio educativo, pero a renglón seguido permite que núcleos de distintos municipios se integren para coordinar y racionalizar recursos."),
      ("B", "procede, porque núcleos de distintos municipios pueden integrarse para coordinar procesos y recursos.",
       "Es correcta. El artículo 154 dispone que los núcleos de desarrollo educativo de distintos municipios podrán integrarse para una mejor coordinación y racionalización de procesos y recursos, como compartir el laboratorio y coordinar la formación docente."),
      ("C", "procede solo si el Ministerio de Educación fusiona antes los municipios en una sola entidad territorial.",
       "Es incorrecta. Es la idea del segundo funcionario. El artículo 154 no condiciona la integración de los núcleos a una fusión de municipios; la permite directamente cuando busca una mejor coordinación y racionalización de procesos y recursos.")],
     "B",
     "El artículo 154 de la Ley 115 de 1994 define el Núcleo de Desarrollo Educativo como la unidad operativa del servicio educativo, integrado por las instituciones y programas de educación formal, no formal e informal, en lo relacionado con la planificación y administración del proceso, la investigación, la integración comunitaria, la identidad cultural y el desarrollo pedagógico. Además, dispone que los núcleos de distintos municipios podrán integrarse para una mejor coordinación y racionalización de procesos y recursos. La propuesta de compartir un laboratorio de robótica y coordinar la formación docente encaja en esa finalidad. En la CNSC, lea la norma completa: un segundo inciso puede ampliar lo que el primero parece limitar.",
     U154, "Núcleos de desarrollo educativo de distintos municipios pueden integrarse para coordinar procesos y recursos.",
     [(L115, T154b, U154), (L115, T154a, U154)])

caso("C713", "La infografía de la JUNE",
     "En 11.°, los estudiantes elaboran con una herramienta de diseño digital infografías sobre los órganos del sector educativo. El equipo que trabaja la Junta Nacional de Educación (JUNE) presenta un borrador que dice: «La JUNE ejecuta la política educativa y la preside el Presidente de la República». Otro equipo corrige: «Es un órgano consultor del Congreso y la preside un investigador». La docente de Tecnología les pide verificar en la Ley 115 de 1994 antes de publicar.")
item("caso", "Q839", "C713", "NOR-SERV", 3, "Naturaleza y presidencia de la Junta Nacional de Educación",
     "Según los artículos 155 y 156 de la Ley 115 de 1994, la Junta Nacional de Educación, JUNE,",
     [("A", "es un órgano ejecutor de la política educativa del Estado, y la preside el Presidente de la República.",
       "Es incorrecta. Es el borrador del primer equipo. El artículo 155 no le asigna la ejecución de la política, sino el carácter de consultor permanente para su planeación y diseño; y el artículo 156 indica que la preside el Ministro de Educación Nacional."),
      ("B", "es un órgano científico consultor del Congreso, y la preside uno de los investigadores que la integran.",
       "Es incorrecta. Es la corrección del segundo equipo. El artículo 155 dispone que la JUNE es consultora permanente del Ministerio de Educación Nacional, no del Congreso, y el artículo 156 señala que la preside el Ministro, no un investigador."),
      ("C", "es un órgano científico consultor permanente del Ministerio de Educación, y la preside el Ministro.",
       "Es correcta. El artículo 155 crea la JUNE como órgano científico, con el carácter de consultor permanente del Ministerio de Educación Nacional para la planeación y diseño de las políticas educativas, y el artículo 156 dispone que la preside el Ministro de Educación.")],
     "C",
     "El artículo 155 de la Ley 115 de 1994 crea la Junta Nacional de Educación, JUNE, que funciona como órgano científico, con el carácter de consultor permanente del Ministerio de Educación Nacional, para la planeación y diseño de las políticas educativas del Estado. El artículo 156 fija su integración: el Ministro de Educación Nacional, quien la preside; delegados de las entidades territoriales; dos investigadores en el campo educativo y un representante de las instituciones de investigación educativa. Por eso, la JUNE asesora y no ejecuta, y su presidente es el Ministro. Los dos borradores fallan en ambas partes. En la CNSC, verifique a la vez la naturaleza de un órgano y quién lo preside.",
     U155, "JUNE: órgano científico consultor permanente del Ministerio de Educación; la preside el Ministro.",
     [(L115, T155, U155), (L115, T156, U156)])

# ---------------- L203 · Ley 1098 de 2006, arts. 87 a 89 ----------------
U87 = "Ley 1098 de 2006, art. 87"; U88 = "Ley 1098 de 2006, art. 88"; U89 = "Ley 1098 de 2006, art. 89"
T87 = "Los horarios de atención de las defensorías de familia y comisarías de Familia serán permanentes y continuos, a fin de asegurar a los niños, las niñas y los adolescentes la protección"
T88 = "Tendrá como cuerpo especializado a la Policía de Infancia y Adolescencia que remplazará a la Policía de Menores."
T89_6 = "Adelantar labores de vigilancia a fin de prevenir, controlar e impedir la entrada de menores de catorce (14) años a las salas de juegos electrónicos."
T89_3 = "Adelantar labores de vigilancia y control en los lugares de recreación y deporte y demás espacios públicos en donde habitualmente concurran niños, niñas y adolescentes y a la entrada de los establecimientos educativos de su jurisdicción."
T89_10 = "Brindar apoyo a las autoridades judiciales, los Defensores y Comisarios de Familia, Personeros Municipales e Inspectores de Policía en las acciones de policía y protección de los niños, las niñas y los adolescentes y de su familia, y trasladarlos cuando sea procedente, a los hogares de paso o a los lugares en donde se desarrollen los programas de atención especializada de acuerdo con la orden emitida por estas autoridades."
T89_10b = "Es obligación de los centros de atención especializada recibir a los niños, las niñas o los adolescentes que sean conducidos por la Policía."

caso("C714", "Un viernes en la noche",
     "Un viernes a las 7:00 p. m., durante la feria tecnológica nocturna de una institución oficial de Yopal, una estudiante de 9.° le revela a la docente de Tecnología una situación grave de vulneración de sus derechos que requiere protección inmediata. La rectora decide comunicarse con la autoridad competente. Un docente opina que la Comisaría de Familia está cerrada hasta el lunes y que fuera del horario laboral solo puede llamarse a la Policía; otra cree que cada concejo municipal fija el horario que quiera.")
item("caso", "Q840", "C714", "NOR-DERECHOS", 2, "Atención permanente de defensorías y comisarías de familia",
     "Según el artículo 87 de la Ley 1098 de 2006, los horarios de atención de las defensorías y comisarías de familia",
     [("A", "son los de la jornada laboral ordinaria, y fuera de ella la atención le corresponde solo a la Policía.",
       "Es incorrecta. Es la opinión del primer docente. El artículo 87 no limita la atención a la jornada ordinaria: dispone que los horarios de las defensorías y comisarías de familia serán permanentes y continuos para asegurar la protección de los niños."),
      ("B", "son permanentes y continuos, para asegurar a los niños la protección y el restablecimiento de sus derechos.",
       "Es correcta. El artículo 87 dispone que los horarios de atención de las defensorías de familia y comisarías de familia serán permanentes y continuos, a fin de asegurar a los niños, niñas y adolescentes la protección y el restablecimiento de sus derechos."),
      ("C", "son los que fije cada concejo municipal según la densidad de población y las necesidades del servicio.",
       "Es incorrecta. Mezcla el artículo 84, que vincula el número de Comisarías a la densidad de población y a las necesidades del servicio, con el horario. El artículo 87 no deja el horario a cada concejo: ordena que sea permanente y continuo.")],
     "B",
     "El artículo 87 de la Ley 1098 de 2006 establece la atención permanente: los horarios de atención de las defensorías de familia y comisarías de familia serán permanentes y continuos, a fin de asegurar a los niños, niñas y adolescentes la protección y el restablecimiento de sus derechos, y el Estado debe desarrollar los mecanismos necesarios para cumplirlo. Por eso, la rectora no tiene que esperar al lunes para comunicarse con la autoridad de familia. La Policía de Infancia y Adolescencia también apoya la protección, pero eso no cierra la atención de las autoridades de familia. En la CNSC, cuando un caso plantee urgencia fuera del horario escolar, recuerde que la protección no se aplaza.",
     U87, "Defensorías y comisarías de familia: horarios de atención permanentes y continuos.",
     [(L1098, T87, U87)])

caso("C715", "La sala de juegos de la esquina",
     "Frente a una institución oficial de Yopal abrió una sala de juegos electrónicos. La docente de Tecnología nota que varios estudiantes de 6.°, de 11 y 12 años, y otros de 10.°, de 15 y 16 años, pasan allí la jornada contraria. La rectora pide apoyo a la Policía de Infancia y Adolescencia y, en el consejo académico, se discute a cuáles de esos estudiantes se refiere específicamente la función policial de impedir la entrada a esas salas.")
item("caso", "Q841", "C715", "NOR-DERECHOS", 3, "Vigilancia policial del ingreso a salas de juegos electrónicos",
     "Según el numeral 6 del artículo 89 de la Ley 1098 de 2006, la vigilancia para impedir la entrada a salas de juegos electrónicos se refiere",
     [("A", "a los estudiantes de 6.° y también a los de 10.°, porque la norma protege a todos los menores de dieciocho años.",
       "Es incorrecta. Es cierto que la ley protege a todos los adolescentes, pero el numeral 6 del artículo 89 fija una edad concreta para esta función: impedir la entrada de menores de catorce años a las salas de juegos electrónicos."),
      ("B", "a los estudiantes de 6.°, de 11 y 12 años, porque la norma busca impedir la entrada de los menores de catorce años.",
       "Es correcta. El numeral 6 del artículo 89 asigna a la Policía adelantar labores de vigilancia para prevenir, controlar e impedir la entrada de menores de catorce años a las salas de juegos electrónicos; en el caso, eso comprende a los estudiantes de 11 y 12 años."),
      ("C", "a ninguno de ellos, porque la norma solo restringe la entrada a lugares de consumo de alcohol y cigarrillo.",
       "Es incorrecta. Confunde dos numerales: el numeral 4 se refiere a lugares de diversión destinados al consumo de bebidas alcohólicas y cigarrillos, pero el numeral 6 trata expresamente de las salas de juegos electrónicos y de los menores de catorce años.")],
     "B",
     "El artículo 89 de la Ley 1098 de 2006 enumera las funciones de la Policía Nacional, y en especial de la Policía de Infancia y Adolescencia, para garantizar los derechos de los niños, niñas y adolescentes. El numeral 6 le asigna adelantar labores de vigilancia a fin de prevenir, controlar e impedir la entrada de menores de catorce años a las salas de juegos electrónicos. Por eso, en el caso, esa función se refiere a los estudiantes de 6.°, de 11 y 12 años. Otros numerales regulan lugares distintos, como los de consumo de alcohol y cigarrillo. Desde Tecnología, el tema puede trabajarse como uso responsable del tiempo y de los videojuegos. En la CNSC, fíjese en las edades exactas que fija la norma.",
     U89, "Salas de juegos electrónicos: la Policía vigila para impedir la entrada de menores de catorce años.",
     [(L1098, T89_6, U89), (L1098, T88, U88)])

caso("C716", "Vendedores a la salida",
     "A la entrada de una institución oficial de Yopal se han ubicado personas que ofrecen a los estudiantes cigarrillos electrónicos y apuestas en línea desde el celular. El comité escolar de convivencia propone solicitar a la Policía de Infancia y Adolescencia vigilancia en ese punto. Un docente sostiene que la entrada del colegio solo puede vigilarla el personal de la institución; la docente de Tecnología revisa las funciones que el Código de la Infancia y la Adolescencia asigna a la Policía.")
item("caso", "Q842", "C716", "NOR-DERECHOS", 1, "Vigilancia policial a la entrada de los establecimientos educativos",
     "Según el numeral 3 del artículo 89 de la Ley 1098 de 2006, entre las funciones de la Policía está",
     [("A", "vigilar el interior de las aulas y los descansos cuando el comité escolar de convivencia lo solicite por escrito.",
       "Es incorrecta. El numeral 3 del artículo 89 no se refiere al interior de las aulas ni lo condiciona a una solicitud escrita del comité; señala la vigilancia en espacios públicos donde concurren niños y a la entrada de los establecimientos educativos."),
      ("B", "apoyar al personal del colegio en la vigilancia de la entrada solo durante los eventos institucionales.",
       "Es incorrecta. Es una verdad a medias: la Policía sí apoya, pero el numeral 3 del artículo 89 no limita su función a los eventos institucionales; le asigna labores de vigilancia y control a la entrada de los establecimientos educativos de su jurisdicción."),
      ("C", "adelantar labores de vigilancia y control a la entrada de los establecimientos educativos de su jurisdicción.",
       "Es correcta. El numeral 3 del artículo 89 asigna a la Policía adelantar labores de vigilancia y control en los espacios públicos donde habitualmente concurran niños, niñas y adolescentes y a la entrada de los establecimientos educativos de su jurisdicción.")],
     "C",
     "El artículo 89 de la Ley 1098 de 2006 enumera las funciones de la Policía Nacional, y en especial de la Policía de Infancia y Adolescencia, para garantizar los derechos de los niños, niñas y adolescentes. El numeral 3 le asigna adelantar labores de vigilancia y control en los lugares de recreación y deporte y demás espacios públicos donde habitualmente concurran niños, niñas y adolescentes, y a la entrada de los establecimientos educativos de su jurisdicción. Por eso, la solicitud del comité escolar de convivencia tiene respaldo legal; no se trata de reemplazar al personal del colegio, sino de una función propia de la Policía. En la CNSC, recuerde que la entrada del colegio es un espacio de protección corresponsable.",
     U89, "La Policía vigila y controla la entrada de los establecimientos educativos de su jurisdicción.",
     [(L1098, T89_3, U89)])

caso("C717", "El traslado al hogar de paso",
     "En una institución oficial de Yopal, la defensora de familia que atiende el caso de un estudiante de 7.° ordena su ubicación inmediata en un hogar de paso mientras avanza el proceso de restablecimiento de derechos. Es mediodía y el niño está en clase de Tecnología. El rector propone llevarlo él mismo en su carro, porque el niño «está bajo responsabilidad del colegio», y la coordinadora teme que el hogar de paso no lo reciba si llega acompañado de policías.")
item("caso", "Q843", "C717", "NOR-DERECHOS", 3, "Apoyo de la Policía en el traslado ordenado por autoridades de familia",
     "Según el numeral 10 del artículo 89 de la Ley 1098 de 2006, frente a la orden de la defensora",
     [("A", "el rector traslada al niño al hogar de paso, y la Policía interviene solo si la familia se opone al traslado.",
       "Es incorrecta. Es la propuesta del rector. El numeral 10 del artículo 89 asigna a la Policía apoyar a los defensores de familia y trasladar a los niños, cuando sea procedente, a los hogares de paso de acuerdo con la orden de estas autoridades."),
      ("B", "la Policía traslada al niño según la orden de la defensora, y el centro que lo acoge está obligado a recibirlo.",
       "Es correcta. El numeral 10 asigna a la Policía apoyar a los defensores de familia y trasladar a los niños a los hogares de paso de acuerdo con la orden emitida, y agrega que los centros de atención especializada tienen la obligación de recibir a quienes conduzca la Policía."),
      ("C", "la Policía traslada al niño según la orden de la defensora, pero el centro que lo acoge puede decidir si lo recibe.",
       "Es incorrecta. Acierta en que el traslado lo apoya la Policía según la orden de la defensora, pero falla en la segunda parte: el numeral 10 establece que es obligación de los centros de atención especializada recibir a los niños conducidos por la Policía.")],
     "B",
     "El numeral 10 del artículo 89 de la Ley 1098 de 2006 asigna a la Policía Nacional brindar apoyo a las autoridades judiciales, los defensores y comisarios de familia, los personeros municipales y los inspectores de policía en las acciones de protección, y trasladar a los niños, niñas y adolescentes, cuando sea procedente, a los hogares de paso o a los lugares de atención especializada de acuerdo con la orden emitida por estas autoridades. La misma norma agrega que es obligación de los centros de atención especializada recibir a los niños conducidos por la Policía. El colegio colabora, pero no reemplaza esa función. En la CNSC, revise las dos partes de la opción: quién traslada y si el centro debe recibir.",
     U89, "Traslado a hogar de paso: lo hace la Policía según la orden de la autoridad; el centro está obligado a recibir.",
     [(L1098, T89_10, U89), (L1098, T89_10b, U89)])

# ---------------- DIS-COMP · Guía 30 (TIC para el aprendizaje, por grupos de grados) ----------------
U_G30_67A = "Guía 30 MEN (2008), Sexto a Séptimo, Apropiación y uso de la tecnología"
U_G30_89A = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología"
U_G30_1011A = "Guía 30 MEN (2008), Décimo a Undécimo, Apropiación y uso de la tecnología"
T_G30_67tic = "Utilizo las tecnologías de la información y la comunicación, para apoyar mis procesos de aprendizaje y actividades personales (recolectar, seleccionar, organizar y procesar información)."
T_G30_89tic = "Utilizo responsable y autónomamente las Tecnologías de la Información y la Comunicación (TIC) para aprender, investigar y comunicarme con otros en el mundo."
T_G30_1011inf = "Utilizo adecuadamente herramientas informáticas de uso común para la búsqueda y procesamiento de la información y la comunicación de ideas."

caso("C718", "La encuesta del tiempo en pantalla",
     "En 7.° de una institución oficial de Yopal, los estudiantes aplican a sus compañeros una encuesta sobre cuántas horas pasan frente a pantallas. Con la orientación de la docente de Tecnología, recogen las respuestas en un formulario en línea, seleccionan las válidas, las organizan en una hoja de cálculo y las procesan con fórmulas para apoyar su proyecto de aula. No se pide comunicarse con personas de otros países ni presentar ideas a públicos externos. La docente debe ubicar el desempeño en el plan de área.")
item("caso", "Q844", "C718", "DIS-COMP", 3, "Ubicar el desempeño de uso de TIC para el aprendizaje según el grupo de grados",
     "Según la Guía 30, el desempeño de Apropiación y uso que corresponde a la actividad, en el grupo de grados del caso, es",
     [("A", "usar responsable y autónomamente las TIC para aprender, investigar y comunicarse con otros, de 8.° a 9.°",
       "Es incorrecta. Es un desempeño cercano de Apropiación y uso, pero la Guía 30 lo prevé para 8.° y 9.° y agrega la comunicación con otros en el mundo. El caso ocurre en 7.° y aclara que no se pide comunicarse con personas de otros países."),
      ("B", "usar herramientas informáticas de uso común para procesar información y comunicar ideas, de 10.° a 11.°",
       "Es incorrecta. Es un desempeño de Apropiación y uso para 10.° y 11.°, que añade la comunicación de ideas. Aunque la actividad usa una hoja de cálculo, ocurre en 7.° y no incluye presentar ideas a públicos externos, de modo que no corresponde a ese grupo."),
      ("C", "usar las TIC para apoyar el aprendizaje al recolectar, organizar y procesar información, de 6.° a 7.°",
       "Es correcta. Para 6.° y 7.°, la Guía 30 incluye en Apropiación y uso el desempeño de utilizar las TIC para apoyar los procesos de aprendizaje y actividades personales (recolectar, seleccionar, organizar y procesar información), que es lo que hacen con la encuesta.")],
     "C",
     "La Guía 30 gradúa el uso de las TIC en el componente de Apropiación y uso de la tecnología. En 6.° y 7.° aparece «Utilizo las tecnologías de la información y la comunicación, para apoyar mis procesos de aprendizaje y actividades personales (recolectar, seleccionar, organizar y procesar información)». En 8.° y 9.°, «Utilizo responsable y autónomamente las TIC para aprender, investigar y comunicarme con otros en el mundo». En 10.° y 11.°, «Utilizo adecuadamente herramientas informáticas de uso común para la búsqueda y procesamiento de la información y la comunicación de ideas». La actividad ocurre en 7.° y sus verbos son recolectar, seleccionar, organizar y procesar. En la CNSC, combine el grado del caso con los verbos del desempeño.",
     U_G30_67A, "Usar TIC para recolectar, seleccionar, organizar y procesar información: Apropiación y uso, 6.° y 7.°",
     [(G30, T_G30_67tic, U_G30_67A), (G30, T_G30_89tic, U_G30_89A), (G30, T_G30_1011inf, U_G30_1011A)])

# ---------------- DIS-DIDAC · Orientaciones Curriculares, 4.4.4 Aula invertida ----------------
U_OC_AI = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.4.4 Aula invertida"
T_OC_ai3 = "después de la enseñanza directa se utilizan documentos adicionales y se profundiza en la aplicación de conceptos, se resuelven tareas, talleres, etc., prácticas en que se evidencia el aprendizaje"
T_OC_ai1 = "antes de la enseñanza directa se plantean las intencionalidades, recursos y actividades que son objeto de estudio por parte de las y los estudiantes en espacios de trabajo autónomo como la casa"
T_OC_ai2 = "durante la enseñanza directa, en clase, se establece un tiempo para resolver dudas, se revisan y aseguran conceptos, se complementan actividades colaborativas"

caso("C719", "Circuitos en serie y en paralelo",
     "En 8.° de una institución oficial de Yopal, la docente de Tecnología aplica el aula invertida para enseñar circuitos en serie y en paralelo. Los estudiantes ya vieron en casa un video corto con una guía de preguntas, y en la clase anterior la docente resolvió dudas y aseguró los conceptos. Hoy, en el tiempo de clase, entrega documentos adicionales y un taller en el que deben aplicar los conceptos para calcular y armar dos circuitos, mientras ella y los estudiantes verifican lo aprendido.")
item("caso", "Q845", "C719", "DIS-DIDAC", 2, "Momentos de la estrategia de aula invertida",
     "Según las Orientaciones Curriculares de Tecnología e Informática, la actividad de hoy corresponde al momento",
     [("A", "antes de la enseñanza directa, en el que se plantean recursos y actividades para el trabajo autónomo.",
       "Es incorrecta. Ese momento ya ocurrió, cuando los estudiantes vieron el video con la guía en casa. Según las Orientaciones, antes de la enseñanza directa se plantean intencionalidades, recursos y actividades en espacios de trabajo autónomo como la casa."),
      ("B", "durante la enseñanza directa, en el que se resuelven dudas y se revisan y aseguran los conceptos.",
       "Es incorrecta. Es lo que hizo la docente en la clase anterior. Según las Orientaciones, durante la enseñanza directa se resuelven dudas, se revisan y aseguran conceptos y se complementan actividades colaborativas, pero hoy se trata de aplicar con un taller."),
      ("C", "después de la enseñanza directa, en el que se profundiza en la aplicación de conceptos con talleres.",
       "Es correcta. Según las Orientaciones, después de la enseñanza directa se utilizan documentos adicionales, se profundiza en la aplicación de conceptos y se resuelven tareas y talleres en que se evidencia el aprendizaje, que es lo que ocurre hoy en la clase.")],
     "C",
     "Las Orientaciones Curriculares de Tecnología e Informática (2022) describen el aula invertida en tres momentos. Antes de la enseñanza directa se plantean intencionalidades, recursos y actividades para el trabajo autónomo, por ejemplo en casa. Durante la enseñanza directa, en clase, se resuelven dudas, se revisan y aseguran conceptos y se complementan actividades colaborativas. Después de la enseñanza directa se usan documentos adicionales, se profundiza en la aplicación de conceptos y se resuelven tareas y talleres que evidencian el aprendizaje, generalmente en el tiempo de clase, para que estudiante y docente verifiquen lo aprendido. El caso describe ya los dos primeros momentos y hoy corresponde el tercero. En la CNSC, ordene la secuencia que narra el caso antes de responder.",
     U_OC_AI, "Aula invertida: antes (trabajo autónomo), durante (dudas y conceptos), después (aplicación con talleres).",
     [(OC, T_OC_ai3, U_OC_AI), (OC, T_OC_ai1, U_OC_AI), (OC, T_OC_ai2, U_OC_AI)])

# ---------------- NOR-SIST · Decreto 1965 de 2013, arts. 36 a 38 ----------------
U38 = "Decreto 1965 de 2013, art. 38"; U36 = "Decreto 1965 de 2013, art. 36"; U37 = "Decreto 1965 de 2013, art. 37"
T38 = "Se consideran acciones de atención aquellas que permitan asistir a los miembros de la comunidad educativa frente a las situaciones que afectan la convivencia escolar y el ejercicio de los Derechos Humanos, sexuales y reproductivos, mediante la implementación y aplicación de los protocolos internos de los establecimientos educativos"
T36 = "Se consideran acciones de promoción las políticas institucionales que se concentran en el fomento de la convivencia y en el mejoramiento del clima escolar"
T37 = "Se consideran acciones de prevención las que buscan intervenir oportunamente en los comportamientos que podrían afectar la realización efectiva de los Derechos Humanos, sexuales y reproductivos en el contexto escolar"

caso("C720", "Los memes del grupo de 9.°",
     "En una institución oficial de Yopal, una estudiante de 9.° muestra a la docente de Tecnología que en el chat del curso circulan memes ofensivos sobre ella desde hace una semana. La docente aplica el protocolo interno del establecimiento para esa situación: escucha a la estudiante, informa a las familias y deja constancia, y el comité escolar de convivencia evalúa si debe activar los protocolos de otras entidades del Sistema. En la reunión del comité, un docente dice que esas acciones son de prevención y otro, que son de promoción.")
item("caso", "Q846", "C720", "NOR-SIST", 3, "Componentes de la Ruta de Atención Integral: acciones de atención",
     "Según el Decreto 1965 de 2013, las acciones que se adelantan en el caso corresponden al componente de",
     [("A", "atención, porque asisten a la comunidad frente a una situación que ya ocurrió, aplicando los protocolos internos.",
       "Es correcta. El artículo 38 del Decreto 1965 considera acciones de atención las que permiten asistir a los miembros de la comunidad educativa frente a situaciones que afectan la convivencia, mediante los protocolos internos y, si es necesario, los de otras entidades."),
      ("B", "prevención, porque intervienen a tiempo en comportamientos que podrían afectar la convivencia en el curso.",
       "Es incorrecta. Es una verdad a medias: el artículo 37 define la prevención como intervenir oportunamente en comportamientos que podrían afectar los derechos. En el caso la situación ya ocurrió y se aplica el protocolo interno, lo que corresponde a la atención."),
      ("C", "promoción, porque fomentan la convivencia y el mejoramiento del clima escolar entre todos los estudiantes del curso.",
       "Es incorrecta. El artículo 36 define la promoción como políticas institucionales que se concentran en el fomento de la convivencia y el mejoramiento del clima escolar. Aplicar un protocolo ante una situación concreta corresponde al componente de atención.")],
     "A",
     "El Decreto 1965 de 2013 desarrolla los componentes de la Ruta de Atención Integral. El artículo 36 considera acciones de promoción las políticas institucionales que se concentran en el fomento de la convivencia y en el mejoramiento del clima escolar. El artículo 37 considera acciones de prevención las que buscan intervenir oportunamente en comportamientos que podrían afectar los derechos, para evitar que se vuelvan patrones. El artículo 38 considera acciones de atención las que permiten asistir a los miembros de la comunidad educativa frente a las situaciones que afectan la convivencia, mediante los protocolos internos y, cuando sea necesario, los de otras entidades del Sistema. En la CNSC, pregunte si la situación ya ocurrió: si ya ocurrió y se aplica un protocolo, es atención.",
     U38, "Atención: asistir a la comunidad ante situaciones que afectan la convivencia, aplicando los protocolos.",
     [(D1965, T38, U38), (D1965, T37, U37), (D1965, T36, U36)])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c not in casos_q]
lote = {"id": "2026-12-23", "fecha": "2026-12-23", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-23.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    cuar = {"id": "2026-12-23", "fecha": "2026-12-23", "casos": casos_q, "fichas": [], "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-23.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
