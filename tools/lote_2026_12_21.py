"""Lote 2026-12-21 (lecturas L191, L192, L193, L194; ficha F64 sobre L194; DIS-DIDAC, NOR-SIST, DIS-COMP, DIS-SEG)."""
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


# ---------------- L191 · Ley 115 de 1994, arts. 125 a 131 ----------------
U125 = "Ley 115 de 1994, art. 125"; U129p = "Ley 115 de 1994, art. 129, parágrafo"; U130 = "Ley 115 de 1994, art. 130"
U130p = "Ley 115 de 1994, art. 130, parágrafo"; U131 = "Ley 115 de 1994, art. 131"
T125 = "Se adiciona a las causales de mala conducta establecidas en el artículo 46 del Decreto 2277 de 1979, el acoso sexual y, en consecuencia, a quien incurra en ella se le aplicará lo previsto en el artículo 53 del mencionado Decreto y la sanción definitiva de exclusión del escalafón, de conformidad con el Estatuto Docente."
T129p = "En las instituciones educativas del Estado, los cargos directivos docentes deben ser provistos con docentes escalafonados y de reconocida trayectoria en materia educativa. Mientras ejerzan el cargo tendrán derecho a una remuneración adicional y cumplirán funciones, según la reglamentación que expida el Gobierno Nacional."
T126 = "Los educadores que ejerzan funciones de dirección, de coordinación, de supervisión e inspección, de programación y de asesoría, son directivos docentes."
T130 = "Los rectores o directores de las instituciones educativas del Estado tienen la facultad de sancionar disciplinariamente a los docentes de su institución de conformidad con el Estatuto Docente y la presente Ley y a los funcionarios administrativos de acuerdo con lo establecido en la carrera administrativa."
T130p = "Los gobernadores y los alcaldes que asuman el nombramiento de los educadores, tienen la facultad de sancionarlos cuando a ello hubiere lugar, de conformidad con el Estatuto Docente y la presente Ley."
T131a = "En caso de ausencias temporales o definitivas de directivos docentes o de educadores en un establecimiento educativo estatal, el rector o director encargará de sus funciones a otra persona calificada vinculada a la institución, mientras la autoridad competente suple la ausencia o provee el cargo."
T131b = "El rector o director informará inmediatamente por escrito a la autoridad competente para que dicte el acto administrativo necesario en un plazo no mayor de quince (15) días hábiles, momento a partir del cual se producen los efectos laborales correspondientes."

caso("C667", "Lo que dice la ley sobre el acoso",
     "En una jornada de inducción para docentes nuevos de las instituciones oficiales de Yopal, la orientadora presenta un supuesto para analizar: un educador incurre en acoso sexual. Un asistente afirma que eso es solo una falta leve que se resuelve con una amonestación privada; otro, que la Ley General de Educación no dice nada al respecto porque es un asunto del manual de convivencia. La docente de Tecnología pide leer el artículo correspondiente.")
item("caso", "Q793", "C667", "NOR-ESTATUTO", 2, "El acoso sexual como causal de mala conducta del educador",
     "Según el artículo 125 de la Ley 115 de 1994, en el supuesto que se analiza",
     [("A", "el acoso sexual se trata en el manual de convivencia y se sanciona con una amonestación escrita en la hoja de vida.",
       "Es incorrecta. El manual de convivencia regula las relaciones de la comunidad educativa, pero el artículo 125 de la Ley 115 trata el acoso sexual del educador como causal de mala conducta, con la sanción definitiva de exclusión del escalafón."),
      ("B", "el acoso sexual es causal de mala conducta y conlleva la sanción definitiva de exclusión del escalafón docente.",
       "Es correcta. El artículo 125 adiciona el acoso sexual a las causales de mala conducta del artículo 46 del Decreto 2277 de 1979 y dispone que a quien incurra en ella se le aplicará la sanción definitiva de exclusión del escalafón, conforme al Estatuto Docente."),
      ("C", "el acoso sexual es una falta leve que se sanciona con amonestación privada, salvo que el educador reincida.",
       "Es incorrecta. Es la postura del primer asistente. La ley no lo trata como falta leve ni condiciona la sanción a la reincidencia: el artículo 125 lo incluye entre las causales de mala conducta y prevé la exclusión definitiva del escalafón.")],
     "B",
     "El artículo 125 de la Ley 115 de 1994 adiciona el acoso sexual a las causales de mala conducta establecidas en el artículo 46 del Decreto 2277 de 1979. En consecuencia, a quien incurra en ella se le aplica lo previsto en el artículo 53 de ese decreto y la sanción definitiva de exclusión del escalafón, de conformidad con el Estatuto Docente. No se trata de una falta leve ni de un asunto que se resuelva solo en el manual de convivencia. Frente a cualquier situación de este tipo, el docente debe además activar los protocolos de protección del estudiante. En la CNSC, asocie acoso sexual del educador con causal de mala conducta y exclusión del escalafón.",
     U125, "Acoso sexual del educador: causal de mala conducta con sanción definitiva de exclusión del escalafón.",
     [(L115, T125, U125)])

caso("C668", "La licencia del profesor de 6.°",
     "El docente de Tecnología de 6.° de una institución oficial de Yopal sale a una licencia de dos meses. Para que los estudiantes no pierdan clases, el rector analiza qué hacer mientras la secretaría de educación cubre la ausencia. La coordinadora le sugiere encargar las clases a una docente de la institución con formación en sistemas que tiene horas disponibles, y le pregunta cuándo debe avisar a la secretaría.")
item("caso", "Q794", "C668", "NOR-ESTATUTO", 3, "Encargo de funciones ante la ausencia de un educador",
     "Según el artículo 131 de la Ley 115 de 1994, el rector debe",
     [("A", "encargar las funciones a una persona calificada vinculada a la institución e informar de inmediato y por escrito a la autoridad.",
       "Es correcta. El artículo 131 dispone que, ante ausencias temporales o definitivas, el rector encargará de las funciones a otra persona calificada vinculada a la institución e informará inmediatamente por escrito a la autoridad competente."),
      ("B", "encargar las funciones a una persona calificada vinculada a la institución e informar a la autoridad dentro de quince días hábiles.",
       "Es incorrecta. Acierta en el encargo, pero confunde los plazos. El rector debe informar inmediatamente por escrito; los quince días hábiles son el plazo máximo de la autoridad competente para dictar el acto administrativo necesario."),
      ("C", "contratar directamente a un profesional externo calificado y comunicarlo por escrito a la autoridad competente de inmediato.",
       "Es incorrecta. El artículo 131 no faculta al rector para contratar a una persona externa: le ordena encargar las funciones a otra persona calificada vinculada a la institución mientras la autoridad competente suple la ausencia o provee el cargo.")],
     "A",
     "El artículo 131 de la Ley 115 de 1994 regula el encargo de funciones. En caso de ausencias temporales o definitivas de directivos docentes o de educadores en un establecimiento estatal, el rector encargará de sus funciones a otra persona calificada vinculada a la institución, mientras la autoridad competente suple la ausencia o provee el cargo. Además, informará inmediatamente por escrito a la autoridad competente, que debe dictar el acto administrativo en un plazo no mayor de quince días hábiles; desde ese momento se producen los efectos laborales. El distractor más cercano traslada al rector el plazo de la autoridad. En la CNSC, distinga quién actúa y en qué plazo: el rector, de inmediato; la autoridad, en quince días hábiles.",
     U131, "Ausencia de un educador: el rector encarga a alguien calificado de la institución y avisa de inmediato por escrito.",
     [(L115, T131a, U131), (L115, T131b, U131)])

caso("C669", "¿Quién puede sancionar?",
     "En una institución oficial de Yopal, un docente incumple de manera reiterada sus horarios de clase. En el consejo académico, una docente opina que solo la secretaría de educación puede iniciar una sanción; otro dice que eso le corresponde al personero estudiantil, porque representa a los estudiantes afectados. La docente de Tecnología propone consultar la Ley General de Educación antes de seguir la discusión.")
