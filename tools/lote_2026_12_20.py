"""Lote 2026-12-20 (lecturas L187, L188, L189, L190; ficha F63 sobre L190; DIS-DIDAC, DIS-COMP, NOR-SIST, NOR-CONV-TIPO)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; L1620 = "ley_1620_2013"; D1965 = "decreto_1965_2013"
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


# ---------------- L187 · Ley 1098 de 2006, arts. 65 a 66 ----------------
U65 = "Ley 1098 de 2006, art. 65"; U66 = "Ley 1098 de 2006, art. 66"
T65a = "Nadie podrá ejercer acción alguna para establecer la filiación consanguínea del adoptivo, ni reconocerle como hijo. Sin embargo, el adoptivo podrá promover en cualquier tiempo las acciones de reclamación del estado civil que le corresponda respecto de sus padres biológicos, únicamente para demostrar que quienes pasaban por tales, al momento de la adopción, no lo eran en realidad."
T65b = "La prosperidad de las pretensiones del adoptivo en este caso, no extinguirá los efectos de la adopción, salvo declaración judicial que la ordene y previo el consentimiento del adoptivo. El adoptante deberá ser oído en el proceso."
T66def = "El consentimiento es la manifestación informada, libre y voluntaria de dar en adopción a un hijo o hija por parte de quienes ejercen la patria potestad ante el defensor de familia, quien los informará ampliamente sobre sus consecuencias jurídicas y psicosociales."
T66rev = "Quien o quienes expresan su consentimiento para la adopción podrán revocarlo dentro del mes siguiente a su otorgamiento."
T66nac = "No tendrá validez el consentimiento que se otorgue para la adopción del hijo que está por nacer. Tampoco lo tendrá el consentimiento que se otorgue en relación con adoptantes determinados, salvo cuando el adoptivo fuere pariente del adoptante hasta el tercer grado de consanguinidad o segundo de afinidad, o que fuere hijo del cónyuge o compañero permanente del adoptante."
T66apt = "Se entenderá tener aptitud para otorgar el consentimiento un mes después del día del parto."
T66icbf = "Los adolescentes deberán recibir apoyo psicosocial especializado por parte del Instituto Colombiano de Bienestar Familiar para que puedan permanecer con su hijo o hija, o para otorgar el consentimiento libre e informado."
T66men = "El consentimiento del padre o madre menor de dieciocho (18) años tendrá validez si se manifiesta con el lleno de los requisitos establecidos en el presente artículo."
T66asis = "En este caso estarán asistidos por sus padres, o personas que los tengan bajo su cuidado y por el Ministerio Público."

caso("C649", "Tres semanas después",
     "Daniela, de 18 años, estudiante de 11.° de una institución oficial de Yopal, dio a luz hace dos meses. Hace tres semanas manifestó ante el defensor de familia, después de recibir la información y la asesoría correspondientes, su consentimiento para dar en adopción a su hija. Ahora le cuenta a la docente de Tecnología, su directora de grupo, que se arrepintió, pero que una compañera le dijo que «ya firmó y no hay vuelta atrás». La docente revisa el Código de la Infancia y la Adolescencia.")
item("caso", "Q775", "C649", "NOR-DERECHOS", 2, "Término para revocar el consentimiento para la adopción",
     "Según el artículo 66 de la Ley 1098 de 2006, frente al consentimiento que otorgó Daniela",
     [("A", "no puede revocarlo, porque lo otorgó ante el defensor de familia con información y asesoría previas.",
       "Es incorrecta. Haber otorgado el consentimiento ante el defensor de familia, con información y asesoría, lo hace válido, pero no irrevocable. El artículo 66 permite revocarlo dentro del mes siguiente a su otorgamiento, y para Daniela han pasado solo tres semanas."),
      ("B", "puede revocarlo, porque aún no ha transcurrido el mes siguiente a la fecha en que lo otorgó.",
       "Es correcta. El artículo 66 dispone que quien expresa su consentimiento para la adopción podrá revocarlo dentro del mes siguiente a su otorgamiento. Daniela lo otorgó hace tres semanas, así que todavía está dentro del término para revocarlo."),
      ("C", "puede revocarlo, porque la revocatoria procede en cualquier momento antes de la sentencia de adopción.",
       "Es incorrecta. Acierta en que Daniela puede revocarlo, pero se equivoca en el fundamento. La ley no permite revocar el consentimiento en cualquier momento: el artículo 66 fija un término preciso, el mes siguiente a su otorgamiento.")],
     "B",
     "El artículo 66 de la Ley 1098 de 2006 define el consentimiento para la adopción como la manifestación informada, libre y voluntaria de dar en adopción a un hijo ante el defensor de familia, quien informa sobre sus consecuencias jurídicas y psicosociales. La misma norma prevé que quien lo expresa podrá revocarlo dentro del mes siguiente a su otorgamiento. Daniela consintió hace tres semanas, de modo que aún está a tiempo. La docente debe escucharla, no emitir juicios y remitirla según el protocolo institucional para que reciba orientación de la autoridad competente. En la CNSC, memorice el término: un mes desde el otorgamiento.",
     U66, "El consentimiento para la adopción puede revocarse dentro del mes siguiente a su otorgamiento.",
     [(L1098, T66rev, U66), (L1098, T66def, U66)])

caso("C650", "Una pareja que ofrece ayuda",
     "Yuliana, de 17 años, estudiante de 11.° de una institución oficial de Yopal, tiene seis meses de embarazo. Le cuenta a la docente de Tecnología que una pareja de su barrio, sin parentesco con ella ni con el padre del bebé, le ofreció adoptar al niño y le pidió firmar desde ya un documento en el que consiente dárselo en adopción a ellos. La docente la escucha, le recuerda que puede contar con orientación escolar y consulta el Código de la Infancia y la Adolescencia.")
item("caso", "Q776", "C650", "NOR-DERECHOS", 3, "Consentimientos para la adopción que no tienen validez",
     "Según el artículo 66 de la Ley 1098 de 2006, el consentimiento que le piden a Yuliana",
     [("A", "tendría validez si lo otorga ante el defensor de familia, asistida por sus padres y por el Ministerio Público.",
       "Es incorrecta. La asistencia de los padres y del Ministerio Público es un requisito para el consentimiento de una madre menor de edad, pero no subsana los otros defectos: el artículo 66 niega validez al consentimiento para el hijo que está por nacer y al dado a adoptantes determinados."),
      ("B", "tendría validez solo frente a esa pareja, porque quien consiente puede escoger a los adoptantes.",
       "Es incorrecta. El artículo 66 dispone lo contrario: no tiene validez el consentimiento que se otorga en relación con adoptantes determinados, salvo que el adoptivo sea pariente del adoptante en los grados que señala o hijo de su cónyuge o compañero permanente."),
      ("C", "no tendría validez, porque es para un hijo por nacer y se da a favor de adoptantes determinados.",
       "Es correcta. El artículo 66 niega validez al consentimiento que se otorga para la adopción del hijo que está por nacer y al que se da en relación con adoptantes determinados, salvo parentesco. El caso reúne las dos condiciones, y además la aptitud se adquiere un mes después del parto.")],
     "C",
     "El caso exige analizar dos condiciones. El artículo 66 de la Ley 1098 de 2006 dispone que no tendrá validez el consentimiento que se otorgue para la adopción del hijo que está por nacer, y tampoco el que se otorgue en relación con adoptantes determinados, salvo que el adoptivo sea pariente del adoptante hasta el tercer grado de consanguinidad o segundo de afinidad, o hijo de su cónyuge o compañero permanente. Además, la ley entiende que se tiene aptitud para consentir un mes después del parto. El documento que le piden a Yuliana falla por ambas razones. En la CNSC, no basta con un requisito formal: revise todas las condiciones de validez.",
     U66, "No vale el consentimiento para el hijo por nacer ni el dado a adoptantes determinados (salvo parentesco).",
     [(L1098, T66nac, U66), (L1098, T66apt, U66)])

caso("C651", "«Es menor, no decide»",
     "Karen, de 16 años, estudiante de 10.° de una institución oficial de Yopal, tuvo un bebé hace tres meses. En una reunión con la orientadora y la docente de Tecnología, su directora de grupo, una tía de Karen afirma que, como ella es menor de edad, su opinión sobre si dar o no al bebé en adopción «no cuenta» y que la familia decidirá por ella. La docente consulta el Código de la Infancia y la Adolescencia.")
item("caso", "Q777", "C651", "NOR-DERECHOS", 2, "Validez del consentimiento de la madre o el padre adolescente",
     "Según el artículo 66 de la Ley 1098 de 2006, el consentimiento que eventualmente otorgue Karen",
     [("A", "carece de validez mientras sea menor de dieciocho años, de modo que la decisión la toman sus padres.",
       "Es incorrecta. Es la postura de la tía. El artículo 66 dispone que el consentimiento del padre o madre menor de dieciocho años tendrá validez si cumple los requisitos; sus padres o cuidadores la asisten, pero no deciden en su lugar."),
      ("B", "tiene validez si cumple los requisitos y la asisten sus padres o cuidadores y el Ministerio Público.",
       "Es correcta. El artículo 66 reconoce validez al consentimiento del padre o madre menor de dieciocho años si se manifiesta con el lleno de los requisitos, y precisa que estarán asistidos por sus padres o cuidadores y por el Ministerio Público."),
      ("C", "tiene validez solo si un juez de familia la autoriza previamente mediante sentencia para otorgarlo.",
       "Es incorrecta. El artículo 66 no exige una autorización judicial previa para que la madre adolescente consienta. Exige que el consentimiento cumpla los requisitos de validez y que ella esté asistida por sus padres o cuidadores y por el Ministerio Público.")],
     "B",
     "El artículo 66 de la Ley 1098 de 2006 reconoce a la madre o al padre adolescente como titulares de la decisión: el consentimiento del padre o madre menor de dieciocho años tendrá validez si se manifiesta con el lleno de los requisitos del artículo, y en ese caso estarán asistidos por sus padres, o por quienes los tengan bajo su cuidado, y por el Ministerio Público. La norma agrega que los adolescentes deben recibir apoyo psicosocial especializado del ICBF, ya sea para permanecer con su hijo o para otorgar un consentimiento libre e informado. En la CNSC, recuerde el enfoque de derechos: la adolescente decide con asistencia, nadie decide por ella.",
     U66, "Madre o padre menor de 18: su consentimiento vale con los requisitos, asistido por sus padres y el Ministerio Público.",
     [(L1098, T66men, U66), (L1098, T66asis, U66), (L1098, T66icbf, U66)])

caso("C652", "Lo que Andrés descubrió",
     "Andrés, estudiante de 11.° de una institución oficial de Yopal, fue adoptado cuando tenía cuatro años. Al revisar documentos familiares para un proyecto de Tecnología sobre árboles genealógicos digitales, descubrió indicios de que las personas registradas como sus padres biológicos al momento de la adopción no lo eran en realidad. Le pregunta a la docente si puede acudir a la justicia y si, en caso de ganar, dejaría de ser hijo de sus padres adoptivos.")
item("caso", "Q778", "C652", "NOR-DERECHOS", 3, "Acciones de reclamación del adoptivo y sus efectos sobre la adopción",
     "Según el artículo 65 de la Ley 1098 de 2006, Andrés",
     [("A", "puede promover la acción en cualquier tiempo y, si prospera, la adopción conserva sus efectos salvo orden judicial con su consentimiento.",
       "Es correcta. El artículo 65 permite al adoptivo promover en cualquier tiempo la reclamación del estado civil para demostrar que quienes pasaban por sus padres biológicos no lo eran, y aclara que su prosperidad no extingue la adopción, salvo declaración judicial y previo su consentimiento."),
      ("B", "puede promover la acción en cualquier tiempo y, si prospera, la adopción se extingue de pleno derecho y recupera su filiación biológica.",
       "Es incorrecta. Acierta en que Andrés puede promover la acción en cualquier tiempo, pero se equivoca en el efecto. El artículo 65 dispone que la prosperidad de sus pretensiones no extinguirá los efectos de la adopción, salvo declaración judicial y previo su consentimiento."),
      ("C", "no puede promover ninguna acción, porque la ley prohíbe establecer por cualquier vía la filiación consanguínea del hijo adoptivo.",
       "Es incorrecta. Es una verdad a medias: el artículo 65 prohíbe ejercer acciones para establecer la filiación consanguínea del adoptivo, pero exceptúa la reclamación que él mismo promueve para demostrar que quienes pasaban por sus padres biológicos no lo eran.")],
     "A",
     "El artículo 65 de la Ley 1098 de 2006 parte de una regla: nadie podrá ejercer acción para establecer la filiación consanguínea del adoptivo ni reconocerle como hijo. Pero establece una excepción a favor del propio adoptivo: podrá promover en cualquier tiempo las acciones de reclamación del estado civil respecto de sus padres biológicos, únicamente para demostrar que quienes pasaban por tales al momento de la adopción no lo eran en realidad. Y si gana, la adopción no se extingue automáticamente: solo una declaración judicial, con su consentimiento previo, podría ordenarlo, y el adoptante debe ser oído. En la CNSC, desconfíe de las opciones que toman solo la primera frase de un artículo.",
     U65, "El adoptivo puede reclamar en cualquier tiempo; si gana, la adopción sigue, salvo orden judicial con su consentimiento.",
     [(L1098, T65a, U65), (L1098, T65b, U65)])

# ---------------- L188 · Ley 115 de 1994, arts. 115 a 118 ----------------
U115 = "Ley 115 de 1994, art. 115"; U116 = "Ley 115 de 1994, art. 116"; U116p = "Ley 115 de 1994, art. 116, parágrafo primero"
U117 = "Ley 115 de 1994, art. 117"; U117p = "Ley 115 de 1994, art. 117, parágrafo"; U118 = "Ley 115 de 1994, art. 118"
T115a = "De conformidad con lo dispuesto en el artículo 53 de la Constitución Política, el estado garantiza el derecho al pago oportuno y al reajuste periódico de las pensiones y salarios legales. En ningún caso se podrán desmejorar los salarios y prestaciones sociales de los educadores."
T116 = "Para ejercer la docencia en el servicio educativo estatal se requiere título de licenciado en educación o de posgrado en educación, expedido por una universidad o por una institución de educación superior nacional o extranjera, o el título de normalista superior expedido por las normales reestructuradas, expresamente autorizadas por el Ministerio de Educación Nacional, y además estar inscrito en el Escalafón Nacional Docente, salvo las excepciones contempladas en la presente Ley y en el Estatuto Docente."
T116p = "Para ejercer la docencia en educación primaria, el título de educación a que se refiere el presente artículo, deberá indicar, además, el énfasis en un área del conocimiento de las establecidas en el artículo 23 de la presente Ley."
T117 = "El ejercicio de la profesión de educador corresponderá a la formación por él recibida."
T117p = "El título de normalista superior sólo acredita para ejercer la docencia en el nivel de preescolar y en el ciclo de educación básica primaria, en los términos de la presente Ley."
T118a = "Por necesidades del servicio, quienes posean título expedido por las instituciones de educación superior, distinto al de profesional en educación o licenciado, podrán ejercer la docencia en la educación por niveles y grados, en el área de su especialidad o en un área afín."
T118b = "Estos profesionales podrán también ser inscritos en el Escalafón Nacional Docente, siempre y cuando acrediten estudios pedagógicos en el país o en el extranjero, en una facultad de educación o en otra unidad académica responsable de la formación de educadores, con una duración no menor de un año."

caso("C653", "Una ingeniera en 8.°",
     "Por necesidades del servicio, una ingeniera de sistemas sin licenciatura es vinculada para orientar Tecnología e Informática en 8.° y 9.° de una institución oficial de Yopal. En la sala de profesores, un colega le dice que, al no ser licenciada, nunca podrá inscribirse en el Escalafón Nacional Docente; otro asegura que le basta un curso corto de pedagogía de seis meses. Ella consulta la Ley General de Educación.")
item("caso", "Q779", "C653", "NOR-ESTATUTO", 3, "Ejercicio de la docencia por profesionales no licenciados y su escalafonamiento",
     "Según el artículo 118 de la Ley 115 de 1994, la ingeniera",
     [("A", "puede enseñar en su especialidad o en un área afín, pero no podrá inscribirse en el escalafón por no ser licenciada.",
       "Es incorrecta. Acierta en el ejercicio de la docencia, pero no en el escalafón. El artículo 118 permite que estos profesionales sean inscritos en el Escalafón Nacional Docente si acreditan estudios pedagógicos con una duración no menor de un año."),
      ("B", "puede enseñar en cualquier área del plan de estudios y escalafonarse con estudios pedagógicos de seis meses.",
       "Es incorrecta. Comete dos errores: el artículo 118 limita la docencia al área de la especialidad o a un área afín, no a cualquier área, y exige estudios pedagógicos con una duración no menor de un año, no de seis meses."),
      ("C", "puede enseñar en su especialidad o en un área afín, y escalafonarse si acredita estudios pedagógicos de al menos un año.",
       "Es correcta. El artículo 118 permite, por necesidades del servicio, que profesionales no licenciados ejerzan la docencia en el área de su especialidad o en un área afín, y que se inscriban en el escalafón si acreditan estudios pedagógicos no menores de un año.")],
     "C",
     "El artículo 118 de la Ley 115 de 1994 regula el ejercicio de la docencia por otros profesionales. Por necesidades del servicio, quienes tengan un título de educación superior distinto al de licenciado pueden enseñar en la educación por niveles y grados, en el área de su especialidad o en un área afín; la Informática es el área de una ingeniera de sistemas. Además, pueden inscribirse en el Escalafón Nacional Docente siempre que acrediten estudios pedagógicos, en una facultad de educación u otra unidad académica formadora de educadores, con una duración no menor de un año. En la CNSC, fíjese en las dos condiciones: área de la especialidad o afín y estudios pedagógicos de al menos un año.",
     U118, "Profesional no licenciado: enseña en su especialidad o área afín; se escalafona con estudios pedagógicos de un año o más.",
     [(L115, T118a, U118), (L115, T118b, U118)])

caso("C654", "Licenciada para primaria",
     "Una licenciada en educación quiere concursar por una vacante de docente de básica primaria en una sede rural de Yopal. Revisando su diploma, la coordinadora le advierte que no basta con que el título diga «licenciada en educación» y le pide verificar qué exige la Ley General de Educación para ejercer la docencia en ese nivel en el servicio educativo estatal.")
item("caso", "Q780", "C654", "NOR-ESTATUTO", 2, "Requisito adicional del título para la docencia en primaria",
     "Según el parágrafo primero del artículo 116 de la Ley 115 de 1994, para la docencia en primaria su título de educación debe",
     [("A", "corresponder a una licenciatura en preescolar, porque es el nivel más cercano a la básica primaria.",
       "Es incorrecta. El parágrafo primero del artículo 116 no exige una licenciatura en preescolar para enseñar en primaria. Exige que el título de educación indique, además, el énfasis en un área del conocimiento de las establecidas en el artículo 23."),
      ("B", "estar acompañado de un posgrado en educación expedido por una universidad colombiana acreditada.",
       "Es incorrecta. El artículo 116 menciona el posgrado en educación como uno de los títulos que permiten ejercer la docencia, pero no lo exige como complemento para primaria. El parágrafo primero pide que el título indique el énfasis en un área."),
      ("C", "indicar, además, el énfasis en un área del conocimiento de las señaladas en el artículo 23.",
       "Es correcta. El parágrafo primero del artículo 116 dispone que, para ejercer la docencia en educación primaria, el título de educación deberá indicar, además, el énfasis en un área del conocimiento de las establecidas en el artículo 23 de la Ley 115.")],
     "C",
     "El artículo 116 de la Ley 115 de 1994 exige, para ejercer la docencia en el servicio educativo estatal, título de licenciado en educación o de posgrado en educación, o el de normalista superior de las normales reestructuradas, y además estar inscrito en el Escalafón Nacional Docente, salvo las excepciones de la ley y del Estatuto Docente. Para primaria, su parágrafo primero agrega una condición: el título de educación debe indicar, además, el énfasis en un área del conocimiento de las establecidas en el artículo 23, es decir, una de las áreas obligatorias y fundamentales, como Tecnología e Informática. En la CNSC, distinga el requisito general del requisito adicional por nivel.",
     U116p, "Docencia en primaria: el título de educación debe indicar el énfasis en un área del artículo 23.",
     [(L115, T116p, U116p), (L115, T116, U116)])

caso("C655", "Una normalista para 9.°",
     "Una normalista superior, egresada de una normal reestructurada y autorizada, e inscrita en el Escalafón Nacional Docente, trabaja en una sede de primaria de Yopal. Como le apasiona la robótica educativa, el rector le propone asumir también las clases de Tecnología e Informática de 9.° en la sede de secundaria, «porque es un área afín a lo que ya hace con los niños». Ella consulta la Ley General de Educación antes de aceptar.")
item("caso", "Q781", "C655", "NOR-ESTATUTO", 3, "Niveles para los que acredita el título de normalista superior",
     "Según el artículo 117 de la Ley 115 de 1994, la propuesta del rector",
     [("A", "es procedente, porque la docente está inscrita en el Escalafón Nacional Docente y eso la habilita para cualquier grado.",
       "Es incorrecta. Estar inscrita en el escalafón es un requisito general del artículo 116, pero no amplía los niveles para los que acredita su título. El parágrafo del artículo 117 limita el título de normalista superior a preescolar y básica primaria."),
      ("B", "no es procedente, porque el título de normalista superior solo acredita para preescolar y para la básica primaria.",
       "Es correcta. El parágrafo del artículo 117 dispone que el título de normalista superior sólo acredita para ejercer la docencia en el nivel de preescolar y en el ciclo de educación básica primaria. El 9.° pertenece a la básica secundaria."),
      ("C", "es procedente, porque cualquier educador puede enseñar en un área afín a su formación cuando lo exija el servicio.",
       "Es incorrecta. Confunde el artículo 117 con el 118. La posibilidad de enseñar en un área afín se refiere a profesionales con título distinto al de educación, y no cambia el límite del parágrafo del artículo 117 para el título de normalista superior.")],
     "B",
     "El artículo 117 de la Ley 115 de 1994 establece que el ejercicio de la profesión de educador corresponderá a la formación recibida, y su parágrafo precisa que el título de normalista superior sólo acredita para ejercer la docencia en el nivel de preescolar y en el ciclo de educación básica primaria. El 9.° grado hace parte de la básica secundaria, así que la propuesta no procede, por más afín que sea el tema y aunque la docente esté escalafonada. El caso tiene dos distractores cercanos: el escalafón, que es un requisito distinto, y el área afín, que corresponde al artículo 118. En la CNSC, la formación recibida determina el nivel en que se ejerce.",
     U117p, "Normalista superior: su título solo acredita para preescolar y básica primaria.",
     [(L115, T117p, U117p), (L115, T117, U117)])

caso("C656", "El rumor del recorte",
     "En una institución oficial de Yopal circula el rumor de que, por un déficit presupuestal de la entidad territorial, se reducirán los salarios de los docentes durante el próximo año y se suspenderán algunas prestaciones sociales. Los estudiantes de 11.° de Tecnología, que hacen un taller de verificación de información en redes, le piden a la docente que contraste el rumor con lo que dice la Ley General de Educación.")
item("caso", "Q782", "C656", "NOR-ESTATUTO", 1, "Garantía de no desmejora salarial de los educadores estatales",
     "Según el artículo 115 de la Ley 115 de 1994, frente a los salarios y prestaciones sociales de los educadores",
     [("A", "en ningún caso se podrán desmejorar, y el Estado garantiza su pago oportuno y su reajuste periódico.",
       "Es correcta. El artículo 115, con base en el artículo 53 de la Constitución, dispone que el Estado garantiza el pago oportuno y el reajuste periódico de pensiones y salarios legales, y que en ningún caso se podrán desmejorar los salarios y prestaciones."),
      ("B", "se podrán reducir de forma temporal cuando la entidad territorial demuestre un déficit presupuestal.",
       "Es incorrecta. Es el contenido del rumor. El artículo 115 no prevé excepciones por déficit presupuestal: dispone que en ningún caso se podrán desmejorar los salarios y prestaciones sociales de los educadores estatales."),
      ("C", "se podrán ajustar a la baja si el consejo directivo lo aprueba con la mayoría de sus integrantes.",
       "Es incorrecta. El consejo directivo de una institución no tiene competencia sobre el régimen salarial de los educadores estatales, y el artículo 115 prohíbe en cualquier caso desmejorar sus salarios y prestaciones sociales.")],
     "A",
     "El artículo 115 de la Ley 115 de 1994 establece que el ejercicio de la profesión docente estatal se rige por el régimen especial del Estatuto Docente y por la Ley 115, y que el régimen prestacional es el de la Ley 91 de 1989, la Ley 60 de 1993 y la misma ley. De acuerdo con el artículo 53 de la Constitución, el Estado garantiza el pago oportuno y el reajuste periódico de pensiones y salarios legales, y en ningún caso se podrán desmejorar los salarios y prestaciones sociales de los educadores. El taller muestra cómo contrastar un rumor con una fuente oficial. En la CNSC, la expresión «en ningún caso» descarta cualquier excepción.",
     U115, "Salarios y prestaciones de los educadores estatales: en ningún caso se pueden desmejorar.",
     [(L115, T115a, U115)])

# ---------------- L189 · Ley 115 de 1994, arts. 119 a 124 ----------------
U119 = "Ley 115 de 1994, art. 119"; U121 = "Ley 115 de 1994, art. 121"; U123 = "Ley 115 de 1994, art. 123"; U124 = "Ley 115 de 1994, art. 124"
T119a = "Para los educadores, el título, el ejercicio eficiente de la profesión y el cumplimiento de la Ley serán prueba de idoneidad profesional."
T119b = "El cumplimiento de los deberes y obligaciones, la no violación de las prohibiciones y el no incurrir en las causales de mala conducta establecidas en el Estatuto Docente, darán lugar a presunción de idoneidad ética."
T121 = "Las oficinas de escalafón harán parte de la estructura de las secretarías de educación de las entidades territoriales respectivas"
T121_1 = "Tramitar, conservar y actualizar la documentación referente al escalafón docente."
T121_3 = "Asesorar a la Secretaría de Educación, o al organismo que haga sus veces, a los directivos docentes y a los docentes en lo relacionado con el escalafón docente"
T123 = "Las solicitudes de inscripción que se presenten a las Juntas Seccionales de Escalafón, de conformidad con el Estatuto Docente, deben ser resueltas en un término máximo de dos (2) meses, transcurrido el cual, operará el silencio administrativo positivo en los términos del artículo 41 del Código Contencioso Administrativo."
T124 = "Para tramitar los procesos disciplinarios ante las Juntas Seccionales de Escalafón habrá un plazo máximo de 30 días, contados a partir del conocimiento del hecho sancionable. El incumplimiento de esta disposición será causal de mala conducta y se sancionará con la destitución del funcionario responsable."

caso("C657", "Cartas de recomendación",
     "En el consejo de padres de una institución oficial de Yopal, un acudiente sostiene que la nueva docente de Tecnología debería presentar cartas de recomendación de líderes de la comunidad «para demostrar su idoneidad ética», porque nadie la conoce en el barrio. La docente tiene su título, cumple sus deberes, no ha violado ninguna prohibición ni ha incurrido en causales de mala conducta. El rector consulta la Ley General de Educación para responder.")
item("caso", "Q783", "C657", "NOR-ESTATUTO", 3, "Diferencia entre idoneidad profesional e idoneidad ética del educador",
     "Según el artículo 119 de la Ley 115 de 1994, la presunción de idoneidad ética de la docente se deriva de",
     [("A", "el título, el ejercicio eficiente de la profesión y el cumplimiento de la ley, que la acreditan ante la comunidad.",
       "Es incorrecta. Es una confusión frecuente: el título, el ejercicio eficiente de la profesión y el cumplimiento de la ley son, según el artículo 119, prueba de idoneidad profesional, no la base de la presunción de idoneidad ética."),
      ("B", "el reconocimiento de la comunidad y la ausencia de quejas, que se acreditan con cartas de recomendación.",
       "Es incorrecta. Es la exigencia del acudiente. El artículo 119 no hace depender la idoneidad ética del reconocimiento comunitario ni de cartas; la presume por el cumplimiento de deberes, la no violación de prohibiciones y no incurrir en mala conducta."),
      ("C", "el cumplimiento de sus deberes, la no violación de prohibiciones y no incurrir en causales de mala conducta.",
       "Es correcta. El artículo 119 dispone que el cumplimiento de los deberes y obligaciones, la no violación de las prohibiciones y el no incurrir en las causales de mala conducta del Estatuto Docente darán lugar a presunción de idoneidad ética.")],
     "C",
     "El artículo 119 de la Ley 115 de 1994 distingue dos tipos de idoneidad. La idoneidad profesional se prueba con el título, el ejercicio eficiente de la profesión y el cumplimiento de la ley. La idoneidad ética, en cambio, se presume cuando el educador cumple sus deberes y obligaciones, no viola las prohibiciones y no incurre en las causales de mala conducta establecidas en el Estatuto Docente. Como la docente cumple esas condiciones, su idoneidad ética se presume y no necesita cartas de recomendación. El distractor más cercano es la definición de idoneidad profesional, que es correcta para otra pregunta. En la CNSC, lea con cuidado qué tipo de idoneidad pide el enunciado.",
     U119, "Idoneidad ética: se presume por cumplir deberes, no violar prohibiciones y no incurrir en mala conducta.",
     [(L115, T119b, U119), (L115, T119a, U119)])

caso("C658", "¿A quién le pregunto?",
     "Un docente recién nombrado en una institución oficial de Yopal necesita actualizar los documentos de su escalafón y tiene dudas sobre el trámite. Un compañero le dice que debe escribir directamente a la Junta Nacional de Escalafón en Bogotá; otro, que eso lo resuelve el consejo directivo del colegio. La docente de Tecnología, que pasó por lo mismo, le sugiere revisar la Ley General de Educación.")
item("caso", "Q784", "C658", "NOR-ESTATUTO", 2, "Funciones de las oficinas de escalafón",
     "Según el artículo 121 de la Ley 115 de 1994, la instancia que tramita y actualiza esa documentación y asesora a los docentes es",
     [("A", "la Junta Nacional de Escalafón, porque de ella depende el registro de los docentes del país.",
       "Es incorrecta. La Junta Nacional de Escalafón existe (artículo 120), pero el artículo 121 asigna a las oficinas de escalafón de las secretarías de educación tramitar, conservar y actualizar la documentación y asesorar a los docentes sobre el escalafón."),
      ("B", "la oficina de escalafón, que hace parte de la estructura de la secretaría de educación.",
       "Es correcta. El artículo 121 dispone que las oficinas de escalafón hacen parte de la estructura de las secretarías de educación y les asigna tramitar, conservar y actualizar la documentación del escalafón y asesorar a los docentes en ese tema."),
      ("C", "el consejo directivo del colegio, porque es la máxima instancia del gobierno escolar.",
       "Es incorrecta. El consejo directivo es una instancia del gobierno escolar con funciones institucionales, pero el artículo 121 no le asigna los trámites del escalafón. Esas funciones corresponden a las oficinas de escalafón de las secretarías de educación.")],
     "B",
     "El artículo 121 de la Ley 115 de 1994 dispone que las oficinas de escalafón harán parte de la estructura de las secretarías de educación de las entidades territoriales, o de los organismos que hagan sus veces. Entre sus funciones están tramitar, conservar y actualizar la documentación referente al escalafón docente; llevar el registro de los docentes escalafonados en concordancia con el Registro Nacional de Docentes; asesorar a la secretaría, a los directivos y a los docentes en lo relacionado con el escalafón, y velar por las normas de nombramiento y traslado. Por eso el docente debe acudir a la oficina de escalafón de su secretaría. En la CNSC, ubique la instancia competente más cercana.",
     U121, "Oficina de escalafón (en la secretaría de educación): tramita la documentación y asesora a los docentes.",
     [(L115, T121, U121), (L115, T121_1, "Ley 115 de 1994, art. 121, num. 1"), (L115, T121_3, "Ley 115 de 1994, art. 121, num. 3")])

caso("C659", "Tres meses sin respuesta",
     "En un grupo de estudio para el concurso docente en Yopal, los aspirantes analizan este supuesto: un educador presentó su solicitud de inscripción ante la Junta Seccional de Escalafón, conforme al Estatuto Docente, y pasaron tres meses sin que la junta la resolviera. Uno dice que el silencio significa que la solicitud fue negada; otro, que la ley no fija plazo y debe seguir esperando. La docente de Tecnología propone leer el artículo correspondiente de la Ley 115.")
item("caso", "Q785", "C659", "NOR-ESTATUTO", 2, "Término para resolver la inscripción en el escalafón y silencio positivo",
     "Según el artículo 123 de la Ley 115 de 1994, en el supuesto que analiza el grupo",
     [("A", "opera el silencio administrativo negativo, porque la junta no resolvió dentro del término de dos meses.",
       "Es incorrecta. Acierta en el término de dos meses, pero invierte el efecto. El artículo 123 dispone que, transcurrido ese término sin resolver la solicitud de inscripción, operará el silencio administrativo positivo, no el negativo."),
      ("B", "el educador debe seguir esperando, porque la ley no fija un término para que la junta resuelva.",
       "Es incorrecta. El artículo 123 sí fija un término: las solicitudes de inscripción deben resolverse en un máximo de dos meses. Pasados tres meses sin respuesta, la consecuencia legal es el silencio administrativo positivo."),
      ("C", "opera el silencio administrativo positivo, porque la junta no resolvió dentro del término de dos meses.",
       "Es correcta. El artículo 123 dispone que las solicitudes de inscripción ante las Juntas Seccionales de Escalafón deben resolverse en un término máximo de dos meses, transcurrido el cual operará el silencio administrativo positivo.")],
     "C",
     "El artículo 123 de la Ley 115 de 1994 dispone que las solicitudes de inscripción que se presenten a las Juntas Seccionales de Escalafón, de conformidad con el Estatuto Docente, deben ser resueltas en un término máximo de dos meses. Si ese término transcurre sin respuesta, opera el silencio administrativo positivo en los términos del artículo 41 del Código Contencioso Administrativo, es decir, la falta de respuesta favorece al solicitante. En el supuesto del grupo pasaron tres meses, así que el término venció. Las opciones A y C solo difieren en una palabra: positivo o negativo. En la CNSC, lea cada palabra de las opciones antes de marcar.",
     U123, "Inscripción en el escalafón: dos meses para resolver; si no, silencio administrativo positivo.",
     [(L115, T123, U123)])

caso("C660", "¿Desde cuándo se cuenta?",
     "En el mismo grupo de estudio para el concurso docente en Yopal, los aspirantes discuten el plazo para tramitar los procesos disciplinarios ante las Juntas Seccionales de Escalafón según la Ley 115. Una compañera afirma que el plazo se cuenta desde el día en que ocurrió el hecho; otro cree que es de dos meses, igual que para la inscripción. La docente de Tecnología lee en voz alta el artículo correspondiente.")
item("caso", "Q786", "C660", "NOR-ESTATUTO", 3, "Plazo para tramitar procesos disciplinarios ante las juntas seccionales",
     "Según el artículo 124 de la Ley 115 de 1994, el plazo máximo para tramitar esos procesos es de",
     [("A", "treinta días contados desde el conocimiento del hecho sancionable, y su incumplimiento es causal de mala conducta.",
       "Es correcta. El artículo 124 fija un plazo máximo de 30 días, contados a partir del conocimiento del hecho sancionable, y dispone que su incumplimiento será causal de mala conducta sancionada con la destitución del funcionario responsable."),
      ("B", "treinta días contados desde la ocurrencia del hecho sancionable, y su incumplimiento es causal de mala conducta.",
       "Es incorrecta. Acierta en los treinta días y en la consecuencia, pero cambia el punto de partida. El artículo 124 cuenta el plazo a partir del conocimiento del hecho sancionable, no desde el día en que ocurrió."),
      ("C", "dos meses contados desde el conocimiento del hecho sancionable, y su vencimiento produce silencio positivo.",
       "Es incorrecta. Mezcla el artículo 124 con el 123. Los dos meses y el silencio administrativo positivo corresponden a las solicitudes de inscripción; para los procesos disciplinarios, el artículo 124 fija treinta días.")],
     "A",
     "El artículo 124 de la Ley 115 de 1994 dispone que, para tramitar los procesos disciplinarios ante las Juntas Seccionales de Escalafón, habrá un plazo máximo de 30 días, contados a partir del conocimiento del hecho sancionable. El incumplimiento de esta disposición es causal de mala conducta y se sanciona con la destitución del funcionario responsable. El ítem tiene dos distractores muy cercanos: uno cambia solo el punto de partida del plazo (ocurrencia en lugar de conocimiento) y otro traslada el término de dos meses y el silencio positivo del artículo 123. En la CNSC, verifique a la vez el número, desde cuándo se cuenta y qué consecuencia tiene.",
     U124, "Procesos disciplinarios ante juntas seccionales: 30 días desde el conocimiento del hecho sancionable.",
     [(L115, T124, U124)])

# ---------------- L190 · Ley 1098 de 2006, arts. 67 a 69 ----------------
U67 = "Ley 1098 de 2006, art. 67"; U67p = "Ley 1098 de 2006, art. 67, parágrafo"; U68 = "Ley 1098 de 2006, art. 68"; U69 = "Ley 1098 de 2006, art. 69"
T67 = "El Estado reconocerá el cumplimiento del deber de solidaridad que ejerce la familia diferente a la de origen, que asume la protección de manera permanente de un niño, niña o adolescente y le ofrece condiciones adecuadas para el desarrollo armónico e integral de sus derechos. En tal caso no se modifica el parentesco."
T67p = "Si alguna persona o pareja quiere adoptar al niño que está al cuidado de la familia distinta a la de origen y cumple con las condiciones de adoptabilidad, que exige el código, podrá hacerlo, a menos que la familia que tiene el cuidado del niño, niña o adolescente, decida adoptarlo."
T68a = "Podrá adoptar quien, siendo capaz, haya cumplido 25 años de edad, tenga al menos 15 años más que el adoptable, y garantice idoneidad física, mental, moral y social suficiente para suministrar una familia adecuada y estable al niño, niña o adolescente."
T68c = "Conjuntamente los compañeros permanentes, que demuestren una convivencia ininterrumpida de por lo menos dos (2) años."
T68h = "La existencia de hijos no es obstáculo para la adopción."
T69a = "Podrá adoptarse al mayor de edad, cuando el adoptante hubiera tenido su cuidado personal y haber convivido bajo el mismo techo con él, por lo menos dos años antes de que éste cumpliera los dieciocho (18) años."
T69b = "La adopción de mayores de edad procede por el solo consentimiento entre el adoptante y el adoptivo. Para estos eventos el proceso se adelantará ante un juez de familia."

caso("C661", "Los padrinos de Camila",
     "Camila, estudiante de 4.° de una institución oficial de Yopal, vive desde hace años con sus padrinos, que no son sus parientes y asumieron su protección de manera permanente. Una pareja de otra ciudad, que cumple las condiciones que exige el código, manifestó que quiere adoptarla. Al saberlo, los padrinos decidieron adoptarla ellos mismos. En el comité escolar de convivencia alguien opina que la otra pareja tiene prioridad porque «la solidaridad no crea parentesco». La docente de Tecnología consulta la ley.")
item("caso", "Q787", "C661", "NOR-DERECHOS", 3, "Solidaridad familiar y prelación de la familia que cuida para adoptar",
     "Según el artículo 67 de la Ley 1098 de 2006, en la situación de Camila",
     [("A", "la pareja podrá adoptarla, porque cumple las condiciones del código y los padrinos no son sus parientes.",
       "Es incorrecta. El parágrafo del artículo 67 permite que otra persona o pareja adopte al niño cuidado por una familia distinta a la de origen, pero exceptúa el caso en que esa familia decide adoptarlo, que es lo que hicieron los padrinos."),
      ("B", "los padrinos no podrán adoptarla, porque la solidaridad familiar que ejercen no modifica el parentesco.",
       "Es incorrecta. Es una verdad a medias: el artículo 67 dice que la solidaridad familiar no modifica el parentesco, pero eso no impide adoptar. Su parágrafo, de hecho, prevé que la familia que tiene el cuidado del niño decida adoptarlo."),
      ("C", "la pareja no podrá adoptarla, porque la familia que tiene su cuidado decidió adoptarla y la ley la exceptúa.",
       "Es correcta. El parágrafo del artículo 67 dispone que la persona o pareja que cumpla las condiciones podrá adoptar al niño cuidado por la familia distinta a la de origen, a menos que esa familia decida adoptarlo, como ocurrió con los padrinos.")],
     "C",
     "El artículo 67 de la Ley 1098 de 2006 reconoce la solidaridad familiar: el Estado reconoce el deber que cumple la familia distinta a la de origen que asume de manera permanente la protección de un niño y le ofrece condiciones para el desarrollo de sus derechos, aunque eso no modifica el parentesco. Su parágrafo resuelve el caso: si otra persona o pareja que cumple las condiciones quiere adoptar al niño, podrá hacerlo, a menos que la familia que lo cuida decida adoptarlo. Los padrinos tomaron esa decisión, de modo que la excepción los favorece. En la CNSC, lea siempre el parágrafo: allí suelen estar las excepciones que deciden el caso.",
     U67p, "Solidaridad familiar: si la familia que cuida al niño decide adoptarlo, otra pareja no puede hacerlo.",
     [(L1098, T67p, U67p), (L1098, T67, U67)])

caso("C662", "Ya cumplió dieciocho",
     "Esteban, estudiante de 11.° de una institución oficial de Yopal, acaba de cumplir 18 años. Desde los 12 vive con la señora Rosa, que ha tenido su cuidado personal y con quien convive bajo el mismo techo. Ambos quieren formalizar la adopción, pero un vecino les dice que eso ya no es posible porque Esteban es mayor de edad y nunca fue declarado en situación de adoptabilidad. La docente de Tecnología, su directora de grupo, revisa el Código de la Infancia y la Adolescencia.")
item("caso", "Q788", "C662", "NOR-DERECHOS", 2, "Procedencia y trámite de la adopción de mayores de edad",
     "Según el artículo 69 de la Ley 1098 de 2006, la adopción de Esteban",
     [("A", "no procede, porque la adopción solo se decreta para niños, niñas o adolescentes declarados adoptables.",
       "Es incorrecta. Es la opinión del vecino. El artículo 69 admite la adopción del mayor de edad cuando el adoptante tuvo su cuidado personal y convivió con él al menos dos años antes de que cumpliera dieciocho, como ocurre con Esteban y la señora Rosa."),
      ("B", "procede por el solo consentimiento de los dos, en un proceso que se adelanta ante un juez de familia.",
       "Es correcta. El artículo 69 permite adoptar al mayor de edad cuando el adoptante tuvo su cuidado personal y convivió con él al menos dos años antes de los dieciocho, y dispone que procede por el solo consentimiento entre ambos, ante un juez de familia."),
      ("C", "procede solo si el defensor de familia lo declara adoptable y sus padres biológicos dan su consentimiento.",
       "Es incorrecta. El artículo 69 no exige declaratoria de adoptabilidad ni el consentimiento de los padres biológicos para adoptar a un mayor de edad: la adopción procede por el solo consentimiento entre el adoptante y el adoptivo.")],
     "B",
     "El artículo 69 de la Ley 1098 de 2006 regula la adopción de mayores de edad. Procede cuando el adoptante hubiera tenido el cuidado personal del adoptivo y hubiera convivido bajo el mismo techo con él por lo menos dos años antes de que cumpliera los dieciocho años. Esteban vive con la señora Rosa desde los doce, así que cumple la condición. En estos casos la adopción procede por el solo consentimiento entre el adoptante y el adoptivo, y el proceso se adelanta ante un juez de familia; no se exige declaratoria de adoptabilidad. En la CNSC, recuerde las dos condiciones: cuidado personal y convivencia de al menos dos años antes de la mayoría de edad.",
     U69, "Adopción de mayor de edad: convivencia y cuidado dos años antes de los 18; solo consentimiento; juez de familia.",
     [(L1098, T69a, U69), (L1098, T69b, U69)])

ficha = {
    "id": "F63", "familia": "NOR-DERECHOS",
    "titulo": "Quién puede adoptar (Ley 1098, art. 68)",
    "lectura": "El artículo 68 del Código de la Infancia y la Adolescencia fija los requisitos para adoptar. Puede adoptar quien, siendo capaz, haya cumplido 25 años de edad, tenga al menos 15 años más que el adoptable y garantice idoneidad física, mental, moral y social suficiente para darle una familia adecuada y estable. Las mismas calidades se exigen a quienes adoptan conjuntamente. La norma enumera quiénes pueden adoptar: las personas solteras; los cónyuges conjuntamente; los compañeros permanentes conjuntamente, si demuestran una convivencia ininterrumpida de por lo menos dos años; el guardador a su pupilo o ex pupilo, una vez aprobadas las cuentas de su administración; y el cónyuge o compañero permanente al hijo de su pareja, con dos años de convivencia, caso en el que no se aplica el requisito de edad. El parágrafo 1 aclara que la existencia de hijos no es obstáculo para la adopción, y el parágrafo 2, que si el niño tiene bienes la adopción se hace con las formalidades exigidas para los guardadores.",
    "puntos": [
        "Requisitos generales: ser capaz, haber cumplido 25 años, tener al menos 15 años más que el adoptable y garantizar idoneidad física, mental, moral y social.",
        "Compañeros permanentes: adoptan conjuntamente si demuestran convivencia ininterrumpida de por lo menos dos años.",
        "Cónyuge o compañero que adopta al hijo de su pareja: dos años de convivencia; no se aplica el requisito de edad.",
        "Parágrafo 1: la existencia de hijos no es obstáculo para la adopción."
    ],
    "citas": [
        {"doc": L1098, "texto": T68a, "ubicacion": U68},
        {"doc": L1098, "texto": T68c, "ubicacion": "Ley 1098 de 2006, art. 68, num. 3"},
        {"doc": L1098, "texto": T68h, "ubicacion": "Ley 1098 de 2006, art. 68, parágrafo 1"}
    ]
}

item("conocimiento", "K125", "F63", "NOR-DERECHOS", 1, "Edad mínima y diferencia de edad para adoptar",
     "Según el artículo 68 de la Ley 1098 de 2006, puede adoptar quien, siendo capaz,",
     [("A", "haya cumplido 18 años de edad y tenga al menos 10 años más que el adoptable.",
       "Es incorrecta. Confunde la mayoría de edad con el requisito para adoptar. El artículo 68 exige haber cumplido 25 años de edad y tener al menos 15 años más que el adoptable, además de garantizar idoneidad física, mental, moral y social."),
      ("B", "haya cumplido 30 años de edad y tenga al menos 20 años más que el adoptable.",
       "Es incorrecta. Exagera las cifras de la norma. El artículo 68 fija la edad mínima en 25 años y la diferencia mínima con el adoptable en 15 años, junto con la idoneidad física, mental, moral y social suficiente."),
      ("C", "haya cumplido 25 años de edad y tenga al menos 15 años más que el adoptable.",
       "Es correcta. El artículo 68 dispone que podrá adoptar quien, siendo capaz, haya cumplido 25 años de edad, tenga al menos 15 años más que el adoptable y garantice idoneidad física, mental, moral y social para darle una familia adecuada.")],
     "C",
     "El artículo 68 de la Ley 1098 de 2006 establece los requisitos generales para adoptar: ser capaz, haber cumplido 25 años de edad, tener al menos 15 años más que el adoptable y garantizar idoneidad física, mental, moral y social suficiente para suministrar una familia adecuada y estable al niño, niña o adolescente. Las mismas calidades se exigen a quienes adoptan conjuntamente. Hay una excepción en cuanto a la edad: no se aplica cuando el cónyuge o compañero permanente adopta al hijo de su pareja o a un pariente en los grados que señala la norma. En la CNSC, memorice la pareja de cifras: 25 años de edad y 15 años de diferencia.",
     U68, "Para adoptar: 25 años cumplidos y al menos 15 años más que el adoptable.",
     [(L1098, T68a, U68)])

item("conocimiento", "K126", "F63", "NOR-DERECHOS", 1, "Adopción conjunta por compañeros permanentes",
     "Según el numeral 3 del artículo 68 de la Ley 1098 de 2006, los compañeros permanentes pueden adoptar conjuntamente si",
     [("A", "demuestran una convivencia ininterrumpida de por lo menos dos años.",
       "Es correcta. El numeral 3 del artículo 68 permite adoptar conjuntamente a los compañeros permanentes que demuestren una convivencia ininterrumpida de por lo menos dos años, término que se cuenta desde el divorcio si había un vínculo matrimonial anterior."),
      ("B", "demuestran una convivencia ininterrumpida de por lo menos un año.",
       "Es incorrecta. Reduce el término de la norma. El numeral 3 del artículo 68 exige a los compañeros permanentes una convivencia ininterrumpida de por lo menos dos años para adoptar conjuntamente, no de un año."),
      ("C", "formalizan antes su unión mediante matrimonio civil o religioso.",
       "Es incorrecta. El artículo 68 distingue a los cónyuges (numeral 2) de los compañeros permanentes (numeral 3) y permite que estos últimos adopten conjuntamente sin casarse, siempre que demuestren dos años de convivencia ininterrumpida.")],
     "A",
     "El artículo 68 de la Ley 1098 de 2006 enumera quiénes pueden adoptar: las personas solteras, los cónyuges conjuntamente, los compañeros permanentes conjuntamente, el guardador a su pupilo o ex pupilo y el cónyuge o compañero permanente al hijo de su pareja. Para los compañeros permanentes, el numeral 3 exige que demuestren una convivencia ininterrumpida de por lo menos dos años; si alguno tuvo un vínculo matrimonial anterior, el término se cuenta desde la sentencia de divorcio. No se exige que formalicen la unión con matrimonio. Además, el parágrafo 1 aclara que la existencia de hijos no es obstáculo para adoptar. En la CNSC, asocie compañeros permanentes con dos años de convivencia ininterrumpida.",
     "Ley 1098 de 2006, art. 68, num. 3", "Compañeros permanentes: adoptan conjuntamente con dos años de convivencia ininterrumpida.",
     [(L1098, T68c, "Ley 1098 de 2006, art. 68, num. 3"), (L1098, T68h, "Ley 1098 de 2006, art. 68, parágrafo 1")])

# ---------------- Familias priorizadas: DIS-DIDAC, DIS-COMP, NOR-SIST, NOR-CONV-TIPO ----------------
U_OC_RED = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.4.1 Redes y comunidades virtuales"
T_OC_red1 = "Las redes sociales buscan desarrollar habilidades de comunicación interactiva, a partir de la conformación de grupos para compartir contenidos, experiencias, realizar discusiones y construcciones conceptuales conjuntas o planificar y desarrollar actividades o productos conjuntos."
T_OC_red2 = "Los miembros de estos grupos sociales asumen roles como, por ejemplo: líder encargado de la producción general, integrador encargado de hacer seguimiento de tareas, documentalista encargado de llevar el registro de las elaboraciones conjuntas, y multimedialista encargado de manejo de medios y producción, el curador o creador de contenidos."

caso("C663", "La campaña del celular",
     "En 8.° de una institución oficial de Yopal, la docente de Tecnología organiza a los estudiantes en un grupo cerrado de una red social escolar para producir una campaña sobre el uso responsable del celular. Mateo se encarga de la producción general; Luisa verifica que cada integrante entregue sus tareas a tiempo; Andrés edita los videos y maneja los medios. A Valentina le asigna guardar las actas de las discusiones y las versiones sucesivas del guion que el grupo va construyendo.")
item("caso", "Q789", "C663", "DIS-DIDAC", 3, "Roles en la estrategia de redes sociales con uso de las TIC",
     "Según las Orientaciones Curriculares de Tecnología e Informática, el rol asignado a Valentina corresponde al de",
     [("A", "integradora, encargada de hacer seguimiento de las tareas del grupo.",
       "Es incorrecta. Según las Orientaciones, el integrador se encarga de hacer seguimiento de tareas, que es lo que hace Luisa. Valentina no verifica entregas: lleva el registro de lo que el grupo elabora en conjunto, función del documentalista."),
      ("B", "multimedialista, encargada del manejo de los medios del grupo.",
       "Es incorrecta. El multimedialista se encarga del manejo de medios y de la producción, que es la tarea de Andrés al editar los videos. Guardar actas y versiones del guion corresponde al registro de las elaboraciones conjuntas."),
      ("C", "documentalista, encargada de registrar lo que el grupo elabora.",
       "Es correcta. Las Orientaciones describen al documentalista como el encargado de llevar el registro de las elaboraciones conjuntas. Las actas de las discusiones y las versiones sucesivas del guion son precisamente ese registro.")],
     "C",
     "Las Orientaciones Curriculares de Tecnología e Informática (2022) incluyen las redes sociales entre las estrategias didácticas con uso de las TIC. Buscan desarrollar habilidades de comunicación interactiva mediante grupos que comparten contenidos, discuten, construyen conceptos o desarrollan productos conjuntos. Sus miembros asumen roles: líder encargado de la producción general, integrador encargado de hacer seguimiento de tareas, documentalista encargado de llevar el registro de las elaboraciones conjuntas y multimedialista encargado del manejo de medios y producción. Valentina guarda actas y versiones del guion: es la documentalista. El distractor más cercano es el integrador, que sigue las tareas, no lo producido. En la CNSC, relacione cada rol con su verbo.",
     U_OC_RED, "Redes sociales (OC 2022): líder, integrador (tareas), documentalista (registro) y multimedialista (medios).",
     [(OC, T_OC_red2, U_OC_RED), (OC, T_OC_red1, U_OC_RED)])

U_G30_1011A = "Guía 30 MEN (2008), Décimo a Undécimo, Apropiación y uso de la tecnología"
U_G30_1011N = "Guía 30 MEN (2008), Décimo a Undécimo, Naturaleza y evolución de la tecnología"
T_G30_int = "Integro componentes y pongo en marcha sistemas informáticos personales utilizando manuales e instrucciones."
T_G30_1011comp = "Tengo en cuenta principios de funcionamiento y criterios de selección, para la utilización eficiente y segura de artefactos, productos, servicios, procesos y sistemas tecnológicos de mi entorno."
T_G30_1011nat = "Analizo y valoro críticamente los componentes y evolución de los sistemas tecnológicos y las estrategias para su desarrollo."

caso("C664", "Computadores de piezas donadas",
     "Una empresa de Yopal dona a una institución oficial cajas con piezas de computador en buen estado: tarjetas madre, memorias, discos y fuentes de poder. En 10.°, la docente de Tecnología propone que los estudiantes, organizados en equipos, ensamblen los equipos siguiendo los manuales de cada fabricante, instalen el sistema operativo y los dejen funcionando para la sala de la sede rural. Todas las piezas funcionan desde la primera prueba. La docente debe ubicar el desempeño en el plan de área.")
item("caso", "Q790", "C664", "DIS-COMP", 3, "Ubicar el desempeño de integrar y poner en marcha sistemas informáticos",
     "Según la Guía 30, para 10.° y 11.°, el desempeño que trabaja la actividad pertenece al componente",
     [("A", "Solución de problemas con tecnología, porque los estudiantes detectan fallas y proponen estrategias para repararlas.",
       "Es incorrecta. Detectar y formular hipótesis sobre fallas es un desempeño de Solución de problemas en 10.° y 11.°, pero en el caso todas las piezas funcionan: los estudiantes no reparan, sino que integran componentes y ponen en marcha los equipos."),
      ("B", "Naturaleza y evolución de la tecnología, porque los estudiantes analizan los componentes de los sistemas tecnológicos.",
       "Es incorrecta. La competencia de Naturaleza y evolución en 10.° y 11.° habla de analizar y valorar críticamente los componentes y la evolución de los sistemas, pero la actividad no analiza su evolución: ensambla y pone en marcha equipos."),
      ("C", "Apropiación y uso de la tecnología, porque los estudiantes integran componentes y ponen en marcha sistemas con manuales.",
       "Es correcta. Entre los desempeños de Apropiación y uso para 10.° y 11.°, la Guía 30 incluye integrar componentes y poner en marcha sistemas informáticos personales utilizando manuales e instrucciones, que es lo que hacen los estudiantes.")],
     "C",
     "La Guía 30 organiza los desempeños por componente y grupo de grados. Para 10.° y 11.°, el componente Apropiación y uso de la tecnología, cuya competencia es tener en cuenta principios de funcionamiento y criterios de selección para la utilización eficiente y segura de artefactos y sistemas, incluye el desempeño «Integro componentes y pongo en marcha sistemas informáticos personales utilizando manuales e instrucciones». La actividad de los computadores donados corresponde exactamente a ese desempeño. Los distractores usan palabras cercanas: componentes (Naturaleza y evolución) y fallas (Solución de problemas). En la CNSC, ubique el desempeño por la acción central del estudiante, no por las palabras sueltas del caso.",
     U_G30_1011A, "Ensamblar y poner en marcha computadores con manuales: Apropiación y uso, 10.° y 11.° (Guía 30).",
     [(G30, T_G30_int, U_G30_1011A), (G30, T_G30_1011comp, U_G30_1011A), (G30, T_G30_1011nat, U_G30_1011N)])

U13_7 = "Ley 1620 de 2013, art. 13, num. 7"; U13_5 = "Ley 1620 de 2013, art. 13, num. 5"
T13_7 = "Hacer seguimiento al cumplimiento de las disposiciones establecidas en el manual de convivencia, y presentar informes a la respectiva instancia que hace parte de la estructura del Sistema Nacional de Convivencia Escolar y Formación para los Derechos Humanos, la Educación para la Sexualidad y la Prevención y Mitigación de la Violencia Escolar, de los casos o situaciones que haya conocido el comité."

caso("C665", "El informe de fin de año",
     "Al cierre del año, el comité escolar de convivencia de una institución oficial de Yopal revisa las catorce situaciones que conoció. Solo en dos de ellas activó la Ruta de Atención Integral ante otras autoridades; las demás se atendieron con los protocolos internos. Un integrante propone informar a la instancia del Sistema Nacional de Convivencia Escolar únicamente esos dos casos, «porque los demás ya se resolvieron». La docente de Tecnología, que lidera estrategias de convivencia y hace parte del comité, revisa la ley.")
item("caso", "Q791", "C665", "NOR-SIST", 2, "Seguimiento al manual e informes del comité escolar de convivencia",
     "Según el artículo 13 de la Ley 1620 de 2013, frente a los informes, al comité le corresponde",
     [("A", "informar a la instancia respectiva del Sistema solo los casos en que activó la Ruta ante otras autoridades.",
       "Es incorrecta. Es la propuesta del integrante. El numeral 7 del artículo 13 no limita los informes a los casos en que se activó la Ruta: el comité debe informar de los casos o situaciones que haya conocido, también de los atendidos internamente."),
      ("B", "informar a la instancia respectiva del Sistema de los casos o situaciones que haya conocido el comité.",
       "Es correcta. El numeral 7 del artículo 13 asigna al comité hacer seguimiento al cumplimiento del manual de convivencia y presentar informes a la respectiva instancia del Sistema Nacional de Convivencia Escolar de los casos o situaciones que haya conocido."),
      ("C", "informar solo al consejo directivo de la institución, que es la instancia que adopta el manual.",
       "Es incorrecta. El consejo directivo tiene funciones sobre el manual de convivencia, pero el numeral 7 del artículo 13 ordena presentar los informes a la respectiva instancia que hace parte de la estructura del Sistema Nacional de Convivencia Escolar.")],
     "B",
     "El artículo 13 de la Ley 1620 de 2013 enumera las funciones del comité escolar de convivencia. Su numeral 7 le asigna hacer seguimiento al cumplimiento de las disposiciones del manual de convivencia y presentar informes a la respectiva instancia que hace parte de la estructura del Sistema Nacional de Convivencia Escolar de los casos o situaciones que haya conocido el comité. La norma no distingue entre los casos resueltos internamente y aquellos en que se activó la Ruta ante otras autoridades, que corresponde al numeral 5. Informar todos los casos permite al Sistema hacer seguimiento y tomar decisiones. En la CNSC, desconfíe de las opciones que recortan el alcance de una función legal.",
     U13_7, "El comité escolar informa a la instancia del Sistema de todos los casos o situaciones que conoció.",
     [(L1620, T13_7, U13_7)])

U39_3 = "Decreto 1965 de 2013, art. 39, num. 3"
T39_3 = "Agresión escolar. Es toda acción realizada por uno o varios integrantes de la comunidad educativa que busca afectar negativamente a otros miembros de la comunidad educativa, de los cuales por lo menos uno es estudiante. La agresión escolar puede ser física, verbal, gestual, relacional y electrónica."
T39_3d = "Agresión relacional. Es toda acción que busque afectar negativamente las relaciones que otros tienen. Incluye excluir de grupos, aislar deliberadamente y difundir rumores o secretos buscando afectar negativamente el estatus o imagen que tiene la persona frente a otros."
T39_3b = "Agresión verbal. Es toda acción que busque con las palabras degradar, humillar, atemorizar, descalificar a otros. Incluye insultos, apodos ofensivos, burlas y amenazas."
T39_3e = "Agresión electrónica. Es toda acción que busque afectar negativamente a otros a través de medios electrónicos."

caso("C666", "Nadie la escoge",
     "En la clase de Tecnología de 7.° de una institución oficial de Yopal, la docente pide formar equipos para un proyecto de robótica. Desde hace dos semanas, un grupo de estudiantes se pone de acuerdo para que nadie acepte a Natalia en ningún equipo y, en los descansos, cuentan de boca en boca un supuesto secreto suyo para que los demás dejen de hablarle. No hay insultos, golpes ni mensajes por celular o redes. La docente debe identificar el tipo de agresión antes de aplicar el protocolo.")
item("caso", "Q792", "C666", "NOR-CONV-TIPO", 2, "Identificar la agresión relacional según el Decreto 1965",
     "Según el artículo 39 del Decreto 1965 de 2013, la conducta del grupo contra Natalia es una agresión",
     [("A", "relacional, porque excluye de los grupos y difunde un secreto para afectar su imagen ante otros.",
       "Es correcta. El artículo 39 define la agresión relacional como la acción que busca afectar negativamente las relaciones que otros tienen, e incluye excluir de grupos, aislar deliberadamente y difundir rumores o secretos para afectar el estatus o la imagen de la persona."),
      ("B", "verbal, porque se vale de palabras dichas de boca en boca para descalificar a una compañera.",
       "Es incorrecta. La agresión verbal busca con las palabras degradar, humillar, atemorizar o descalificar, e incluye insultos, apodos, burlas y amenazas. Aquí no hay insultos: lo que se busca es aislar a Natalia y dañar sus relaciones, rasgo de la agresión relacional."),
      ("C", "electrónica, porque busca afectar negativamente a una compañera difundiendo información privada suya.",
       "Es incorrecta. La agresión electrónica se realiza a través de medios electrónicos, como redes sociales, correos o mensajes. El caso aclara que no hubo mensajes por celular ni redes: el secreto circuló de boca en boca y se acompañó de exclusión de los grupos.")],
     "A",
     "El artículo 39 del Decreto 1965 de 2013 define la agresión escolar como toda acción de uno o varios integrantes de la comunidad educativa que busca afectar negativamente a otros, de los cuales por lo menos uno es estudiante, y la clasifica en física, verbal, gestual, relacional y electrónica. La agresión relacional busca afectar negativamente las relaciones que otros tienen e incluye excluir de grupos, aislar deliberadamente y difundir rumores o secretos para dañar el estatus o la imagen de la persona. Eso hace el grupo con Natalia. No es electrónica porque no usa medios electrónicos, ni verbal porque no hay insultos ni burlas. En la CNSC, identifique el tipo por el medio y por el fin de la acción.",
     U39_3, "Agresión relacional: excluir, aislar o difundir rumores o secretos para dañar las relaciones o la imagen.",
     [(D1965, T39_3d, "Decreto 1965 de 2013, art. 39, num. 3, lit. d"), (D1965, T39_3b, "Decreto 1965 de 2013, art. 39, num. 3, lit. b"), (D1965, T39_3, U39_3), (D1965, T39_3e, "Decreto 1965 de 2013, art. 39, num. 3, lit. e")])

lote = {"id": "2026-12-20", "fecha": "2026-12-20", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-20.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems")
