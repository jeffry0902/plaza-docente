"""Lote 2026-12-19 (lecturas L183, L184, L185, L186; ficha F62 sobre L186; DIS-DIDAC, NOR-SIST, DIS-COMP, DIS-SEG)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; L1620 = "ley_1620_2013"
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


# ---------------- L183 · Ley 1098 de 2006, arts. 57 a 59 ----------------
U57 = "Ley 1098 de 2006, art. 57"; U58 = "Ley 1098 de 2006, art. 58"; U59 = "Ley 1098 de 2006, art. 59"
T57a = "La ubicación en hogar de paso es la ubicación inmediata y provisional del niño, niña o adolescente con familias que forman parte de la red de hogares de paso. Procede la medida cuando no aparezcan los padres, parientes o las personas responsables de su cuidado y atención."
T57b = "La ubicación en Hogar de Paso es una medida transitoria, y su duración no podrá exceder de ocho (8) días hábiles, término en el cual la autoridad competente debe decretar otra medida de protección."
T58a = "Se entiende por red de hogares de paso el grupo de familias registradas en el programa de protección de los niños, las niñas y los adolescentes, que están dispuestas a acogerlos, de manera voluntaria y subsidiada por el Estado, en forma inmediata, para brindarles el cuidado y atención necesarios."
T58b = "En todos los distritos, municipios y territorios indígenas del territorio nacional, los gobernadores, los alcaldes, con la asistencia técnica del Instituto Colombiano de Bienestar Familiar, organizarán las redes de hogares de paso"
T59a = "Esta medida se decretará por el menor tiempo posible de acuerdo a las circunstancias y los objetivos que se persiguen sin que pueda exceder de seis (6) meses. El Defensor de Familia podrá prorrogarla, por causa justificada, hasta por un término igual al inicial, previo concepto favorable del jefe jurídico de la dirección regional del Instituto Colombiano de Bienestar Familiar."
T59b = "En ningún caso podrá otorgarse a personas residentes en el exterior"
T59p = "En el caso de los niños, niñas y adolescentes indígenas, se propenderá como primera opción, la ubicación del menor en una familia indígena."

caso("C631", "Nadie llegó por Sara",
     "Durante una emergencia por inundación en un barrio de Yopal, Sara, estudiante de 3.° de una institución oficial, queda en la sede al final de la jornada sin que aparezcan sus padres, parientes ni otra persona responsable de su cuidado. La autoridad competente la ubica en un hogar de paso. La docente de Tecnología, que es su directora de grupo, quiere saber cuánto puede durar esa medida para organizar el acompañamiento académico de la niña.")
item("caso", "Q757", "C631", "NOR-DERECHOS", 2, "Procedencia y duración de la ubicación en hogar de paso",
     "Según el artículo 57 de la Ley 1098 de 2006, la ubicación de Sara en un hogar de paso",
     [("A", "es una medida transitoria que no puede exceder de ocho días hábiles, término en que se decreta otra medida.",
       "Es correcta. El artículo 57 define el hogar de paso como ubicación inmediata y provisional, procedente cuando no aparecen los padres ni los responsables, y fija que no podrá exceder de ocho días hábiles, término en el cual se debe decretar otra medida."),
      ("B", "es una medida transitoria que no puede exceder de seis meses, prorrogable por el Defensor de Familia.",
       "Es incorrecta. Confunde el hogar de paso con el hogar sustituto. El término de seis meses prorrogable por el Defensor de Familia corresponde al artículo 59; el hogar de paso, según el artículo 57, no supera ocho días hábiles."),
      ("C", "es una medida transitoria que dura hasta que aparezcan sus padres, sin un término máximo fijado.",
       "Es incorrecta. Acierta en que la medida es transitoria y en que procede porque no aparecen los padres, pero ignora el límite legal. El artículo 57 fija un máximo de ocho días hábiles, al cabo de los cuales la autoridad debe decretar otra medida.")],
     "A",
     "El artículo 57 de la Ley 1098 de 2006 regula la ubicación en hogar de paso: es la ubicación inmediata y provisional del niño con familias que forman parte de la red de hogares de paso, y procede cuando no aparecen los padres, parientes o responsables de su cuidado, como le ocurre a Sara. La norma insiste en su carácter transitorio y pone un límite preciso: no podrá exceder de ocho días hábiles, término en el cual la autoridad competente debe decretar otra medida de protección. En la CNSC es frecuente que se confundan los términos de las medidas: ocho días hábiles para el hogar de paso y seis meses para el hogar sustituto.",
     U57, "Hogar de paso: inmediato y provisional, cuando no aparecen los responsables; máximo ocho días hábiles.",
     [(L1098, T57a, U57), (L1098, T57b, U57)])

caso("C632", "Pocas familias en la red",
     "En una reunión del comité escolar de convivencia de una institución oficial de Yopal, la orientadora comenta que en el municipio hay pocas familias registradas para acoger de inmediato a niños que se quedan sin cuidador. Un docente propone que cada institución educativa organice su propia red de hogares de paso con las familias voluntarias de su comunidad. La docente de Tecnología consulta el Código de la Infancia y la Adolescencia antes de opinar.")
item("caso", "Q758", "C632", "NOR-DERECHOS", 2, "Quién organiza las redes de hogares de paso",
     "Según el artículo 58 de la Ley 1098 de 2006, organizar las redes de hogares de paso corresponde",
     [("A", "a las instituciones educativas, con el apoyo de las familias voluntarias de cada comunidad educativa.",
       "Es incorrecta. Es la propuesta del docente. El artículo 58 no asigna esta tarea a los establecimientos educativos, sino a los gobernadores y alcaldes con asistencia técnica del ICBF, que además fijan el registro, el reglamento y los controles."),
      ("B", "a los gobernadores y alcaldes, con la asistencia técnica del Instituto Colombiano de Bienestar Familiar.",
       "Es correcta. El artículo 58 dispone que en todos los distritos, municipios y territorios indígenas los gobernadores y los alcaldes, con la asistencia técnica del ICBF, organizarán las redes de hogares de paso y establecerán su registro y seguimiento."),
      ("C", "al Instituto Colombiano de Bienestar Familiar, con la asistencia técnica de las comisarías de familia.",
       "Es incorrecta. Invierte los papeles. El ICBF no organiza directamente las redes según el artículo 58: presta asistencia técnica a los gobernadores y alcaldes, que son quienes las organizan en cada territorio.")],
     "B",
     "El artículo 58 de la Ley 1098 de 2006 define la red de hogares de paso como el grupo de familias registradas en el programa de protección, dispuestas a acoger niños de manera voluntaria y subsidiada por el Estado, en forma inmediata. La misma norma asigna la responsabilidad de organizarlas: en todos los distritos, municipios y territorios indígenas lo harán los gobernadores y los alcaldes, con la asistencia técnica del ICBF, y establecerán el registro, el reglamento, los recursos, los criterios de selección y los mecanismos de seguimiento de las familias. La institución educativa puede informar y articularse, pero no organiza la red. En la CNSC, distinga quién organiza y quién asiste técnicamente.",
     U58, "Redes de hogares de paso: las organizan gobernadores y alcaldes, con asistencia técnica del ICBF.",
     [(L1098, T58a, U58), (L1098, T58b, U58)])

caso("C633", "Casi seis meses",
     "Julián, estudiante de 7.° de una institución oficial de Yopal, vive en un hogar sustituto desde hace casi seis meses por decisión de la autoridad competente. En la sala de profesores, un docente asegura que la medida «se vence» y que Julián tendrá que volver de inmediato con su familia de origen; otro afirma que puede prolongarse cuantas veces haga falta. La docente de Tecnología, su directora de grupo, revisa lo que dice la ley.")
item("caso", "Q759", "C633", "NOR-DERECHOS", 3, "Término y prórroga de la ubicación en hogar sustituto",
     "Según el artículo 59 de la Ley 1098 de 2006, al cumplirse el término inicial de la medida",
     [("A", "la medida termina sin prórroga posible, y el comisario debe ordenar el regreso de Julián con su familia de origen.",
       "Es incorrecta. Es la postura del primer docente. El artículo 59 fija un máximo de seis meses, pero permite que el Defensor de Familia prorrogue la medida por causa justificada, de modo que no termina de forma automática."),
      ("B", "el Defensor de Familia puede prorrogarla, por causa justificada, cuantas veces sea necesario hasta la mayoría de edad.",
       "Es incorrecta. Es la postura del segundo docente. Acierta en que hay prórroga y en quién la decide, pero el artículo 59 la limita a un término igual al inicial y exige concepto favorable previo del jefe jurídico regional del ICBF."),
      ("C", "el Defensor de Familia puede prorrogarla, por causa justificada, hasta por otros seis meses, con concepto del ICBF.",
       "Es correcta. El artículo 59 dispone que la medida no puede exceder de seis meses y que el Defensor de Familia podrá prorrogarla por causa justificada hasta por un término igual al inicial, previo concepto favorable del jefe jurídico regional del ICBF.")],
     "C",
     "El artículo 59 de la Ley 1098 de 2006 define el hogar sustituto como una medida de protección provisional: el niño se ubica en una familia que se compromete a cuidarlo en sustitución de la familia de origen. Se decreta por el menor tiempo posible y no puede exceder de seis meses. Sin embargo, el Defensor de Familia puede prorrogarla por causa justificada, hasta por un término igual al inicial, previo concepto favorable del jefe jurídico de la dirección regional del ICBF. Por eso ninguno de los dos docentes tiene razón: la medida no termina automáticamente ni puede prorrogarse sin límite. En la CNSC, las respuestas correctas suelen reunir todas las condiciones de la norma: quién, por qué causa y hasta cuándo.",
     U59, "Hogar sustituto: máximo seis meses; prórroga por el Defensor de Familia, con causa justificada, hasta por un término igual.",
     [(L1098, T59a, U59)])

caso("C634", "Una niña sikuani",
     "Mariela, estudiante sikuani de 5.° de una sede de una institución oficial de Yopal, necesita una medida de ubicación en hogar sustituto. En el comité escolar de convivencia se comenta que una tía de la niña que vive en Venezuela ofrece recibirla, y que también hay familias de la red municipal sin pertenencia étnica disponibles. La docente de Tecnología, que conoce a Mariela, pregunta qué orienta la ley sobre la familia que debe acogerla.")
item("caso", "Q760", "C634", "NOR-DERECHOS", 3, "Hogar sustituto para niños indígenas y prohibición de residentes en el exterior",
     "Según el artículo 59 de la Ley 1098 de 2006, para la ubicación de Mariela en hogar sustituto se debe",
     [("A", "preferir a la tía por ser su familiar, siempre que la autoridad autorice de forma expresa la salida del país de la niña.",
       "Es incorrecta. Mezcla dos reglas del artículo 59. La autorización expresa se refiere a la salida del país del niño en la medida, pero la norma dice que en ningún caso el hogar sustituto podrá otorgarse a personas residentes en el exterior, como la tía."),
      ("B", "propender, como primera opción, por una familia indígena, y no otorgar la medida a personas residentes en el exterior.",
       "Es correcta. El parágrafo del artículo 59 dispone que, para niños indígenas, se propenderá como primera opción por su ubicación en una familia indígena, y el mismo artículo prohíbe otorgar la medida a personas residentes en el exterior."),
      ("C", "preferir a cualquier familia de la red municipal, porque la ley no hace distinción por la pertenencia étnica del niño.",
       "Es incorrecta. Desconoce el parágrafo del artículo 59, que sí distingue: para los niños, niñas y adolescentes indígenas se propenderá como primera opción por una familia indígena, a la que el ICBF también asegura el aporte mensual.")],
     "B",
     "El artículo 59 de la Ley 1098 de 2006 contiene dos reglas que se aplican al caso de Mariela. Primera: el hogar sustituto en ningún caso podrá otorgarse a personas residentes en el exterior, ni el niño podrá salir del país sin autorización expresa de la autoridad competente; por eso la tía que vive en Venezuela no puede ser hogar sustituto. Segunda: su parágrafo establece que, en el caso de niños indígenas, se propenderá como primera opción por la ubicación en una familia indígena. Así se protege la identidad cultural de la niña. En la CNSC, los casos con enfoque diferencial suelen tener la respuesta en el parágrafo de la norma.",
     U59, "Hogar sustituto: nunca a residentes en el exterior; para niños indígenas, primero una familia indígena.",
     [(L1098, T59p, U59), (L1098, T59b, U59)])

# ---------------- L184 · Ley 115 de 1994, arts. 106 a 110 ----------------
U107 = "Ley 115 de 1994, art. 107"; U108 = "Ley 115 de 1994, art. 108"; U109 = "Ley 115 de 1994, art. 109"; U110 = "Ley 115 de 1994, art. 110"
T107a = "Es ilegal el nombramiento o vinculación de personal docente o administrativo que se haga por fuera de la planta aprobada por las entidades territoriales o sin el cumplimiento de los requisitos establecidos en el artículo 105 de la presente Ley."
T107b = "Los nombramientos ilegales no producen efecto alguno y el nominador que así lo hiciere, incurrirá en causal de mala conducta sancionable con la destitución del cargo."
T108 = "En las áreas de la educación media técnica para las cuales se demuestre la carencia de personas licenciadas o escalafonadas con experiencia en el área, podrán ejercer la docencia los profesionales egresados de la educación superior en campos afines. Para el ingreso posterior al Escalafón Nacional Docente, se exigirá el cumplimiento de los requisitos correspondientes."
T109a = "La formación de educadores tendrá como fines generales:"
T109b = "Desarrollar la teoría y la práctica pedagógica como parte fundamental del saber del educador;"
T110a = "La enseñanza estará a cargo de personas de reconocida idoneidad moral, ética, pedagógica y profesional."
T110b = "La responsabilidad de dicho mejoramiento será de los propios educadores, de la Nación, de las entidades territoriales y de las instituciones educativas."

caso("C635", "Un nombramiento rápido",
     "En una sede rural de una institución oficial de Yopal falta docente de Tecnología. Un concejal propone que la administración nombre de inmediato a un ingeniero conocido, sin concurso y por fuera de la planta de personal aprobada, «mientras se resuelve la vacante». La docente de Tecnología de la sede principal, que preside la asociación de docentes, consulta la Ley General de Educación para responder en la reunión.")
item("caso", "Q761", "C635", "NOR-ESTATUTO", 2, "Efectos de un nombramiento por fuera de la planta aprobada",
     "Según el artículo 107 de la Ley 115 de 1994, ese nombramiento",
     [("A", "sería válido si hay disponibilidad presupuestal, aunque el nominador debería justificarlo ante la secretaría.",
       "Es incorrecta. La disponibilidad presupuestal es un requisito adicional de todo nombramiento, pero no lo vuelve legal. El artículo 107 declara ilegal la vinculación hecha por fuera de la planta aprobada o sin los requisitos del artículo 105."),
      ("B", "sería ilegal y no produciría efecto alguno, y quien lo hiciera incurriría en causal de mala conducta.",
       "Es correcta. El artículo 107 dispone que es ilegal el nombramiento por fuera de la planta aprobada o sin los requisitos del artículo 105, que no produce efecto alguno y que el nominador incurre en causal de mala conducta sancionable con destitución."),
      ("C", "sería anulable solo si otro aspirante lo demanda, y mientras tanto el ingeniero podría ejercer el cargo.",
       "Es incorrecta. Supone que el nombramiento produce efectos hasta que alguien lo impugne. El artículo 107 es expreso: los nombramientos ilegales no producen efecto alguno, y además generan responsabilidad para el nominador.")],
     "B",
     "El artículo 107 de la Ley 115 de 1994 protege el orden de la carrera docente. Es ilegal el nombramiento o vinculación de personal docente o administrativo que se haga por fuera de la planta aprobada por las entidades territoriales o sin cumplir los requisitos del artículo 105, que exige concurso y requisitos legales. Las consecuencias son tres: el nombramiento no produce efecto alguno, el nominador incurre en causal de mala conducta sancionable con destitución y los costos ilegales generan responsabilidad económica personal. La urgencia de cubrir la vacante no cambia esa regla. En la CNSC, ante atajos administrativos, la respuesta correcta es la que respeta la planta aprobada y el mérito.",
     U107, "Nombramiento por fuera de la planta o sin requisitos: ilegal, sin efecto alguno y causal de mala conducta.",
     [(L115, T107a, U107), (L115, T107b, U107)])

caso("C636", "Media técnica sin licenciados",
     "Una institución oficial rural de Yopal ofrece media técnica en desarrollo de software. Tras una convocatoria, la secretaría de educación demostró que no hay personas licenciadas ni escalafonadas con experiencia en esa área dispuestas a trabajar allí. Se propone que una ingeniera de sistemas, egresada de la universidad, asuma las clases de programación de la media técnica. Ella pregunta qué implica esa vinculación para su situación en el escalafón.")
item("caso", "Q762", "C636", "NOR-ESTATUTO", 3, "Excepción para ejercer la docencia en la media técnica",
     "De acuerdo con el artículo 108 de la Ley 115 de 1994, la situación de la ingeniera es que",
     [("A", "puede ejercer la docencia por la carencia demostrada, y luego ingresa al escalafón cumpliendo los requisitos exigidos.",
       "Es correcta. El artículo 108 permite que, en áreas de la media técnica con carencia demostrada de licenciados o escalafonados con experiencia, ejerzan la docencia profesionales de campos afines, y exige cumplir los requisitos correspondientes para el ingreso posterior al escalafón."),
      ("B", "puede ejercer la docencia por la carencia demostrada, y con ello queda inscrita en el escalafón sin otros requisitos.",
       "Es incorrecta. Acierta en la excepción, pero le atribuye un efecto que la norma no da. El artículo 108 aclara que para el ingreso posterior al Escalafón Nacional Docente se exigirá el cumplimiento de los requisitos correspondientes."),
      ("C", "puede ejercer la docencia en cualquier área de la básica o la media, siempre que su título sea de un campo afín.",
       "Es incorrecta. Amplía la excepción más allá de lo que permite la ley. El artículo 108 la limita a las áreas de la educación media técnica en las que se demuestre la carencia de licenciados o escalafonados con experiencia.")],
     "A",
     "El artículo 108 de la Ley 115 de 1994 establece una excepción para ejercer la docencia con dos condiciones: que se trate de áreas de la educación media técnica y que se demuestre la carencia de personas licenciadas o escalafonadas con experiencia en el área. Cumplidas ambas, pueden ejercer la docencia profesionales egresados de la educación superior en campos afines, como la ingeniera de sistemas en programación. Pero la excepción no la incorpora automáticamente a la carrera: para el ingreso posterior al Escalafón Nacional Docente se exige el cumplimiento de los requisitos correspondientes. En la CNSC, desconfíe de las opciones que convierten una excepción en una regla general.",
     U108, "Media técnica con carencia demostrada: pueden enseñar profesionales afines; el escalafón exige luego sus requisitos.",
     [(L115, T108, U108)])

caso("C637", "La formación en inteligencia artificial",
     "La docente de Tecnología de una institución oficial de Yopal quiere actualizarse en el uso pedagógico de la inteligencia artificial. Cuando lo comenta, un colega le dice que no gaste su tiempo, porque el mejoramiento profesional de los docentes es asunto exclusivo del Ministerio de Educación; otro opina lo contrario: que es un asunto exclusivamente personal de cada educador. Ella decide revisar la Ley General de Educación.")
item("caso", "Q763", "C637", "NOR-ESTATUTO", 2, "Responsables del mejoramiento profesional de los educadores",
     "Según el artículo 110 de la Ley 115 de 1994, la responsabilidad del mejoramiento profesional de los educadores es",
     [("A", "exclusiva del Gobierno Nacional, que debe crear y financiar los programas de formación de los educadores.",
       "Es incorrecta. Es una verdad a medias: el artículo 110 dice que el Gobierno Nacional creará las condiciones para facilitar el mejoramiento profesional, pero no le asigna la responsabilidad en forma exclusiva, sino compartida con otros actores."),
      ("B", "compartida por los propios educadores, la Nación, las entidades territoriales y las instituciones educativas.",
       "Es correcta. El artículo 110 establece que la responsabilidad del mejoramiento profesional será de los propios educadores, de la Nación, de las entidades territoriales y de las instituciones educativas, para ofrecer un servicio educativo de calidad."),
      ("C", "exclusiva de cada educador, que debe costear su formación para conservar la idoneidad exigida en el cargo.",
       "Es incorrecta. Acierta en que el educador es responsable de su mejoramiento, pero omite a los demás responsables. El artículo 110 incluye también a la Nación, las entidades territoriales y las instituciones educativas.")],
     "B",
     "El artículo 110 de la Ley 115 de 1994 parte de una exigencia: la enseñanza estará a cargo de personas de reconocida idoneidad moral, ética, pedagógica y profesional. Para sostener esa idoneidad, el Gobierno Nacional creará las condiciones necesarias que faciliten el mejoramiento profesional de los educadores, con el fin de ofrecer un servicio de calidad. Sin embargo, la ley reparte la responsabilidad: será de los propios educadores, de la Nación, de las entidades territoriales y de las instituciones educativas. Por eso ninguno de los dos colegas tiene razón. En la CNSC, cuando una opción usa la palabra «exclusiva», verifique si la norma en realidad reparte la responsabilidad.",
     U110, "Mejoramiento profesional: responsabilidad compartida de educadores, Nación, entidades territoriales e instituciones.",
     [(L115, T110b, U110), (L115, T110a, U110)])

caso("C638", "«La pedagogía es relleno»",
     "En la inducción de los docentes recién nombrados en una institución oficial de Yopal, una ingeniera que asumirá Tecnología e Informática comenta que su dominio de la programación basta para enseñar y que los cursos de pedagogía «son relleno». El rector le responde que la Ley General de Educación señala los fines de la formación de educadores y le pide revisar el artículo correspondiente.")
item("caso", "Q764", "C638", "PED-CURR", 2, "Fines de la formación de educadores",
     "Según el artículo 109 de la Ley 115 de 1994, uno de los fines generales de la formación de educadores es",
     [("A", "desarrollar el saber disciplinar específico como parte suficiente y principal del saber del educador.",
       "Es incorrecta. Coincide con la opinión de la ingeniera. El artículo 109 sí menciona fortalecer la investigación en el saber específico, pero no lo presenta como suficiente: incluye la teoría y la práctica pedagógica como parte fundamental del saber del educador."),
      ("B", "desarrollar la práctica pedagógica como un complemento opcional del saber disciplinar del educador.",
       "Es incorrecta. Reconoce la práctica pedagógica, pero la rebaja a complemento opcional. El literal b del artículo 109 dice que la teoría y la práctica pedagógica son parte fundamental del saber del educador, no un añadido voluntario."),
      ("C", "desarrollar la teoría y la práctica pedagógica como parte fundamental del saber del educador.",
       "Es correcta. El literal b del artículo 109 fija como fin general de la formación de educadores desarrollar la teoría y la práctica pedagógica como parte fundamental del saber del educador, lo que contradice la idea de que la pedagogía es relleno.")],
     "C",
     "El artículo 109 de la Ley 115 de 1994 enumera los fines generales de la formación de educadores: formar un educador de la más alta calidad científica y ética; desarrollar la teoría y la práctica pedagógica como parte fundamental del saber del educador; fortalecer la investigación en el campo pedagógico y en el saber específico; y preparar educadores de pregrado y posgrado. Para la ley, el docente no es solo un experto en su disciplina: la pedagogía es parte fundamental de su saber. Este punto es clave para profesionales no licenciados que ingresan por concurso, como en Tecnología e Informática. En la CNSC, la respuesta correcta suele integrar el saber disciplinar con el saber pedagógico.",
     U109, "Fin de la formación docente: la teoría y la práctica pedagógica son parte fundamental del saber del educador.",
     [(L115, T109b, U109), (L115, T109a, U109)])

# ---------------- L185 · Ley 1098 de 2006, arts. 60 a 64 ----------------
U60 = "Ley 1098 de 2006, art. 60"; U62 = "Ley 1098 de 2006, art. 62"; U63 = "Ley 1098 de 2006, art. 63"; U64 = "Ley 1098 de 2006, art. 64, num. 3"; U61 = "Ley 1098 de 2006, art. 61"
T60 = "Cuando un niño, una niña o un adolescente sea víctima de cualquier acto que vulnere sus derechos de protección, de su integridad personal, o sea víctima de un delito, o cuando se trate de una adolescente o mujer mayor de 18 años embarazada, deberán vincularse a un programa de atención especializada que asegure el restablecimiento de sus derechos."
T61 = "La adopción es, principalmente y por excelencia, una medida de protección a través de la cual, bajo la suprema vigilancia del Estado, se establece de manera irrevocable, la relación paterno filial entre personas que no la tienen por naturaleza."
T62a = "La autoridad central en materia de adopción es el Instituto Colombiano de Bienestar Familiar."
T62b = "Solamente podrán desarrollar programas de adopción, el Instituto Colombiano de Bienestar Familiar y las instituciones debidamente autorizadas por éste."
T63 = "Sólo podrán adoptarse los menores de 18 años declarados en situación de adoptabilidad, o aquellos cuya adopción haya sido consentida previamente por sus padres."
T64 = "El adoptivo llevará como apellidos los de los adoptantes. En cuanto al nombre, sólo podrá ser modificado cuando el adoptado sea menor de tres (3) años, o consienta en ello, o el Juez encontrare justificadas las razones de su cambio."

caso("C639", "Lo que Laura contó",
     "Laura, de 16 años, estudiante de 10.° de una institución oficial de Yopal, se queda después de la clase de Tecnología y le cuenta a la docente que está embarazada y que tiene miedo de decírselo a su familia. La docente la escucha con respeto, le asegura que no está sola y, antes de informar al orientador según el protocolo institucional, revisa qué establece el Código de la Infancia y la Adolescencia para esta situación.")
item("caso", "Q765", "C639", "NOR-DERECHOS", 2, "Vinculación a programas de atención especializada",
     "Según el artículo 60 de la Ley 1098 de 2006, la situación de Laura implica que",
     [("A", "debe trasladarse a una modalidad de educación flexible mientras dura el embarazo, para proteger su salud.",
       "Es incorrecta. El artículo 60 no ordena retirar a la adolescente de la oferta regular. Trasladarla sin necesidad afectaría su derecho a la educación; lo que la norma exige es vincularla a un programa de atención especializada que asegure sus derechos."),
      ("B", "debe ser atendida solo por su familia, porque el embarazo es un asunto privado que no involucra a la escuela.",
       "Es incorrecta. Desconoce que el artículo 60 menciona expresamente a la adolescente embarazada entre quienes deben vincularse a un programa de atención especializada. No es un asunto que la escuela pueda ignorar ni dejar solo a la familia."),
      ("C", "debe vincularse a un programa de atención especializada que asegure el restablecimiento de sus derechos.",
       "Es correcta. El artículo 60 dispone que, cuando se trate de una adolescente embarazada, deberá vincularse a un programa de atención especializada que asegure el restablecimiento de sus derechos, como ocurre con las víctimas de vulneraciones o de delitos.")],
     "C",
     "El artículo 60 de la Ley 1098 de 2006 enumera las situaciones en que un niño, niña o adolescente debe vincularse a un programa de atención especializada que asegure el restablecimiento de sus derechos: cuando es víctima de actos que vulneran sus derechos de protección o su integridad, cuando es víctima de un delito y cuando se trata de una adolescente o mujer mayor de 18 años embarazada. Laura está en el último supuesto. La docente actúa bien al escucharla sin juzgar y seguir el protocolo institucional, que permite activar la atención. En la CNSC, la respuesta correcta protege los derechos de la estudiante y nunca la excluye de la escuela.",
     U60, "Adolescente embarazada: debe vincularse a un programa de atención especializada que restablezca sus derechos.",
     [(L1098, T60, U60)])

caso("C640", "La fundación de las redes sociales",
     "En una reunión de padres de familia de una institución oficial de Yopal, una madre cuenta que vio en redes sociales una fundación que ofrece «entregar niños en adopción» de manera rápida y sin trámites ante el Estado. Otra madre opina que, si la fundación está legalmente constituida, no habría ningún problema. La docente de Tecnología, que dirige un taller sobre información falsa en internet, aprovecha para consultar el Código de la Infancia y la Adolescencia.")
item("caso", "Q766", "C640", "NOR-DERECHOS", 2, "Autoridad central y programas de adopción",
     "Según el artículo 62 de la Ley 1098 de 2006, los programas de adopción",
     [("A", "solo pueden desarrollarlos el ICBF y las instituciones que hayan sido debidamente autorizadas por este.",
       "Es correcta. El artículo 62 establece que la autoridad central en materia de adopción es el ICBF y que solamente podrán desarrollar programas de adopción el ICBF y las instituciones debidamente autorizadas por este. Una fundación sin esa autorización no puede hacerlo."),
      ("B", "pueden desarrollarlos las fundaciones legalmente constituidas, siempre que informen después al ICBF.",
       "Es incorrecta. Es la opinión de la segunda madre. Estar legalmente constituida no basta: el artículo 62 exige que la institución esté debidamente autorizada por el ICBF, que es la autoridad central en materia de adopción."),
      ("C", "pueden desarrollarlos los juzgados de familia, que son la autoridad central en materia de adopción.",
       "Es incorrecta. Confunde la autoridad central. El artículo 62 dice expresamente que la autoridad central en materia de adopción es el Instituto Colombiano de Bienestar Familiar, y es este quien autoriza a las instituciones que desarrollan programas.")],
     "A",
     "El artículo 62 de la Ley 1098 de 2006 tiene dos reglas sencillas. La autoridad central en materia de adopción es el Instituto Colombiano de Bienestar Familiar, y solamente pueden desarrollar programas de adopción el ICBF y las instituciones debidamente autorizadas por este. Además, el artículo 61 recuerda que la adopción es una medida de protección que se establece bajo la suprema vigilancia del Estado y de manera irrevocable. Por eso una oferta en redes de «entregar niños» sin pasar por el Estado no es legal, aunque quien la haga sea una fundación constituida. En la CNSC, recuerde que la adopción siempre pasa por el ICBF o por quien él autorice.",
     U62, "Adopción: autoridad central el ICBF; solo el ICBF y las instituciones autorizadas por él desarrollan programas.",
     [(L1098, T62b, U62), (L1098, T62a, U62), (L1098, T61, U61)])

caso("C641", "«Yo lo crié»",
     "Una vecina acompaña desde hace años a Brayan, estudiante de 6.° de una institución oficial de Yopal, y asiste a las reuniones de padres en su nombre. Les dice a los docentes que piensa adoptarlo «porque prácticamente lo ha criado». Los padres de Brayan viven, no han consentido la adopción y no existe ninguna declaración de situación de adoptabilidad. La docente de Tecnología, directora de grupo, consulta la ley para orientarla.")
item("caso", "Q767", "C641", "NOR-DERECHOS", 2, "Procedencia de la adopción",
     "Según el artículo 63 de la Ley 1098 de 2006, para que Brayan pueda ser adoptado se requiere que",
     [("A", "la vecina demuestre que lo ha cuidado varios años y que tiene recursos suficientes para su manutención.",
       "Es incorrecta. El cuidado prolongado y los recursos pueden importar en otras etapas, pero no son lo que hace procedente la adopción. El artículo 63 exige la declaración de adoptabilidad o el consentimiento previo de los padres."),
      ("B", "haya sido declarado en situación de adoptabilidad, o que sus padres hayan consentido antes la adopción.",
       "Es correcta. El artículo 63 dispone que solo podrán adoptarse los menores de 18 años declarados en situación de adoptabilidad, o aquellos cuya adopción haya sido consentida previamente por sus padres. En el caso no se cumple ninguna de las dos condiciones."),
      ("C", "Brayan, por ser mayor de doce años, manifieste por escrito ante el colegio su deseo de ser adoptado por ella.",
       "Es incorrecta. Inventa un requisito que el artículo 63 no contempla. La opinión del niño es importante, pero la norma condiciona la adopción a la declaración de adoptabilidad o al consentimiento previo de los padres.")],
     "B",
     "El artículo 63 de la Ley 1098 de 2006 define cuándo procede la adopción: solo podrán adoptarse los menores de 18 años declarados en situación de adoptabilidad, o aquellos cuya adopción haya sido consentida previamente por sus padres. En el caso, los padres de Brayan viven, no han consentido y no hay declaración de adoptabilidad, de modo que la adopción no procede por el solo cariño o cuidado de la vecina. Esto no le resta valor a su acompañamiento, pero la docente debe orientarla con la norma. En la CNSC, identifique la condición legal exacta y descarte las opciones que la reemplazan por méritos personales.",
     U63, "Solo se adoptan menores declarados en adoptabilidad o con consentimiento previo de sus padres.",
     [(L1098, T63, U63)])

caso("C642", "¿Tomás o Santiago?",
     "Tomás, de 11 años, estudiante de 5.° de una institución oficial de Yopal, fue adoptado por una pareja. Los adoptantes piden a la secretaría que actualice los registros escolares con sus apellidos y que, además, cambie el nombre del niño por «Santiago», porque les gusta más. Tomás le dice a la docente de Tecnología que no quiere cambiar su nombre. La docente revisa los efectos jurídicos de la adopción en el Código de la Infancia y la Adolescencia.")
item("caso", "Q768", "C642", "NOR-DERECHOS", 3, "Efectos de la adopción sobre apellidos y nombre",
     "Según el artículo 64 de la Ley 1098 de 2006, respecto de la identidad de Tomás se debe tener en cuenta que",
     [("A", "llevará los apellidos de los adoptantes, y su nombre puede cambiarse por decisión de ellos como sus padres.",
       "Es incorrecta. Acierta en los apellidos, pero no en el nombre. Como Tomás tiene más de tres años, el artículo 64 solo permite cambiarle el nombre si él consiente o si el juez encuentra justificadas las razones; el gusto de los adoptantes no basta."),
      ("B", "conservará los apellidos de origen, y su nombre solo cambia si él consiente o si un juez lo justifica.",
       "Es incorrecta. Acierta en la regla del nombre, pero falla en los apellidos. El numeral 3 del artículo 64 dispone que el adoptivo llevará como apellidos los de los adoptantes, como efecto jurídico de la adopción."),
      ("C", "llevará los apellidos de los adoptantes, y su nombre solo cambia si él consiente o si un juez lo justifica.",
       "Es correcta. El numeral 3 del artículo 64 dispone que el adoptivo lleva los apellidos de los adoptantes y que el nombre solo podrá modificarse si es menor de tres años, si consiente o si el juez encuentra justificadas las razones.")],
     "C",
     "El numeral 3 del artículo 64 de la Ley 1098 de 2006 separa dos efectos. En cuanto a los apellidos, el adoptivo llevará como apellidos los de los adoptantes. En cuanto al nombre, solo podrá ser modificado cuando el adoptado sea menor de tres años, o consienta en ello, o el juez encuentre justificadas las razones del cambio. Tomás tiene 11 años y no consiente, así que el deseo de los adoptantes no basta para cambiarle el nombre. Esta regla protege la identidad del niño y su derecho a ser escuchado. En la CNSC, este tipo de ítem tiene dos condiciones: la opción correcta debe acertar en ambas, no solo en una.",
     U64, "Adopción: apellidos de los adoptantes; el nombre solo cambia si es menor de 3 años, si consiente o si el juez lo justifica.",
     [(L1098, T64, U64)])

# ---------------- L186 · Ley 115 de 1994, arts. 111 a 114 (ficha F62 + 2 casos) ----------------
U111 = "Ley 115 de 1994, art. 111"; U112 = "Ley 115 de 1994, art. 112, parágrafo"; U113 = "Ley 115 de 1994, art. 113"; U114 = "Ley 115 de 1994, art. 114"
T111a = "Los programas para ascenso en el escalafón docente deberán ser ofrecidos por una institución de educación superior o, al menos, bajo su tutoría. Estos programas tendrán que estar relacionados con las áreas de formación de los docentes o ser de complementación para su formación pedagógica."
T111b = "En cada departamento y distrito se creará un comité de capacitación de docentes bajo la dirección de la respectiva secretaría de educación al cual se incorporarán representantes de las universidades, de las facultades de educación, de los centros experimentales piloto, de las escuelas normales y de los centros especializados en educación."
T112 = "Las escuelas normales debidamente reestructuradas y aprobadas, están autorizadas para formar educadores en el nivel de preescolar y en el ciclo de educación básica primaria."
T113 = "Con el fin de mantener un mejoramiento continuo de la calidad de los docentes, todo programa de formación de docentes debe estar acreditado en forma previa, de acuerdo con las disposiciones que fije el Consejo Nacional de Educación Superior, CESU, o el Ministerio de Educación Nacional, para el caso de las Normales Superiores."
T114 = "Las universidades, los centros de investigación y las demás instituciones que se ocupan de la formación de educadores cooperarán con las Secretarías de Educación, o con los organismos que haga sus veces, las asesorarán en los aspectos científicos y técnicos"

ficha = {
    "id": "F62", "familia": "PED-CURR",
    "titulo": "La formación de los educadores (Ley 115, arts. 111 a 114)",
    "lectura": "La Ley General de Educación dedica varios artículos a la formación de los educadores. El artículo 111 la orienta a la profesionalización, actualización, especialización y perfeccionamiento hasta los más altos niveles de posgrado, y precisa que los programas para ascenso en el escalafón deben ser ofrecidos por una institución de educación superior o, al menos, bajo su tutoría, y estar relacionados con las áreas de formación de los docentes o ser de complementación pedagógica. El mismo artículo crea, en cada departamento y distrito, un comité de capacitación de docentes dirigido por la secretaría de educación. El artículo 112 asigna la formación profesional y de posgrado a las universidades e instituciones con facultad de educación, y su parágrafo autoriza a las escuelas normales reestructuradas y aprobadas para formar educadores de preescolar y básica primaria. El artículo 113 exige que todo programa de formación de docentes esté acreditado en forma previa, según las disposiciones del CESU o del Ministerio para las Normales Superiores. El artículo 114 pide a las instituciones formadoras cooperar con las secretarías y asesorarlas en lo científico y técnico.",
    "puntos": [
        "Art. 111: los programas para ascenso los ofrece una institución de educación superior o se dan bajo su tutoría, y se relacionan con el área de formación o complementan la formación pedagógica.",
        "Art. 111: en cada departamento y distrito hay un comité de capacitación de docentes dirigido por la secretaría de educación.",
        "Art. 112, parágrafo: las escuelas normales reestructuradas y aprobadas forman educadores para preescolar y básica primaria.",
        "Art. 113: todo programa de formación de docentes debe estar acreditado en forma previa (CESU, o MEN para las Normales Superiores).",
    ],
    "citas": [
        {"doc": L115, "texto": T111a, "ubicacion": U111},
        {"doc": L115, "texto": T112, "ubicacion": U112},
        {"doc": L115, "texto": T113, "ubicacion": U113},
        {"doc": L115, "texto": T114, "ubicacion": U114},
    ],
}

item("conocimiento", "K123", "F62", "PED-CURR", 1, "Niveles para los que forman las escuelas normales",
     "Según el parágrafo del artículo 112 de la Ley 115 de 1994, las escuelas normales debidamente reestructuradas y aprobadas están autorizadas para formar educadores",
     [("A", "en el ciclo de educación básica secundaria y en el nivel de la educación media.",
       "Es incorrecta. Asigna a las normales los niveles superiores. El parágrafo del artículo 112 las autoriza para formar educadores en el nivel de preescolar y en el ciclo de educación básica primaria, no en secundaria ni en media."),
      ("B", "en el nivel de preescolar y en el ciclo de educación básica primaria.",
       "Es correcta. El parágrafo del artículo 112 dispone que las escuelas normales debidamente reestructuradas y aprobadas están autorizadas para formar educadores en el nivel de preescolar y en el ciclo de educación básica primaria."),
      ("C", "en todos los niveles, siempre que actúen en convenio con universidades.",
       "Es incorrecta. Exagera el alcance del convenio. El parágrafo dice que, mediante convenio con instituciones de educación superior, las normales pueden ofrecer formación complementaria hacia el título de normalista superior, no formar para todos los niveles.")],
     "B",
     "El artículo 112 de la Ley 115 de 1994 asigna a las universidades y demás instituciones de educación superior con facultad de educación la formación profesional, la de posgrado y la actualización de los educadores. Su parágrafo da un papel específico a las escuelas normales debidamente reestructuradas y aprobadas: están autorizadas para formar educadores en el nivel de preescolar y en el ciclo de educación básica primaria, y operan como unidades de apoyo académico para la formación inicial. Mediante convenio con instituciones de educación superior pueden ofrecer formación complementaria que conduce al título de normalista superior. En la CNSC, recuerde: normales, preescolar y primaria.",
     U112, "Escuelas normales reestructuradas y aprobadas: forman educadores para preescolar y básica primaria.",
     [(L115, T112, U112)])

item("conocimiento", "K124", "F62", "PED-CURR", 1, "Acreditación previa de los programas de formación de docentes",
     "Según el artículo 113 de la Ley 115 de 1994, todo programa de formación de docentes",
     [("A", "debe ser evaluado al terminar su primera cohorte, según lo que defina la secretaría de educación.",
       "Es incorrecta. Traslada el control al final del programa y a otra autoridad. El artículo 113 exige que la acreditación sea previa y conforme a las disposiciones del CESU, o del Ministerio de Educación para las Normales Superiores."),
      ("B", "debe estar registrado ante la entidad territorial, según lo que defina el comité de capacitación.",
       "Es incorrecta. Confunde funciones. El comité de capacitación del artículo 111 organiza la actualización y la formación pedagógica, pero el artículo 113 exige acreditación previa según el CESU o el Ministerio para las Normales Superiores."),
      ("C", "debe estar acreditado en forma previa, según lo que fije el CESU o el MEN para las Normales.",
       "Es correcta. El artículo 113 dispone que todo programa de formación de docentes debe estar acreditado en forma previa, de acuerdo con las disposiciones que fije el CESU, o el Ministerio de Educación Nacional en el caso de las Normales Superiores.")],
     "C",
     "El artículo 113 de la Ley 115 de 1994 busca mantener un mejoramiento continuo de la calidad de los docentes. Para ello establece que todo programa de formación de docentes debe estar acreditado en forma previa, de acuerdo con las disposiciones que fije el Consejo Nacional de Educación Superior, CESU, o el Ministerio de Educación Nacional para el caso de las Normales Superiores. La palabra clave es «previa»: la calidad del programa se verifica antes de que forme educadores, no después. En la CNSC, distinga quién fija las disposiciones: el CESU para la educación superior y el Ministerio para las Normales Superiores.",
     U113, "Todo programa de formación de docentes requiere acreditación previa (CESU, o MEN para Normales Superiores).",
     [(L115, T113, U113)])

caso("C643", "Tres ofertas para el ascenso",
     "La docente de Tecnología de una institución oficial de Yopal revisa tres ofertas de formación que dicen servir para el ascenso en el escalafón: un curso de ofimática avanzada de una plataforma comercial que no tiene vínculo con ninguna institución de educación superior; un diplomado en repostería ofrecido por una universidad; y un diplomado en didáctica de la programación ofrecido por una fundación bajo la tutoría de una universidad. Antes de inscribirse, consulta la Ley General de Educación.")
item("caso", "Q769", "C643", "PED-CURR", 3, "Condiciones de los programas para ascenso en el escalafón",
     "Según el artículo 111 de la Ley 115 de 1994, la oferta que cumple las condiciones de los programas para ascenso es",
     [("A", "el curso de ofimática de la plataforma comercial, porque se relaciona con el área de formación de la docente.",
       "Es incorrecta. Cumple solo una de las dos condiciones. Se relaciona con el área, pero el artículo 111 exige además que el programa sea ofrecido por una institución de educación superior o, al menos, bajo su tutoría, y esta plataforma no tiene ese vínculo."),
      ("B", "el diplomado universitario de repostería, porque lo ofrece directamente una institución de educación superior.",
       "Es incorrecta. Cumple solo la condición de quién lo ofrece. El artículo 111 exige también que el programa se relacione con las áreas de formación del docente o complemente su formación pedagógica, y la repostería no tiene esa relación."),
      ("C", "el diplomado en didáctica de la programación, porque tiene tutoría universitaria y se relaciona con su área.",
       "Es correcta. El artículo 111 exige que los programas para ascenso sean ofrecidos por una institución de educación superior o, al menos, bajo su tutoría, y que se relacionen con el área de formación o complementen la formación pedagógica. Esta oferta cumple ambas condiciones.")],
     "C",
     "El artículo 111 de la Ley 115 de 1994 fija dos condiciones que deben cumplirse a la vez para los programas de ascenso en el escalafón docente. La primera se refiere a quién los ofrece: una institución de educación superior o, al menos, una entidad que actúe bajo su tutoría. La segunda se refiere al contenido: deben estar relacionados con las áreas de formación de los docentes o ser de complementación para su formación pedagógica. Solo el diplomado en didáctica de la programación reúne ambas, pues tiene tutoría universitaria y se relaciona con Tecnología e Informática y con la pedagogía. En la CNSC, cuando la norma pone dos condiciones, descarte las opciones que cumplen solo una.",
     U111, "Programas para ascenso: de una IES o bajo su tutoría, y relacionados con el área o complementarios en pedagogía.",
     [(L115, T111a, U111)])

caso("C644", "¿Quién organiza la capacitación?",
     "En una jornada pedagógica en Yopal, los docentes discuten quién debe organizar la actualización y la formación pedagógica de los educadores del departamento de Casanare. Un docente dice que eso lo decide directamente el Ministerio de Educación desde Bogotá; otro asegura que lo dirige la universidad pública de la región. La docente de Tecnología busca en la Ley General de Educación la instancia que la ley crea para ese fin en cada departamento.")
item("caso", "Q770", "C644", "PED-CURR", 2, "Comité de capacitación de docentes",
     "Según el artículo 111 de la Ley 115 de 1994, el comité de capacitación de docentes del departamento",
     [("A", "lo dirige el Ministerio de Educación e incorpora representantes de los rectores y de los sindicatos, entre otros.",
       "Es incorrecta. Coincide con la opinión del primer docente. El artículo 111 crea el comité en cada departamento y distrito bajo la dirección de la respectiva secretaría de educación, no del Ministerio, y no menciona a los rectores ni a los sindicatos."),
      ("B", "lo dirige la secretaría de educación e incorpora representantes de universidades y normales, entre otros.",
       "Es correcta. El artículo 111 dispone que en cada departamento y distrito se creará un comité de capacitación de docentes bajo la dirección de la secretaría de educación, con representantes de universidades, facultades de educación, escuelas normales y otros centros."),
      ("C", "lo dirige la universidad pública e incorpora representantes de la secretaría y de los docentes, entre otros.",
       "Es incorrecta. Coincide con la opinión del segundo docente. Las universidades sí se incorporan al comité, pero el artículo 111 asigna la dirección a la respectiva secretaría de educación del departamento o distrito.")],
     "B",
     "El artículo 111 de la Ley 115 de 1994 orienta la formación de los educadores hacia su profesionalización, actualización, especialización y perfeccionamiento. Para organizarla, crea en cada departamento y distrito un comité de capacitación de docentes bajo la dirección de la respectiva secretaría de educación, al que se incorporan representantes de las universidades, las facultades de educación, los centros experimentales piloto, las escuelas normales y los centros especializados en educación. Este comité organiza la actualización, la especialización, la investigación y la formación pedagógica. En la CNSC, recuerde que la secretaría dirige y las instituciones formadoras participan y asesoran.",
     U111, "Comité de capacitación docente: en cada departamento y distrito, dirigido por la secretaría de educación.",
     [(L115, T111b, U111), (L115, T114, U114)])

# ---------------- Casos adicionales (familias con más fallos: DIS-DIDAC, NOR-SIST, DIS-COMP, DIS-SEG) ----------------
U_EVD = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 5.2.3, Tabla 7: Actividades de Diseño/Rediseño"
T_EVD_a = "La niña, niño o adolescente alcanza las competencias del área mediante el desarrollo de acciones que le permiten em- plear su ingenio y creatividad, en la configuración de diversas alternativas de respuestas a problemáticas específicas, haciendo uso de la información y del conocimiento disponible."
T_EVD_b = "Búsqueda y selección de la información para sustentar la solución al problema de diseño planteado."
T_EVD_c = "Argumentación sobre el proceso de diseño realizado y de la obtención de la alternativa de solución."

caso("C645", "La fila de la tienda escolar",
     "En 9.° de una institución oficial de Yopal, la docente de Tecnología propone una actividad de diseño y rediseño: los grupos deben replantear el sistema de pedidos de la tienda escolar para reducir las filas en el descanso. Cada grupo consulta información, plantea alternativas y presenta un prototipo. Su primera rúbrica solo verifica si el prototipo final funciona. La coordinadora le sugiere ajustarla según lo que las Orientaciones Curriculares proponen evaluar en esta estrategia.")
item("caso", "Q771", "C645", "DIS-DIDAC", 3, "Qué evaluar en las actividades de diseño/rediseño",
     "Según las Orientaciones Curriculares, además del prototipo, la rúbrica para esta estrategia debe valorar",
     [("A", "la calidad de los acabados del producto fabricado y la selección de las herramientas para materializarlo.",
       "Es incorrecta. Son aspectos que las Orientaciones proponen evaluar en la estrategia de construcción-fabricación. Serían adecuados si la actividad consistiera en materializar un producto ya diseñado, pero aquí la estrategia es de diseño y rediseño."),
      ("B", "la búsqueda de información que sustenta la solución y la argumentación sobre el proceso de diseño realizado.",
       "Es correcta. La Tabla 7 de las Orientaciones indica que en las actividades de diseño/rediseño se valora, entre otros aspectos, la búsqueda y selección de la información para sustentar la solución y la argumentación sobre el proceso de diseño realizado."),
      ("C", "la historia del producto analizado y el dominio de los conceptos de forma, función y estructura del artefacto.",
       "Es incorrecta. Son aspectos que las Orientaciones asignan a la evaluación del análisis de productos tecnológicos. Serían pertinentes si los estudiantes estudiaran un artefacto existente para derivar sus principios, no si diseñan una solución nueva.")],
     "B",
     "Las Orientaciones Curriculares relacionan cada estrategia didáctica del área con lo que se debe evaluar. En las actividades de diseño/rediseño, el estudiante alcanza las competencias empleando su ingenio y creatividad para configurar alternativas de respuesta a problemáticas específicas, usando la información y el conocimiento disponible. Por eso la evaluación valora, entre otros aspectos, la identificación de las condiciones del problema, la capacidad propositiva, la búsqueda y selección de información para sustentar la solución, su presentación con un recurso comunicativo y la argumentación sobre el proceso de diseño. Una rúbrica que solo mira si el prototipo funciona deja por fuera el proceso. En la CNSC, la evaluación debe corresponder a la estrategia elegida.",
     U_EVD, "Diseño/rediseño: evalúe el proceso (información que sustenta, alternativas, argumentación), no solo el prototipo.",
     [(OC, T_EVD_b, U_EVD), (OC, T_EVD_c, U_EVD)])

U13_8 = "Ley 1620 de 2013, art. 13, num. 8"; U13_1 = "Ley 1620 de 2013, art. 13, num. 1"
T13_8 = "Proponer, analizar y viabilizar estrategias pedagógicas que permitan la flexibilización del modelo pedagógico y la articulación de diferentes áreas de estudio que lean el contexto educativo y su pertinencia en la comunidad para determinar más y mejores maneras de relacionarse en la construcción de la ciudadanía."
T13_1 = "Identificar, documentar, analizar y resolver los conflictos que se presenten entre docentes y estudiantes, directivos y estudiantes, entre estudiantes y entre docentes."

caso("C646", "Un proyecto entre áreas",
     "La docente de Tecnología de una institución oficial de Yopal, que hace parte del comité escolar de convivencia, presenta allí una propuesta: un proyecto en el que Tecnología, Ética y Ciencias Sociales trabajen juntas, con horarios flexibles por proyecto, para que los estudiantes de 8.° diseñen campañas digitales sobre el trato respetuoso en el barrio. Un integrante del comité responde que ese tema no les corresponde, porque el comité «solo está para resolver conflictos».")
item("caso", "Q772", "C646", "NOR-SIST", 3, "Funciones pedagógicas del comité escolar de convivencia",
     "Según el artículo 13 de la Ley 1620 de 2013, la respuesta adecuada del comité frente a la propuesta es",
     [("A", "rechazarla, porque al comité le corresponde identificar, documentar, analizar y resolver los conflictos escolares.",
       "Es incorrecta. Es una verdad a medias: esa es la función del numeral 1 del artículo 13, pero no la única. El numeral 8 asigna al comité proponer, analizar y viabilizar estrategias pedagógicas que articulen áreas y flexibilicen el modelo pedagógico."),
      ("B", "remitirla al comité municipal de convivencia, porque las estrategias regionales de ciudadanía se definen allí.",
       "Es incorrecta. El numeral 3 habla de promover la vinculación del establecimiento a estrategias regionales, pero eso no obliga a remitir una propuesta interna. El numeral 8 le permite al propio comité escolar analizarla y viabilizarla."),
      ("C", "analizarla y viabilizarla, porque le corresponde estudiar estrategias que articulen áreas y flexibilicen el modelo.",
       "Es correcta. El numeral 8 del artículo 13 asigna al comité escolar de convivencia la función de proponer, analizar y viabilizar estrategias pedagógicas que permitan la flexibilización del modelo pedagógico y la articulación de diferentes áreas de estudio.")],
     "C",
     "El artículo 13 de la Ley 1620 de 2013 enumera las funciones del comité escolar de convivencia. Además de identificar, documentar, analizar y resolver conflictos, el comité tiene funciones pedagógicas y preventivas. Su numeral 8 le asigna proponer, analizar y viabilizar estrategias pedagógicas que permitan la flexibilización del modelo pedagógico y la articulación de diferentes áreas de estudio que lean el contexto, para determinar mejores maneras de relacionarse en la construcción de la ciudadanía. La propuesta interdisciplinaria de la docente encaja exactamente en esa función. En la CNSC, recuerde que el comité no es solo un tribunal de conflictos: también promueve la convivencia desde lo pedagógico.",
     U13_8, "El comité escolar de convivencia también propone, analiza y viabiliza estrategias pedagógicas que articulen áreas.",
     [(L1620, T13_8, U13_8), (L1620, T13_1, U13_1)])

U_G30_89A = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología"
U_G30C = "Guía 30 MEN (2008), componentes del área"
T_G30_med = "Utilizo instrumentos tecnológicos para realizar mediciones e identifico algunas fuentes de error en dichas mediciones."
T_G30_apro = "Se trata de la utilización adecuada, pertinente y crítica de la tecnología (artefactos, productos, procesos y sistemas) con el fin de optimizar, aumentar la productividad, facilitar la realización de diferentes tareas y potenciar los procesos de aprendizaje, entre otros."
T_G30_89comp = "Tengo en cuenta normas de mantenimiento y utilización de artefactos, productos, servicios, procesos y sistemas tecnológicos de mi entorno para su uso eficiente y seguro."

caso("C647", "Dos termómetros, dos lecturas",
     "En 8.° de una institución oficial de Yopal, los estudiantes miden la temperatura del aula cada hora con un termómetro digital y con un sensor conectado a una placa programable. Registran los datos en una hoja de cálculo, calculan promedios y discuten por qué los dos instrumentos no marcan lo mismo: la ubicación del sensor cerca de la ventana, la calibración y la forma de leer los datos. La docente debe ubicar el desempeño trabajado en el plan de área.")
item("caso", "Q773", "C647", "DIS-COMP", 3, "Ubicar el desempeño de mediciones y fuentes de error en su componente",
     "Según la Guía 30, para el grupo de 8.° y 9.°, el desempeño que trabaja la actividad pertenece al componente",
     [("A", "Naturaleza y evolución de la tecnología, porque explica los principios científicos con que funciona el sensor.",
       "Es incorrecta. En 8.° y 9.° ese componente incluye identificar principios científicos aplicados a los artefactos, pero la actividad no se centra en explicar cómo funciona el sensor, sino en usar instrumentos para medir e identificar fuentes de error."),
      ("B", "Solución de problemas con tecnología, porque detecta fallas en un sistema mediante un proceso de prueba y descarte.",
       "Es incorrecta. La detección de fallas por prueba y descarte es un desempeño de Solución de problemas, pero aquí los instrumentos no fallan: los estudiantes los usan para medir y analizan las fuentes de error de las mediciones."),
      ("C", "Apropiación y uso de la tecnología, porque usa instrumentos de medición e identifica las fuentes de error.",
       "Es correcta. Entre los desempeños de Apropiación y uso para 8.° y 9.°, la Guía 30 incluye utilizar instrumentos tecnológicos para realizar mediciones e identificar algunas fuentes de error, que es exactamente lo que hacen los estudiantes.")],
     "C",
     "La Guía 30 organiza los desempeños por componente y grupo de grados. Para 8.° y 9.°, el componente Apropiación y uso de la tecnología, cuya competencia es tener en cuenta normas de mantenimiento y utilización de artefactos para su uso eficiente y seguro, incluye el desempeño «Utilizo instrumentos tecnológicos para realizar mediciones e identifico algunas fuentes de error en dichas mediciones». Este componente se refiere a la utilización adecuada, pertinente y crítica de la tecnología. La actividad de los termómetros, además, se integra con matemáticas al calcular promedios. En la CNSC, para ubicar un desempeño, fíjese en el verbo central de la actividad: aquí es medir con instrumentos y analizar sus errores.",
     U_G30_89A, "Medir con instrumentos e identificar fuentes de error: Apropiación y uso, 8.° y 9.° (Guía 30).",
     [(G30, T_G30_med, U_G30_89A), (G30, T_G30_89comp, U_G30_89A), (G30, T_G30_apro, U_G30C)])

T_G30_prot = "Utilizo correctamente elementos de protección cuando involucro artefactos y procesos tecnológicos en las diferentes actividades que realizo (por ejemplo, en deporte uso cascos, rodilleras, guantes, etc.)."

caso("C648", "Del taller a la ciclovía",
     "En 9.° de una institución oficial de Yopal, la docente de Tecnología desarrolla un proyecto de mantenimiento de bicicletas: los estudiantes ajustan frenos y cadenas en el taller y, al final, participan en un ciclopaseo organizado con Educación Física. Un estudiante dice que los guantes y las gafas solo se usan en el taller, cuando se manipulan herramientas, y que en el ciclopaseo el casco «ya no es tema de Tecnología».")
item("caso", "Q774", "C648", "DIS-SEG", 2, "Uso de elementos de protección en distintas actividades con artefactos",
     "Según la Guía 30, para 8.° y 9.°, la orientación de la docente sobre los elementos de protección debe ser que",
     [("A", "se usan solo al manipular herramientas y equipos en el taller, porque allí se concentra el riesgo del proyecto.",
       "Es incorrecta. Es la idea del estudiante. La Guía 30 sí pide usar protección al manipular herramientas, pero también plantea usarla correctamente en las diferentes actividades que involucran artefactos, con ejemplos como el casco en el deporte."),
      ("B", "se usan cuando lo exige el reglamento del colegio, porque su uso depende de las normas de cada institución.",
       "Es incorrecta. Las normas institucionales importan, pero el desempeño de la Guía 30 no hace depender la protección del reglamento. Plantea que el estudiante use correctamente los elementos de protección en las diferentes actividades que realiza."),
      ("C", "se usan correctamente en las diferentes actividades con artefactos, como el casco al montar en bicicleta.",
       "Es correcta. Para 8.° y 9.°, la Guía 30 incluye utilizar correctamente elementos de protección cuando se involucran artefactos y procesos tecnológicos en las diferentes actividades, y da como ejemplo el uso de cascos, rodilleras y guantes en el deporte.")],
     "C",
     "En el componente de Apropiación y uso de la tecnología para 8.° y 9.°, la Guía 30 incluye el desempeño «Utilizo correctamente elementos de protección cuando involucro artefactos y procesos tecnológicos en las diferentes actividades que realizo (por ejemplo, en deporte uso cascos, rodilleras, guantes, etc.)». La seguridad no se limita al taller: la bicicleta es un artefacto tecnológico y el ciclopaseo es una actividad en la que también se usa. Por eso la docente debe extender la orientación más allá de la manipulación de herramientas, y la articulación con Educación Física es una buena oportunidad. En la CNSC, el uso seguro de la tecnología se entiende en todos los contextos, no solo en el aula.",
     U_G30_89A, "Elementos de protección: en todas las actividades con artefactos, también en el deporte (Guía 30, 8.° y 9.°).",
     [(G30, T_G30_prot, U_G30_89A)])

# Reubicar claves para equilibrar A/B/C
MOVER = {"Q765": "A", "Q768": "A", "Q772": "A", "Q774": "A", "Q770": "C"}
for it in items:
    dest = MOVER.get(it["id"])
    if not dest:
        continue
    ops = it["opciones"]
    correcta = next(o for o in ops if o["l"] == it["clave"])
    otras = [o for o in ops if o is not correcta]
    pos = "ABC".index(dest)
    nuevas = otras[:pos] + [correcta] + otras[pos:]
    for l, o in zip("ABC", nuevas):
        o["l"] = l
    it["opciones"] = nuevas
    it["clave"] = dest

lote = {"id": "2026-12-19", "fecha": "2026-12-19", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-19.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems")