item("caso", "Q795", "C669", "NOR-ESTATUTO", 2, "Facultad sancionatoria del rector sobre los docentes",
     "Según el artículo 130 de la Ley 115 de 1994, frente a los docentes de la institución",
     [("A", "el personero estudiantil puede sancionarlos, porque representa los derechos de los estudiantes afectados.",
       "Es incorrecta. El personero estudiantil promueve los derechos y deberes de los estudiantes, pero el artículo 130 no le asigna facultades disciplinarias. Esa facultad sobre los docentes la tiene el rector, conforme al Estatuto Docente y a la Ley 115."),
      ("B", "solo la secretaría de educación puede sancionarlos, porque el rector no tiene facultades disciplinarias sobre ellos.",
       "Es incorrecta. El artículo 130 reconoce expresamente al rector la facultad de sancionar disciplinariamente a los docentes de su institución. Su parágrafo agrega que gobernadores y alcaldes que asuman el nombramiento también pueden sancionarlos, pero no de forma exclusiva."),
      ("C", "el rector tiene la facultad de sancionarlos disciplinariamente, de conformidad con el Estatuto Docente y la ley.",
       "Es correcta. El artículo 130 dispone que los rectores o directores de las instituciones educativas del Estado tienen la facultad de sancionar disciplinariamente a los docentes de su institución, de conformidad con el Estatuto Docente y la Ley 115.")],
     "C",
     "El artículo 130 de la Ley 115 de 1994 otorga a los rectores o directores de las instituciones educativas del Estado la facultad de sancionar disciplinariamente a los docentes de su institución, de conformidad con el Estatuto Docente y la misma ley, y a los funcionarios administrativos según las normas de carrera administrativa. Su parágrafo añade que los gobernadores y alcaldes que asuman el nombramiento de los educadores también pueden sancionarlos cuando haya lugar. Ni el personero estudiantil ni el consejo académico tienen esa facultad. En la CNSC, identifique la autoridad que la norma nombra expresamente y desconfíe de las opciones que dicen «solo» cuando la ley prevé varias autoridades.",
     U130, "El rector puede sancionar disciplinariamente a los docentes de su institución (Estatuto Docente y Ley 115).",
     [(L115, T130, U130), (L115, T130p, U130p)])

caso("C670", "Una coordinación por proveer",
     "En una institución oficial de Yopal queda vacante el cargo de coordinador. Un integrante del consejo directivo propone que lo asuma un ingeniero que acaba de llegar como docente provisional de Tecnología, todavía sin escalafón, «porque domina las plataformas de gestión académica». La docente de Tecnología, representante de los docentes en el consejo, consulta qué exige la Ley General de Educación para proveer los cargos directivos docentes.")
item("caso", "Q796", "C670", "NOR-ESTATUTO", 2, "Provisión de los cargos directivos docentes en instituciones estatales",
     "Según el parágrafo del artículo 129 de la Ley 115 de 1994, los cargos directivos docentes en las instituciones del Estado deben proveerse con",
     [("A", "profesionales con dominio de herramientas tecnológicas y experiencia en gestión, sin importar el escalafón.",
       "Es incorrecta. Es el argumento del integrante del consejo. El dominio de plataformas puede ser útil, pero el parágrafo del artículo 129 exige que los cargos directivos se provean con docentes escalafonados y de reconocida trayectoria en materia educativa."),
      ("B", "docentes escalafonados y de reconocida trayectoria en materia educativa, que reciben remuneración adicional.",
       "Es correcta. El parágrafo del artículo 129 dispone que los cargos directivos docentes deben ser provistos con docentes escalafonados y de reconocida trayectoria en materia educativa, que mientras ejerzan el cargo tendrán derecho a una remuneración adicional."),
      ("C", "docentes elegidos por el consejo directivo entre quienes tengan la mayor antigüedad dentro de la institución.",
       "Es incorrecta. El parágrafo del artículo 129 no hace depender la provisión de la elección del consejo directivo ni de la antigüedad en la institución: exige docentes escalafonados y de reconocida trayectoria en materia educativa.")],
     "B",
     "El artículo 126 de la Ley 115 de 1994 define como directivos docentes a los educadores que ejercen funciones de dirección, coordinación, supervisión e inspección, programación y asesoría, y el artículo 129 enumera los cargos, entre ellos el de coordinador. Su parágrafo fija el requisito: en las instituciones del Estado, los cargos directivos docentes deben ser provistos con docentes escalafonados y de reconocida trayectoria en materia educativa; mientras ejerzan el cargo, tienen derecho a una remuneración adicional. Un docente sin escalafón no cumple ese requisito, por más que domine las plataformas. En la CNSC, separe las cualidades deseables de los requisitos legales del cargo.",
     U129p, "Cargos directivos docentes estatales: docentes escalafonados y de reconocida trayectoria educativa.",
     [(L115, T129p, U129p), (L115, T126, "Ley 115 de 1994, art. 126")])

# ---------------- L192 · Ley 1098 de 2006, arts. 70 a 73 ----------------
U70 = "Ley 1098 de 2006, art. 70"; U71 = "Ley 1098 de 2006, art. 71"; U72 = "Ley 1098 de 2006, art. 72"; U73 = "Ley 1098 de 2006, art. 73"
T70a = "Atendiendo las facultades jurisdiccionales de las autoridades indígenas, la adopción de un niño, una niña o un adolescente indígena cuando los adoptantes sean miembros de su propia comunidad procederá de acuerdo con sus usos y costumbres."
T70b = "Cuando los adoptantes sean personas que no pertenecen a la comunidad del niño, niña o adolescente indígena, la adopción procederá mediante consulta previa y con el concepto favorable de las autoridades de la comunidad de origen y se realizará de acuerdo con lo establecido en el presente Código."
T71 = "Si hay una familia colombiana residente en el país o en el exterior y una extranjera, se preferirá a la familia colombiana, y si hay dos familias extranjeras una de un país no adherido a la Convención de La Haya o a otro convenio de carácter bilateral o multilateral en el mismo sentido y otra sí, se privilegiará aquella del país firmante del convenio respectivo."
T71a = "El Instituto Colombiano de Bienestar Familiar y las instituciones autorizadas por éste para adelantar el programa de adopción, preferirán, en igualdad de condiciones, las solicitudes presentadas por los y las colombianas, cuando llenen los requisitos establecidos en el presente Código."
T72a = "Además de las disposiciones anteriores, la adopción internacional se regirá por los Tratados y Convenios Internacionales ratificados por Colombia sobre esta materia."
T72b = "Tanto las agencias internacionales como los organismos acreditados deberán renovar la autorización ante el Instituto Colombiano de Bienestar Familiar cada dos años."
T73a = "Por programa de adopción se entiende el conjunto de actividades tendientes a restablecer el derecho del niño, niña o adolescente a tener una familia."
T73b = "El Instituto Colombiano de Bienestar Familiar a través del Comité de Adopción en cada Regional y Agencia y las instituciones autorizadas por este para desarrollar el Programa de Adopción a través de su Comité de Adopción será la instancia responsable de la selección de las familias colombianas y extranjeras adoptantes y de la asignación de los niños, niñas y adolescentes adoptables."

caso("C671", "Un niño de la comunidad",
     "Wilson, estudiante indígena de 3.° de una sede rural de Yopal, perteneciente a una comunidad del departamento, fue declarado en situación de adoptabilidad. Una pareja de Yopal que no pertenece a la comunidad desea adoptarlo. En una charla sobre derechos que la docente de Tecnología orienta con apoyo de una presentación interactiva, un padre de familia pregunta si basta con que la pareja cumpla los requisitos generales del código o si se necesita algo más.")
