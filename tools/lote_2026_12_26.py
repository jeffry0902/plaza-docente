"""Lote 2026-12-26 (lecturas L209, L216, L221, L223, L224; ficha F70 sobre L224; DIS-FALLAS, DIS-COMP, NOR-SIST).

Lecturas omitidas por vigencia (no se escriben preguntas sobre ellas): L210 y L212 (Ley 1098, arts. 96-102, trámite
modificado por la Ley 1878 de 2018), L213 y L215 (Ley 115, arts. 175-185: situado fiscal, FER y fondo de servicios
docentes, sustituidos por la Ley 715 de 2001) y L214 (Ley 1098, arts. 103-107, modificados por la Ley 1878 de 2018).
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; L1620 = "ley_1620_2013"
G30 = "guia30_mineducacion_2008"; OC = "orientaciones_tecnologia_2022"

casos, items = [], []


def caso(cid, titulo, texto):
    casos.append({"id": cid, "titulo": titulo, "texto": texto})


def item(tipo, iid, ref, familia, dif, comp, enun, ops, clave, expl, fuente, consejo, citas):
    """ops: la primera opción es la correcta; se ubica en la letra 'clave'."""
    corr, *otras = ops
    orden = {"A": [corr] + otras, "B": [otras[0], corr, otras[1]], "C": otras + [corr]}[clave]
    it = {"tipo": tipo, "id": iid}
    it["caso" if tipo == "caso" else "ficha"] = ref
    it.update({"familia": familia, "dificultad": dif, "competencia": comp, "enunciado": enun,
               "opciones": [{"l": l, "t": t, "j": j} for l, (t, j) in zip("ABC", orden)], "clave": clave,
               "explicacion": expl, "fuente": fuente, "consejo": consejo,
               "citas": [{"doc": d, "texto": t, "ubicacion": u} for d, t, u in citas]})
    items.append(it)


# ---------------- L209 · Ley 115, art. 167 ----------------
U167 = "Ley 115 de 1994, art. 167, parágrafo"
T167p = "Los miembros de la Junta Nacional de Educación, June, asistirán a este foro por derecho propio. Podrán participar representantes de las organizaciones que tengan relación con la educación a nivel nacional, por invitación de la Junta."
T167e = "Un representante de los educadores, designado por la asociación sindical de educadores que acredite mayor número de afiliados."
caso("C758", "Una asociación de docentes quiere ir al foro nacional",
     "Una asociación nacional de docentes de tecnología, distinta de la asociación sindical de educadores con más afiliados, quiere presentar en el Foro Educativo Nacional una propuesta sobre conectividad rural. La docente de Tecnología de una institución oficial de Yopal, que pertenece a esa asociación, escucha dos opiniones: que la asociación puede ocupar el puesto de representante de los educadores porque agrupa docentes, y que su única vía es el foro departamental de Casanare.")
item("caso", "Q884", "C758", "NOR-SERV", 2, "Participación en el Foro Educativo Nacional",
     "Según el artículo 167 de la Ley 115 de 1994, la asociación de docentes de tecnología puede participar en el Foro Educativo Nacional",
     [("por invitación de la Junta Nacional de Educación, como organización relacionada con la educación a nivel nacional.",
       "Es correcta. El parágrafo del artículo 167 permite que participen representantes de las organizaciones que tengan relación con la educación a nivel nacional, por invitación de la Junta. Esa es la vía que corresponde a una asociación nacional que no es la que designa al representante de los educadores."),
      ("con el puesto de representante de los educadores, porque agrupa a docentes de un área obligatoria del currículo.",
       "Es incorrecta. El artículo 167 asigna ese puesto a un representante designado por la asociación sindical de educadores que acredite mayor número de afiliados. Una asociación distinta no puede ocuparlo por el solo hecho de agrupar docentes de un área."),
      ("solo por medio del foro departamental de Casanare, porque el foro nacional no recibe a otras organizaciones.",
       "Es incorrecta. Es cierto que el foro nacional agrupa las recomendaciones de los foros departamentales, pero el parágrafo abre otra vía: las organizaciones relacionadas con la educación a nivel nacional pueden participar por invitación de la Junta.")],
     "B",
     "El artículo 167 de la Ley 115 de 1994 enumera quiénes participan en el Foro Educativo Nacional. Entre ellos está un representante de los educadores, designado por la asociación sindical que acredite mayor número de afiliados; ese puesto no se reparte entre otras asociaciones. El parágrafo agrega que los miembros de la JUNE asisten por derecho propio y que pueden participar representantes de las organizaciones relacionadas con la educación a nivel nacional, por invitación de la Junta. Por eso la asociación de docentes de tecnología llega al foro por invitación. En la CNSC, distinga quién tiene un puesto fijo, quién asiste por derecho propio y quién participa por invitación.",
     "Ley 115 de 1994, art. 167", "Puesto de los educadores: la asociación sindical con más afiliados; otras organizaciones nacionales: por invitación de la Junta.",
     [(L115, T167p, U167), (L115, T167e, "Ley 115 de 1994, art. 167")])

# ---------------- L216 · Ley 115, arts. 186, 190, 191, 192 ----------------
U186 = "Ley 115 de 1994, art. 186"
T186 = "Los hijos del personal de educadores, directivo y administrativo del sector educativo estatal y los de los miembros de las Fuerzas Armadas y de la Policía Nacional muertos en servicio activo, tendrán prioridad para el ingreso y estudio gratuito en los establecimientos educativos estatales de educación básica, media y superior."
caso("C759", "El hijo de la auxiliar administrativa",
     "La auxiliar administrativa de la secretaría de una institución oficial de Yopal pregunta a la docente de Tecnología si su hijo tiene prioridad para ingresar a un establecimiento educativo estatal. Un colega opina que ese beneficio es solo para los hijos de los docentes de aula; otro sostiene que es para todo el personal, pero únicamente al ingresar a la educación superior.")
item("caso", "Q885", "C759", "NOR-SERV", 2, "Prioridad y estudio gratuito para hijos del personal educativo estatal",
     "Según el artículo 186 de la Ley 115 de 1994, la respuesta acertada para la auxiliar administrativa es que el beneficio",
     [("cubre a los hijos de educadores, directivos y administrativos estatales, en básica, media y superior.",
       "Es correcta. El artículo 186 incluye a los hijos del personal de educadores, directivo y administrativo del sector educativo estatal, y les da prioridad para el ingreso y estudio gratuito en establecimientos estatales de educación básica, media y superior."),
      ("cubre solo a los hijos de los educadores de aula, en los niveles de básica, media y superior estatales.",
       "Es incorrecta. Acierta en los niveles, pero deja por fuera al personal directivo y administrativo, que el artículo 186 nombra de forma expresa junto con los educadores. La auxiliar administrativa sí está incluida."),
      ("cubre a los hijos de todo el personal del sector estatal, pero solo para ingresar a la educación superior.",
       "Es incorrecta. Acierta en que incluye al personal administrativo, pero recorta los niveles: el artículo 186 habla de establecimientos estatales de educación básica, media y superior, no solo de la superior.")],
     "A",
     "El artículo 186 de la Ley 115 de 1994 establece dos grupos de beneficiarios: los hijos del personal de educadores, directivo y administrativo del sector educativo estatal, y los hijos de los miembros de las Fuerzas Armadas y de la Policía Nacional muertos en servicio activo. Ambos tienen prioridad para el ingreso y estudio gratuito en los establecimientos estatales de educación básica, media y superior. Las opciones incorrectas recortan una de las dos variables: quiénes son los beneficiarios o en qué niveles aplica. En preguntas de la CNSC sobre listas legales, verifique cada elemento de la lista: una opción que acierta en una parte y recorta la otra sigue siendo incorrecta.",
     U186, "Hijos de educadores, directivos y administrativos estatales: prioridad y estudio gratuito en básica, media y superior estatales.",
     [(L115, T186, U186)])

U190 = "Ley 115 de 1994, art. 190"
T190a = "Las cajas de compensación familiar tendrán la obligación de contar con programas de educación básica y educación media en forma directa o contratada."
T190b = "En estos programas participarán prioritariamente los hijos de los trabajadores beneficiarios del subsidio familiar."
caso("C760", "El colegio de la caja de compensación",
     "En un taller sobre lectura de normas con padres de familia, un trabajador afiliado a una caja de compensación familiar de Casanare cuenta que la caja ofrece programas de educación básica y media. Otro padre cree que esos cupos son, ante todo, para los adolescentes que trabajan; un tercero, que primero se atiende a los trabajadores afiliados que no terminaron el bachillerato. La docente de Tecnología propone leer el artículo 190 de la Ley 115 de 1994.")
item("caso", "Q886", "C760", "LC-LIT", 1, "Identificar información explícita en un texto normativo",
     "Según el artículo 190 de la Ley 115 de 1994, en los programas de educación básica y media de las cajas de compensación familiar participan prioritariamente",
     [("los hijos de los trabajadores beneficiarios del subsidio familiar.",
       "Es correcta. El artículo 190 dice de manera explícita que en estos programas participarán prioritariamente los hijos de los trabajadores beneficiarios del subsidio familiar. Es la información literal que pide el enunciado."),
      ("los adolescentes trabajadores que tienen autorización del inspector.",
       "Es incorrecta. El artículo 190 no menciona a los adolescentes trabajadores. Esta opción trae un tema de otra norma (la autorización de trabajo de la Ley 1098) que el texto leído no contiene."),
      ("los trabajadores afiliados que no terminaron la educación básica.",
       "Es incorrecta. El texto no da prioridad a los trabajadores afiliados, sino a sus hijos. Confundir a los beneficiarios del subsidio con los destinatarios prioritarios de los programas es un error de lectura literal.")],
     "C",
     "Esta pregunta evalúa la lectura literal: ubicar en el texto un dato que aparece de forma explícita. El artículo 190 de la Ley 115 de 1994 obliga a las cajas de compensación familiar a contar con programas de educación básica y media, en forma directa o contratada, y precisa que en ellos participarán prioritariamente los hijos de los trabajadores beneficiarios del subsidio familiar. Las opciones incorrectas cambian el sujeto: una trae a los adolescentes trabajadores, que no aparecen en el artículo, y otra pone a los trabajadores en lugar de sus hijos. En lectura crítica, antes de elegir, vuelva al texto y subraye el sujeto exacto de la oración que responde la pregunta.",
     U190, "Programas de básica y media de las cajas: prioridad para los hijos de los trabajadores beneficiarios del subsidio.",
     [(L115, T190b, U190), (L115, T190a, U190)])

U191 = "Ley 115 de 1994, art. 191"
T191 = "Para asegurar la universalidad de la educación básica, el Gobierno Nacional y las entidades territoriales podrán estimular la conformación de asociaciones sin ánimo de lucro o de economía solidaria, formadas por padres de familia y educadores"
caso("C761", "Un colegio creado por padres y educadores",
     "En una vereda de Yopal, un grupo de padres de familia y educadores piensa crear una asociación sin ánimo de lucro para fundar un establecimiento educativo que se financie con sus aportes y con ayuda del Estado. En el taller de lectura de normas, la docente de Tecnología pide analizar cómo está construido el artículo 191 de la Ley 115 de 1994 y qué papel cumple su frase inicial.")
item("caso", "Q887", "C761", "LC-INF", 2, "Comprender cómo se articulan las partes de un texto",
     "En el artículo 191 de la Ley 115 de 1994, la frase «Para asegurar la universalidad de la educación básica» cumple la función de",
     [("señalar la finalidad por la que el Estado puede estimular esas asociaciones de padres y educadores.",
       "Es correcta. La preposición «para» introduce un propósito: la frase explica con qué fin el Gobierno Nacional y las entidades territoriales podrán estimular la conformación de esas asociaciones. Es la finalidad que justifica la facultad del Estado."),
      ("fijar un requisito que la asociación debe demostrar antes de recibir cualquier tipo de ayuda del Estado.",
       "Es incorrecta. Lee la frase de finalidad como si fuera una condición. El artículo no exige que la asociación pruebe que asegura la universalidad; dice para qué el Estado podrá estimularlas. Convertir un propósito en requisito agrega al texto algo que no dice."),
      ("restringir el estímulo a las asociaciones cuyos establecimientos ofrezcan solo educación básica.",
       "Es incorrecta. Interpreta la finalidad como una restricción de niveles. El artículo no prohíbe que el establecimiento ofrezca otros niveles; la mención de la educación básica expresa el objetivo de política, no un límite a la oferta.")],
     "B",
     "La pregunta evalúa cómo se relacionan las partes de una oración normativa. En el artículo 191, la frase «Para asegurar la universalidad de la educación básica» va al inicio y está introducida por «para», un conector de finalidad. Lo que sigue es la facultad: el Gobierno Nacional y las entidades territoriales podrán estimular asociaciones sin ánimo de lucro o de economía solidaria formadas por padres de familia y educadores. Las opciones incorrectas convierten el propósito en requisito o en restricción de niveles, dos lecturas que el texto no respalda. En lectura crítica, identifique el conector (para, salvo, siempre que, sin perjuicio de) antes de decidir qué papel cumple cada parte.",
     U191, "«Para…» al inicio de una norma expresa la finalidad, no un requisito ni una restricción.",
     [(L115, T191, U191)])

U192 = "Ley 115 de 1994, art. 192"
T192 = "La Nación y las entidades territoriales podrán crear incentivos de capacitación, profesionalización y otros para los docentes y directivos docentes, cuyas instituciones y educandos se destaquen en los procesos evaluativos que se convoquen para el efecto."
caso("C762", "Resultados destacados en la evaluación",
     "La institución oficial de Yopal donde trabaja la docente de Tecnología, junto con sus estudiantes, se destacó en un proceso evaluativo convocado por la Secretaría de Educación. En la reunión de profesores, un colega asegura que, por ley, todo docente con calificación sobresaliente en su evaluación anual debe recibir un incentivo de capacitación; otro propone que el consejo directivo cree esos incentivos por su cuenta.")
item("caso", "Q888", "C762", "NOR-SERV", 3, "Incentivos de capacitación y profesionalización",
     "Según el artículo 192 de la Ley 115 de 1994, la afirmación acertada sobre los incentivos de capacitación y profesionalización es que",
     [("la Nación y los entes territoriales podrán crearlos para docentes y directivos de instituciones destacadas en evaluaciones.",
       "Es correcta. El artículo 192 dice que la Nación y las entidades territoriales podrán crear estos incentivos para los docentes y directivos docentes cuyas instituciones y educandos se destaquen en los procesos evaluativos convocados para el efecto."),
      ("la Nación y las entidades territoriales deberán darlos a todo docente sobresaliente en su evaluación anual de desempeño individual.",
       "Es incorrecta. Comete dos errores: convierte una facultad («podrán») en obligación («deberán») y cambia el criterio, pues el artículo atiende a que las instituciones y los educandos se destaquen en procesos evaluativos, no a la evaluación individual."),
      ("el consejo directivo podrá crearlos para los docentes cuya institución y educandos se destaquen en procesos evaluativos.",
       "Es incorrecta. Acierta en el criterio de las instituciones y los educandos destacados, pero se equivoca de autoridad: el artículo 192 faculta a la Nación y a las entidades territoriales, no al consejo directivo de la institución.")],
     "C",
     "El artículo 192 de la Ley 115 de 1994 tiene tres elementos que conviene leer por separado: quién (la Nación y las entidades territoriales), con qué fuerza (podrán, es decir, una facultad) y para quiénes (docentes y directivos docentes cuyas instituciones y educandos se destaquen en los procesos evaluativos convocados para el efecto). Cada distractor cambia uno de esos elementos: uno convierte la facultad en obligación y la ata a la evaluación individual de desempeño; otro traslada la competencia al consejo directivo. En la CNSC, desconfíe de las opciones que transforman «podrán» en «deberán» o que cambian la autoridad que la norma nombra, aunque el resto de la frase suene correcto.",
     U192, "Incentivos del art. 192: los PUEDE crear la Nación o la entidad territorial; criterio: instituciones y educandos destacados.",
     [(L115, T192, U192)])

# ---------------- L221 · Ley 1098, arts. 113 a 115 ----------------
U113 = "Ley 1098 de 2006, art. 113"
T113 = "Corresponde al inspector de trabajo expedir por escrito la autorización para que un adolescente pueda trabajar, a solicitud de los padres, del respectivo representante legal o del Defensor de Familia. A falta del inspector del trabajo la autorización será expedida por el comisario de familia y en defecto de este por el alcalde municipal."
T113_4 = "Para obtener la autorización se requiere la presentación del certificado de escolaridad del adolescente y si este no ha terminado su formación básica, el empleador procederá a inscribirlo y, en todo caso, a facilitarle el tiempo necesario para continuar el proceso educativo o de formación, teniendo en cuenta su orientación vocacional."
T113p = "La autorización para trabajar podrá ser negada o revocada en caso de que no se den las garantías mínimas de salud, seguridad social y educación del adolescente."
U114 = "Ley 1098 de 2006, art. 114"
T114 = "Los adolescentes mayores de 15 y menores de 17 años, sólo podrán trabajar en jornada diurna máxima de seis horas diarias y treinta horas a la semana y hasta las 6:00 de la tarde."
U115 = "Ley 1098 de 2006, art. 115"
T115a = "Los adolescentes autorizados para trabajar tendrán derecho a un salario de acuerdo a la actividad desempeñada y proporcional al tiempo trabajado."
T115b = "En ningún caso la remuneración podrá ser inferior al salario mínimo legal vigente."
caso("C763", "Un trabajo en la ferretería del barrio",
     "Mateo tiene 16 años y cursa noveno en una institución oficial de Yopal. Una ferretería del barrio le ofreció trabajo y sus padres buscan a la docente de Tecnología, su directora de grupo, para saber qué hacer. El dueño de la ferretería les dijo tres cosas: que basta con una carta firmada por el rector, que el horario sería de lunes a sábado de 2:00 p. m. a 8:00 p. m., y que le pagaría menos del salario mínimo «porque es menor de edad y está aprendiendo».")
item("caso", "Q889", "C763", "NOR-DERECHOS", 2, "Autorización de trabajo para adolescentes",
     "Según el artículo 113 de la Ley 1098 de 2006, la autorización escrita para que Mateo pueda trabajar la expide",
     [("el inspector de trabajo; a falta de este, el comisario de familia y, en su defecto, el alcalde.",
       "Es correcta. El artículo 113 asigna al inspector de trabajo la expedición escrita de la autorización y fija el orden de reemplazo: a falta del inspector, el comisario de familia, y en defecto de este, el alcalde municipal."),
      ("el rector de la institución, a solicitud de los padres y con el certificado de escolaridad del estudiante.",
       "Es incorrecta. El rector no está entre las autoridades que nombra el artículo 113. El certificado de escolaridad sí es un requisito para obtener la autorización, pero lo presenta el interesado ante la autoridad competente, no lo convierte al rector en ella."),
      ("el defensor de familia; a falta de este, el inspector de trabajo y, en su defecto, el alcalde.",
       "Es incorrecta. El defensor de familia aparece en el artículo 113 como uno de los que pueden solicitar la autorización, no como quien la expide. Además, altera el orden: la autoridad principal es el inspector de trabajo.")],
     "A",
     "El artículo 113 de la Ley 1098 de 2006 dice quién autoriza el trabajo de un adolescente y en qué orden: corresponde al inspector de trabajo expedirla por escrito; a falta de él, al comisario de familia, y en defecto de este, al alcalde municipal. La solicitud la pueden presentar los padres, el representante legal o el Defensor de Familia. Los distractores confunden los papeles: uno pone al rector, que no aparece en la norma, y otro convierte al defensor de familia, que solo puede solicitar, en la autoridad que expide. En la CNSC, separe siempre quién solicita, quién decide y quién reemplaza a quién cuando falta la autoridad principal.",
     U113, "Autoriza el trabajo adolescente: inspector de trabajo → comisario de familia → alcalde. El defensor puede solicitarla.",
     [(L1098, T113, U113)])

caso("C764", "Trabajar sin dejar el colegio",
     "Valentina tiene 16 años, cursa octavo en una institución oficial de Yopal y no ha terminado la educación básica. Un taller de reparación de celulares quiere contratarla. El empleador propone que se retire del colegio mientras trabaje y que retome los estudios al cumplir 18 años; asegura que, si respeta el límite de horas diarias, no hay problema. Los padres le preguntan a la docente de Tecnología si eso es posible.")
item("caso", "Q890", "C764", "NOR-DERECHOS", 3, "Garantía de la educación del adolescente trabajador",
     "Con base en el artículo 113 de la Ley 1098 de 2006, la orientación acertada para los padres de Valentina es que",
     [("el empleador debe darle el tiempo necesario para seguir estudiando, y sin esa garantía la autorización puede negarse.",
       "Es correcta. El numeral 4 exige el certificado de escolaridad y, si la adolescente no ha terminado la básica, obliga al empleador a inscribirla y a facilitarle el tiempo necesario para continuar el proceso educativo. El parágrafo permite negar o revocar la autorización si no hay garantías de educación."),
      ("puede retirarse del colegio por un tiempo si los padres lo aceptan por escrito, porque son ellos quienes piden la autorización.",
       "Es incorrecta. Es verdad que los padres pueden solicitar la autorización, pero eso no les permite renunciar a la educación de su hija: el numeral 4 obliga al empleador a facilitarle tiempo para continuar sus estudios, y sin esa garantía la autorización puede negarse."),
      ("puede trabajar sin estudiar si su jornada no pasa de seis horas diarias y termina antes de las 6:00 de la tarde.",
       "Es incorrecta. Aplica una regla real, la de la jornada del artículo 114, a una pregunta que no resuelve: cumplir los límites de horas no reemplaza la exigencia del artículo 113 de garantizar que la adolescente continúe su proceso educativo.")],
     "C",
     "El caso exige combinar dos partes del artículo 113 de la Ley 1098 de 2006. El numeral 4 pide el certificado de escolaridad y, si la adolescente no ha terminado la formación básica, obliga al empleador a inscribirla y, en todo caso, a facilitarle el tiempo necesario para continuar el proceso educativo. El parágrafo añade que la autorización puede negarse o revocarse si no se dan las garantías mínimas de educación. Los distractores son atractivos porque usan elementos verdaderos: que los padres solicitan la autorización y que existen límites de jornada; pero ninguno permite sacrificar el estudio. En la CNSC, ante un adolescente trabajador, la educación es una garantía que condiciona el permiso.",
     U113, "Adolescente trabajador sin básica terminada: el empleador lo inscribe y le da tiempo para estudiar; si no, se niega o revoca el permiso.",
     [(L1098, T113_4, U113 + ", numeral 4"), (L1098, T113p, U113 + ", parágrafo")])

item("caso", "Q891", "C763", "NOR-DERECHOS", 2, "Jornada de trabajo de los adolescentes",
     "Según el artículo 114 de la Ley 1098 de 2006, el horario que la ferretería le propone a Mateo",
     [("no se ajusta: a su edad la jornada es diurna, de máximo seis horas diarias, treinta semanales y hasta las 6:00 p. m.",
       "Es correcta. Mateo tiene 16 años, así que está entre los mayores de 15 y menores de 17. Para ellos el artículo 114 fija jornada diurna máxima de seis horas diarias y treinta a la semana, hasta las 6:00 de la tarde; el horario propuesto suma 36 horas y termina a las 8:00 p. m."),
      ("se ajusta: no pasa de seis horas diarias y, desde los 16 años, el límite de salida es a las 8:00 de la noche.",
       "Es incorrecta. Acierta en las seis horas diarias, pero el límite de las 8:00 de la noche corresponde a los adolescentes mayores de diecisiete años. A los 16 años, el artículo 114 fija la salida hasta las 6:00 de la tarde y un máximo de treinta horas semanales."),
      ("se ajusta: el tope de treinta horas a la semana solo rige para quienes todavía no han cumplido 16 años.",
       "Es incorrecta. Inventa un corte de edad que el artículo 114 no tiene. El tope de treinta horas semanales se aplica a los mayores de 15 y menores de 17 años, grupo en el que está Mateo con 16 años.")],
     "B",
     "Para resolver el caso hay que hacer dos operaciones. Primero, ubicar a Mateo en el grupo de edad: con 16 años es mayor de 15 y menor de 17. Segundo, comparar el horario propuesto con la regla de ese grupo en el artículo 114 de la Ley 1098 de 2006: jornada diurna, máximo seis horas diarias y treinta a la semana, hasta las 6:00 de la tarde. De lunes a sábado, de 2:00 a 8:00 p. m., suma 36 horas y termina dos horas después del límite. El distractor más cercano usa la regla de los mayores de 17 años. En la CNSC, cuando una norma tiene tramos de edad, ubique primero el tramo y solo después aplique los límites.",
     U114, "Entre 15 y 17 años: máximo 6 h diarias, 30 h semanales, hasta las 6:00 p. m. Mayores de 17: 8 h, 40 h, hasta las 8:00 p. m.",
     [(L1098, T114, U114 + ", numeral 1")])

item("caso", "Q892", "C763", "NOR-DERECHOS", 2, "Salario de los adolescentes autorizados para trabajar",
     "Sobre la oferta de pagarle a Mateo menos del salario mínimo, el artículo 115 de la Ley 1098 de 2006 establece que",
     [("su salario depende de la actividad y del tiempo trabajado, y nunca puede ser inferior al salario mínimo legal vigente.",
       "Es correcta. El artículo 115 dice que el adolescente autorizado tiene derecho a un salario de acuerdo con la actividad y proporcional al tiempo trabajado, y agrega que en ningún caso la remuneración podrá ser inferior al salario mínimo legal vigente."),
      ("su salario puede quedar por debajo del mínimo mientras sea aprendiz, si es proporcional al tiempo trabajado.",
       "Es incorrecta. Toma una parte real del artículo, la proporcionalidad al tiempo trabajado, y le agrega una excepción que no existe. El artículo 115 dice que en ningún caso la remuneración podrá ser inferior al salario mínimo legal vigente."),
      ("su salario lo acuerdan libremente el empleador y los padres, porque el código solo regula el permiso y la jornada.",
       "Es incorrecta. El Código de la Infancia y la Adolescencia no se limita al permiso y a la jornada: el artículo 115 regula el salario y prohíbe que la remuneración sea inferior al salario mínimo legal vigente.")],
     "C",
     "El artículo 115 de la Ley 1098 de 2006 contiene dos reglas que funcionan juntas. La primera: el adolescente autorizado para trabajar tiene derecho a un salario de acuerdo con la actividad que desempeña y proporcional al tiempo trabajado. La segunda pone un piso: en ningún caso la remuneración podrá ser inferior al salario mínimo legal vigente. Por eso la oferta de pagarle menos «porque es menor de edad» va contra la norma. El distractor más atractivo usa la proporcionalidad para justificar una excepción que el artículo no prevé. En la CNSC, cuando lea «en ningún caso», tómelo como un límite que no admite las excepciones que propongan las opciones.",
     U115, "Adolescente trabajador: salario según actividad y tiempo, y en ningún caso inferior al mínimo legal vigente.",
     [(L1098, T115b, U115), (L1098, T115a, U115)])

# ---------------- L223 · Ley 1098, arts. 116 a 118 ----------------
U116 = "Ley 1098 de 2006, art. 116"
T116 = "la jornada de la adolescente mayor de quince (15) y menor de dieciocho (18) años, no podrá exceder de cuatro horas diarias"
T116b = "partir del séptimo mes de gestación y durante la lactancia, sin disminución de su salario y prestaciones sociales."
T116a = "Sin perjuicio de los derechos consagrados en el Capítulo V del Título VIII del Código Sustantivo del Trabajo"
caso("C765", "Una estudiante gestante que trabaja",
     "Daniela tiene 17 años, estudia undécimo en la jornada de la mañana y trabaja en las tardes en una panadería, con autorización del inspector de trabajo. Está en el séptimo mes de gestación. Su empleador le dice que, si quiere trabajar menos horas, se le descontarán del salario; además sostiene que, por ser adolescente, a ella solo le aplica el Código de la Infancia y la Adolescencia y no las normas de maternidad del Código Sustantivo del Trabajo. Daniela se lo cuenta a la docente de Tecnología, su directora de grupo.")
item("caso", "Q893", "C765", "NOR-DERECHOS", 2, "Derechos de la adolescente trabajadora en caso de maternidad",
     "Según el artículo 116 de la Ley 1098 de 2006, la situación laboral de Daniela debe atenderse así:",
     [("desde el séptimo mes y en la lactancia, su jornada no puede exceder cuatro horas diarias, sin bajar su salario.",
       "Es correcta. El artículo 116 dispone que la jornada de la adolescente mayor de 15 y menor de 18 años no podrá exceder de cuatro horas diarias a partir del séptimo mes de gestación y durante la lactancia, sin disminución de su salario y prestaciones sociales."),
      ("desde el séptimo mes y en la lactancia, su jornada puede bajar a cuatro horas, con salario proporcional a ellas.",
       "Es incorrecta. Acierta en el límite de cuatro horas y en el periodo, pero acepta el descuento que propone el empleador. El artículo 116 dice expresamente que la reducción se hace sin disminución de su salario y prestaciones sociales."),
      ("desde el séptimo mes, su jornada no puede exceder seis horas diarias, y la protección termina con el parto.",
       "Es incorrecta. Cambia el límite y el periodo: el artículo 116 fija cuatro horas diarias, no seis, y la protección se mantiene durante la lactancia, de modo que no termina el día del parto.")],
     "B",
     "El artículo 116 de la Ley 1098 de 2006 protege a la adolescente trabajadora gestante o lactante con tres elementos: un límite (no más de cuatro horas diarias), un periodo (desde el séptimo mes de gestación y durante la lactancia) y una garantía económica (sin disminución de su salario y prestaciones sociales). El distractor más cercano conserva el límite y el periodo, pero acepta el descuento salarial; el otro cambia las horas y acorta la protección. En la CNSC, cuando una norma protege un derecho, revise si la opción conserva todas las garantías: una que acierta en las horas pero permite reducir el salario sigue siendo contraria a la norma.",
     U116, "Adolescente gestante (desde el 7.º mes) o lactante: máximo 4 h diarias, sin rebajar salario ni prestaciones.",
     [(L1098, T116, U116), (L1098, T116b, U116)])

item("caso", "Q896", "C765", "LC-INF", 3, "Comprender cómo se articulan las partes de un texto",
     "En el artículo 116 de la Ley 1098 de 2006, la expresión «Sin perjuicio de los derechos consagrados en el Capítulo V del Título VIII del Código Sustantivo del Trabajo» indica que la regla de las cuatro horas",
     [("se suma a los derechos de maternidad del Código Sustantivo del Trabajo, que la adolescente conserva.",
       "Es correcta. «Sin perjuicio de» significa que la regla no afecta ni elimina lo que ya está reconocido: la protección de las cuatro horas se agrega a los derechos de maternidad del Código Sustantivo del Trabajo, que Daniela mantiene."),
      ("reemplaza los derechos de maternidad del Código Sustantivo del Trabajo cuando la trabajadora es adolescente.",
       "Es incorrecta. Lee la expresión al revés, como si significara «en lugar de». Es la tesis del empleador del caso, pero «sin perjuicio de» indica justamente que los derechos del Código Sustantivo del Trabajo no se pierden."),
      ("solo se aplica si la adolescente no tiene los derechos de maternidad del Código Sustantivo del Trabajo.",
       "Es incorrecta. Convierte la expresión en una condición excluyente que el texto no establece. «Sin perjuicio de» no fija cuándo se aplica la regla; indica que convive con los derechos del Código Sustantivo del Trabajo.")],
     "A",
     "La pregunta evalúa el sentido de un conector frecuente en las normas. «Sin perjuicio de» significa que lo que se dispone a continuación no afecta, no elimina ni reemplaza lo que se menciona. En el artículo 116 de la Ley 1098 de 2006, la regla de las cuatro horas diarias para la adolescente gestante o lactante se aplica sin perjuicio de los derechos de maternidad del Código Sustantivo del Trabajo: ambos se suman. Por eso el argumento del empleador del caso es equivocado. Los distractores leen el conector como sustitución o como condición. En lectura crítica de normas, cada vez que aparezca «sin perjuicio de», pregúntese qué derecho o competencia se está conservando.",
     U116 + " (lectura inferencial)", "«Sin perjuicio de» = se suma y se conserva; no reemplaza ni condiciona.",
     [(L1098, T116a, U116)])

U117 = "Ley 1098 de 2006, art. 117"
T117 = "Ninguna persona menor de 18 años podrá ser empleada o realizar trabajos que impliquen peligro o que sean nocivos para su salud e integridad física o psicológica o los considerados como peores formas de trabajo infantil."
caso("C766", "Fumigar el arrozal en vacaciones",
     "Julián tiene 17 años, estudia décimo en una institución oficial de Casanare y cuenta con autorización del inspector de trabajo para trabajar en una finca arrocera. Para las vacaciones, el capataz quiere asignarle la fumigación del cultivo con agroquímicos. Argumenta que los padres firmaron su consentimiento, que le entregará equipo de protección y que la jornada respetará los límites legales para su edad. Julián le cuenta a la docente de Tecnología.")
item("caso", "Q894", "C766", "NOR-DERECHOS", 3, "Prohibición de trabajos peligrosos para menores de 18 años",
     "Con base en el artículo 117 de la Ley 1098 de 2006, la asignación de fumigar con agroquímicos",
     [("está prohibida, porque es nociva para su salud y él es menor de 18, aunque tenga permiso y consentimiento.",
       "Es correcta. El artículo 117 prohíbe que una persona menor de 18 años realice trabajos que impliquen peligro o sean nocivos para su salud. La prohibición no se levanta con la autorización de trabajo, el consentimiento de los padres ni el equipo de protección."),
      ("es válida, porque tiene permiso del inspector, consentimiento de los padres y jornada dentro del límite.",
       "Es incorrecta. Suma requisitos reales del trabajo adolescente (autorización, solicitud de los padres, límites de jornada), pero ninguno habilita una labor nociva. El artículo 117 prohíbe esos trabajos a toda persona menor de 18 años."),
      ("es válida solo si el empleador le entrega el equipo de protección y la jornada no pasa de cuatro horas.",
       "Es incorrecta. Propone condiciones que el artículo 117 no prevé para estos trabajos. Las cuatro horas diarias son la regla del artículo 116 para la adolescente gestante o lactante, y el equipo de protección no vuelve permitido un trabajo nocivo.")],
     "B",
     "El caso pone a prueba la diferencia entre requisitos y prohibiciones. La autorización del inspector, la solicitud de los padres y los límites de jornada son requisitos para que un adolescente trabaje; pero el artículo 117 de la Ley 1098 de 2006 establece una prohibición: ninguna persona menor de 18 años podrá ser empleada ni realizar trabajos que impliquen peligro o sean nocivos para su salud e integridad, ni las peores formas de trabajo infantil. Fumigar con agroquímicos es nocivo para la salud, así que ningún requisito cumplido la vuelve permitida. En la CNSC, cuando una opción acumula requisitos cumplidos, verifique primero si la actividad está prohibida, porque la prohibición prevalece.",
     U117, "Trabajo peligroso o nocivo: prohibido a menores de 18, aunque haya permiso, consentimiento o equipo de protección.",
     [(L1098, T117, U117)])

U118 = "Ley 1098 de 2006, art. 118"
T118 = "En los procesos laborales en que sea demandante un adolescente indígena será obligatoria la intervención de las autoridades de su respectivo pueblo. Igualmente se informará a la Dirección de Etnias del Ministerio del Interior o de la dependencia que haga sus veces."
caso("C767", "Una demanda laboral de un estudiante indígena",
     "Un estudiante indígena de 16 años, de una comunidad de Casanare, trabajó con autorización en una finca durante las vacaciones y no le pagaron lo acordado. Con apoyo de su familia presentó una demanda laboral. En la escuela de padres, la docente de Tecnología explica qué garantías especiales prevé el Código de la Infancia y la Adolescencia para ese proceso.")
item("caso", "Q895", "C767", "NOR-DERECHOS", 2, "Garantías del adolescente indígena trabajador",
     "Según el artículo 118 de la Ley 1098 de 2006, en el proceso laboral que inició el estudiante",
     [("es obligatoria la intervención de las autoridades de su pueblo, y se informa a la Dirección de Etnias del Ministerio del Interior.",
       "Es correcta. El artículo 118 dispone que, cuando el demandante en un proceso laboral es un adolescente indígena, es obligatoria la intervención de las autoridades de su respectivo pueblo, y que se informará a la Dirección de Etnias del Ministerio del Interior."),
      ("las autoridades de su pueblo pueden intervenir si el juez lo considera conveniente, y se informa al defensor de familia.",
       "Es incorrecta. Convierte en facultativa una intervención que el artículo 118 declara obligatoria y cambia la entidad a la que se informa: la norma nombra a la Dirección de Etnias del Ministerio del Interior, no al defensor de familia."),
      ("es obligatoria la intervención del inspector de trabajo que lo autorizó, y se informa a la Dirección de Etnias.",
       "Es incorrecta. Acierta en el aviso a la Dirección de Etnias, pero cambia a quién corresponde intervenir: el artículo 118 exige la intervención de las autoridades del pueblo del adolescente, no la del inspector de trabajo.")],
     "A",
     "El artículo 118 de la Ley 1098 de 2006 establece dos garantías cuando un adolescente indígena es demandante en un proceso laboral: la intervención obligatoria de las autoridades de su respectivo pueblo y el aviso a la Dirección de Etnias del Ministerio del Interior o la dependencia que haga sus veces. Esta regla reconoce el carácter diverso de la Nación y el papel de las autoridades propias de cada pueblo. Los distractores cambian la fuerza de la regla (de obligatoria a facultativa) o el sujeto que interviene. En la CNSC, preste atención a las palabras «será obligatoria»: una opción que la vuelve opcional o la traslada a otra autoridad no respeta la norma.",
     U118, "Adolescente indígena demandante en proceso laboral: intervienen obligatoriamente sus autoridades; se informa a la Dirección de Etnias.",
     [(L1098, T118, U118)])

# ---------------- L224 · Ley 115, arts. 203 y 204 (ficha F70) ----------------
U203 = "Ley 115 de 1994, art. 203"
T203a = "Los establecimientos educativos no podrán exigir por sí mismos, ni por medio de las asociaciones de padres de familia, ni de otras organizaciones, cuotas, bonos o tarifas adicionales a las aprobadas por concepto de matrículas, pensiones y cobros periódicos"
T203b = "Sólo los establecimientos educativos privados sin ánimo de lucro, podrán establecer un bono como aporte de capital, con destino al mejoramiento del proyecto educativo institucional, siempre y cuando se encuentren bajo el régimen controlado establecido en el artículo 202. En este caso se deberá expedir el título correspondiente."
caso("C768", "Una cuota para los kits de robótica",
     "En una institución oficial de Yopal, la docente de Tecnología quiere iniciar un proyecto de robótica con séptimo grado. La asociación de padres de familia propone cobrar a cada familia una cuota obligatoria para comprar los kits; el estudiante cuya familia no pague no participaría. Un padre sugiere llamarla «bono de aporte de capital», porque servirá para mejorar el proyecto educativo institucional.")
item("caso", "Q897", "C768", "NOR-SERV", 3, "Prohibición de cuotas adicionales",
     "Con base en el artículo 203 de la Ley 115 de 1994, la docente debe advertir que la cuota",
     [("no se puede exigir, ni directamente ni por medio de la asociación, y el bono solo aplica a privados sin ánimo de lucro.",
       "Es correcta. El artículo 203 prohíbe exigir cuotas adicionales por sí mismos o por medio de las asociaciones de padres, y la única excepción, el bono como aporte de capital, es solo para establecimientos privados sin ánimo de lucro en régimen controlado."),
      ("se puede exigir si la recauda la asociación de padres y no la institución, que así no la cobra por sí misma.",
       "Es incorrecta. Busca un atajo que el artículo 203 cierra de forma expresa: los establecimientos no pueden exigir cuotas adicionales por sí mismos ni por medio de las asociaciones de padres de familia ni de otras organizaciones."),
      ("se puede exigir como bono de aporte de capital, porque su destino es el mejoramiento del proyecto educativo institucional.",
       "Es incorrecta. Acierta en que el bono tiene como destino el mejoramiento del proyecto educativo institucional, pero olvida a quién se permite: solo a los establecimientos privados sin ánimo de lucro en régimen controlado, no a una institución oficial.")],
     "C",
     "El artículo 203 de la Ley 115 de 1994 tiene una regla general y una excepción. La regla: los establecimientos educativos no pueden exigir cuotas, bonos o tarifas adicionales a las aprobadas, ni por sí mismos ni por medio de las asociaciones de padres de familia u otras organizaciones. La excepción: solo los establecimientos privados sin ánimo de lucro bajo régimen controlado pueden establecer un bono como aporte de capital destinado al proyecto educativo institucional. Una institución oficial no cabe en la excepción, y cambiar el nombre del cobro o el recaudador no lo vuelve válido. En la CNSC, antes de aplicar una excepción, verifique que el caso cumpla cada una de sus condiciones.",
     U203, "Ninguna cuota adicional exigida, ni por medio de la asociación de padres. El bono de capital: solo privados sin ánimo de lucro en régimen controlado.",
     [(L115, T203a, U203), (L115, T203b, U203)])

caso("C769", "Leer una excepción con varias condiciones",
     "En un taller de lectura de normas para docentes, la docente de Tecnología presenta el inciso primero del artículo 203 de la Ley 115 de 1994. Pide a los participantes identificar qué condiciones deben cumplirse para que opere la excepción del bono como aporte de capital y qué obligación trae consigo, y advierte que una lista incompleta o ampliada cambia el sentido de la norma.")
item("caso", "Q898", "C769", "LC-INF", 3, "Comprender cómo se articulan las partes de un texto",
     "Según el texto, la excepción del bono como aporte de capital opera cuando",
     [("el establecimiento es privado sin ánimo de lucro, está en régimen controlado, destina el bono al PEI y expide el título.",
       "Es correcta. Reúne todas las condiciones del texto: «Sólo» los privados sin ánimo de lucro, con destino al mejoramiento del proyecto educativo institucional, «siempre y cuando» estén en régimen controlado, y en ese caso se deberá expedir el título correspondiente."),
      ("el establecimiento es privado, con o sin ánimo de lucro, está en régimen controlado y destina el bono al PEI.",
       "Es incorrecta. Amplía la excepción a los privados con ánimo de lucro, cuando el texto empieza con «Sólo los establecimientos educativos privados sin ánimo de lucro». Además omite la obligación de expedir el título correspondiente."),
      ("el establecimiento, oficial o privado, tiene el aval de la asociación de padres, destina el bono al PEI y expide el título.",
       "Es incorrecta. Incluye a los establecimientos oficiales, que el texto no menciona, y agrega el aval de la asociación de padres como condición, cuando la norma prohíbe exigir cobros por medio de esas asociaciones.")],
     "A",
     "La pregunta evalúa cómo se articulan las condiciones de una excepción. En el artículo 203, la palabra «Sólo» limita el sujeto (establecimientos privados sin ánimo de lucro); la expresión «con destino a» fija la finalidad (mejorar el proyecto educativo institucional); «siempre y cuando» introduce una condición adicional (estar bajo el régimen controlado del artículo 202), y la última oración agrega una obligación (expedir el título correspondiente). Las opciones incorrectas amplían el sujeto o inventan condiciones. En lectura crítica, cuando un texto use «sólo», «siempre y cuando» o «en este caso», haga una lista de las condiciones y compruebe que la opción elegida no quite ni agregue ninguna.",
     U203 + " (lectura inferencial)", "«Sólo» limita el sujeto; «siempre y cuando» suma una condición: compruebe la lista completa.",
     [(L115, T203b, U203)])

U204 = "Ley 115 de 1994, art. 204"
T204a = "El proceso educativo se desarrolla en la familia, en el establecimiento educativo, en el ambiente y en la sociedad."
T204b = "La educación en el ambiente es aquella que se practica en los espacios pedagógicos diferentes a los familiares y escolares mediante la utilización del tiempo libre de los educandos."
T204c = "Propiciar las formas asociativas, para que los educandos complementen la educación ofrecida en la familia y en los establecimientos educativos."
T204d = "Enseñar la utilización constructiva del tiempo libre para el perfeccionamiento personal y el servicio a la comunidad;"
ficha = {"id": "F70", "familia": "PED-CURR", "titulo": "Educación en el ambiente (Ley 115, art. 204)",
         "lectura": "El artículo 204 de la Ley 115 de 1994 parte de una idea amplia: el proceso educativo se desarrolla en la familia, en el establecimiento educativo, en el ambiente y en la sociedad. Define la educación en el ambiente como la que se practica en los espacios pedagógicos diferentes a los familiares y escolares, mediante la utilización del tiempo libre de los educandos. Le fija tres objetivos: enseñar la utilización constructiva del tiempo libre para el perfeccionamiento personal y el servicio a la comunidad; fomentar actividades de recreación, arte, cultura, deporte y semejantes, apropiadas a la edad de los niños, jóvenes, adultos y personas de la tercera edad, y propiciar las formas asociativas para que los educandos complementen la educación ofrecida en la familia y en los establecimientos educativos. Para el docente de Tecnología, esto ayuda a reconocer el valor formativo de clubes, semilleros y actividades comunitarias que ocurren en el tiempo libre, fuera de la casa y del colegio.",
         "puntos": ["El proceso educativo ocurre en la familia, el establecimiento, el ambiente y la sociedad.",
                    "Educación en el ambiente: espacios pedagógicos diferentes a los familiares y escolares, en el tiempo libre.",
                    "Objetivos: uso constructivo del tiempo libre; recreación, arte, cultura y deporte; formas asociativas.",
                    "Las formas asociativas complementan (no reemplazan) la educación de la familia y del establecimiento."],
         "citas": [{"doc": L115, "texto": T204a, "ubicacion": U204}, {"doc": L115, "texto": T204b, "ubicacion": U204},
                   {"doc": L115, "texto": T204c, "ubicacion": U204 + ", literal c"}]}

item("conocimiento", "K139", "F70", "PED-CURR", 1, "Concepto de educación en el ambiente",
     "Según el artículo 204 de la Ley 115 de 1994, la educación en el ambiente es la que se practica",
     [("en espacios pedagógicos distintos a los familiares y escolares, usando el tiempo libre de los educandos.",
       "Es correcta. El artículo 204 la define como la que se practica en los espacios pedagógicos diferentes a los familiares y escolares mediante la utilización del tiempo libre de los educandos. Las dos notas que la identifican son el espacio y el tiempo libre."),
      ("en espacios del colegio distintos al aula, durante la jornada escolar, por medio de proyectos pedagógicos transversales.",
       "Es incorrecta. Confunde la educación en el ambiente con actividades escolares fuera del aula. El artículo 204 la ubica en espacios diferentes a los escolares y en el tiempo libre, no durante la jornada ni dentro del colegio."),
      ("en el hogar y en el barrio, por medio de actividades que la familia organiza en el tiempo libre.",
       "Es incorrecta. Acierta en el tiempo libre, pero incluye el hogar, que es un espacio familiar. El artículo 204 define la educación en el ambiente justamente por practicarse en espacios diferentes a los familiares y escolares.")],
     "B",
     "El artículo 204 de la Ley 115 de 1994 reconoce que el proceso educativo se desarrolla en la familia, en el establecimiento educativo, en el ambiente y en la sociedad. Dentro de ese marco, la educación en el ambiente tiene dos rasgos que la distinguen: se practica en espacios pedagógicos diferentes a los familiares y escolares, y utiliza el tiempo libre de los educandos. Los distractores cambian uno de esos rasgos: uno la lleva al colegio durante la jornada y otro la ubica en el hogar. Para la prueba, recuerde la definición por exclusión: no es la casa ni el colegio, y ocurre en el tiempo libre.",
     U204, "Educación en el ambiente: ni casa ni colegio; espacios pedagógicos distintos y tiempo libre.",
     [(L115, T204b, U204)])

item("conocimiento", "K140", "F70", "PED-CURR", 2, "Objetivos de la educación en el ambiente",
     "Según el artículo 204 de la Ley 115 de 1994, uno de los objetivos de la educación en el ambiente es",
     [("propiciar formas asociativas para que los educandos complementen la educación de la familia y del establecimiento.",
       "Es correcta. El literal c del artículo 204 fija como objetivo propiciar las formas asociativas para que los educandos complementen la educación ofrecida en la familia y en los establecimientos educativos. La palabra clave es «complementen»."),
      ("reemplazar las actividades extracurriculares del establecimiento por actividades organizadas por la comunidad.",
       "Es incorrecta. El artículo 204 habla de complementar la educación de la familia y del establecimiento, no de reemplazar lo que hace el colegio. Ningún objetivo de la norma propone sustituir actividades escolares."),
      ("valorar los aprendizajes logrados fuera del aula para incluirlos en el informe periódico de evaluación escolar.",
       "Es incorrecta. Mezcla la educación en el ambiente con la evaluación escolar. Los objetivos del artículo 204 se refieren al uso constructivo del tiempo libre, a actividades de recreación, arte, cultura y deporte, y a las formas asociativas.")],
     "C",
     "El artículo 204 de la Ley 115 de 1994 señala tres objetivos para la educación en el ambiente: enseñar la utilización constructiva del tiempo libre para el perfeccionamiento personal y el servicio a la comunidad; fomentar actividades de recreación, arte, cultura, deporte y semejantes, apropiadas a la edad; y propiciar las formas asociativas para que los educandos complementen la educación ofrecida en la familia y en los establecimientos educativos. La relación que establece la norma es de complemento: la educación en el ambiente se suma a la de la familia y la escuela, no las reemplaza ni se confunde con la evaluación escolar. Recuerde los tres objetivos como tiempo libre, actividades y asociación.",
     U204, "Tres objetivos: tiempo libre constructivo; recreación, arte, cultura y deporte; formas asociativas que complementan.",
     [(L115, T204c, U204 + ", literal c"), (L115, T204d, U204 + ", literal a")])

# ---------------- DIS · Guía 30 y Orientaciones Curriculares ----------------
T30_1011 = "Detecto, describo y formulo hipótesis sobre fallas en sistemas tecnológicos sencillos (siguiendo un proceso de prueba y descarte) y propongo estrategias para repararlas."
T30_89 = "Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones."
caso("C770", "El riego que se enciende con la tierra húmeda",
     "En décimo grado, los estudiantes montaron un sistema de riego automático para la huerta escolar con un sensor de humedad, una placa programable y una electrobomba. Desde hace una semana la bomba se enciende aunque la tierra está húmeda. La docente de Tecnología quiere aprovechar la situación con una actividad que corresponda al desempeño de detección de fallas que la Guía 30 propone para décimo a undécimo, y no al que propone para octavo a noveno.")
item("caso", "Q899", "C770", "DIS-FALLAS", 3, "Detección de fallas según el grupo de grados",
     "La actividad que mejor corresponde al desempeño de décimo a undécimo es pedir a los estudiantes que",
     [("describan la falla, formulen hipótesis sobre su causa, las prueben por descarte y propongan cómo repararla.",
       "Es correcta. Corresponde al estándar de décimo a undécimo: detectar, describir y formular hipótesis sobre fallas en sistemas tecnológicos sencillos, siguiendo un proceso de prueba y descarte, y proponer estrategias para repararlas. La formulación de hipótesis es lo que marca el avance."),
      ("ubiquen la falla en el sistema mediante prueba y descarte y luego propongan soluciones para el riego.",
       "Es incorrecta. Es una buena actividad, pero corresponde al estándar de octavo a noveno: detectar fallas en sistemas tecnológicos sencillos mediante prueba y descarte y proponer soluciones. Le falta describir la falla y formular hipótesis, que la Guía 30 agrega en décimo a undécimo."),
      ("comparen sistemas de riego comerciales según características, costos y eficiencia, y elijan el mejor.",
       "Es incorrecta. Comparar soluciones según características, costos y eficiencia es otro desempeño de la Guía 30, de octavo a noveno, y no trabaja la detección de fallas: reemplaza el sistema en lugar de diagnosticar qué le pasa.")],
     "A",
     "La Guía 30 gradúa la detección de fallas por grupos de grados. En octavo a noveno, el estudiante detecta fallas en sistemas tecnológicos sencillos mediante prueba y descarte y propone soluciones. En décimo a undécimo se agrega un paso de razonamiento: describir la falla y formular hipótesis sobre ella, siguiendo un proceso de prueba y descarte, para proponer estrategias de reparación. Por eso, aunque ubicar la falla por descarte es valioso, solo la actividad que incluye describir y formular hipótesis responde a lo que pide el caso. En la CNSC, cuando el enunciado nombra un grupo de grados, compare los verbos del estándar: el nivel superior suele agregar análisis o explicación.",
     "Guía 30 MEN (2008), estándares de octavo a noveno y de décimo a undécimo", "Fallas: 8.°-9.° detecta por prueba y descarte; 10.°-11.° además describe y formula hipótesis.",
     [(G30, T30_1011, "Guía 30 MEN (2008), estándares de décimo a undécimo"),
      (G30, T30_89, "Guía 30 MEN (2008), estándares de octavo a noveno")])

TOC = "Las evidencias de aprendizaje están organizadas según una progresión interna que van desde la detección de fallas en un producto tecnológico, por ejemplo, cuando un niño dice que un juguete no funciona, hasta la presentación de alternativas de solución novedosas e innovadoras"
TOC2 = "Se centra en el estudio, reflexión, comprensión y manejo de los actos de diseño, descubrimiento, creación, proposición y transformación de la realidad cotidiana en soluciones tecnológicas"
UOC = "Orientaciones Curriculares T&I (2022), 3.3.1.3. Solución de problemas con Tecnología e Informática"
caso("C771", "Dos evidencias en la malla curricular",
     "Al construir la malla curricular de Tecnología e Informática de primero a undécimo con las Orientaciones Curriculares de 2022, un colega ubica la evidencia «el niño dice que un juguete no funciona» en el componente Uso y apropiación, y la evidencia «presenta alternativas de solución novedosas e innovadoras» en el componente Naturaleza y evolución. La docente de Tecnología revisa la descripción de los cuatro componentes antes de aprobar la malla.")
item("caso", "Q900", "C771", "DIS-COMP", 2, "Ubicación de evidencias en los componentes del área",
     "Según las Orientaciones Curriculares, la ubicación adecuada de ambas evidencias es",
     [("el componente Solución de problemas, como extremos de una progresión que va de las fallas a soluciones innovadoras.",
       "Es correcta. Las Orientaciones describen el componente Solución de problemas con Tecnología e Informática con una progresión interna que va desde la detección de fallas, como cuando un niño dice que un juguete no funciona, hasta las alternativas de solución novedosas e innovadoras."),
      ("el componente Tecnología, Informática y Sociedad, porque las dos evidencias evalúan productos y sus impactos.",
       "Es incorrecta. Ese componente se centra en las dimensiones ética, política y crítica frente a los productos tecnológicos y sus impactos. Las Orientaciones ubican la detección de fallas y las soluciones innovadoras en Solución de problemas."),
      ("dos componentes distintos: la falla del juguete en Uso y apropiación, y las soluciones innovadoras en Solución de problemas.",
       "Es incorrecta. Acierta en una de las dos ubicaciones, pero separa lo que las Orientaciones presentan como una sola progresión interna del mismo componente: de la detección de fallas a las alternativas innovadoras, ambas en Solución de problemas.")],
     "B",
     "Las Orientaciones Curriculares de Tecnología e Informática (2022) organizan el área en cuatro componentes. El de Solución de problemas con Tecnología e Informática se centra en el diseño, la creación y la transformación de la realidad cotidiana en soluciones tecnológicas, y sus evidencias siguen una progresión interna: desde la detección de fallas en un producto tecnológico, por ejemplo cuando un niño dice que un juguete no funciona, hasta la presentación de alternativas de solución novedosas e innovadoras. Por eso ambas evidencias van en el mismo componente, en grados distintos. En la CNSC, una progresión dentro de un componente no se reparte entre componentes diferentes.",
     UOC, "Solución de problemas: progresión desde detectar fallas (el juguete no funciona) hasta proponer soluciones innovadoras.",
     [(OC, TOC, UOC), (OC, TOC2, UOC)])

# ---------------- NOR-SIST · Ley 1620, arts. 10 y 13 ----------------
T13_3 = "Promover la vinculación de los establecimientos educativos a estrategias, programas y actividades de convivencia y construcción de ciudadanía que se adelanten en la región y que respondan a las necesidades de su comunidad educativa."
T10_2 = "Garantizar que la Ruta de Atención Integral para la Convivencia Escolar sea apropiada e implementada adecuadamente en la jurisdicción respectiva, por las entidades que hacen parte del Sistema en el marco de sus responsabilidades."
T10_10 = "Formular recomendaciones para garantizar el adecuado funcionamiento del Sistema en el nivel municipal, distrital o departamental."
caso("C772", "El plan de trabajo del comité escolar",
     "En la primera sesión del año del comité escolar de convivencia de una institución oficial de Yopal, la docente de Tecnología, que lidera procesos de convivencia, recibe tres propuestas para el plan de trabajo. Un integrante advierte que algunas de ellas corresponden al comité municipal de convivencia escolar y no al comité de la institución, y pide revisarlas con la Ley 1620 de 2013 antes de aprobar el plan.")
item("caso", "Q901", "C772", "NOR-SIST", 3, "Funciones del comité escolar frente al comité municipal",
     "De acuerdo con los artículos 10 y 13 de la Ley 1620 de 2013, la propuesta que corresponde al comité escolar de convivencia es",
     [("promover la vinculación de la institución a estrategias y programas de convivencia que se adelanten en la región.",
       "Es correcta. Es la función 3 del artículo 13: promover la vinculación de los establecimientos a estrategias, programas y actividades de convivencia que se adelanten en la región. La mención de «la región» no la convierte en función del comité municipal."),
      ("garantizar que las entidades del Sistema en el municipio apropien e implementen adecuadamente la Ruta de Atención.",
       "Es incorrecta. Es la función 2 del artículo 10, propia de los comités municipales, distritales o departamentales: garantizar que la Ruta sea apropiada e implementada en su jurisdicción por las entidades del Sistema. El comité escolar activa la Ruta en casos concretos."),
      ("formular recomendaciones para garantizar el buen funcionamiento del Sistema de convivencia en el municipio.",
       "Es incorrecta. Es la función 10 del artículo 10, que corresponde a los comités municipales, distritales o departamentales. El comité escolar actúa en el establecimiento y no formula recomendaciones sobre el Sistema en el nivel municipal.")],
     "C",
     "La Ley 1620 de 2013 reparte funciones por niveles. El artículo 10 asigna a los comités municipales, distritales o departamentales tareas sobre el territorio, como garantizar que las entidades del Sistema apropien e implementen la Ruta en su jurisdicción o formular recomendaciones para el funcionamiento del Sistema en ese nivel. El artículo 13 asigna al comité escolar tareas en el establecimiento, entre ellas promover que la institución se vincule a estrategias y programas de convivencia que se adelanten en la región. El error típico es pensar que toda mención a la región o al territorio es del comité municipal. En la CNSC, pregúntese sobre quién recae la acción: el establecimiento o las entidades del territorio.",
     "Ley 1620 de 2013, arts. 10 y 13", "Comité escolar: vincula el colegio a programas de la región. Comité municipal: garantiza la Ruta y recomienda sobre el Sistema en su territorio.",
     [(L1620, T13_3, "Ley 1620 de 2013, art. 13, numeral 3"), (L1620, T10_2, "Ley 1620 de 2013, art. 10, numeral 2"),
      (L1620, T10_10, "Ley 1620 de 2013, art. 10, numeral 10")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F70" for i in items) else []
lote = {"id": "2026-12-26", "fecha": "2026-12-26", "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-26.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F70" for i in cq) else []
    cuar = {"id": "2026-12-26", "fecha": "2026-12-26", "motivo": MOTIVO if "MOTIVO" in globals() else "", "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-26.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
