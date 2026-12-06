"""Lote 2026-12-06 (cierre de L123 y L128; lecturas L129, L131, L132; ficha F49 sobre L133)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; L1620 = "ley_1620_2013"; L1098 = "ley_1098_2006"; D1075 = "decreto_1075_2015"
D1421 = "decreto_1421_2017"; G30 = "guia30_mineducacion_2008"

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


# ---------------- L123 (cierre) · Ley 115, art. 22, lit. a ----------------
caso("C395", "Manuales de uso",
     "En una reunión de área, la docente de Lengua Castellana y la de Tecnología e Informática leen juntas el literal a) del artículo 22 de la Ley 115 de 1994: «El desarrollo de la capacidad para comprender textos y expresar correctamente mensajes complejos, orales y escritos en lengua castellana, así como para entender, mediante un estudio sistemático, los diferentes elementos constitutivos de la lengua». Quieren que los estudiantes de 8.° escriban los manuales de uso de una aplicación que ellos mismos diseñaron.")
item("caso", "Q521", "C395", "LC-LIT", 2, "Identificar lo que dice literalmente un enunciado normativo",
     "Según el literal a), además de comprender textos y expresar mensajes complejos, ese objetivo de la secundaria incluye",
     [("A", "entender, mediante un estudio sistemático, los diferentes elementos constitutivos de la lengua.",
       "Es correcta. Después de la expresión «así como», el literal a) agrega una segunda capacidad: entender, mediante un estudio sistemático, los diferentes elementos constitutivos de la lengua. Es lo que el texto dice de forma literal."),
      ("B", "valorar la lengua castellana como medio de expresión literaria y estudiar la creación literaria.",
       "Es incorrecta. Ese contenido existe en el artículo 22, pero corresponde al literal b), no al a). La pregunta pide lo que dice el literal citado en el caso, y allí no se habla de la expresión ni de la creación literaria."),
      ("C", "comprender y expresarse en una lengua extranjera, como la que aparece en muchas aplicaciones.",
       "Es incorrecta. La comprensión y la capacidad de expresarse en una lengua extranjera es el literal l) del mismo artículo. El literal a) se refiere solo a la lengua castellana y a sus elementos constitutivos.")],
     "A",
     "Es una pregunta de lectura literal sobre un solo literal. El texto tiene dos partes unidas por «así como»: primero, la capacidad para comprender textos y expresar correctamente mensajes complejos, orales y escritos, en lengua castellana; después, la capacidad para entender, mediante un estudio sistemático, los diferentes elementos constitutivos de la lengua. Las otras opciones traen contenidos reales del mismo artículo 22 (literales b y l), y por eso son atractivas, pero no están en el literal a). En la CNSC, cuando el enunciado delimita un fragmento, responda solo con lo que ese fragmento dice, aunque otra opción sea verdadera en otra parte de la norma.",
     "Ley 115 de 1994, art. 22, lit. a", "Lit. a): comprender y expresar en castellano «así como» entender los elementos constitutivos de la lengua.",
     [(L115, "así como para entender, mediante un estudio sistemático, los diferentes elementos constitutivos de la lengua", "Ley 115 de 1994, art. 22, lit. a")])

# ---------------- L128 (cierre) · Ley 1620, arts. 24 y 25 ----------------
caso("C396", "La denuncia que llega del colegio",
     "Una estudiante de 7.° le cuenta a su directora de grupo que un adulto ajeno al colegio la agredió sexualmente durante el fin de semana. El rector activa de inmediato la Ruta de Atención Integral. En el comité escolar de convivencia se discute cuál de las entidades del Sistema Nacional de Convivencia Escolar tiene a su cargo, según la Ley 1620, recibir la denuncia y adoptar las medidas de emergencia y de protección.")
item("caso", "Q522", "C396", "NOR-SIST", 3, "Funciones del ICBF frente a los casos que llegan por la ruta",
     "Entre las entidades que mencionan los artículos 24 a 26 de la Ley 1620 de 2013, la que tiene a su cargo esa función es",
     [("A", "el personero municipal, porque atiende los casos que el comité escolar de convivencia no pudo resolver.",
       "Es incorrecta. El personero atiende los casos no resueltos por el Comité Escolar de Convivencia, pero este caso no llega por esa vía: llega por la activación de la ruta que hace el rector, y para eso la ley asigna la función al ICBF."),
      ("B", "el ICBF, porque recibe denuncias de los casos que llegan por la activación de la ruta del rector.",
       "Es correcta. El numeral 3 del artículo 24 encarga al ICBF recibir denuncias y adoptar las medidas de emergencia y de protección cuando los niños son víctimas de delitos o en los casos que provienen de la activación de la ruta por parte de los rectores."),
      ("C", "el comisario de familia, una vez que el comité escolar de convivencia haya agotado su instancia.",
       "Es incorrecta. Es la norma correcta aplicada al momento equivocado. El numeral 4 sí habla del comisario de familia después del comité, pero para medidas de prevención o protección; ante un delito con activación de la ruta, la ley no exige esperar al comité.")],
     "B",
     "Hay dos numerales del artículo 24 que se confunden. El numeral 3 encarga al ICBF recibir denuncias y adoptar las medidas de emergencia y de protección necesarias en los casos en que los niños son víctimas de delitos o en los que provienen de la activación de la ruta de atención integral por parte de los rectores. El numeral 4 habla del comisario de familia una vez agotada la instancia del comité escolar, para medidas de prevención o protección. Aquí hay un posible delito y el rector ya activó la ruta: no hay que esperar al comité. En la CNSC, ante un delito contra un estudiante, la respuesta nunca es esperar a que se agote la instancia escolar.",
     "Ley 1620 de 2013, art. 24, num. 3", "Delito o caso que llega por la ruta activada por el rector → el ICBF recibe la denuncia y adopta medidas de emergencia.",
     [(L1620, "El Instituto Colombiano de Bienestar Familiar, en su carácter de coordinador del Sistema Nacional de Bienestar Familiar, será el encargado de", "Ley 1620 de 2013, art. 24"),
      (L1620, "Recibir denuncias y adoptar las medidas de emergencia y de protección necesarias en los casos en que los niños, las niñas y los adolescentes sean víctimas de delitos", "Ley 1620 de 2013, art. 24, num. 3"),
      (L1620, "que provienen de la activación de la ruta de atención integral por parte de los rectores de los establecimientos educativos", "Ley 1620 de 2013, art. 24, num. 3")])

caso("C397", "Festival por la convivencia",
     "La Secretaría de Educación de Yopal quiere incluir en su plan de prevención de la violencia escolar un festival de música, teatro y deporte que ocupe las tardes de los estudiantes. Un funcionario pregunta cuál entidad del orden nacional tiene, según la Ley 1620, la tarea de promover estrategias de ese tipo dentro del Sistema Nacional de Convivencia Escolar.")
item("caso", "Q523", "C397", "NOR-SIST", 2, "Papel del Ministerio de Cultura en el Sistema Nacional de Convivencia Escolar",
     "Según la Ley 1620 de 2013, la entidad que promueve estrategias de ese tipo en el Sistema es",
     [("A", "el Ministerio de Cultura, que promueve el arte, la recreación y el deporte contra la violencia escolar.",
       "Es correcta. El artículo 25 dice que el Ministerio de Cultura promoverá estrategias que, mediante el arte, la recreación, la cultura y el deporte, aporten a la prevención y mitigación de situaciones de violencia escolar y al uso del tiempo libre."),
      ("B", "el ICBF, que da los lineamientos a las autoridades administrativas y a los consejos de política social.",
       "Es incorrecta. El ICBF sí da lineamientos a las autoridades administrativas y a los consejos territoriales de política social, pero esa función es de coordinación. La promoción de estrategias de arte, cultura y deporte la asigna la ley a otra entidad."),
      ("C", "la Personería, que orienta e instruye a los habitantes de su jurisdicción en el ejercicio de sus derechos.",
       "Es incorrecta. Orientar e instruir a los habitantes en sus derechos es una función real del personero según el artículo 26, pero no es una entidad del orden nacional ni se encarga de promover estrategias artísticas o deportivas.")],
     "A",
     "Cada entidad del Sistema Nacional de Convivencia Escolar tiene una función propia en la Ley 1620. El artículo 25 dice que el Ministerio de Cultura, en el marco del Sistema, promoverá estrategias que mediante el arte, la recreación, la cultura y el deporte aporten a la prevención y mitigación de situaciones de violencia escolar, a la cualificación del uso del tiempo libre y a la formulación de iniciativas de convivencia y cultura ciudadana. Un festival de música, teatro y deporte para ocupar las tardes encaja exactamente con esa descripción. El ICBF coordina y protege; el personero atiende casos no resueltos y orienta. En la CNSC, asocie cada entidad con su verbo: el Ministerio de Cultura promueve.",
     "Ley 1620 de 2013, art. 25", "Ministerio de Cultura: arte, recreación, cultura y deporte para prevenir la violencia escolar y cualificar el tiempo libre.",
     [(L1620, "promoverá estrategias que mediante el arte, la recreación, la cultura y el deporte, aporten a la prevención y mitigación de situaciones de violencia escolar y a la cualificación del uso de tiempo libre", "Ley 1620 de 2013, art. 25")])

# ---------------- L129 · Ley 1098 de 2006, arts. 21 a 26 ----------------
caso("C398", "Una casa pequeña",
     "En el comité de convivencia, la orientadora comenta que un estudiante de 6.° vive con su madre y tres hermanos en una casa muy pequeña y que la familia tiene pocos ingresos. La madre trabaja todo el día, pero lo cuida, lo lleva al colegio y está pendiente de sus tareas. Un docente propone pedir al ICBF que el niño sea ubicado fuera de su familia «para que esté mejor».")
item("caso", "Q524", "C398", "NOR-DERECHOS", 2, "Derecho a tener una familia y a no ser separado de ella",
     "De acuerdo con el artículo 22 de la Ley 1098 de 2006, la propuesta del docente",
     [("A", "procede, porque la falta de recursos impide garantizar los derechos del niño a la alimentación y la vivienda.",
       "Es incorrecta. Confunde pobreza con desprotección. El artículo 22 permite la separación solo cuando la familia no garantiza las condiciones para el ejercicio de los derechos, y prohíbe expresamente que la condición económica sea la causa."),
      ("B", "no procede, porque en ningún caso la condición económica de la familia puede dar lugar a la separación.",
       "Es correcta. El artículo 22 dice que en ningún caso la condición económica de la familia podrá dar lugar a la separación. Además, el caso describe una madre que cuida al niño, lo lleva al colegio y acompaña sus tareas."),
      ("C", "procede solo si la madre lo acepta por escrito, porque así se respeta su papel de representante legal.",
       "Es incorrecta. La aceptación escrita de la madre no cambia la causa de la propuesta, que sigue siendo económica. El código no convierte la pobreza en motivo de separación por el hecho de que la familia firme su conformidad.")],
     "B",
     "El artículo 22 del Código de la Infancia y la Adolescencia reconoce el derecho de los niños a tener y crecer en el seno de la familia, a ser acogidos y no ser expulsados de ella. Solo pueden ser separados cuando la familia no garantice las condiciones para la realización y el ejercicio de sus derechos, y la norma cierra con una regla tajante: en ningún caso la condición económica de la familia podrá dar lugar a la separación. En el caso, la única razón es la falta de recursos, y la madre cumple con el cuidado. En la CNSC, la pobreza nunca justifica separar a un estudiante de su familia; lo que procede es apoyar a la familia.",
     "Ley 1098 de 2006, art. 22", "La condición económica de la familia nunca es causa de separación del niño.",
     [(L1098, "En ningún caso la condición económica de la familia podrá dar lugar a la separación.", "Ley 1098 de 2006, art. 22")])

caso("C399", "La salida pedagógica",
     "Durante una salida pedagógica a una feria tecnológica, organizada por la institución en horario escolar, un estudiante de 9.° se aleja del grupo para tomar fotos de unos drones y tarda media hora en regresar. Cuando el grupo vuelve al colegio, el docente de Tecnología responsable de la salida comenta a sus colegas: «El cuidado de los muchachos es asunto de los padres; nosotros respondemos solo por lo académico».")
item("caso", "Q525", "C399", "NOR-DERECHOS", 3, "Custodia y cuidado personal en el ámbito institucional",
     "Según el artículo 23 de la Ley 1098 de 2006, la afirmación del docente es",
     [("A", "acertada, porque la ley asigna la custodia a los padres, que deben asumirla de forma permanente y solidaria.",
       "Es incorrecta. Es una verdad a medias: el artículo 23 sí dice que los padres asumen la custodia en forma permanente y solidaria, pero agrega que la obligación de cuidado personal se extiende a quienes conviven con los niños en el ámbito institucional."),
      ("B", "inexacta, porque durante la jornada escolar la custodia pasa por completo de los padres a la institución.",
       "Es incorrecta. Exagera la norma en sentido contrario. El artículo no dice que la custodia pase por completo a la institución: dice que la obligación de cuidado personal se extiende a quienes conviven con el niño, sin quitarles a los padres la suya."),
      ("C", "inexacta, porque la obligación de cuidado personal se extiende a quienes conviven con ellos en lo institucional.",
       "Es correcta. El artículo 23 dice que la obligación de cuidado personal se extiende, además, a quienes convivan con los niños en los ámbitos familiar, social o institucional. Durante una salida organizada por el colegio, el docente tiene ese deber.")],
     "C",
     "Dos opciones dicen que el docente se equivoca, pero difieren en el alcance. El artículo 23 de la Ley 1098 dice que los niños tienen derecho a que sus padres asuman directa y oportunamente su custodia, y luego agrega: la obligación de cuidado personal se extiende, además, a quienes convivan con ellos en los ámbitos familiar, social o institucional. La palabra clave es «se extiende»: el deber de los padres no desaparece, pero el docente que acompaña a los estudiantes en una actividad institucional también lo tiene. En la CNSC, recuerde que el docente responde por el cuidado de los estudiantes a su cargo, no solo por lo académico.",
     "Ley 1098 de 2006, art. 23", "El cuidado personal se extiende a quienes conviven con el niño en el ámbito institucional: el docente también responde.",
     [(L1098, "La obligación de cuidado personal se extiende, además, a quienes convivan con ellos en los ámbitos familiar, social o institucional, o a sus representantes legales.", "Ley 1098 de 2006, art. 23")])

caso("C400", "En su propia lengua",
     "A una sede rural de Yopal llega un estudiante de 5.° que pertenece a una comunidad indígena de la región. Durante el trabajo en grupo de Tecnología e Informática, le explica a un compañero de su misma comunidad, en su lengua materna, cómo armar el circuito. La docente le pide que no vuelva a hacerlo, porque «en el colegio solo se habla español», y anota la falta en el observador.")
item("caso", "Q526", "C400", "NOR-DERECHOS", 2, "Derecho a la identidad: lengua de origen y cultura",
     "Según el artículo 25 de la Ley 1098 de 2006, la actuación de la docente",
     [("A", "desconoce el derecho del niño a preservar su lengua de origen, su cultura y su idiosincrasia.",
       "Es correcta. El artículo 25 reconoce el derecho a la identidad y dice que los niños tienen derecho a preservar su lengua de origen, su cultura e idiosincrasia. Prohibirle usarla y anotarlo como falta contradice ese derecho."),
      ("B", "es adecuada, porque la escuela debe garantizar que todos aprendan y usen la lengua castellana.",
       "Es incorrecta. Es una verdad a medias: aprender la lengua castellana es un objetivo de la educación, pero eso no autoriza a prohibir la lengua de origen. El código protege expresamente el derecho a preservarla como parte de la identidad."),
      ("C", "es adecuada en la clase, porque fuera del aula el estudiante puede seguir usando su propia lengua.",
       "Es incorrecta. Limitar el derecho a los espacios fuera del aula no lo respeta. El artículo 25 no establece esa restricción, y en el caso el estudiante usaba su lengua precisamente para aprender y ayudar a un compañero.")],
     "A",
     "El artículo 25 de la Ley 1098 regula el derecho a la identidad: el nombre, la nacionalidad y la filiación, y además dice que los niños tienen derecho a preservar su lengua de origen, su cultura e idiosincrasia. En el caso, el estudiante usa su lengua para explicar el circuito a un compañero, es decir, la usa para aprender. Prohibirla y registrarla como falta en el observador vulnera ese derecho. Enseñar la lengua castellana es compatible con respetar la lengua materna; no la reemplaza. En la CNSC, desconfíe de las opciones que convierten un rasgo de la identidad cultural de un estudiante en una falta disciplinaria.",
     "Ley 1098 de 2006, art. 25", "Identidad: derecho a preservar la lengua de origen, la cultura y la idiosincrasia.",
     [(L1098, "Tienen derecho a preservar su lengua de origen, su cultura e idiosincrasia.", "Ley 1098 de 2006, art. 25")])

caso("C401", "Las contraseñas cambiadas",
     "Dos estudiantes de 10.° son señalados de haber cambiado las contraseñas de las cuentas de varios compañeros en la plataforma del colegio. El comité escolar de convivencia revisa los registros de acceso y se dispone a acordar las medidas pedagógicas. El coordinador propone no citarlos, porque «los registros técnicos son claros» y, en todo caso, sus padres ya fueron informados y pueden opinar por ellos.")
item("caso", "Q527", "C401", "NOR-DERECHOS", 3, "Derecho al debido proceso y a ser escuchado",
     "Según el artículo 26 de la Ley 1098 de 2006, antes de decidir, el comité debe",
     [("A", "escuchar a los padres de los estudiantes y tener en cuenta sus opiniones, porque son sus representantes.",
       "Es incorrecta. Escuchar a los padres es valioso, pero no reemplaza lo que exige la norma. El artículo 26 dice que los propios niños y adolescentes tendrán derecho a ser escuchados, y que sus opiniones deberán ser tenidas en cuenta."),
      ("B", "revisar de nuevo los registros técnicos, porque si son claros no hace falta escuchar a los estudiantes.",
       "Es incorrecta. La claridad de las pruebas no suprime una garantía del debido proceso. El artículo 26 reconoce el derecho a ser escuchado en toda actuación, cualquiera que sea la fuerza de la evidencia disponible."),
      ("C", "escuchar a los estudiantes y tener en cuenta sus opiniones, porque la ley les da ese derecho en toda actuación.",
       "Es correcta. El artículo 26 dice que, en toda actuación administrativa, judicial o de cualquier otra naturaleza en que estén involucrados, los niños y adolescentes tendrán derecho a ser escuchados y sus opiniones deberán ser tenidas en cuenta.")],
     "C",
     "Las opciones A y C proponen escuchar a alguien antes de decidir; la diferencia está en a quién. El artículo 26 de la Ley 1098 reconoce el derecho al debido proceso y agrega que, en toda actuación administrativa, judicial o de cualquier otra naturaleza en que estén involucrados, los niños, las niñas y los adolescentes tendrán derecho a ser escuchados y sus opiniones deberán ser tenidas en cuenta. La expresión «de cualquier otra naturaleza» incluye una actuación del comité escolar. Informar a los padres no sustituye la voz del estudiante. En la CNSC, toda opción que decida sobre un estudiante sin oírlo es contraria al debido proceso.",
     "Ley 1098 de 2006, art. 26", "Debido proceso: el estudiante tiene derecho a ser escuchado en toda actuación; oír a los padres no lo reemplaza.",
     [(L1098, "En toda actuación administrativa, judicial o de cualquier otra naturaleza en que estén involucrados, los niños, las niñas y los adolescentes, tendrán derecho a ser escuchados y sus opiniones deberán ser tenidas en cuenta.", "Ley 1098 de 2006, art. 26")])

# ---------------- L131 · Decreto 1075 de 2015, arts. 2.3.3.3.3.13 a 2.3.3.3.3.17 ----------------
caso("C402", "Criterios al final del periodo",
     "En marzo, varios padres de 7.° piden a la docente de Tecnología e Informática que les explique los criterios, procedimientos e instrumentos con los que evaluará a sus hijos durante el año. Ella responde que los dará a conocer al cierre del primer periodo, junto con el informe de evaluación, para que «no se presten a reclamos anticipados».")
item("caso", "Q528", "C402", "PED-EVAL-NORM", 2, "Derechos de los padres frente al sistema institucional de evaluación",
     "Según el artículo 2.3.3.3.3.14 del Decreto 1075 de 2015, la respuesta de la docente",
     [("A", "desconoce el derecho de los padres a conocer el sistema de evaluación desde el inicio del año escolar.",
       "Es correcta. El numeral 1 del artículo 2.3.3.3.3.14 dice que los padres tienen derecho a conocer el sistema institucional de evaluación: criterios, procedimientos e instrumentos de evaluación y promoción, desde el inicio de año escolar."),
      ("B", "es válida, porque los padres tienen derecho a recibir informes periódicos, no a conocer criterios por anticipado.",
       "Es incorrecta. Es una verdad a medias: recibir los informes periódicos sí es un derecho de los padres, pero no es el único. El mismo artículo reconoce, en primer lugar, el derecho a conocer los criterios desde el inicio del año escolar."),
      ("C", "es válida si el consejo académico la avala, porque es la instancia que orienta la evaluación del área.",
       "Es incorrecta. Ninguna instancia institucional puede avalar que se aplace un derecho que la norma fija en un momento preciso. Los padres deben conocer el sistema de evaluación desde el inicio del año escolar, no al cierre del periodo.")],
     "A",
     "El artículo 2.3.3.3.3.14 del Decreto 1075 de 2015, que recoge el artículo 14 del Decreto 1290 de 2009, enumera cuatro derechos de los padres en el proceso formativo: conocer el sistema institucional de evaluación (criterios, procedimientos e instrumentos de evaluación y promoción) desde el inicio de año escolar, acompañar el proceso evaluativo, recibir los informes periódicos y recibir oportunamente respuestas a sus inquietudes. La clave está en el momento: «desde el inicio de año escolar». Aplazar los criterios hasta el informe del periodo desconoce ese derecho. En la CNSC, la evaluación transparente se anuncia antes de evaluar, no después.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.14, num. 1 (Decreto 1290 de 2009, art. 14)", "Padres: conocen criterios, procedimientos e instrumentos de evaluación desde el inicio del año escolar.",
     [(D1075, "Derechos de los padres de familia. En el proceso formativo de sus hijos, los padres de familia tienen los siguientes derechos", "Decreto 1075 de 2015, art. 2.3.3.3.3.14"),
      (D1075, "Conocer el sistema institucional de evaluación de los estudiantes: criterios, procedimientos e instrumentos de evaluación y promoción desde el inicio de año escolar.", "Decreto 1075 de 2015, art. 2.3.3.3.3.14, num. 1")])

caso("C403", "Un criterio para mi hijo",
     "Un padre de familia de 9.° no está de acuerdo con que, en Tecnología e Informática, el proyecto final tenga más peso que las pruebas escritas. Le pide a la docente que cambie ese criterio solo para su hijo y anuncia que se quejará si no lo hace. La institución está revisando su sistema institucional de evaluación para el próximo año.")
item("caso", "Q529", "C403", "PED-EVAL-NORM", 3, "Deberes de los padres en la definición de criterios de evaluación",
     "De acuerdo con el artículo 2.3.3.3.3.15 del Decreto 1075 de 2015, la docente debe orientar al padre para que",
     [("A", "lleve su propuesta directamente al rector, que es quien aprueba los criterios de evaluación del área.",
       "Es incorrecta. Acudir al rector parece un conducto razonable, pero no es lo que dice la norma. El decreto pide a los padres participar en la definición de los criterios a través de las instancias del gobierno escolar, no por gestión individual ante el rector."),
      ("B", "participe, a través de las instancias del gobierno escolar, en la definición de los criterios de evaluación.",
       "Es correcta. El numeral 1 del artículo 2.3.3.3.3.15 dice que los padres deben participar, a través de las instancias del gobierno escolar, en la definición de criterios y procedimientos de la evaluación del aprendizaje y la promoción escolar."),
      ("C", "acuerde con ella un criterio diferente para su hijo, ya que los padres deben acompañar el proceso evaluativo.",
       "Es incorrecta. Acompañar el proceso evaluativo es un derecho de los padres, pero no autoriza a pactar criterios individuales con un docente. Los criterios se definen de manera institucional y la participación de los padres se canaliza por el gobierno escolar.")],
     "B",
     "La petición del padre mezcla dos cosas: su inconformidad con un criterio, que es legítima, y la forma de resolverla, que no lo es. El artículo 2.3.3.3.3.15 del Decreto 1075 (artículo 15 del Decreto 1290) dice que los padres deben participar, a través de las instancias del gobierno escolar, en la definición de criterios y procedimientos de la evaluación del aprendizaje de los estudiantes y la promoción escolar. Como la institución está revisando su sistema de evaluación, el padre tiene un canal formal para su propuesta. Ni un pacto individual con la docente ni una gestión directa ante el rector sustituyen ese canal. En la CNSC, la participación de los padres pasa por el gobierno escolar.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.15, num. 1 (Decreto 1290 de 2009, art. 15)", "Padres: participan en los criterios de evaluación a través de las instancias del gobierno escolar.",
     [(D1075, "Participar, a través de las instancias del gobierno escolar, en la definición de criterios procedimientos de la evaluación del aprendizaje de los estudiantes y promoción escolar.", "Decreto 1075 de 2015, art. 2.3.3.3.3.15, num. 1")])

caso("C404", "Promovida, pero sin bases",
     "Una estudiante llega trasladada desde otro municipio con una constancia de desempeño que dice que fue promovida a 8.°. En la evaluación diagnóstica de Tecnología e Informática, la institución receptora encuentra que nunca ha usado hojas de cálculo ni ha programado con bloques, temas que el grupo de 8.° ya trabaja. El coordinador sugiere matricularla en 7.° para que «no se atrase».")
item("caso", "Q530", "C404", "PED-EVAL-NORM", 3, "Constancias de desempeño y traslado entre establecimientos",
     "Según el artículo 2.3.3.3.3.17 del Decreto 1075 de 2015, la institución debe",
     [("A", "matricularla en 7.°, porque la evaluación diagnóstica mostró que no tiene las bases que exige el grado 8.°.",
       "Es incorrecta. El decreto no permite que la evaluación diagnóstica deshaga la promoción. Dice que el estudiante será matriculado en el grado al que fue promovido según la constancia, y que el diagnóstico sirve para definir apoyos."),
      ("B", "matricularla en 8.° sin más acciones, porque la constancia de desempeño obliga a respetar su promoción.",
       "Es incorrecta. Acierta en el grado, pero se queda corta. El mismo artículo dice que, si la evaluación diagnóstica muestra que el estudiante necesita procesos de apoyo, el establecimiento receptor debe implementarlos."),
      ("C", "matricularla en 8.° e implementar procesos de apoyo, porque el diagnóstico mostró que los necesita.",
       "Es correcta. El artículo 2.3.3.3.3.17 dice que el estudiante será matriculado en el grado al que fue promovido y que, si la evaluación diagnóstica muestra que necesita apoyo para estar acorde con el nuevo curso, el establecimiento debe implementar esos procesos.")],
     "C",
     "Este caso tiene dos condiciones y cada una lleva a una parte de la respuesta. Primera: la constancia de desempeño reporta que la estudiante fue promovida, así que será matriculada en el grado al que fue promovida según el reporte. Segunda: la evaluación diagnóstica del colegio receptor encontró vacíos; en ese caso, el establecimiento debe implementar procesos de apoyo para que esté acorde con las exigencias académicas del nuevo curso. La opción B cumple solo la primera condición y la A desconoce la promoción. En la CNSC, un traslado no es motivo para devolver de grado a un estudiante: se respeta la promoción y se dan apoyos.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.17 (Decreto 1290 de 2009, art. 17)", "Traslado: se matricula en el grado al que fue promovido; si el diagnóstico muestra vacíos, se implementan apoyos.",
     [(D1075, "será matriculado en el grado al que fue promovido según el reporte", "Decreto 1075 de 2015, art. 2.3.3.3.3.17"),
      (D1075, "considera que el estudiante necesita procesos de apoyo para estar acorde con las exigencias académicas del nuevo curso, debe implementarlos", "Decreto 1075 de 2015, art. 2.3.3.3.3.17")])

caso("C405", "El plan de mejoramiento",
     "Al terminar el segundo periodo, un estudiante de 10.° firmó con la docente de Tecnología e Informática un plan de mejoramiento con actividades para superar sus dificultades en programación. Tres semanas después no ha entregado ninguna y le dice a la docente que «eso es problema de la profesora, que es la que tiene que enseñar».")
item("caso", "Q531", "C405", "PED-EVAL-NORM", 1, "Deberes del estudiante en el proceso evaluativo",
     "Según el artículo 2.3.3.3.3.13 del Decreto 1075 de 2015, entre los deberes del estudiante está",
     [("A", "cumplir con las recomendaciones y compromisos adquiridos para la superación de sus debilidades.",
       "Es correcta. El numeral 2 del artículo 2.3.3.3.3.13 dice que el estudiante debe cumplir con las recomendaciones y compromisos adquiridos para la superación de sus debilidades. El plan de mejoramiento firmado es uno de esos compromisos."),
      ("B", "pedir a sus padres que asuman el seguimiento de las actividades pendientes de su plan de mejora.",
       "Es incorrecta. El seguimiento permanente al proceso evaluativo es un deber de los padres según el artículo siguiente, pero no reemplaza el deber propio del estudiante. Él mismo debe cumplir los compromisos que adquirió para superar sus debilidades."),
      ("C", "recibir oportunamente respuestas a las inquietudes presentadas sobre su proceso de evaluación.",
       "Es incorrecta. Recibir oportunamente respuestas sobre el proceso de evaluación aparece en el decreto como un derecho de los padres de familia, no como un deber del estudiante. Además, no responde a lo que pide el enunciado.")],
     "A",
     "El artículo 2.3.3.3.3.13 del Decreto 1075 (artículo 13 del Decreto 1290 de 2009) fija dos deberes del estudiante para el mejor desarrollo de su proceso formativo: cumplir con los compromisos académicos y de convivencia definidos por el establecimiento, y cumplir con las recomendaciones y compromisos adquiridos para la superación de sus debilidades. El estudiante del caso firmó un plan de mejoramiento y no lo cumple: incumple el segundo deber. La docente tiene sus propias responsabilidades, pero la norma reparte las obligaciones entre todos los actores. En la CNSC, recuerde que el sistema de evaluación asigna deberes al estudiante, a los padres y a la institución.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.13, num. 2 (Decreto 1290 de 2009, art. 13)", "Estudiante: cumple las recomendaciones y compromisos adquiridos para superar sus debilidades.",
     [(D1075, "Cumplir con las recomendaciones y compromisos adquiridos para la superación de sus debilidades.", "Decreto 1075 de 2015, art. 2.3.3.3.3.13, num. 2")])

# ---------------- L132 · Decreto 1421 de 2017, arts. 8 a 11 ----------------
caso("C406", "Talentos en programación",
     "En una institución de Yopal, el equipo de inclusión quiere organizar la atención de dos estudiantes con capacidades excepcionales en programación. Una docente propone basarse solo en la Sección 2 del Capítulo 5, Título 3, Parte 3, Libro 2 del Decreto 1075 de 2015, porque, según ella, «desde 2017 allí quedó todo lo de inclusión y lo anterior se derogó».")
item("caso", "Q532", "C406", "PED-INCL", 2, "Alcance de la regulación para capacidades o talentos excepcionales",
     "Según el artículo 10 del Decreto 1421 de 2017, las disposiciones de la Sección 1 de ese capítulo",
     [("A", "quedaron derogadas, porque desde 2017 toda la atención educativa inclusiva se rige por la Sección 2.",
       "Es incorrecta. El artículo 10 dice lo contrario: las disposiciones de la Sección 1 continúan vigentes. Lo que cambió es su alcance, que quedó limitado a la población con capacidades o talentos excepcionales."),
      ("B", "continúan vigentes y rigen únicamente para la población con capacidades o talentos excepcionales.",
       "Es correcta. El artículo 10 dice que las disposiciones de la Sección 1, Capítulo 5, Título 3, Parte 3, Libro 2 del Decreto 1075 continúan vigentes y regirán únicamente para la población con capacidades o talentos excepcionales."),
      ("C", "continúan vigentes y rigen tanto para la población con discapacidad como para la de talentos.",
       "Es incorrecta. Acierta en la vigencia, pero no en el alcance. El artículo 10 dice que la Sección 1 rige únicamente para la población con talentos excepcionales; lo relativo a la discapacidad quedó principalmente en la Sección 2.")],
     "B",
     "El Decreto 1421 de 2017 reorganizó las normas de atención educativa dentro del Decreto 1075 de 2015. Su artículo 10 aclara que, a partir de su expedición, las disposiciones de la Sección 1, Capítulo 5, Título 3, Parte 3, Libro 2 continúan vigentes y regirán únicamente para la población con capacidades o talentos excepcionales; y que las disposiciones sobre la población con discapacidad se encuentran principalmente en la Sección 2. Para los dos estudiantes con talentos en programación, la referencia es la Sección 1, que no fue derogada. En la CNSC, no confunda la atención a talentos excepcionales con la atención a estudiantes con discapacidad: están en secciones distintas.",
     "Decreto 1421 de 2017, art. 10", "Sección 1 (talentos excepcionales) sigue vigente; Sección 2 = población con discapacidad.",
     [(D1421, "continúan vigentes y regirán únicamente para la población con capacidades o talentos excepcionales", "Decreto 1421 de 2017, art. 10")])

caso("C407", "¿Dónde busco?",
     "Un docente de Tecnología e Informática debe revisar la norma sobre la atención educativa a la población con discapacidad para proponer ajustes razonables en el PIAR de un estudiante de 6.°. Un colega le recomienda buscar en la Sección 1 del Capítulo 5, Título 3, Parte 3, Libro 2 del Decreto 1075 de 2015, «que es la sección de inclusión».")
item("caso", "Q533", "C407", "PED-INCL", 2, "Ubicación normativa de la atención a la población con discapacidad",
     "De acuerdo con el artículo 10 del Decreto 1421 de 2017, las disposiciones sobre la población con discapacidad se encuentran",
     [("A", "principalmente en la Sección 1, que se mantuvo vigente para toda la población de la educación inclusiva.",
       "Es incorrecta. La Sección 1 sí se mantuvo vigente, pero el artículo 10 dice que rige únicamente para la población con capacidades o talentos excepcionales. Por eso no es la sección indicada para el PIAR de un estudiante con discapacidad."),
      ("B", "únicamente en el texto del Decreto 1421, porque sus normas no se incorporaron al Decreto 1075 de 2015.",
       "Es incorrecta. El Decreto 1421 de 2017 modificó y adicionó el Decreto 1075 de 2015, y el artículo 10 remite precisamente a una sección de ese decreto para las disposiciones relacionadas con la población con discapacidad."),
      ("C", "principalmente en la Sección 2 del Capítulo 5, Título 3, Parte 3, Libro 2 del Decreto 1075 de 2015.",
       "Es correcta. El segundo inciso del artículo 10 dice que las disposiciones que tengan que ver con la población con discapacidad se encontrarán establecidas, principalmente, en la Sección 2 de ese capítulo, título, parte y libro del Decreto 1075.")],
     "C",
     "El artículo 10 del Decreto 1421 de 2017 tiene dos incisos que funcionan juntos. El primero dice que la Sección 1 del Capítulo 5, Título 3, Parte 3, Libro 2 del Decreto 1075 de 2015 continúa vigente, pero solo para la población con capacidades o talentos excepcionales. El segundo dice que las disposiciones que tengan que ver con la población con discapacidad se encontrarán establecidas, principalmente, en la Sección 2. Allí están, entre otras, las reglas sobre el PIAR y los ajustes razonables. El colega confunde «inclusión» con una sola sección. En la CNSC, recuerde la división: Sección 1 para talentos, Sección 2 para discapacidad.",
     "Decreto 1421 de 2017, art. 10, inc. 2", "Población con discapacidad → principalmente Sección 2 del Cap. 5, Tít. 3, Parte 3, Libro 2 del Decreto 1075.",
     [(D1421, "las disposiciones que tengan que ver con la población con discapacidad, se encontrarán establecidas principalmente, en la Sección 2", "Decreto 1421 de 2017, art. 10")])

caso("C408", "La universidad y la inclusión",
     "Una universidad de la Orinoquía prepara la documentación sobre las condiciones de calidad de un programa de licenciatura que ofrecerá en Yopal. La oficina de calidad pregunta qué debe enviar al Ministerio de Educación Nacional, según los parágrafos que el Decreto 1421 de 2017 adicionó a los artículos 2.5.3.2.2.1 y 2.5.3.2.2.2 del Decreto 1075 de 2015, en relación con la población con discapacidad.")
item("caso", "Q534", "C408", "PED-INCL", 2, "Inclusión de la población con discapacidad en la educación superior",
     "Según esos parágrafos, las instituciones de educación superior remitirán al Ministerio",
     [("A", "el listado de los estudiantes con discapacidad que estén matriculados y el plan de apoyos de cada uno.",
       "Es incorrecta. Los parágrafos no piden listados de estudiantes ni planes individuales. Piden información sobre cómo la institución formalizará las políticas de inclusión en las condiciones de calidad, es decir, información institucional."),
      ("B", "la información que permita verificar cómo formalizarán las políticas de inclusión en cada condición de calidad.",
       "Es correcta. Los parágrafos dicen que las instituciones de educación superior remitirán la información necesaria y suficiente que permita verificar al Ministerio la manera en que se formalizarán en cada una de las condiciones de calidad las políticas de inclusión."),
      ("C", "la certificación de accesibilidad física de sus sedes expedida por la secretaría de educación del municipio.",
       "Es incorrecta. Los parágrafos no mencionan certificaciones de accesibilidad ni a las secretarías de educación. La información que se remite se refiere a la formalización de las políticas de inclusión en las condiciones de calidad.")],
     "B",
     "Los artículos 8 y 9 del Decreto 1421 de 2017 adicionaron el mismo parágrafo a dos artículos del Decreto 1075 de 2015 sobre condiciones de calidad en la educación superior. El texto dice que las instituciones de educación superior remitirán la información necesaria y suficiente que permita verificar al Ministerio de Educación Nacional la manera en que se formalizarán en cada una de las condiciones de calidad las políticas de inclusión para la población con discapacidad, cuando ello resulte procedente. Es una exigencia institucional, no un reporte de estudiantes ni una certificación local. En la CNSC, recuerde que la educación inclusiva del Decreto 1421 alcanza también la educación superior.",
     "Decreto 1421 de 2017, arts. 8 y 9", "Educación superior: remitir información que permita verificar cómo se formalizan las políticas de inclusión en las condiciones de calidad.",
     [(D1421, "Las instituciones de educación superior remitirán la información necesaria y suficiente que permita verificar al Ministerio de Educación Nacional la manera en que se formalizarán en cada una de las condiciones de calidad previstas en este artículo las políticas de inclusión para la población con discapacidad", "Decreto 1421 de 2017, art. 8")])

caso("C409", "¿Desde cuándo rige?",
     "En una capacitación sobre educación inclusiva, un asistente afirma que el Decreto 1421 de 2017 empezó a regir un año después de su expedición, para que las instituciones tuvieran tiempo de adaptarse, y que no derogó ninguna disposición anterior. La capacitadora le pide revisar el último artículo del decreto.")
item("caso", "Q535", "C409", "PED-INCL", 1, "Vigencia y derogatoria del Decreto 1421 de 2017",
     "Según el artículo 11 del Decreto 1421 de 2017, el decreto",
     [("A", "rige desde el año escolar siguiente a su expedición y no deroga ninguna disposición del Decreto 1075.",
       "Es incorrecta. El artículo 11 no difiere la vigencia al año escolar siguiente: dice que el decreto rige a partir de la fecha de su publicación. Además, sí deroga una disposición: el artículo 2.3.3.4.3.6 del Decreto 1075 de 2015."),
      ("B", "rige desde su publicación y deroga el artículo 2.3.3.4.3.6 del Decreto 1075 de 2015.",
       "Es correcta. El artículo 11 dice que el presente decreto rige a partir de la fecha de su publicación y deroga el artículo 2.3.3.4.3.6 del Decreto número 1075 de 2015. Así lo recuerda la capacitadora al asistente."),
      ("C", "rige un año después de su publicación y deroga toda la Sección 1 del Capítulo 5 del Decreto 1075.",
       "Es incorrecta. Falla en la vigencia y en la derogatoria. El decreto rige desde su publicación, y el artículo 10 dice expresamente que las disposiciones de la Sección 1 continúan vigentes para la población con talentos excepcionales.")],
     "B",
     "El artículo 11 del Decreto 1421 de 2017, titulado «Vigencia y derogatoria», es breve: el presente decreto rige a partir de la fecha de su publicación y deroga el artículo 2.3.3.4.3.6 del Decreto número 1075 de 2015. El asistente se equivoca en las dos cosas. La opción C añade un error frecuente: creer que el decreto derogó la Sección 1, cuando el artículo 10 dice que esa sección continúa vigente para la población con capacidades o talentos excepcionales. En la CNSC, las preguntas de vigencia se responden con el último artículo de la norma; no suponga plazos de transición que el texto no menciona para su entrada en vigor.",
     "Decreto 1421 de 2017, art. 11", "Decreto 1421: rige desde su publicación; deroga el art. 2.3.3.4.3.6 del Decreto 1075.",
     [(D1421, "El presente decreto rige a partir de la fecha de su publicación y deroga el artículo 2.3.3.4.3.6 del Decreto número 1075 de 2015", "Decreto 1421 de 2017, art. 11")])

# ---------------- L133 · Ley 1620, arts. 27 y 28 ----------------
caso("C410", "Fuera del colegio",
     "A la salida del colegio, un estudiante de 11.°, de 16 años, amenaza con un arma blanca a un compañero y le quita el celular. El rector activa la Ruta de Atención Integral y la Comisaría de Familia, tras conocer el caso, lo remite según la ruta. En el consejo de profesores alguien pregunta quién debe intervenir ahora, según la Ley 1620.")
item("caso", "Q536", "C410", "NOR-SIST", 3, "Intervención del Sistema de Responsabilidad Penal para Adolescentes",
     "Según el artículo 27 de la Ley 1620 de 2013, en un caso como este, una vez remitido, corresponde intervenir a",
     [("A", "las autoridades del Sistema de Responsabilidad Penal para Adolescentes, por ser una conducta punible.",
       "Es correcta. El artículo 27 dice que al coordinador y a las autoridades del Sistema de Responsabilidad Penal para Adolescentes les corresponde intervenir en los casos de violencia escolar que trasciendan el ámbito escolar y revistan las características de una conducta punible."),
      ("B", "el comité escolar de convivencia, porque el caso se presentó entre estudiantes del mismo establecimiento.",
       "Es incorrecta. Que los estudiantes sean del mismo colegio no mantiene el caso en la instancia escolar. Cuando la violencia trasciende el ámbito escolar y reviste las características de una conducta punible, la ley asigna la intervención a otro sistema."),
      ("C", "el personero municipal, porque atiende los casos que el comité escolar de convivencia no logró resolver.",
       "Es incorrecta. Es la autoridad equivocada para este tipo de caso. El personero atiende los casos que no resolvió el comité, pero aquí hay una conducta punible que la Comisaría ya remitió, y la ley la asigna al Sistema de Responsabilidad Penal para Adolescentes.")],
     "A",
     "El artículo 27 de la Ley 1620 de 2013 dice que corresponde al coordinador del Sistema de Responsabilidad Penal para Adolescentes, a las autoridades judiciales especializadas y a los demás entes de ese Sistema intervenir en aquellos casos de violencia escolar que trasciendan el ámbito escolar y revistan las características de la comisión de una conducta punible, y que les sean remitidos por el ICBF, las Comisarías de Familia o la Personería. El caso cumple las dos condiciones: amenaza con arma y despojo del celular, fuera del colegio, y remisión de la Comisaría. En la CNSC, cuando hay una posible conducta punible, la respuesta sale del ámbito escolar.",
     "Ley 1620 de 2013, art. 27", "Violencia escolar que trasciende el ámbito escolar y es conducta punible → Sistema de Responsabilidad Penal para Adolescentes.",
     [(L1620, "intervenir en aquellos casos de violencia escolar que trasciendan el ámbito escolar y revistan las características de la comisión de una conducta punible", "Ley 1620 de 2013, art. 27")])

caso("C411", "El enlace con la policía",
     "En la jornada de planeación institucional, el rector de una institución de Yopal quiere dejar claro con qué autoridad tendrá contacto directo en los casos de la Ruta de Atención Integral que requieran apoyo policial. Un docente propone que cada director de grupo llame por su cuenta al cuadrante de policía más cercano cuando lo necesite.")
item("caso", "Q537", "C411", "NOR-SIST", 2, "Enlace de la policía con los establecimientos en la Ruta de Atención Integral",
     "Según el artículo 27 de la Ley 1620 de 2013, en la Ruta de Atención Integral el enlace con los rectores es",
     [("A", "el cuadrante de la Policía Nacional más cercano a la sede del establecimiento educativo.",
       "Es incorrecta. La ley no designa como enlace al cuadrante del barrio ni deja el contacto a cada director de grupo. El artículo 27 nombra una dependencia especializada como enlace con los rectores o directores."),
      ("B", "el comisario de familia, que actúa una vez agotada la instancia del comité escolar.",
       "Es incorrecta. El comisario de familia tiene funciones en la ruta, como adoptar medidas de prevención o protección una vez agotada la instancia del comité, pero la ley no lo designa como enlace policial con los rectores."),
      ("C", "la Policía de Infancia y Adolescencia, que la ley designa como enlace con los rectores.",
       "Es correcta. El artículo 27 dice que, en la Ruta de Atención Integral, la Policía de Infancia y Adolescencia es el enlace con los rectores o directores de los establecimientos educativos. Es la autoridad con la que el rector debe articularse.")],
     "C",
     "El segundo inciso del artículo 27 de la Ley 1620 de 2013 es corto y muy preguntado: en la Ruta de Atención Integral, la Policía de Infancia y Adolescencia es el enlace con los rectores o directores de los establecimientos educativos. Eso tiene dos consecuencias para el caso. La primera, que la autoridad es una dependencia especializada, no cualquier cuadrante. La segunda, que el enlace es con el rector o director, no con cada docente por su cuenta. El comisario de familia cumple otras funciones dentro de la ruta. En la CNSC, cuando una opción ponga a la policía en la ruta escolar, verifique que sea la de Infancia y Adolescencia y que el contacto pase por el rector.",
     "Ley 1620 de 2013, art. 27, inc. 2", "Ruta de Atención Integral: la Policía de Infancia y Adolescencia es el enlace con los rectores.",
     [(L1620, "En la Ruta de Atención Integral, la Policía de Infancia y Adolescencia es el enlace con los rectores o directores de los establecimientos educativos.", "Ley 1620 de 2013, art. 27")])

# ---------------- DIS · Guía 30: ética y TIC ----------------
caso("C412", "La informática es neutral",
     "En 10.°, la docente de Tecnología e Informática organiza un debate sobre ética y tecnología. Un estudiante sostiene que los dilemas éticos solo aparecen con desarrollos como la energía nuclear o la manipulación biomédica, y que la informática «es neutral: todo depende de quién la use». La docente prepara su respuesta con la Guía 30 del MEN.")
item("caso", "Q538", "C412", "DIS-CTS", 3, "Reflexión ética sobre las TIC",
     "Con base en la Guía 30, la respuesta más adecuada de la docente es que",
     [("A", "el estudiante tiene razón, pues la guía ubica la controversia ética sobre todo en la energía nuclear y la biomedicina.",
       "Es incorrecta. Es una verdad a medias: la Guía 30 sí menciona la energía nuclear y las manipulaciones biomédicas como ejemplos de mayor controversia, pero a continuación dice que las TIC también son fuente de discusiones éticas."),
      ("B", "las TIC también son fuente de discusiones éticas, por ejemplo sobre privacidad, propiedad de programas y equidad.",
       "Es correcta. La Guía 30 dice que las TIC también son fuente de discusiones éticas relacionadas con su uso, y da ejemplos: la privacidad y la confidencialidad, los derechos de propiedad de los programas y el acceso en condiciones de equidad."),
      ("C", "las TIC plantean sobre todo problemas técnicos de seguridad, que se resuelven con antivirus y claves seguras.",
       "Es incorrecta. Reduce el asunto a lo técnico. Las medidas de seguridad informática son útiles, pero la Guía 30 habla de discusiones éticas sobre las TIC, como la privacidad, la propiedad de los programas y las relaciones con el poder social.")],
     "B",
     "La Guía 30 explica que el cuestionamiento ético sobre la tecnología surge porque algunos desarrollos aportan beneficios y, a la vez, plantean dilemas, y menciona la energía nuclear y las manipulaciones biomédicas. Pero inmediatamente agrega que las TIC también son fuente de discusiones éticas relacionadas con su uso y con las situaciones de amenaza que se derivan de ellas, con ejemplos como la privacidad y la confidencialidad, los derechos de propiedad de los programas, la responsabilidad por su mal funcionamiento y el acceso en condiciones de equidad. La informática no es neutral. En la CNSC, el componente tecnología y sociedad pide reflexionar éticamente también sobre las herramientas digitales cotidianas.",
     "Guía 30 MEN (2008), cap. 1, ética y tecnología", "Las TIC también generan dilemas éticos: privacidad, propiedad de los programas, responsabilidad, equidad en el acceso.",
     [(G30, "Las Tecnologías de la Información y la Comunicación (TIC), también son fuente de discusiones éticas relacionadas con su uso y con las situaciones de amenaza que se derivan de ellas.", "Guía 30 MEN (2008), p. 10"),
      (G30, "que ver con la privacidad y la confidencialidad, con los derechos de propiedad de los programas", "Guía 30 MEN (2008), p. 10"),
      (G30, "el acceso a dichas tecnologías en condiciones de equidad", "Guía 30 MEN (2008), p. 10")])

# ---------------- Ficha F49 · Ley 1620, arts. 27 y 28 (L133) ----------------
ficha = {
    "id": "F49", "familia": "NOR-SIST",
    "titulo": "Responsabilidad penal, Policía de Infancia y Sistema de Información Unificado (Ley 1620, arts. 27 y 28)",
    "lectura": "Los artículos 27 y 28 de la Ley 1620 de 2013 cierran el mapa de actores y abren el de herramientas. El artículo 27 dice que el coordinador del Sistema de Responsabilidad Penal para Adolescentes, las autoridades judiciales especializadas y los demás entes de ese Sistema intervienen en los casos de violencia escolar que trasciendan el ámbito escolar y revistan las características de una conducta punible, cuando les sean remitidos por el ICBF, las Comisarías de Familia o la Personería. Además, en la Ruta de Atención Integral, la Policía de Infancia y Adolescencia es el enlace con los rectores o directores. El artículo 28 crea el Sistema de Información Unificado de Convivencia Escolar para la identificación, registro y seguimiento de los casos de acoso, violencia escolar y vulneración de derechos sexuales y reproductivos; garantiza el derecho a la intimidad y la confidencialidad de las personas involucradas. Sus estadísticas e informes, junto con datos de encuestas e investigaciones de otras fuentes, sirven de base para la toma de decisiones y para reorientar estrategias y programas de convivencia. En la prueba, recuerde: el sistema de información identifica, registra y hace seguimiento; no publica nombres ni sanciona.",
    "puntos": [
        "Conducta punible que trasciende el colegio → Sistema de Responsabilidad Penal para Adolescentes.",
        "Policía de Infancia y Adolescencia: enlace con los rectores en la Ruta de Atención Integral.",
        "Sistema de Información Unificado: identificación, registro y seguimiento de casos.",
        "El sistema garantiza la intimidad y la confidencialidad de las personas involucradas.",
        "Sus estadísticas, junto con encuestas e investigaciones, orientan decisiones y estrategias.",
    ],
    "citas": [
        {"doc": L1620, "texto": "para la identificación, registro y seguimiento de los casos de acoso, violencia escolar y de vulneración de derechos sexuales y reproductivos que afecten a los niños, niñas y adolescentes de los establecimientos educativos", "ubicacion": "Ley 1620 de 2013, art. 28"},
        {"doc": L1620, "texto": "Este sistema garantizará el derecho a la intimidad y la confidencialidad de las personas involucradas", "ubicacion": "Ley 1620 de 2013, art. 28"},
        {"doc": L1620, "texto": "En la Ruta de Atención Integral, la Policía de Infancia y Adolescencia es el enlace con los rectores o directores de los establecimientos educativos.", "ubicacion": "Ley 1620 de 2013, art. 27"},
    ],
}

item("conocimiento", "K097", "F49", "NOR-SIST", 2, "Finalidad del Sistema de Información Unificado de Convivencia Escolar",
     "Según el artículo 28 de la Ley 1620 de 2013, el Sistema de Información Unificado de Convivencia Escolar se crea para",
     [("A", "la identificación, registro y sanción de los estudiantes que cometan acoso o violencia en el colegio.",
       "Es incorrecta. El sistema identifica y registra, pero no sanciona. La ley habla de identificación, registro y seguimiento de los casos, y las medidas frente a cada situación se toman en otras instancias de la ruta."),
      ("B", "el registro público de los casos de acoso, con acceso abierto a los datos de las personas involucradas.",
       "Es incorrecta. Contradice la ley de forma directa. El artículo 28 dice que el sistema garantizará el derecho a la intimidad y la confidencialidad de las personas involucradas, de modo que sus datos no son de acceso abierto."),
      ("C", "la identificación, registro y seguimiento de casos de acoso, violencia escolar y vulneración de derechos.",
       "Es correcta. El artículo 28 crea el sistema para la identificación, registro y seguimiento de los casos de acoso, violencia escolar y de vulneración de derechos sexuales y reproductivos que afecten a los niños, niñas y adolescentes.")],
     "C",
     "El artículo 28 de la Ley 1620 crea el Sistema de Información Unificado de Convivencia Escolar para la identificación, registro y seguimiento de los casos de acoso, violencia escolar y de vulneración de derechos sexuales y reproductivos que afecten a los niños, niñas y adolescentes de los establecimientos educativos. En la misma frase siguiente dice que el sistema garantizará el derecho a la intimidad y la confidencialidad de las personas involucradas. Por eso las opciones que hablan de sancionar o de acceso abierto fallan: cambian el verbo de la ley o contradicen su garantía. En la CNSC, recuerde los tres verbos del sistema: identificar, registrar y hacer seguimiento.",
     "Ley 1620 de 2013, art. 28", "Sistema de Información Unificado: identifica, registra y hace seguimiento; garantiza intimidad y confidencialidad.",
     [(L1620, "para la identificación, registro y seguimiento de los casos de acoso, violencia escolar y de vulneración de derechos sexuales y reproductivos", "Ley 1620 de 2013, art. 28")])

item("conocimiento", "K098", "F49", "NOR-SIST", 3, "Uso de la información del Sistema para la toma de decisiones",
     "Según el artículo 28 de la Ley 1620 de 2013, las estadísticas e informes que reporte el Sistema de Información",
     [("A", "servirán, junto con datos de encuestas e investigaciones, de base para decidir y reorientar estrategias.",
       "Es correcta. El artículo 28 dice que las estadísticas e informes del sistema, junto con los datos de encuestas e investigaciones de otras fuentes, servirán de base para la toma de decisiones y para la reorientación de estrategias y programas."),
      ("B", "servirán de base para orientar las políticas, pero solo con los datos que produzca el propio sistema.",
       "Es incorrecta. Acierta en el uso, pero falla en un detalle de la norma. La ley no limita las decisiones a los datos del sistema: dice que sus estadísticas se usan junto con los datos de encuestas e investigaciones de otras fuentes."),
      ("C", "servirán como prueba en los procesos disciplinarios que adelanten los colegios contra los estudiantes.",
       "Es incorrecta. La ley no destina la información del sistema a procesos disciplinarios individuales. Su función es orientar decisiones, estrategias y programas que fomenten la convivencia y la formación para el ejercicio de los derechos.")],
     "A",
     "Las opciones A y B coinciden en que la información sirve para orientar decisiones; la diferencia está en las fuentes. El artículo 28 dice que las estadísticas e informes que reporte el Sistema de Información, junto con los datos de encuestas e investigaciones de otras fuentes, servirán de base para la toma de decisiones y para la reorientación de estrategias y programas que fomenten la convivencia escolar y la formación para el ejercicio de los derechos humanos, sexuales y reproductivos. La B agrega una restricción («solo») que el texto no tiene. En la CNSC, en las preguntas de dificultad alta, revise si una opción añade palabras como «solo» o «únicamente» que la norma no dice.",
     "Ley 1620 de 2013, art. 28, inc. 2", "Estadísticas del sistema + encuestas e investigaciones de otras fuentes → base para decisiones y estrategias.",
     [(L1620, "Las estadísticas e informes que reporte el Sistema de Información junto con los datos de encuestas e investigaciones de otras fuentes servirán de base para la toma de decisiones", "Ley 1620 de 2013, art. 28")])

lote = {"id": "2026-12-06", "fecha": "2026-12-06", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-06.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