item("caso", "Q797", "C671", "NOR-DERECHOS", 3, "Adopción de niños indígenas por adoptantes ajenos a la comunidad",
     "Según el artículo 70 de la Ley 1098 de 2006, la adopción de Wilson por esa pareja",
     [("A", "procede según los usos y costumbres de la comunidad, porque se trata de un niño indígena de esa comunidad.",
       "Es incorrecta. El artículo 70 prevé que la adopción proceda según los usos y costumbres de la comunidad cuando los adoptantes son miembros de ella. La pareja no pertenece a la comunidad, de modo que se aplica la otra regla del artículo."),
      ("B", "procede con el solo cumplimiento de los requisitos del código, porque los adoptantes no son de la comunidad.",
       "Es incorrecta. Es una verdad a medias: la adopción se realiza conforme al código, pero el artículo 70 agrega dos condiciones para adoptantes ajenos a la comunidad: la consulta previa y el concepto favorable de las autoridades de la comunidad de origen."),
      ("C", "procede mediante consulta previa y con concepto favorable de las autoridades de su comunidad de origen.",
       "Es correcta. El artículo 70 dispone que, cuando los adoptantes no pertenecen a la comunidad del niño indígena, la adopción procederá mediante consulta previa y con el concepto favorable de las autoridades de la comunidad de origen, conforme al código.")],
     "C",
     "El artículo 70 de la Ley 1098 de 2006 distingue dos situaciones en la adopción de un niño, niña o adolescente indígena. Si los adoptantes son miembros de su propia comunidad, la adopción procede de acuerdo con sus usos y costumbres, en atención a las facultades jurisdiccionales de las autoridades indígenas. Si los adoptantes no pertenecen a la comunidad, como la pareja del caso, la adopción procede mediante consulta previa y con el concepto favorable de las autoridades de la comunidad de origen, y se realiza conforme al código. Por eso no basta con los requisitos generales. En la CNSC, verifique primero a qué supuesto corresponde el caso antes de aplicar la regla.",
     U70, "Niño indígena con adoptantes ajenos a su comunidad: consulta previa y concepto favorable de sus autoridades.",
     [(L1098, T70b, U70), (L1098, T70a, U70)])

caso("C672", "Dos solicitudes para Sara",
     "En un taller de 11.° sobre bases de datos, la docente de Tecnología usa como ejemplo un caso ficticio de asignación de familias. Sara, niña declarada adoptable, tiene dos solicitudes que cumplen en igualdad de condiciones los requisitos del código: una pareja colombiana que reside en España y una pareja extranjera de un país firmante de la Convención de La Haya. Los estudiantes deben programar la regla de prelación que aplicaría el comité según la ley.")
item("caso", "Q798", "C672", "NOR-DERECHOS", 3, "Prelación para adoptantes colombianos",
     "Según el artículo 71 de la Ley 1098 de 2006, la regla que deben programar indica que se prefiere a",
     [("A", "la pareja colombiana, porque se prefiere a la familia colombiana aunque resida en el exterior.",
       "Es correcta. El artículo 71 dispone que, si hay una familia colombiana residente en el país o en el exterior y una extranjera, se preferirá a la familia colombiana. Que la pareja viva en España no le quita esa prelación."),
      ("B", "la pareja extranjera, porque su país es firmante de la Convención de La Haya sobre adopción.",
       "Es incorrecta. Aplica la regla en el supuesto equivocado. El criterio del país firmante de la Convención de La Haya sirve para decidir entre dos familias extranjeras; frente a una familia colombiana y una extranjera, se prefiere a la colombiana."),
      ("C", "ninguna de las dos, porque la familia colombiana solo tiene prelación si reside en Colombia.",
       "Es incorrecta. El artículo 71 no exige que la familia colombiana resida en el país: dispone expresamente que se preferirá a la familia colombiana residente en el país o en el exterior frente a una familia extranjera.")],
     "A",
     "El artículo 71 de la Ley 1098 de 2006 establece la prelación para adoptantes colombianos. El ICBF y las instituciones autorizadas preferirán, en igualdad de condiciones, las solicitudes de colombianos que llenen los requisitos del código. La norma precisa dos reglas: si hay una familia colombiana, residente en el país o en el exterior, y una extranjera, se prefiere a la colombiana; y si hay dos familias extranjeras, una de un país adherido a la Convención de La Haya o a un convenio similar y otra no, se privilegia la del país firmante. En el caso compiten una familia colombiana y una extranjera, así que se aplica la primera regla. En la CNSC, identifique qué regla corresponde a cada combinación.",
     U71, "Familia colombiana (en el país o en el exterior) frente a extranjera: se prefiere la colombiana.",
     [(L1098, T71, U71), (L1098, T71a, U71)])

caso("C673", "La agencia del informe",
     "Para un proyecto de 10.° sobre gobierno digital, un grupo revisa en internet la información pública de una agencia internacional acreditada para adelantar adopciones internacionales en Colombia. La página dice que su autorización ante el ICBF «es permanente». La docente de Tecnología, que trabaja la verificación de información en fuentes oficiales, les pide contrastar ese dato con el Código de la Infancia y la Adolescencia.")
item("caso", "Q799", "C673", "NOR-DERECHOS", 1, "Renovación de la autorización de las agencias de adopción internacional",
     "Según el artículo 72 de la Ley 1098 de 2006, las agencias internacionales y los organismos acreditados deben renovar su autorización ante el ICBF",
     [("A", "cada cinco años, ante el Ministerio del Interior y de Justicia de Colombia.",
       "Es incorrecta. Cambia el plazo y la entidad. El artículo 72 menciona al Ministerio del Interior y de Justicia para reconocer personería jurídica, pero la renovación de la autorización se hace ante el ICBF cada dos años."),
      ("B", "cada dos años, ante el Instituto Colombiano de Bienestar Familiar.",
       "Es correcta. El artículo 72 dispone que tanto las agencias internacionales como los organismos acreditados deberán renovar la autorización ante el Instituto Colombiano de Bienestar Familiar cada dos años; por eso el dato de la página es falso."),
      ("C", "una sola vez, cuando cambie su representante legal en Colombia.",
       "Es incorrecta. El artículo 72 no condiciona la renovación al cambio de representante legal. Fija un período fijo: las agencias y organismos acreditados deben renovar la autorización ante el ICBF cada dos años.")],
     "B",
     "El artículo 72 de la Ley 1098 de 2006 dispone que la adopción internacional se rige, además, por los tratados y convenios internacionales ratificados por Colombia. El ICBF, como autoridad central, autoriza a los organismos acreditados y agencias internacionales, previo cumplimiento de los requisitos legales y de los convenios, y teniendo en cuenta la necesidad del servicio; el Ministerio del Interior y de Justicia reconoce su personería jurídica. La norma agrega que tanto las agencias internacionales como los organismos acreditados deben renovar la autorización ante el ICBF cada dos años. Por eso, una autorización «permanente» contradice la ley. En la CNSC, memorice el dato: renovación ante el ICBF cada dos años.",
     U72, "Agencias de adopción internacional: renuevan la autorización ante el ICBF cada dos años.",
     [(L1098, T72b, U72), (L1098, T72a, U72)])

caso("C674", "¿Quién escoge la familia?",
     "Durante una actividad de 9.° sobre algoritmos de asignación, una estudiante cuenta que a su prima, declarada adoptable, «le va a escoger familia el juez que lleve el caso». Otro compañero cree que eso lo decide la defensora de familia que la acompaña. La docente de Tecnología aprovecha para mostrar que en la vida real estas decisiones las toman instancias definidas por la ley y propone consultar el Código de la Infancia y la Adolescencia.")
item("caso", "Q800", "C674", "NOR-DERECHOS", 2, "Instancia responsable de seleccionar familias y asignar niños adoptables",
     "Según el artículo 73 de la Ley 1098 de 2006, la instancia responsable de seleccionar a las familias adoptantes y asignar a los niños adoptables es",
     [("A", "el Comité de Adopción del ICBF en cada regional y agencia, o el de la institución autorizada.",
       "Es correcta. El artículo 73 dispone que el ICBF, a través del Comité de Adopción en cada regional y agencia, y las instituciones autorizadas, a través de su propio comité, son la instancia responsable de seleccionar familias y asignar niños adoptables."),
      ("B", "el juez de familia que conoce del proceso, porque es quien decreta la adopción mediante sentencia.",
       "Es incorrecta. Es la idea de la estudiante. El artículo 73 no asigna al juez la selección de familias ni la asignación de los niños adoptables: esa responsabilidad corresponde a los Comités de Adopción del ICBF y de las instituciones autorizadas."),
      ("C", "la defensora de familia que acompaña a la niña, porque es quien conoce de cerca su situación.",
       "Es incorrecta. La defensora de familia cumple funciones de protección, pero el artículo 73 señala como instancia responsable de seleccionar a las familias adoptantes y asignar a los niños a los Comités de Adopción del ICBF y de las instituciones autorizadas.")],
     "A",
     "El artículo 73 de la Ley 1098 de 2006 define el programa de adopción como el conjunto de actividades tendientes a restablecer el derecho del niño, niña o adolescente a tener una familia. La misma norma señala la instancia responsable de la selección de las familias colombianas y extranjeras adoptantes y de la asignación de los niños adoptables: el ICBF a través del Comité de Adopción en cada regional y agencia, y las instituciones autorizadas a través de su propio Comité de Adopción. En esa asignación se da prelación a las familias colombianas. Ni el juez ni la defensora escogen la familia. En la CNSC, ubique la instancia que la norma nombra de manera expresa.",
     U73, "Seleccionar familias y asignar niños adoptables: Comité de Adopción del ICBF o de la institución autorizada.",
     [(L1098, T73b, U73), (L1098, T73a, U73)])

# ---------------- L193 · Ley 115 de 1994, arts. 132 a 138 ----------------
U132 = "Ley 115 de 1994, art. 132"; U133 = "Ley 115 de 1994, art. 133"; U134 = "Ley 115 de 1994, art. 134"; U136 = "Ley 115 de 1994, art. 136"
U138 = "Ley 115 de 1994, art. 138"; U138p = "Ley 115 de 1994, art. 138, parágrafo"
T132 = "El rector o director del establecimiento educativo podrá otorgar distinciones o imponer sanciones a los estudiantes según el reglamento o manual de convivencia de éste, en concordancia con lo que al respecto disponga el Ministerio de Educación Nacional."
T133 = "Anualmente los veinte (20) educadores estatales de la educación por niveles y grados mejor evaluados del país y que además hayan cumplido 10 años de servicio, tendrán por una (1) sola vez, como estímulo, un (1) año de estudio sabático, por cuenta del Estado, según la reglamentación que expida el Gobierno Nacional."
T134 = "Los docentes estatales que presten sus servicios en zonas de difícil acceso o en situación crítica de inseguridad o mineras, disfrutarán, además, de una bonificación especial y de una disminución en el tiempo requerido para el ascenso dentro del escalafón, según reglamentación que expida el Gobierno Nacional."
T136 = "El uno por ciento (1%) de los proyectos de vivienda social, será adjudicado prioritariamente a solicitantes que sean educadores o administradores educativos de establecimientos públicos o privados y que reúnan las condiciones del proyecto respectivo."
T138req = "c) Ofrecer un proyecto educativo institucional. Los establecimientos educativos por niveles y grados, deben contar con la infraestructura administrativa y soportes de la actividad pedagógica para ofrecer al menos un grado de preescolar y los nueve grados de educación básica."
T138p = "Cumplidos estos plazos, no podrán existir establecimientos educativos que ofrezcan exclusivamente educación básica, en uno sólo de sus ciclos de primaria o secundaria."
T138conv = "Mientras ofrezcan un nivel de educación de manera parcial, deberán establecer convenios con otros establecimientos que desarrollen un proyecto educativo similar o complementario, para garantizar la continuidad del proceso educativo de sus alumnos."

caso("C675", "Campeones de robótica",
     "Un equipo de 9.° de una institución oficial de Yopal gana el primer puesto en un torneo regional de robótica, preparado en la clase de Tecnología. El consejo de padres quiere entregarles una distinción oficial de la institución en la izada de bandera, y el docente de Tecnología, que los entrenó, propone otorgarla él mismo. La coordinadora sugiere revisar quién tiene la facultad de otorgar distinciones a los estudiantes.")
item("caso", "Q801", "C675", "NOR-ORG", 2, "Facultad del rector para otorgar distinciones e imponer sanciones a los estudiantes",
     "Según el artículo 132 de la Ley 115 de 1994, la distinción oficial a los estudiantes la puede otorgar",
     [("A", "el docente de Tecnología, porque fue quien preparó y acompañó al equipo durante el torneo regional.",
       "Es incorrecta. El docente puede reconocer el esfuerzo en su clase y postular al equipo, pero el artículo 132 asigna la facultad de otorgar distinciones a los estudiantes al rector o director, según el manual de convivencia."),
      ("B", "el consejo de padres, porque fue la instancia que propuso formalmente el reconocimiento ante la institución educativa.",
       "Es incorrecta. El consejo de padres puede proponer el reconocimiento, pero el artículo 132 no le atribuye la facultad de otorgar distinciones: esa facultad corresponde al rector o director, conforme al reglamento o manual de convivencia."),
      ("C", "el rector, según el manual de convivencia y en concordancia con lo que disponga el Ministerio de Educación.",
       "Es correcta. El artículo 132 dispone que el rector o director podrá otorgar distinciones o imponer sanciones a los estudiantes según el reglamento o manual de convivencia, en concordancia con lo que disponga el Ministerio de Educación Nacional.")],
     "C",
     "El artículo 132 de la Ley 115 de 1994 dispone que el rector o director del establecimiento educativo podrá otorgar distinciones o imponer sanciones a los estudiantes según el reglamento o manual de convivencia, en concordancia con lo que disponga el Ministerio de Educación Nacional. Por eso, el docente y el consejo de padres pueden proponer o postular el reconocimiento, pero la distinción oficial la otorga el rector conforme al manual. La misma lógica aplica a las sanciones: se imponen según lo previsto en el manual y con debido proceso. En la CNSC, diferencie quién propone una decisión de quién tiene la facultad legal de tomarla.",
     U132, "Distinciones y sanciones a estudiantes: las otorga o impone el rector según el manual de convivencia.",
     [(L115, T132, U132)])

caso("C676", "La mejor evaluada",
     "Una docente de Tecnología de una institución oficial de Yopal, con ocho años de servicio en el sector oficial, recibe la noticia de que quedó entre los veinte educadores estatales mejor evaluados del país. Sus colegas la felicitan y le dicen que ya tiene asegurado un año sabático pagado por el Estado y que, si vuelve a quedar entre los mejores, podrá repetirlo. Ella revisa la Ley General de Educación.")
item("caso", "Q802", "C676", "NOR-ESTATUTO", 3, "Condiciones del estímulo de año sabático",
     "Según el artículo 133 de la Ley 115 de 1994, frente al año sabático la docente",
     [("A", "accede al estímulo y podrá repetirlo cada vez que vuelva a quedar entre los veinte mejor evaluados.",
       "Es incorrecta. Comete dos errores: la docente no cumple los diez años de servicio que exige el artículo 133, y el estímulo se concede por una sola vez, de modo que no puede repetirse aunque vuelva a quedar entre los mejores."),
      ("B", "no accede todavía, porque además de estar entre los mejor evaluados se exigen diez años de servicio.",
       "Es correcta. El artículo 133 exige dos condiciones concurrentes: estar entre los veinte educadores estatales mejor evaluados del país y haber cumplido diez años de servicio. Con ocho años, la docente aún no cumple la segunda condición."),
      ("C", "accede al estímulo por una sola vez, porque basta con estar entre los veinte educadores mejor evaluados.",
       "Es incorrecta. Acierta en que el estímulo se concede por una sola vez, pero olvida la segunda condición del artículo 133: además de estar entre los veinte mejor evaluados, el educador debe haber cumplido diez años de servicio.")],
     "B",
     "El artículo 133 de la Ley 115 de 1994 establece el año sabático como estímulo: anualmente, los veinte educadores estatales de la educación por niveles y grados mejor evaluados del país y que además hayan cumplido diez años de servicio tendrán, por una sola vez, un año de estudio sabático por cuenta del Estado, según la reglamentación del Gobierno Nacional. Las dos condiciones son concurrentes, como lo indica la expresión «y que además». La docente cumple la primera, pero no la segunda, porque lleva ocho años. Además, el estímulo no se repite. En la CNSC, revise todas las condiciones de un beneficio y fíjese en expresiones como «por una sola vez».",
     U133, "Año sabático: estar entre los 20 mejor evaluados y tener 10 años de servicio; se concede una sola vez.",
     [(L115, T133, U133)])

caso("C677", "La sede de la vereda",
     "Una docente de Tecnología acepta un traslado a una sede rural de Yopal reconocida por la secretaría de educación como zona de difícil acceso. Antes de mudarse, le pregunta a la coordinadora qué estímulo específico prevé la Ley General de Educación para los docentes estatales que prestan sus servicios en ese tipo de zonas. La coordinadora le recomienda leer el capítulo de estímulos para docentes.")
item("caso", "Q803", "C677", "NOR-ESTATUTO", 2, "Incentivo para docentes en zonas de difícil acceso",
     "Según el artículo 134 de la Ley 115 de 1994, la docente disfrutará de",
     [("A", "una bonificación especial y una disminución del tiempo requerido para el ascenso en el escalafón.",
       "Es correcta. El artículo 134 dispone que los docentes estatales que presten sus servicios en zonas de difícil acceso disfrutarán de una bonificación especial y de una disminución en el tiempo requerido para el ascenso dentro del escalafón."),
      ("B", "un año de estudio sabático por cuenta del Estado, una vez cumpla diez años en esa zona rural.",
       "Es incorrecta. Confunde el artículo 134 con el 133. El año sabático es un estímulo para los veinte educadores mejor evaluados con diez años de servicio, no un incentivo ligado a trabajar en zonas de difícil acceso."),
      ("C", "la adjudicación prioritaria de una vivienda dentro del uno por ciento de los proyectos sociales.",
       "Es incorrecta. Confunde el artículo 134 con el 136. La adjudicación prioritaria del uno por ciento de los proyectos de vivienda social beneficia a educadores en general, no es el incentivo específico para quienes laboran en zonas de difícil acceso.")],
     "A",
     "El capítulo de estímulos para docentes de la Ley 115 de 1994 prevé varios beneficios distintos. El artículo 134 se refiere específicamente a los docentes estatales que prestan sus servicios en zonas de difícil acceso, en situación crítica de inseguridad o mineras: disfrutarán, además, de una bonificación especial y de una disminución en el tiempo requerido para el ascenso dentro del escalafón, según la reglamentación del Gobierno Nacional. Los demás estímulos tienen otros destinatarios: el año sabático (artículo 133) es para los veinte mejor evaluados con diez años de servicio, y el uno por ciento de la vivienda social (artículo 136) es para educadores en general. En la CNSC, relacione cada estímulo con su destinatario.",
     U134, "Zonas de difícil acceso, inseguridad o mineras: bonificación especial y menos tiempo para ascender.",
     [(L115, T134, U134), (L115, T133, U133), (L115, T136, U136)])

caso("C678", "Un colegio solo de primaria",
     "Una fundación quiere abrir en una vereda de Yopal un establecimiento educativo que ofrezca únicamente de 1.° a 5.° de primaria, sin preescolar ni secundaria, porque «es lo que más se necesita». En la mesa de trabajo con la secretaría de educación participa la docente de Tecnología de la institución vecina, que pregunta qué dice la Ley General de Educación sobre los grados que deben ofrecer los establecimientos por niveles y grados.")
item("caso", "Q804", "C678", "NOR-SERV", 3, "Grados que deben ofrecer los establecimientos educativos",
     "Según el artículo 138 de la Ley 115 de 1994, los establecimientos educativos por niveles y grados",
     [("A", "pueden ofrecer solo la básica primaria de manera permanente, siempre que tengan licencia de funcionamiento y PEI.",
       "Es incorrecta. La licencia y el PEI son requisitos del establecimiento, pero no lo autorizan a ofrecer solo primaria de forma permanente. El parágrafo del artículo 138 dispone que no podrán existir establecimientos que ofrezcan exclusivamente uno de los ciclos de la básica."),
      ("B", "deben ofrecer todos los grados desde preescolar hasta la media, y no se admiten convenios con otros establecimientos.",
       "Es incorrecta. Exagera la exigencia y niega una salida que la ley sí prevé. El artículo 138 pide al menos un grado de preescolar y los nueve de la básica, y mientras la oferta sea parcial ordena establecer convenios para garantizar la continuidad."),
      ("C", "deben poder ofrecer al menos un grado de preescolar y los nueve de la básica, y si su oferta es parcial, hacer convenios.",
       "Es correcta. El artículo 138 exige contar con infraestructura y soportes para ofrecer al menos un grado de preescolar y los nueve grados de la básica, y mientras se ofrezca un nivel de manera parcial, establecer convenios que garanticen la continuidad.")],
     "C",
     "El artículo 138 de la Ley 115 de 1994 exige que todo establecimiento educativo tenga licencia de funcionamiento o reconocimiento oficial, disponga de estructura administrativa, planta física y medios educativos adecuados, y ofrezca un proyecto educativo institucional. Además, los establecimientos por niveles y grados deben contar con la infraestructura y los soportes pedagógicos para ofrecer al menos un grado de preescolar y los nueve grados de educación básica. Su parágrafo agrega que, cumplidos los plazos, no podrán existir establecimientos que ofrezcan exclusivamente uno de los ciclos de la básica, y que mientras la oferta sea parcial deben establecer convenios para garantizar la continuidad. En la CNSC, recuerde: preescolar más nueve grados de básica, o convenios mientras tanto.",
     U138, "Establecimiento por niveles y grados: al menos un grado de preescolar y los nueve de básica; si es parcial, convenios.",
     [(L115, T138req, U138), (L115, T138p, U138p), (L115, T138conv, U138p)])

# ---------------- L194 · Ley 1098 de 2006, arts. 73 (parágrafos) a 75 ----------------
U73p1 = "Ley 1098 de 2006, art. 73, parágrafo 1"; U73p2 = "Ley 1098 de 2006, art. 73, parágrafo 2"
U74 = "Ley 1098 de 2006, art. 74"; U74p = "Ley 1098 de 2006, art. 74, parágrafo"; U75 = "Ley 1098 de 2006, art. 75"; U75p1 = "Ley 1098 de 2006, art. 75, parágrafo 1"
T73p1 = "Las instituciones autorizadas para desarrollar el Programa de Adopción garantizarán plenamente los derechos de los niños, niñas y adolescentes susceptibles de ser adoptados, mientras permanezcan bajo su cuidado y no podrán entregarlos a persona alguna sin el cumplimiento de los requisitos establecidos en el presente Código."
T73p2 = "Los Comités de Adopciones del ICBF y de las instituciones autorizadas estarán integrados por el director regional del ICBF o su delegado, el director de la institución o su delegado, un trabajador social, un psicólogo y por las demás personas que designen, según sea el caso, el ICBF o las juntas directivas de las instituciones."
T74a = "Ni el Instituto Colombiano de Bienestar Familiar ni las instituciones autorizadas por este para desarrollar el programa de adopción, podrán cobrar directa o indirectamente retribución alguna por la entrega de un niño, niña o adolescente para ser adoptado."
T74b = "Tampoco podrán recibir donaciones de familias adoptantes, previamente a la adopción."
T74c = "Quedan absolutamente prohibidas las donaciones de personas naturales o instituciones extranjeras a las instituciones colombianas como retribución por la entrega de niños, niñas o adolescentes en adopción."
T74p = "Sin perjuicio de las acciones penales a que haya lugar, el incumplimiento de esta disposición acarreará la destitución del funcionario infractor, o la cancelación de la autorización para adelantar el programa de adopción si el hecho se hubiere cometido por una institución autorizada."
T75a = "Todos los documentos y actuaciones administrativas o judiciales propios del proceso de adopción, serán reservados por el término de veinte (20) años a partir de la ejecutoria de la sentencia judicial."
T75b = "De ellos solo se podrá expedir copia de la solicitud que los adoptantes hicieren directamente, a través de su apoderado o del Defensor de Familia o del adoptivo que hubiere llegado a la mayoría de edad"
T75p1 = "El adoptado, no obstante, podrá acudir ante el Tribunal Superior correspondiente, mediante apoderado o asistido por el defensor de familia, según el caso, para solicitar que se ordene el levantamiento de la reserva y el acceso a la información."

caso("C679", "Las tabletas de la familia Rojas",
     "La familia Rojas, colombiana, adelanta un proceso de adopción en una institución autorizada por el ICBF en Casanare. Mientras espera la asignación, ofrece donar a la institución veinte tabletas para su sala de sistemas. La directora de la institución consulta a una docente de Tecnología de Yopal, amiga suya, sobre cómo configurar los equipos, y ella le sugiere verificar primero si la institución puede recibir esa donación.")
item("caso", "Q805", "C679", "NOR-DERECHOS", 2, "Prohibición de recibir donaciones de familias adoptantes",
     "Según el artículo 74 de la Ley 1098 de 2006, frente a la donación ofrecida por la familia Rojas, la institución",
     [("A", "puede recibirla, porque la prohibición de donaciones solo se aplica a personas o instituciones extranjeras.",
       "Es incorrecta. Es una verdad a medias: el artículo 74 prohíbe absolutamente las donaciones extranjeras como retribución, pero además dispone que las instituciones autorizadas no podrán recibir donaciones de familias adoptantes previamente a la adopción, sean o no colombianas."),
      ("B", "no puede recibirla, porque no se pueden recibir donaciones de familias adoptantes antes de la adopción.",
       "Es correcta. El artículo 74 dispone que ni el ICBF ni las instituciones autorizadas podrán recibir donaciones de familias adoptantes previamente a la adopción. La familia Rojas aún espera la asignación, de modo que la donación está prohibida."),
      ("C", "puede recibirla, siempre que la registre en sus estados contables y la información sea pública.",
       "Es incorrecta. La transparencia contable es una exigencia para las agencias de adopción internacional, pero no vuelve permitida una donación prohibida. El artículo 74 impide recibir donaciones de familias adoptantes antes de la adopción.")],
     "B",
     "El artículo 74 de la Ley 1098 de 2006 establece la prohibición de pago. Ni el ICBF ni las instituciones autorizadas pueden cobrar directa o indirectamente retribución alguna por la entrega de un niño para ser adoptado, ni dar recompensa a los padres o presionarlos para obtener su consentimiento. Tampoco pueden recibir donaciones de familias adoptantes previamente a la adopción, y quedan absolutamente prohibidas las donaciones extranjeras como retribución. El incumplimiento acarrea la destitución del funcionario o la cancelación de la autorización de la institución. La familia Rojas está en proceso, así que la donación no puede recibirse. En la CNSC, fíjese en el momento: «previamente a la adopción».",
     U74, "Instituciones de adopción: no pueden recibir donaciones de familias adoptantes antes de la adopción.",
     [(L1098, T74b, U74), (L1098, T74c, U74), (L1098, T74a, U74)])

caso("C680", "La copia del expediente",
     "Julián, estudiante de 11.° de una institución oficial de Yopal, fue adoptado cuando era bebé y acaba de cumplir 18 años. La sentencia de adopción quedó ejecutoriada hace diecisiete años. Para un proyecto de Tecnología sobre su historia familiar, quiere pedir copia de los documentos de su proceso de adopción, pero un funcionario le dice que solo sus padres adoptivos pueden solicitarla y que, además, debe esperar a que se cumplan veinte años de reserva. La docente revisa el Código de la Infancia y la Adolescencia.")
item("caso", "Q806", "C680", "NOR-DERECHOS", 3, "Reserva del proceso de adopción y quiénes pueden pedir copia",
     "Según el artículo 75 de la Ley 1098 de 2006, Julián",
     [("A", "puede solicitar la copia directamente, porque la ley lo autoriza como adoptivo que llegó a la mayoría de edad.",
       "Es correcta. El artículo 75 establece una reserva de veinte años, pero permite expedir copia a solicitud, entre otros, del adoptivo que hubiere llegado a la mayoría de edad. Julián ya cumplió 18 años, así que puede pedirla aunque la reserva siga vigente."),
      ("B", "no puede solicitar la copia, porque la ley reserva esa solicitud a sus padres adoptivos y a su apoderado.",
       "Es incorrecta. Es lo que dice el funcionario. El artículo 75 incluye entre quienes pueden solicitar copia a los adoptantes, al defensor de familia y también al adoptivo que hubiere llegado a la mayoría de edad, como Julián."),
      ("C", "podrá solicitar la copia solo cuando se cumplan los veinte años de reserva contados desde la sentencia.",
       "Es incorrecta. Acierta en el término de veinte años de reserva, pero no en su efecto: durante la reserva el artículo 75 permite expedir copia a ciertas personas, entre ellas el adoptivo que llegó a la mayoría de edad.")],
     "A",
     "El artículo 75 de la Ley 1098 de 2006 dispone que todos los documentos y actuaciones del proceso de adopción son reservados por veinte años a partir de la ejecutoria de la sentencia. Sin embargo, la reserva no es absoluta: de ellos se puede expedir copia a solicitud de los adoptantes, directamente o mediante apoderado, del defensor de familia o del adoptivo que hubiere llegado a la mayoría de edad, además de ciertas autoridades para investigaciones penales o disciplinarias. El parágrafo 1 permite también al adoptado acudir al Tribunal Superior para pedir el levantamiento de la reserva. Julián es mayor de edad, así que puede pedir la copia. En la CNSC, recuerde que una reserva puede tener excepciones expresas.",
     U75, "Reserva de 20 años del proceso de adopción; el adoptivo mayor de edad puede pedir copia.",
     [(L1098, T75b, U75), (L1098, T75a, U75), (L1098, T75p1, U75p1)])

ficha = {
    "id": "F64", "familia": "NOR-DERECHOS",
    "titulo": "Comités de adopción y prohibición de pago (Ley 1098, arts. 73 y 74)",
    "lectura": "El artículo 73 del Código de la Infancia y la Adolescencia define el programa de adopción y señala al Comité de Adopción del ICBF, en cada regional y agencia, y al de cada institución autorizada como la instancia que selecciona a las familias adoptantes y asigna a los niños adoptables. Sus parágrafos agregan reglas importantes. Las instituciones autorizadas deben garantizar plenamente los derechos de los niños susceptibles de ser adoptados mientras estén bajo su cuidado y no pueden entregarlos a nadie sin cumplir los requisitos del código. Los Comités de Adopciones están integrados por el director regional del ICBF o su delegado, el director de la institución o su delegado, un trabajador social, un psicólogo y las demás personas que designen el ICBF o las juntas directivas. El artículo 74 prohíbe cobrar retribución por la entrega de un niño, recompensar a los padres o presionarlos, y recibir donaciones de familias adoptantes antes de la adopción. Su parágrafo fija la consecuencia del incumplimiento, sin perjuicio de las acciones penales.",
    "puntos": [
        "Comités de Adopciones: director regional del ICBF o su delegado, director de la institución o su delegado, un trabajador social, un psicólogo y los demás que se designen.",
        "Las instituciones autorizadas garantizan plenamente los derechos de los niños adoptables bajo su cuidado.",
        "Prohibido cobrar retribución por la entrega de un niño y recibir donaciones de familias adoptantes antes de la adopción.",
        "Incumplimiento del artículo 74: destitución del funcionario infractor o cancelación de la autorización de la institución."
    ],
    "citas": [
        {"doc": L1098, "texto": T73p2, "ubicacion": U73p2},
        {"doc": L1098, "texto": T73p1, "ubicacion": U73p1},
        {"doc": L1098, "texto": T74p, "ubicacion": U74p}
    ]
}

item("conocimiento", "K127", "F64", "NOR-DERECHOS", 1, "Integración de los Comités de Adopciones",
     "Según el parágrafo 2 del artículo 73 de la Ley 1098 de 2006, los Comités de Adopciones están integrados, entre otros, por",
     [("A", "el defensor de familia, un juez de familia, un médico pediatra y un representante de los padres.",
       "Es incorrecta. Ninguno de esos integrantes aparece en el parágrafo 2 del artículo 73. La norma menciona al director regional del ICBF o su delegado, al director de la institución o su delegado, a un trabajador social y a un psicólogo."),
      ("B", "el gobernador o su delegado, el secretario de educación, un abogado y un docente orientador.",
       "Es incorrecta. El parágrafo 2 del artículo 73 no incluye autoridades territoriales ni del sector educativo. Los comités se integran con el director regional del ICBF o su delegado, el director de la institución, un trabajador social y un psicólogo."),
      ("C", "el director regional del ICBF, el director de la institución, un trabajador social y un psicólogo.",
       "Es correcta. El parágrafo 2 del artículo 73 dispone que los Comités de Adopciones se integran por el director regional del ICBF o su delegado, el director de la institución o su delegado, un trabajador social, un psicólogo y las demás personas designadas.")],
     "C",
     "El parágrafo 2 del artículo 73 de la Ley 1098 de 2006 regula la integración de los Comités de Adopciones del ICBF y de las instituciones autorizadas. Están conformados por el director regional del ICBF o su delegado, el director de la institución o su delegado, un trabajador social, un psicólogo y las demás personas que designen, según el caso, el ICBF o las juntas directivas de las instituciones. Estos comités son la instancia responsable de seleccionar a las familias adoptantes y de asignar a los niños adoptables. La composición combina la autoridad del ICBF y de la institución con miradas profesionales del trabajo social y la psicología. En la CNSC, recuerde los cuatro integrantes fijos.",
     U73p2, "Comité de Adopciones: director regional ICBF, director de la institución, trabajador social y psicólogo.",
     [(L1098, T73p2, U73p2)])

item("conocimiento", "K128", "F64", "NOR-DERECHOS", 1, "Consecuencia del incumplimiento de la prohibición de pago",
     "Según el parágrafo del artículo 74 de la Ley 1098 de 2006, el incumplimiento de la prohibición de pago acarrea",
     [("A", "una multa a cargo de la institución y la suspensión temporal de la sentencia de adopción.",
       "Es incorrecta. El parágrafo del artículo 74 no prevé multas ni la suspensión de la sentencia. Dispone la destitución del funcionario infractor o la cancelación de la autorización de la institución, sin perjuicio de las acciones penales."),
      ("B", "la destitución del funcionario o la cancelación de la autorización de la institución autorizada.",
       "Es correcta. El parágrafo del artículo 74 dispone que, sin perjuicio de las acciones penales, el incumplimiento acarrea la destitución del funcionario infractor, o la cancelación de la autorización para adelantar el programa si el hecho lo cometió una institución."),
      ("C", "una amonestación escrita al funcionario y un plan de mejoramiento para la institución autorizada.",
       "Es incorrecta. Rebaja la consecuencia que fija la ley. El parágrafo del artículo 74 no habla de amonestaciones ni de planes de mejoramiento, sino de destitución del funcionario infractor o cancelación de la autorización de la institución.")],
     "B",
     "El artículo 74 de la Ley 1098 de 2006 prohíbe cobrar directa o indirectamente retribución por la entrega de un niño en adopción, recompensar a los padres o presionarlos para obtener el consentimiento y recibir donaciones de familias adoptantes antes de la adopción. Su parágrafo fija la consecuencia: sin perjuicio de las acciones penales a que haya lugar, el incumplimiento acarrea la destitución del funcionario infractor, o la cancelación de la autorización para adelantar el programa de adopción si el hecho lo cometió una institución autorizada. La severidad de la sanción muestra que la adopción no puede convertirse en un negocio. En la CNSC, asocie esta prohibición con destitución o cancelación de la autorización.",
     U74p, "Violar la prohibición de pago: destitución del funcionario o cancelación de la autorización de la institución.",
     [(L1098, T74p, U74p)])

# ---------------- Familias priorizadas: DIS-DIDAC, NOR-SIST, DIS-COMP, DIS-SEG ----------------
U_OC_APT = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.2.3 Análisis de los productos tecnológicos"
U_OC_CTS = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.2.4 Enfoques CTS"
T_OC_apt1 = "Esta estrategia didáctica encarna los procesos de razonamiento inductivo con el fin de comprender y apropiarse de la naturaleza de los procesos de determinación asociados al diseño, construcción y uso de los productos tecnológicos"
T_OC_apt2 = "Se parte de un producto tecnológico terminado para descomponerlo en sus partes"
T_OC_apt3 = "descubrir la manera en que cada parte contribuye al funcionamiento total del producto tecnológico"
T_OC_cts = "De otro lado, se puede comenzar desde la evaluación de un producto tecnológico cuyos efectos aún no son visibles en la sociedad o el ambiente"

caso("C681", "El parlante que nadie usa",
     "En 7.° de una institución oficial de Yopal, la docente de Tecnología lleva a clase varios parlantes portátiles en desuso que funcionan bien. Su propósito es que los estudiantes, organizados en equipos, los abran, separen sus partes y, a partir de preguntas, descubran cómo la batería, el circuito, el imán y la membrana contribuyen al funcionamiento total del aparato. No busca que debatan sus impactos ni que fabriquen uno nuevo.")
item("caso", "Q807", "C681", "DIS-DIDAC", 3, "Reconocer la estrategia de análisis de productos tecnológicos",
     "Según las Orientaciones Curriculares de Tecnología e Informática, la estrategia que corresponde al propósito de la docente es",
     [("A", "el análisis de productos tecnológicos, que parte de un producto terminado y lo descompone en sus partes.",
       "Es correcta. Las Orientaciones describen esta estrategia como un proceso de razonamiento inductivo que parte de un producto tecnológico terminado para descomponerlo en sus partes y descubrir cómo cada una contribuye al funcionamiento total, que es el propósito de la docente."),
      ("B", "el enfoque CTS, que puede comenzar desde la evaluación de un producto cuyos efectos aún no son visibles.",
       "Es incorrecta. El enfoque CTS sí puede comenzar desde un producto tecnológico, pero su fin es la reflexión crítica y el debate sobre sus impactos. El caso aclara que la docente no busca debatir impactos, sino entender cómo funcionan las partes."),
      ("C", "el movimiento Maker, que se basa en la creación de artefactos con las propias manos como forma de expresión.",
       "Es incorrecta. El movimiento Maker se centra en crear y producir artefactos, con experimentación y fabricación. Aquí los estudiantes no construyen un artefacto nuevo: descomponen uno terminado para comprender su funcionamiento.")],
     "A",
     "Las Orientaciones Curriculares de Tecnología e Informática (2022) presentan el análisis de productos tecnológicos como una estrategia que encarna los procesos de razonamiento inductivo para comprender el diseño, la construcción y el uso de los productos. Se parte de un producto tecnológico terminado para descomponerlo en sus partes y, mediante preguntas orientadoras, descubrir la manera en que cada parte contribuye al funcionamiento total. Eso es lo que propone la docente con los parlantes. El enfoque CTS también puede partir de un producto, pero para evaluar críticamente sus efectos, y el movimiento Maker apunta a crear. En la CNSC, elija la estrategia por su propósito, no por el objeto que se usa en clase.",
     U_OC_APT, "Análisis de productos: razonamiento inductivo; se descompone un producto terminado para ver cómo aporta cada parte.",
     [(OC, T_OC_apt1, U_OC_APT), (OC, T_OC_apt2, U_OC_APT), (OC, T_OC_apt3, U_OC_APT), (OC, T_OC_cts, U_OC_CTS)])

U10_8 = "Ley 1620 de 2013, art. 10, num. 8"; U18_4 = "Ley 1620 de 2013, art. 18, num. 4"
T10 = "Son funciones de estos comités, en el marco del Sistema Nacional"
T10_8 = "Coordinar el registro oportuno y confiable de información regional en el Sistema de Información Unificado de que trata el artículo 28 de esta ley, que permita realizar seguimiento y evaluar las acciones y resultados del Sistema en el nivel municipal, distrital o departamental."
T18_4 = "Reportar aquellos casos de acoso y violencia escolar y vulneración de derechos sexuales y reproductivos de los niños, niñas y adolescentes del establecimiento educativo, en su calidad de presidente del comité escolar de convivencia"

caso("C682", "Los datos del municipio",
     "La secretaría de educación de Yopal detecta que la información sobre convivencia escolar del municipio llega incompleta y tarde al Sistema de Información Unificado, lo que impide evaluar las acciones del Sistema en el nivel municipal. En una mesa de trabajo, una docente de Tecnología, invitada por su experiencia en bases de datos, pregunta qué instancia tiene a su cargo, según la Ley 1620, coordinar ese registro de información en el municipio.")
item("caso", "Q808", "C682", "NOR-SIST", 2, "Funciones de los comités municipales de convivencia escolar",
     "Según el artículo 10 de la Ley 1620 de 2013, coordinar el registro oportuno y confiable de la información regional en el Sistema de Información Unificado le corresponde",
     [("A", "al rector de cada establecimiento, en su calidad de presidente del comité escolar de convivencia.",
       "Es incorrecta. El artículo 18 asigna al rector reportar los casos de acoso, violencia escolar y vulneración de derechos de su establecimiento, pero coordinar el registro de la información regional es función del comité municipal, distrital o departamental."),
      ("B", "al comité escolar de convivencia de cada establecimiento educativo, porque conoce los casos de primera mano.",
       "Es incorrecta. El comité escolar conoce y atiende los casos de su institución, pero el numeral 8 del artículo 10 asigna a los comités municipales, distritales o departamentales coordinar el registro de la información regional en el Sistema."),
      ("C", "al comité municipal de convivencia escolar, para hacer seguimiento y evaluar las acciones en el municipio.",
       "Es correcta. El numeral 8 del artículo 10 asigna a los comités municipales, distritales o departamentales coordinar el registro oportuno y confiable de información regional en el Sistema de Información Unificado, para hacer seguimiento y evaluar acciones y resultados.")],
     "C",
     "La Ley 1620 de 2013 organiza el Sistema Nacional de Convivencia Escolar en tres niveles: nacional, territorial y escolar. El artículo 10 enumera las funciones de los comités municipales, distritales o departamentales de convivencia escolar. Su numeral 8 les asigna coordinar el registro oportuno y confiable de información regional en el Sistema de Información Unificado del artículo 28, de manera que se pueda hacer seguimiento y evaluar las acciones y resultados del Sistema en el nivel municipal, distrital o departamental. El rector y el comité escolar reportan los casos de su establecimiento, pero no coordinan el registro regional. En la CNSC, ubique cada función en el nivel del Sistema que le corresponde.",
     U10_8, "Coordinar el registro regional en el Sistema de Información Unificado: comité municipal, distrital o departamental.",
     [(L1620, T10_8, U10_8), (L1620, T10, "Ley 1620 de 2013, art. 10"), (L1620, T18_4, U18_4)])

U_G30_67A = "Guía 30 MEN (2008), Sexto a Séptimo, Apropiación y uso de la tecnología"
U_G30_89A = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología"
U_G30_89S = "Guía 30 MEN (2008), Octavo a Noveno, Solución de problemas con tecnología"
T_G30_67med = "Utilizo apropiadamente instrumentos para medir diferentes magnitudes físicas."
T_G30_89med = "Utilizo instrumentos tecnológicos para realizar mediciones e identifico algunas fuentes de error en dichas mediciones."
T_G30_89fal = "Detecto fallas en sistemas  tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones."

caso("C683", "Medidas que no coinciden",
     "En 9.° de una institución oficial de Yopal, los equipos de Tecnología miden con calibrador, regla y balanza digital las piezas de un prototipo de puente. Al comparar resultados, las medidas de una misma pieza difieren entre equipos. La docente les pide repetir las mediciones y explicar por qué no coinciden; los estudiantes concluyen que influyen la posición desde la que leen la regla y que una balanza no estaba en cero. El prototipo no tiene ninguna falla. La docente debe ubicar el desempeño en el plan de área.")
item("caso", "Q809", "C683", "DIS-COMP", 3, "Ubicar el desempeño de medir e identificar fuentes de error",
     "Según la Guía 30, la actividad corresponde al desempeño de Apropiación y uso de la tecnología que consiste en",
     [("A", "medir magnitudes físicas con el uso apropiado de instrumentos, desempeño previsto para 6.° y 7.°",
       "Es incorrecta. Ese desempeño de Apropiación y uso existe en la Guía 30 para 6.° y 7.°, pero no incluye identificar fuentes de error. La actividad de 9.° va un paso más allá: los estudiantes explican por qué las mediciones no coinciden."),
      ("B", "medir con instrumentos e identificar fuentes de error en las mediciones, desempeño previsto para 8.° y 9.°",
       "Es correcta. Para 8.° y 9.°, la Guía 30 incluye en Apropiación y uso el desempeño de utilizar instrumentos tecnológicos para realizar mediciones e identificar algunas fuentes de error en dichas mediciones, que es lo que hacen los estudiantes."),
      ("C", "detectar fallas en sistemas sencillos por prueba y descarte y proponer soluciones, previsto para 8.° y 9.°",
       "Es incorrecta. Detectar fallas por prueba y descarte es un desempeño de Solución de problemas para 8.° y 9.°, y no de Apropiación y uso. Además, el caso aclara que el prototipo no tiene fallas: lo que se analiza son errores de medición.")],
     "B",
     "La Guía 30 gradúa los desempeños por grupos de grados. En Apropiación y uso de la tecnología, para 6.° y 7.° aparece «Utilizo apropiadamente instrumentos para medir diferentes magnitudes físicas», y para 8.° y 9.° el desempeño avanza: «Utilizo instrumentos tecnológicos para realizar mediciones e identifico algunas fuentes de error en dichas mediciones». La actividad de 9.° exige justamente explicar por qué no coinciden las medidas, como la posición de lectura o una balanza descalibrada. El distractor de fallas pertenece a Solución de problemas y no aplica, porque el prototipo funciona. En la CNSC, compare la progresión entre grupos de grados: el detalle que se agrega suele decidir la respuesta.",
     U_G30_89A, "Medir e identificar fuentes de error: Apropiación y uso, 8.° y 9.° (en 6.° y 7.° solo se mide apropiadamente).",
     [(G30, T_G30_89med, U_G30_89A), (G30, T_G30_67med, U_G30_67A), (G30, T_G30_89fal, U_G30_89S)])

U_G30_89A2 = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología"
T_G30_prot = "Utilizo correctamente elementos de protección cuando involucro artefactos y procesos tecnológicos en las diferentes actividades que realizo (por ejemplo, en deporte uso cascos, rodilleras, guantes, etc.)."
T_G30_89comp = "Tengo en cuenta normas de mantenimiento y utilización de artefactos, productos, servicios, procesos y sistemas tecnológicos de mi entorno para su uso eficiente y seguro."

caso("C684", "Patinetas al colegio",
     "En 8.° de una institución oficial de Yopal, muchos estudiantes llegan al colegio en patineta o bicicleta. La docente de Tecnología quiere evaluar el desempeño de la Guía 30 sobre el uso correcto de elementos de protección al involucrar artefactos tecnológicos en las actividades cotidianas. Para elegir la evidencia, compara tres propuestas de su equipo de área.")
item("caso", "Q810", "C684", "DIS-SEG", 2, "Evidencia del uso correcto de elementos de protección",
     "Según la Guía 30, la evidencia más coherente con ese desempeño es que cada estudiante",
     [("A", "elabore una línea de tiempo sobre la evolución histórica del casco y de las rodilleras deportivas.",
       "Es incorrecta. Una línea de tiempo sobre la evolución del casco trabaja la naturaleza y evolución de la tecnología, que es otro componente. No evidencia que el estudiante use correctamente los elementos de protección en sus actividades."),
      ("B", "compare precios y marcas de cascos y rodilleras para recomendar la opción de menor costo.",
       "Es incorrecta. Comparar precios y marcas se relaciona con evaluar costos y beneficios antes de adquirir productos, propio de Tecnología y sociedad. No muestra el uso correcto de los elementos de protección cuando el estudiante usa el artefacto."),
      ("C", "demuestre en un recorrido de práctica cómo se ajusta y usa el casco, las rodilleras y los guantes.",
       "Es correcta. La Guía 30 plantea para 8.° y 9.° utilizar correctamente elementos de protección al involucrar artefactos y procesos tecnológicos en las actividades, con ejemplos como cascos, rodilleras y guantes. Demostrar su ajuste y uso es la evidencia directa.")],
     "C",
     "En la Guía 30, la competencia de Apropiación y uso de la tecnología para 8.° y 9.° es tener en cuenta normas de mantenimiento y utilización de artefactos y sistemas para su uso eficiente y seguro. Uno de sus desempeños es «Utilizo correctamente elementos de protección cuando involucro artefactos y procesos tecnológicos en las diferentes actividades que realizo», con el ejemplo de cascos, rodilleras y guantes en el deporte. La evidencia coherente es aquella en la que el estudiante muestra que usa correctamente esos elementos, como una práctica observada. Las otras propuestas son valiosas, pero evalúan otros componentes. En la CNSC, la evidencia debe mostrar el verbo del desempeño: aquí, utilizar correctamente.",
     U_G30_89A2, "Elementos de protección (8.° y 9.°): la evidencia es usarlos correctamente al emplear el artefacto.",
     [(G30, T_G30_prot, U_G30_89A2), (G30, T_G30_89comp, U_G30_89A2)])

# Verificación ciega: Q806 tuvo más de una opción defendible -> cuarentena
CUARENTENA = {"Q806"}
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq}]
casos = [c for c in casos if c not in casos_q]
lote = {"id": "2026-12-21", "fecha": "2026-12-21", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-21.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
cuar = {"id": "2026-12-21", "fecha": "2026-12-21", "casos": casos_q, "fichas": [], "items": cq}
json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-21.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
