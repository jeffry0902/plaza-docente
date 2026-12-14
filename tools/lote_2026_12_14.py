"""Lote 2026-12-14 (lecturas L163, L164, L165, L166; ficha F57 sobre L165; DIS-INNOV, DIS-DISENO, DIS-CTS, DIS-COMP)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"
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


# ---------------- L163 · Decreto 1278 de 2002, arts. 39 a 42 ----------------
U41 = "Decreto 1278 de 2002, art. 41"; U42 = "Decreto 1278 de 2002, art. 42"
T41_cal = "Buscar de manera permanente el incremento de la calidad del proceso de enseñanza - aprendizaje y sus resultados, mediante la investigación, la innovación y el mejoramiento continuo, de acuerdo con el plan de desarrollo educativo de la correspondiente entidad territorial y el Proyecto Educativo Institucional del establecimiento donde labora."
T42_vender = "Vender objetos o mercancías a los alumnos o dentro del centro educativo en beneficio propio o de terceros, que no responda a proyectos institucionales"
T42_elegido = "Ser elegido en un cargo de representación popular, a menos que haya renunciado al cargo docente o directivo con seis (6) meses de antelación a la elección respectiva."
T42_prosel = "Realizar propaganda o proselitismo político o religioso dentro de los centros educativos o lugares de trabajo."
T42_manip = "Manipular alumnos o padres de familia para obtener apoyos en causas personales o exclusivas de los docentes."
T42_eval = "Utilizar la evaluación de los alumnos para buscar provecho personal o de terceros."

caso("C539", "Los kits de robótica del profesor",
     "Fabián, docente de Tecnología de una institución oficial de Yopal, arma en su casa kits de robótica con sensores y placas programables. Como sabe que sus estudiantes de 8.° los necesitan para el proyecto del periodo, les ofrece venderlos en el salón a un precio menor que el de las tiendas. La ganancia es para él. El consejo directivo no ha aprobado ningún proyecto institucional relacionado con esta venta.")
item("caso", "Q665", "C539", "NOR-ESTATUTO", 3, "Prohibición de vender objetos a los alumnos",
     "De acuerdo con el artículo 42 del Decreto 1278 de 2002, la conducta de Fabián",
     [("A", "está permitida, porque los kits son material didáctico del área y su precio es menor que el de las tiendas.",
       "Es incorrecta. El carácter didáctico de los kits y el precio bajo no cambian la situación. La prohibición se refiere a vender objetos o mercancías a los alumnos en beneficio propio cuando la venta no responde a un proyecto institucional, que es lo que ocurre."),
      ("B", "está prohibida, porque vende a los alumnos en beneficio propio y la venta no responde a un proyecto institucional.",
       "Es correcta. El artículo 42 prohíbe vender objetos o mercancías a los alumnos o dentro del centro educativo en beneficio propio o de terceros, que no responda a proyectos institucionales. Fabián se queda con la ganancia y no hay proyecto aprobado."),
      ("C", "está permitida solo si los padres de familia firman una autorización escrita antes de que se realice la compra de los kits.",
       "Es incorrecta. La autorización de los padres no es una excepción que contemple la norma. La única salvedad del artículo 42 es que la venta responda a proyectos institucionales; si existiera un proyecto aprobado, la situación sería diferente.")],
     "B",
     "El artículo 42 del Decreto 1278 de 2002 prohíbe a los docentes vender objetos o mercancías a los alumnos o dentro del centro educativo en beneficio propio o de terceros, que no responda a proyectos institucionales. El caso reúne las dos condiciones: la venta es a los alumnos, la ganancia es para Fabián y no existe un proyecto institucional que la respalde. La buena intención, el precio bajo o una autorización de los padres no son excepciones que la norma contemple. En la CNSC, cuando una conducta parece útil para los estudiantes, verifique si la norma pone una condición precisa, como el proyecto institucional, antes de considerarla permitida.",
     U42, "Vender a los alumnos en beneficio propio está prohibido, salvo que responda a un proyecto institucional.",
     [(D1278, T42_vender, U42)])

caso("C540", "Candidata al concejo",
     "Marcela es docente de Tecnología en propiedad, regida por el Decreto 1278 de 2002, en una institución oficial de Yopal. Un partido le ofrece encabezar su lista al concejo municipal en las elecciones que se realizarán dentro de cuatro meses. Ella quiere aceptar sin dejar su cargo docente y planea no hacer campaña dentro del colegio para no tener problemas.")
item("caso", "Q666", "C540", "NOR-ESTATUTO", 3, "Prohibición de ser elegido en cargos de representación popular",
     "Según el artículo 42 del Decreto 1278 de 2002, la situación de Marcela es que",
     [("A", "puede ser elegida conservando su cargo, siempre que no haga propaganda política dentro del colegio.",
       "Es incorrecta. Es una verdad a medias: la propaganda o el proselitismo político dentro de los centros educativos sí está prohibido, pero cumplir esa prohibición no la habilita para ser elegida sin haber renunciado con la antelación que fija la norma."),
      ("B", "puede ser elegida y luego pedir una licencia, porque la norma solo prohíbe ejercer los dos cargos a la vez.",
       "Es incorrecta. La norma no se limita a prohibir el ejercicio simultáneo. El artículo 42 prohíbe ser elegido en un cargo de representación popular, salvo que el docente haya renunciado con seis meses de antelación a la elección respectiva."),
      ("C", "le está prohibido ser elegida, porque no renunció al cargo docente con seis meses de antelación a la elección.",
       "Es correcta. El artículo 42 prohíbe ser elegido en un cargo de representación popular, a menos que se haya renunciado al cargo docente con seis meses de antelación. Faltan cuatro meses para la elección, así que ese plazo ya no puede cumplirse.")],
     "C",
     "El artículo 42 del Decreto 1278 de 2002 prohíbe a los docentes ser elegidos en un cargo de representación popular, a menos que hayan renunciado al cargo docente o directivo con seis meses de antelación a la elección respectiva. En el caso hay dos datos clave: Marcela no quiere renunciar y la elección es dentro de cuatro meses, así que no cumple la excepción. La opción A mezcla otra prohibición real, la del proselitismo en el colegio, que no resuelve el problema. La B inventa una salida con licencia. En la CNSC, cuando aparezca un plazo en el caso, compárelo con el plazo exacto de la norma.",
     U42, "Cargo de elección popular: solo si renunció al cargo docente seis meses antes de la elección.",
     [(D1278, T42_elegido, U42), (D1278, T42_prosel, U42)])

caso("C541", "Puntos extra por una firma",
     "Germán, docente de Tecnología de una institución oficial de Yopal, pidió traslado a una sede urbana y necesita apoyo para su solicitud. En la clase de 9.° anuncia que los estudiantes cuyos padres firmen una carta de respaldo a su traslado recibirán medio punto adicional en la nota final del periodo. Algunos estudiantes dicen que es injusto porque sus padres no están de acuerdo.")
item("caso", "Q667", "C541", "NOR-ESTATUTO", 2, "Prohibición de usar la evaluación para provecho personal",
     "Con base en el artículo 42 del Decreto 1278 de 2002, la actuación de Germán",
     [("A", "es válida, porque los puntos son voluntarios y ningún estudiante pierde nota por no conseguir la firma.",
       "Es incorrecta. Que los puntos sean voluntarios no cambia lo esencial: la nota se usa para conseguir un beneficio personal del docente. Además, quien no consigue la firma queda en desventaja frente a sus compañeros por una razón ajena al aprendizaje."),
      ("B", "es válida si el sistema institucional de evaluación permite asignar puntos extra por actividades adicionales.",
       "Es incorrecta. Un sistema de evaluación puede prever actividades de mejoramiento, pero ninguna norma institucional puede autorizar lo que el decreto prohíbe: utilizar la evaluación de los alumnos para buscar provecho personal o de terceros."),
      ("C", "está prohibida, porque usa la evaluación para provecho personal y busca apoyos de padres para su causa.",
       "Es correcta. El artículo 42 prohíbe utilizar la evaluación de los alumnos para buscar provecho personal y manipular alumnos o padres de familia para obtener apoyos en causas personales. El traslado es una causa personal de Germán.")],
     "C",
     "El artículo 42 del Decreto 1278 de 2002 contiene dos prohibiciones que se aplican al caso: manipular alumnos o padres de familia para obtener apoyos en causas personales o exclusivas de los docentes, y utilizar la evaluación de los alumnos para buscar provecho personal o de terceros. Germán ofrece nota a cambio de firmas para su traslado, que es una causa personal, así que incurre en ambas. Que el puntaje sea voluntario o que el sistema de evaluación permita puntos extra no cambia la prohibición. En la CNSC, la evaluación siempre debe estar al servicio del aprendizaje del estudiante, nunca de los intereses del docente.",
     U42, "La evaluación nunca se usa para provecho personal ni para conseguir apoyos a causas del docente.",
     [(D1278, T42_eval, U42), (D1278, T42_manip, U42)])

caso("C542", "Resultados bajos en hojas de cálculo",
     "En la prueba diagnóstica institucional, los estudiantes de 10.° de una institución oficial de Yopal obtuvieron resultados bajos en el uso de hojas de cálculo. El PEI de la institución tiene un énfasis en emprendimiento agropecuario. La docente de Tecnología debe decidir cómo responder a estos resultados durante el segundo periodo.")
item("caso", "Q668", "C542", "NOR-ESTATUTO", 3, "Deber de buscar el mejoramiento continuo de la calidad",
     "La decisión que mejor cumple el deber del artículo 41 del Decreto 1278 de 2002 sobre la calidad de la enseñanza es",
     [("A", "adoptar una plataforma internacional de moda, aunque sus contenidos no se relacionen con el énfasis del PEI.",
       "Es incorrecta. Incorporar una plataforma puede ser una innovación, pero el deber del artículo 41 exige que la búsqueda de calidad se haga de acuerdo con el Proyecto Educativo Institucional. Una herramienta desconectada del énfasis agropecuario no cumple esa condición."),
      ("B", "esperar a que la secretaría de educación programe una capacitación, porque mejorar la calidad le corresponde a ella.",
       "Es incorrecta. La secretaría tiene responsabilidades en la calidad, pero el artículo 41 también le asigna al docente el deber de buscar de manera permanente el incremento de la calidad. Esperar sin actuar traslada a otros una obligación que también es suya."),
      ("C", "diseñar y probar proyectos de hojas de cálculo con costos de cultivos, y ajustarlos según los resultados obtenidos.",
       "Es correcta. Diseñar, probar y ajustar una estrategia con base en resultados es mejoramiento continuo, y usar costos de cultivos la alinea con el énfasis agropecuario del PEI, como exige el deber del artículo 41.")],
     "C",
     "El artículo 41 del Decreto 1278 de 2002 establece como deber de los docentes buscar de manera permanente el incremento de la calidad del proceso de enseñanza-aprendizaje y sus resultados, mediante la investigación, la innovación y el mejoramiento continuo, de acuerdo con el plan de desarrollo educativo de la entidad territorial y el Proyecto Educativo Institucional. El caso tiene dos condiciones: hay resultados bajos y el PEI tiene un énfasis agropecuario. Solo la opción C responde a ambas, porque mejora a partir de evidencias y se articula con el PEI. La A innova sin el PEI y la B renuncia al deber. En la CNSC, la innovación del docente siempre se ancla en el PEI.",
     U41, "Deber de calidad: investigar, innovar y mejorar de forma continua, de acuerdo con el PEI.",
     [(D1278, T41_cal, U41)])

# ---------------- L164 · Ley 1098 de 2006, art. 41 (numerales 16 a 37) ----------------
U41L = "Ley 1098 de 2006, art. 41"
T20 = "Erradicar del sistema educativo las prácticas pedagógicas discriminatorias o excluyentes y las sanciones que conlleven maltrato, o menoscabo de la dignidad o integridad física, psicológica o moral de los niños, las niñas y los adolescentes."
T19 = "Garantizar un ambiente escolar respetuoso de la dignidad y los derechos humanos de los niños, las niñas y los adolescentes"
T23 = "Diseñar y aplicar estrategias para la prevención y el control de la deserción escolar y para evitar la expulsión de los niños, las niñas y los adolescentes del sistema educativo."
T32 = "proteger a los adolescentes autorizados para trabajar, y garantizar su acceso y la permanencia en el sistema educativo."
T36 = "Garantizar la asistencia de un traductor o un especialista en comunicación cuando las condiciones de edad, discapacidad o cultura de los niños, las niñas o los adolescentes lo exijan."
T34 = "Asegurar la presencia del niño, niña o adolescente en todas las actuaciones que sean de su interés o que los involucren cualquiera sea su naturaleza"
TPAR = "Esta enumeración no es taxativa y en todo caso el Estado deberá garantizar de manera prevalente, el ejercicio de todos los derechos de los niños, las niñas y los adolescentes consagrados en la Constitución Política, los tratados y convenios internacionales de derechos humanos y en este Código."

caso("C543", "El examen en el tablero",
     "Al entregar las notas de la evaluación de algoritmos, un docente de Tecnología de 7.° de una institución oficial de Yopal pega en el tablero los exámenes de los tres estudiantes con las notas más bajas, «para que les dé vergüenza y estudien». Uno de ellos se queda en silencio el resto de la clase y al día siguiente no quiere entrar al aula.")
item("caso", "Q669", "C543", "NOR-DERECHOS", 2, "Erradicar sanciones que menoscaben la dignidad",
     "A la luz del artículo 41 de la Ley 1098 de 2006, la actuación del docente",
     [("A", "es una sanción que menoscaba la dignidad psicológica del estudiante y debe erradicarse del sistema educativo.",
       "Es correcta. El artículo 41 ordena erradicar del sistema educativo las sanciones que conlleven menoscabo de la dignidad o integridad psicológica o moral. Exponer públicamente las notas para avergonzar a los estudiantes es una sanción de ese tipo."),
      ("B", "es aceptable si la institución avisó al inicio del año que las notas bajas se publicarían en el salón.",
       "Es incorrecta. Avisar con anticipación no cambia el efecto de la práctica: sigue exponiendo a los estudiantes y afectando su dignidad. Ningún aviso previo convierte en válida una sanción que la ley ordena erradicar del sistema educativo."),
      ("C", "es una estrategia de motivación válida, porque busca que los estudiantes mejoren en la siguiente evaluación.",
       "Es incorrecta. La intención de que mejoren no justifica el medio. Avergonzar en público es una sanción que menoscaba la integridad psicológica, y la reacción del estudiante muestra el daño. Motivar a mejorar sí sería válido con retroalimentación privada y apoyo.")],
     "A",
     "El artículo 41 de la Ley 1098 de 2006 enumera obligaciones del Estado frente a la niñez. Entre ellas, garantizar un ambiente escolar respetuoso de la dignidad y los derechos humanos de los niños, las niñas y los adolescentes, y erradicar del sistema educativo las prácticas pedagógicas discriminatorias o excluyentes y las sanciones que conlleven maltrato o menoscabo de la dignidad o integridad física, psicológica o moral. Pegar los exámenes para avergonzar es una sanción de ese tipo, aunque el docente busque motivar. En la CNSC, ninguna intención pedagógica ni aviso previo justifica una práctica que afecta la dignidad del estudiante.",
     U41L, "Sanciones que avergüenzan o maltratan: se erradican del sistema educativo, aunque la intención sea motivar.",
     [(L1098, T20, U41L), (L1098, T19, U41L)])

caso("C544", "Trabaja en la cosecha",
     "Yesid tiene 16 años, cursa 10.° en una institución oficial de Yopal y cuenta con autorización para trabajar en la temporada de cosecha de arroz. Desde hace tres semanas llega tarde, no entrega los proyectos de Tecnología y faltó cuatro días seguidos. En la reunión de docentes, un colega propone sugerirle a la familia que cancele la matrícula y que Yesid regrese el próximo año.")
item("caso", "Q670", "C544", "NOR-DERECHOS", 3, "Prevenir la deserción y garantizar la permanencia de adolescentes que trabajan",
     "De acuerdo con el artículo 41 de la Ley 1098 de 2006, la respuesta más ajustada es",
     [("A", "acordar con Yesid y su familia estrategias para que permanezca, como un plan de entregas adaptado a la cosecha.",
       "Es correcta. El artículo 41 obliga a aplicar estrategias para la prevención y el control de la deserción escolar y a garantizar la permanencia en el sistema educativo de los adolescentes autorizados para trabajar, como Yesid."),
      ("B", "sugerir a la familia que cancele la matrícula este año, para evitar que Yesid repruebe por inasistencia.",
       "Es incorrecta. Parece una salida para protegerlo de reprobar, pero cancelar la matrícula lo saca del sistema educativo. La ley pide justamente lo contrario: estrategias para prevenir la deserción y garantizar la permanencia del adolescente que trabaja."),
      ("C", "reportar el caso a la autoridad laboral, para que le retiren a Yesid la autorización de trabajar durante la cosecha de arroz.",
       "Es incorrecta. La autorización para trabajar de un adolescente de 16 años es legal, y la ley pide proteger a los adolescentes autorizados para trabajar. Sería pertinente acudir a una autoridad si hubiera explotación, pero el caso no la describe.")],
     "A",
     "El artículo 41 de la Ley 1098 de 2006 incluye entre las obligaciones del Estado diseñar y aplicar estrategias para la prevención y el control de la deserción escolar y para evitar la expulsión de los niños, las niñas y los adolescentes del sistema educativo. También ordena proteger a los adolescentes autorizados para trabajar y garantizar su acceso y la permanencia en el sistema educativo. El caso tiene dos condiciones: Yesid está en riesgo de desertar y trabaja con autorización. La única opción que responde a ambas es la A. En la CNSC, ante el riesgo de deserción, la respuesta correcta mantiene al estudiante dentro del sistema con estrategias concretas.",
     U41L, "Riesgo de deserción: estrategias de permanencia, nunca cancelar la matrícula; el adolescente autorizado para trabajar se protege.",
     [(L1098, T23, U41L), (L1098, T32, U41L)])

caso("C545", "Un estudiante sikuani en el comité",
     "En una institución oficial de Yopal, el comité escolar de convivencia debe atender una situación en la que está involucrado Wilmer, estudiante sikuani de 8.° que llegó hace dos meses de un resguardo y todavía se comunica con dificultad en castellano. La coordinadora propone tratar el caso sin Wilmer, con base en lo que cuenten sus compañeros, para no hacerlo pasar un mal rato.")
item("caso", "Q671", "C545", "NOR-DERECHOS", 3, "Presencia del adolescente y asistencia de traductor en las actuaciones",
     "Según el artículo 41 de la Ley 1098 de 2006, lo que corresponde es",
     [("A", "atender la situación con los testimonios de los compañeros, para proteger a Wilmer de un momento incómodo ante el comité.",
       "Es incorrecta. Proteger a Wilmer de un mal rato parece considerado, pero el artículo 41 obliga a asegurar la presencia del adolescente en todas las actuaciones que lo involucren. Decidir sin escucharlo afecta su derecho a participar en lo que le concierne."),
      ("B", "asegurar la presencia de Wilmer y la asistencia de un traductor, porque su cultura y su lengua así lo exigen.",
       "Es correcta. El artículo 41 ordena asegurar la presencia del adolescente en todas las actuaciones que lo involucren y garantizar un traductor o un especialista en comunicación cuando su cultura lo exija, como ocurre con Wilmer."),
      ("C", "citar a Wilmer y pedirle que responda en castellano, porque es la lengua en la que se tramita el comité.",
       "Es incorrecta. Citar a Wilmer cumple la primera obligación, la de su presencia, pero exigirle responder en castellano ignora la segunda: garantizar un traductor o especialista en comunicación cuando las condiciones de cultura del adolescente lo exijan.")],
     "B",
     "El artículo 41 de la Ley 1098 de 2006 obliga a asegurar la presencia del niño, niña o adolescente en todas las actuaciones que sean de su interés o que lo involucren, cualquiera sea su naturaleza, y a garantizar la asistencia de un traductor o un especialista en comunicación cuando las condiciones de edad, discapacidad o cultura lo exijan. El caso tiene dos condiciones: Wilmer está involucrado y tiene dificultad para comunicarse en castellano por su cultura. La opción A incumple la presencia y la C la cumple a medias, sin traductor. En la CNSC, cuando dos opciones parezcan buenas, elija la que cumple todas las garantías del estudiante.",
     U41L, "Actuaciones que involucran al estudiante: su presencia, y traductor si su edad, discapacidad o cultura lo exigen.",
     [(L1098, T34, U41L), (L1098, T36, U41L)])

caso("C546", "No aparece en la lista",
     "En una jornada pedagógica de una institución oficial de Yopal se analiza un caso de estudiantes de 9.° que difunden por redes sociales fotos editadas de un compañero para burlarse de él. Un docente afirma que, como el artículo 41 de la Ley 1098 de 2006 no menciona expresamente el acoso por redes sociales entre sus numerales, el Estado no tiene una obligación específica frente a esa situación.")
item("caso", "Q672", "C546", "NOR-DERECHOS", 2, "La enumeración de obligaciones del Estado no es taxativa",
     "Con base en el parágrafo del artículo 41 de la Ley 1098 de 2006, la afirmación del docente",
     [("A", "es correcta, porque el Estado solo está obligado frente a las situaciones que la ley menciona de forma expresa.",
       "Es incorrecta. Es la idea del docente, pero el parágrafo dice que la enumeración no es taxativa. Que una situación no aparezca en la lista no elimina la obligación del Estado de garantizar de manera prevalente todos los derechos."),
      ("B", "es incorrecta, porque la lista no es taxativa y el Estado debe garantizar de manera prevalente todos los derechos.",
       "Es correcta. El parágrafo del artículo 41 dice que esta enumeración no es taxativa y que el Estado deberá garantizar de manera prevalente el ejercicio de todos los derechos de los niños, las niñas y los adolescentes."),
      ("C", "es correcta mientras el Congreso no expida una ley nueva que incluya el acoso por redes en el artículo 41.",
       "Es incorrecta. Supone que la lista debe ampliarse para que surja la obligación, pero el parágrafo ya aclara que la enumeración no es taxativa. La garantía prevalente de todos los derechos no depende de que se agregue un numeral nuevo.")],
     "B",
     "El parágrafo del artículo 41 de la Ley 1098 de 2006 dice que esta enumeración no es taxativa y que en todo caso el Estado deberá garantizar de manera prevalente el ejercicio de todos los derechos de los niños, las niñas y los adolescentes consagrados en la Constitución Política, los tratados y convenios internacionales de derechos humanos y en el Código. «No taxativa» significa que la lista es de ejemplos, no cerrada. Por eso, aunque el acoso por redes no figure con ese nombre, el Estado sigue obligado a proteger los derechos del estudiante afectado. En la CNSC, desconfíe de las opciones que limitan una garantía de derechos solo a lo que aparece en una lista.",
     U41L, "Lista no taxativa: el Estado garantiza de manera prevalente todos los derechos, estén o no enumerados.",
     [(L1098, TPAR, U41L)])

# ---------------- L165 · Ley 115 de 1994, arts. 63 a 69 ----------------
U64 = "Ley 115 de 1994, art. 64"; U66 = "Ley 115 de 1994, art. 66"; U67 = "Ley 115 de 1994, art. 67"; U68 = "Ley 115 de 1994, art. 68"; U69 = "Ley 115 de 1994, art. 69"
T64 = "Este servicio comprenderá especialmente la formación técnica en actividades agrícolas, pecuarias, pesqueras, forestales y agroindustriales que contribuyan a mejorar las condiciones humanas, de trabajo y la calidad de vida de los campesinos y a incrementar la producción de alimentos en el país."
T66 = "Los estudiantes de establecimientos de educación formal en programas de carácter agropecuario, agroindustrial o ecológico prestarán el servicio social obligatorio capacitando y asesorando a la población campesina de la región."
T67 = "funcionará una granja integral o una huerta escolar anexa a uno o varios establecimientos educativos, en donde los educandos puedan desarrollar prácticas agropecuarias y de economía solidaria o asociativa que mejoren su nivel alimentario y sirvan de apoyo para alcanzar la autosuficiencia del establecimiento."
T68 = "La educación para la rehabilitación social comprende los programas educativos que se ofrecen a personas y grupos cuyo comportamiento individual y social exige procesos educativos integrales que le permitan su reincorporación a la sociedad."
T69 = "La educación para la rehabilitación social es parte integrante del servicio educativo; comprende la educación formal, no formal e informal y requiere métodos didácticos, contenidos y procesos pedagógicos acordes con la situación de los educandos."

ficha = {
    "id": "F57", "familia": "NOR-SERV",
    "titulo": "Educación campesina y rural, y educación para la rehabilitación social (Ley 115, arts. 64 a 69)",
    "lectura": "La Ley 115 de 1994 ordena al Gobierno Nacional y a las entidades territoriales promover un servicio de educación campesina y rural, formal, no formal e informal, que comprende especialmente la formación técnica en actividades agrícolas, pecuarias, pesqueras, forestales y agroindustriales para mejorar las condiciones humanas, de trabajo y la calidad de vida de los campesinos e incrementar la producción de alimentos. Las secretarías de educación, en coordinación con las de agricultura, orientan Proyectos Institucionales de Educación Campesina y Rural ajustados a las particularidades regionales y locales. Los estudiantes de programas agropecuarios, agroindustriales o ecológicos prestan el servicio social obligatorio capacitando y asesorando a la población campesina, y en los corregimientos funciona una granja integral o huerta escolar para prácticas agropecuarias y de economía solidaria o asociativa. El capítulo 5 define la educación para la rehabilitación social: programas para personas y grupos que requieren procesos educativos integrales para su reincorporación a la sociedad, con métodos, contenidos y procesos acordes con su situación.",
    "puntos": [
        "Educación campesina (art. 64): formación técnica agrícola, pecuaria, pesquera, forestal y agroindustrial, para la calidad de vida de los campesinos y la producción de alimentos.",
        "Servicio social (art. 66): en programas agropecuarios, agroindustriales o ecológicos se presta capacitando y asesorando a la población campesina de la región.",
        "Granja integral o huerta escolar (art. 67): prácticas agropecuarias y de economía solidaria o asociativa, nivel alimentario y autosuficiencia del establecimiento.",
        "Rehabilitación social (arts. 68 y 69): parte integrante del servicio educativo, con métodos, contenidos y procesos acordes con la situación de los educandos.",
    ],
    "citas": [
        {"doc": L115, "texto": T64, "ubicacion": U64},
        {"doc": L115, "texto": T69, "ubicacion": U69},
    ],
}

item("conocimiento", "K113", "F57", "NOR-SERV", 1, "Contenido del servicio de educación campesina y rural",
     "Según el artículo 64 de la Ley 115 de 1994, el servicio de educación campesina y rural comprenderá especialmente",
     [("A", "la formación técnica en actividades agrícolas, pecuarias, pesqueras, forestales y agroindustriales.",
       "Es correcta. El artículo 64 dice que este servicio comprenderá especialmente la formación técnica en actividades agrícolas, pecuarias, pesqueras, forestales y agroindustriales, para mejorar la calidad de vida de los campesinos."),
      ("B", "la formación de los jóvenes campesinos para que continúen sus estudios en las universidades urbanas.",
       "Es incorrecta. El artículo 64 no orienta la educación campesina a sacar a los jóvenes del campo hacia la ciudad. Su énfasis es mejorar las condiciones humanas, de trabajo y la calidad de vida de los campesinos e incrementar la producción de alimentos."),
      ("C", "la enseñanza de las mismas asignaturas urbanas, sin adaptaciones a las particularidades de la región.",
       "Es incorrecta. La norma va en la dirección contraria: el artículo 65 pide proyectos institucionales de educación campesina y rural ajustados a las particularidades regionales y locales, y el 64 enfatiza la formación técnica propia del campo.")],
     "A",
     "El artículo 64 de la Ley 115 de 1994 ordena al Gobierno Nacional y a las entidades territoriales promover un servicio de educación campesina y rural, formal, no formal e informal. Agrega que este servicio comprenderá especialmente la formación técnica en actividades agrícolas, pecuarias, pesqueras, forestales y agroindustriales que contribuyan a mejorar las condiciones humanas, de trabajo y la calidad de vida de los campesinos y a incrementar la producción de alimentos en el país. Las otras opciones describen enfoques que desconocen el contexto rural. En la CNSC, la educación rural siempre se asocia con la formación técnica propia del campo y con la calidad de vida de los campesinos.",
     U64, "Educación campesina: formación técnica agrícola, pecuaria, pesquera, forestal y agroindustrial.",
     [(L115, T64, U64)])

item("conocimiento", "K114", "F57", "NOR-SERV", 1, "Naturaleza de la educación para la rehabilitación social",
     "De acuerdo con el artículo 69 de la Ley 115 de 1994, la educación para la rehabilitación social",
     [("A", "es un servicio asistencial aparte del educativo, a cargo solo de las instituciones carcelarias del país.",
       "Es incorrecta. El artículo 69 dice expresamente que la educación para la rehabilitación social es parte integrante del servicio educativo. El INPEC aparece en el parágrafo solo como referente de políticas para los establecimientos carcelarios."),
      ("B", "es parte del servicio educativo y requiere métodos y contenidos acordes con la situación de los educandos.",
       "Es correcta. El artículo 69 dice que la educación para la rehabilitación social es parte integrante del servicio educativo y requiere métodos didácticos, contenidos y procesos pedagógicos acordes con la situación de los educandos."),
      ("C", "comprende solo la educación no formal, porque sus programas no conducen a grados ni a títulos académicos oficiales.",
       "Es incorrecta. El artículo 69 dice que la educación para la rehabilitación social comprende la educación formal, no formal e informal. Limitarla a la no formal desconoce que también puede conducir a grados y títulos.")],
     "B",
     "El artículo 68 de la Ley 115 de 1994 define la educación para la rehabilitación social como los programas para personas y grupos cuyo comportamiento individual y social exige procesos educativos integrales que permitan su reincorporación a la sociedad. El artículo 69 agrega que es parte integrante del servicio educativo, que comprende la educación formal, no formal e informal y que requiere métodos didácticos, contenidos y procesos pedagógicos acordes con la situación de los educandos. Por eso la opción B es la única fiel a la norma. En la CNSC, recuerde que esta modalidad no es un servicio aparte: hace parte del servicio educativo y exige adaptar la pedagogía.",
     U69, "Rehabilitación social: parte integrante del servicio educativo; formal, no formal e informal; pedagogía acorde.",
     [(L115, T69, U69), (L115, T68, U68)])

caso("C547", "El servicio social en la vereda",
     "Una institución oficial de Yopal ofrece la media técnica con especialidad agropecuaria. Los estudiantes de 11.° deben prestar el servicio social obligatorio y el coordinador propone que lo hagan ordenando el archivo de la secretaría del colegio. La docente de Tecnología sabe que en la vereda vecina varios productores de plátano llevan sus cuentas en cuadernos y pierden información.")
item("caso", "Q673", "C547", "NOR-SERV", 2, "Servicio social obligatorio en programas agropecuarios",
     "Según el artículo 66 de la Ley 115 de 1994, la propuesta más ajustada para el servicio social de estos estudiantes es",
     [("A", "ordenar el archivo de la secretaría, porque el servicio social se presta dentro de la propia institución.",
       "Es incorrecta. El servicio social puede tener distintas modalidades, pero para estudiantes de programas agropecuarios el artículo 66 dice que se presta capacitando y asesorando a la población campesina de la región, no en tareas administrativas del colegio."),
      ("B", "eximirlos del servicio social, porque las prácticas de la especialidad agropecuaria ya cumplen ese requisito.",
       "Es incorrecta. Las prácticas de la especialidad hacen parte de su formación, pero no reemplazan el servicio social. El artículo 66 dice que estos estudiantes prestarán el servicio social obligatorio, y precisa que lo hacen asesorando a los campesinos."),
      ("C", "capacitar a los productores de la vereda en el registro de sus cuentas con hojas de cálculo sencillas.",
       "Es correcta. El artículo 66 dice que los estudiantes de programas de carácter agropecuario prestarán el servicio social obligatorio capacitando y asesorando a la población campesina de la región, que es lo que propone esta opción.")],
     "C",
     "El artículo 66 de la Ley 115 de 1994 dice que los estudiantes de establecimientos de educación formal en programas de carácter agropecuario, agroindustrial o ecológico prestarán el servicio social obligatorio capacitando y asesorando a la población campesina de la región. Los estudiantes del caso cursan la media técnica agropecuaria, así que su servicio social debe orientarse a los campesinos. Capacitar a los productores de plátano en el registro de cuentas con hojas de cálculo une esa finalidad con el área de Tecnología. La opción A los aleja de la población campesina y la B los exime sin fundamento. En la CNSC, identifique la modalidad del programa antes de decidir cómo se presta el servicio social.",
     U66, "Servicio social en programas agropecuarios: capacitar y asesorar a la población campesina de la región.",
     [(L115, T66, U66)])

caso("C548", "Riego por goteo en la huerta",
     "En una sede rural de Yopal funciona una huerta escolar anexa al establecimiento. Con el docente de Tecnología, los estudiantes de 8.° construyeron un sistema de riego por goteo con mangueras recicladas y la cosecha de este año fue la mejor en mucho tiempo. Ahora deben decidir qué hacer con la producción y con la organización de la huerta para el próximo año.")
item("caso", "Q674", "C548", "NOR-SERV", 3, "Finalidades de la granja integral o huerta escolar",
     "De acuerdo con el artículo 67 de la Ley 115 de 1994, la decisión más coherente con la finalidad de la huerta es",
     [("A", "que cada estudiante venda por su cuenta la parte de la cosecha que cultivó y conserve la ganancia que obtenga.",
       "Es incorrecta. Vender lo cultivado puede enseñar sobre comercio, pero de forma individual no desarrolla la economía solidaria o asociativa que pide el artículo 67, ni aporta al nivel alimentario ni a la autosuficiencia del establecimiento."),
      ("B", "organizar a los estudiantes en una asociación que destine la cosecha al restaurante escolar y lleve sus cuentas.",
       "Es correcta. Una asociación de estudiantes desarrolla prácticas de economía solidaria o asociativa, y destinar la cosecha al restaurante escolar mejora el nivel alimentario y apoya la autosuficiencia del establecimiento, como dice el artículo 67."),
      ("C", "usar la huerta solo como laboratorio para medir el caudal del riego, sin importar el destino de la cosecha.",
       "Es incorrecta. Medir el caudal es una buena actividad de Tecnología, pero dejar de lado el destino de la cosecha desaprovecha las finalidades de la huerta escolar: mejorar el nivel alimentario y apoyar la autosuficiencia del establecimiento.")],
     "B",
     "El artículo 67 de la Ley 115 de 1994 dice que, según el plan de desarrollo municipal, funcionará una granja integral o una huerta escolar anexa a uno o varios establecimientos educativos, en donde los educandos puedan desarrollar prácticas agropecuarias y de economía solidaria o asociativa que mejoren su nivel alimentario y sirvan de apoyo para alcanzar la autosuficiencia del establecimiento. La pregunta pide la decisión más coherente con esa finalidad, y la opción B reúne las tres condiciones: lo asociativo, lo alimentario y la autosuficiencia. Las opciones A y C tienen valor pedagógico, pero cada una deja por fuera parte de la finalidad. En la CNSC, la mejor opción es la que cumple todas las condiciones de la norma.",
     U67, "Huerta escolar: prácticas agropecuarias y asociativas, nivel alimentario y autosuficiencia del establecimiento.",
     [(L115, T67, U67)])

# ---------------- L166 · Ley 115 de 1994, arts. 70 a 73 ----------------
U70 = "Ley 115 de 1994, art. 70"; U72 = "Ley 115 de 1994, art. 72"; U73 = "Ley 115 de 1994, art. 73"
T70 = "es deber del Estado apoyar y fomentar las instituciones, programas y experiencias dirigidos a formar docentes capacitados e idóneos para orientar la educación para la rehabilitación social"
T72 = "El Ministerio de Educación Nacional, en coordinación con las entidades territoriales, preparará por lo menos cada diez (10) años el Plan Nacional de Desarrollo Educativo que incluirá las acciones correspondientes para dar cumplimiento a los mandatos constitucionales y legales sobre la prestación del servicio educativo."
T72b = "Este Plan tendrá carácter indicativo, será evaluado, revisado permanentemente y considerado en los planes nacionales y territoriales de desarrollo."
T73 = "Con el fin de lograr la formación integral del educando, cada establecimiento educativo deberá elaborar y poner en práctica un Proyecto Educativo Institucional en el que se especifiquen entre otros aspectos, los principios y fines del establecimiento, los recursos docentes y didácticos disponibles y necesarios, la estrategia pedagógica, el reglamento para docentes y estudiantes y el sistema de gestión"
T73p = "El Proyecto Educativo Institucional debe responder a situaciones y necesidades de los educandos, de la comunidad local, de la región y del país, ser concreto, factible y evaluable."

caso("C549", "¿Qué dice el PEI?",
     "Una docente de Tecnología recién nombrada en una institución oficial de Yopal quiere ajustar el plan de área a la institución. Le pregunta al coordinador qué aspectos debe revisar en el Proyecto Educativo Institucional, y él le responde que primero mire lo que la Ley 115 de 1994 exige que se especifique en ese documento.")
item("caso", "Q675", "C549", "NOR-SERV", 1, "Aspectos que especifica el Proyecto Educativo Institucional",
     "Según el artículo 73 de la Ley 115 de 1994, entre los aspectos que se especifican en el PEI están",
     [("A", "los principios y fines, la estrategia pedagógica, los recursos docentes y didácticos y el sistema de gestión.",
       "Es correcta. El artículo 73 dice que en el PEI se especifican, entre otros aspectos, los principios y fines del establecimiento, los recursos docentes y didácticos disponibles y necesarios, la estrategia pedagógica, el reglamento y el sistema de gestión."),
      ("B", "las metas del Plan Nacional de Desarrollo Educativo, copiadas sin cambios para cada uno de los grados.",
       "Es incorrecta. El Plan Nacional de Desarrollo Educativo es un instrumento distinto, de carácter indicativo, que regula el artículo 72. El PEI no copia sus metas sin cambios: responde a las situaciones y necesidades de los educandos y de la comunidad local."),
      ("C", "solo el manual de convivencia y el horario de clases de los docentes, aprobados por la secretaría.",
       "Es incorrecta. El reglamento para docentes y estudiantes sí hace parte del PEI, pero no es lo único. El artículo 73 también exige especificar los principios y fines, los recursos, la estrategia pedagógica y el sistema de gestión.")],
     "A",
     "El artículo 73 de la Ley 115 de 1994 dice que, con el fin de lograr la formación integral del educando, cada establecimiento educativo deberá elaborar y poner en práctica un Proyecto Educativo Institucional en el que se especifiquen, entre otros aspectos, los principios y fines del establecimiento, los recursos docentes y didácticos disponibles y necesarios, la estrategia pedagógica, el reglamento para docentes y estudiantes y el sistema de gestión. La opción A recoge esos elementos. La B confunde el PEI con el Plan Decenal y la C toma una parte por el todo. En la CNSC, recuerde que el plan de área se ajusta a la estrategia pedagógica y a los recursos que define el PEI.",
     U73, "PEI: principios y fines, recursos docentes y didácticos, estrategia pedagógica, reglamento y sistema de gestión.",
     [(L115, T73, U73)])

caso("C550", "El Plan Decenal en la jornada pedagógica",
     "En la jornada pedagógica de una institución oficial de Yopal, un docente sostiene que el Plan Nacional de Desarrollo Educativo es obligatorio como una ley, que lo expide cada año la secretaría de educación del municipio y que, por eso, el PEI debe copiar literalmente todas sus metas. Otra docente no está de acuerdo y pide revisar lo que dice la Ley 115 de 1994.")
item("caso", "Q676", "C550", "NOR-SERV", 3, "Naturaleza y elaboración del Plan Nacional de Desarrollo Educativo",
     "De acuerdo con el artículo 72 de la Ley 115 de 1994, la afirmación correcta sobre el Plan Nacional de Desarrollo Educativo es que",
     [("A", "lo prepara cada año la secretaría de educación municipal y sus metas son de cumplimiento obligatorio en el PEI.",
       "Es incorrecta. Repite las dos ideas del docente y ambas contradicen la norma: el plan lo prepara el Ministerio de Educación Nacional con las entidades territoriales, por lo menos cada diez años, y tiene carácter indicativo, no obligatorio."),
      ("B", "lo prepara el Ministerio con las entidades territoriales cada diez años, pero sus metas son obligatorias en el PEI.",
       "Es incorrecta. Acierta en quién lo prepara y en la periodicidad, pero falla en su naturaleza: el artículo 72 dice que el plan tendrá carácter indicativo. Por eso no impone metas que el PEI deba copiar literalmente."),
      ("C", "lo prepara el Ministerio con las entidades territoriales al menos cada diez años y tiene carácter indicativo.",
       "Es correcta. El artículo 72 dice que el Ministerio de Educación Nacional, en coordinación con las entidades territoriales, preparará por lo menos cada diez años el Plan Nacional de Desarrollo Educativo, y que este tendrá carácter indicativo.")],
     "C",
     "El artículo 72 de la Ley 115 de 1994 dice que el Ministerio de Educación Nacional, en coordinación con las entidades territoriales, preparará por lo menos cada diez años el Plan Nacional de Desarrollo Educativo, y que este tendrá carácter indicativo, será evaluado, revisado permanentemente y considerado en los planes nacionales y territoriales de desarrollo. La pregunta tiene tres datos para verificar: quién lo prepara, cada cuánto y qué carácter tiene. La opción B acierta en los dos primeros, pero falla en el tercero, y por eso es el distractor más cercano. En la CNSC, cuando dos opciones comparten varios datos, busque el detalle que las diferencia y compárelo con la norma.",
     U72, "Plan Decenal: lo prepara el MEN con las entidades territoriales, al menos cada diez años; carácter indicativo.",
     [(L115, T72, U72), (L115, T72b, U72)])

caso("C551", "Clases en el centro de reintegración",
     "La secretaría de educación asigna a un docente de Tecnología de Yopal algunas horas en un programa educativo para jóvenes y adultos en proceso de reincorporación a la sociedad. El docente siente que no tiene la preparación para orientar a esta población y quiere pedir apoyo para formarse. Un colega le dice que la formación para ese tipo de programas es un asunto personal y que el Estado no tiene ningún deber al respecto.")
item("caso", "Q677", "C551", "NOR-SERV", 2, "Deber del Estado de formar docentes para la rehabilitación social",
     "Con base en el artículo 70 de la Ley 115 de 1994, la afirmación del colega",
     [("A", "es correcta, porque la ley deja la formación de los docentes de estos programas a la decisión de cada educador.",
       "Es incorrecta. Es la idea del colega, pero el artículo 70 dice lo contrario: es deber del Estado apoyar y fomentar las instituciones, programas y experiencias dirigidos a formar docentes idóneos para la educación para la rehabilitación social."),
      ("B", "es correcta, porque estos programas los atienden solo entidades privadas sin ánimo de lucro, y no el Estado.",
       "Es incorrecta. Es una verdad a medias: el artículo 71 permite contratar con entidades privadas sin ánimo de lucro, pero eso no elimina el deber del Estado, que fomenta esta educación con sus presupuestos y apoya la formación de docentes."),
      ("C", "es incorrecta, porque el Estado debe apoyar y fomentar programas para formar docentes idóneos en esta educación.",
       "Es correcta. El artículo 70 dice que es deber del Estado apoyar y fomentar las instituciones, programas y experiencias dirigidos a formar docentes capacitados e idóneos para orientar la educación para la rehabilitación social.")],
     "C",
     "El artículo 70 de la Ley 115 de 1994, en cumplimiento de los artículos 13 y 68 de la Constitución, establece que es deber del Estado apoyar y fomentar las instituciones, programas y experiencias dirigidos a formar docentes capacitados e idóneos para orientar la educación para la rehabilitación social, y así garantizar la calidad del servicio para las personas que lo necesiten. Por eso la solicitud del docente tiene fundamento y la afirmación del colega es incorrecta. La opción B usa una idea del artículo 71 para llegar a una conclusión equivocada. En la CNSC, la formación docente para poblaciones con necesidades particulares es un deber del Estado, no solo una decisión individual.",
     U70, "Rehabilitación social: el Estado debe apoyar y fomentar la formación de docentes idóneos para esa educación.",
     [(L115, T70, U70)])

caso("C552", "Un PEI comprado",
     "El rector de una institución oficial de Yopal recibe la oferta de una empresa que vende un Proyecto Educativo Institucional «listo para usar», el mismo que han adquirido varios colegios de otras ciudades. Propone comprarlo para ahorrar tiempo, cambiar el nombre y el logo, y archivarlo hasta la próxima visita de la secretaría de educación. Los docentes de Tecnología y de Ciencias tienen dudas.")
item("caso", "Q678", "C552", "NOR-SERV", 2, "El PEI se elabora, se pone en práctica y responde al contexto",
     "Según el artículo 73 de la Ley 115 de 1994, la objeción más sólida a la propuesta del rector es que el PEI",
     [("A", "solo puede ser elaborado por la secretaría de educación, porque es ella la que lo aprueba en sus visitas.",
       "Es incorrecta. El artículo 73 asigna la tarea a cada establecimiento educativo, que debe elaborar y poner en práctica su propio PEI. Atribuírselo a la secretaría desconoce la autonomía y la responsabilidad del establecimiento sobre su proyecto."),
      ("B", "debe elaborarlo y ponerlo en práctica cada establecimiento, y responder a las necesidades de la comunidad local.",
       "Es correcta. El artículo 73 dice que cada establecimiento debe elaborar y poner en práctica su PEI, y el parágrafo exige que responda a las situaciones y necesidades de los educandos y de la comunidad local, la región y el país."),
      ("C", "debe ser revisado por un abogado, porque un documento comprado podría violar los derechos de autor de la empresa.",
       "Es incorrecta. La preocupación legal puede existir, pero no es la objeción que plantea la Ley 115. El problema de fondo es que un PEI ajeno y archivado no se elabora ni se pone en práctica en el establecimiento, ni responde a su contexto.")],
     "B",
     "El artículo 73 de la Ley 115 de 1994 dice que, con el fin de lograr la formación integral del educando, cada establecimiento educativo deberá elaborar y poner en práctica un Proyecto Educativo Institucional. Su parágrafo agrega que el PEI debe responder a situaciones y necesidades de los educandos, de la comunidad local, de la región y del país, y ser concreto, factible y evaluable. La propuesta del rector falla en todo: el documento no lo elabora la institución, no responde al contexto de Yopal y se archiva en lugar de ponerse en práctica. En la CNSC, el PEI es un proyecto vivo y propio de cada establecimiento, no un trámite documental.",
     U73, "PEI: lo elabora y lo pone en práctica cada establecimiento; responde a su comunidad; concreto, factible y evaluable.",
     [(L115, T73, U73), (L115, T73p, U73)])

# ---------------- DIS ----------------
U_G30_1011N = "Guía 30 MEN, desempeños de 10.° a 11.°, Naturaleza y evolución de la tecnología"
U_G30_1011A = "Guía 30 MEN, desempeños de 10.° a 11.°, Apropiación y uso de la tecnología"
U_G30_67S = "Guía 30 MEN, desempeños de 6.° a 7.°, Solución de problemas con tecnología"
U_G30_67T = "Guía 30 MEN, desempeños de 6.° a 7.°, Tecnología y sociedad"
T_INNOV = "Describo cómo los procesos de innovación, investigación, desarrollo y experimentación guiados por objetivos, producen avances tecnológicos."
T_ADAPTO = "Adapto soluciones tecnológicas a nuevos contextos y problemas."
T_DERECH = "Reconozco y divulgo los derechos de las comunidades para acceder a bienes y servicios ( como por ejemplo, los recursos energéticos e hídricos)."
T_MANT = "Diseño y aplico planes sistemáticos de mantenimiento de artefactos tecnológicos utilizados en la vida cotidiana."
T_EST_A1011 = "Tengo en cuenta principios de funcionamiento y criterios de selección, para la utilización eficiente y segura de artefactos, productos, servicios, procesos y sistemas tecnológicos de mi entorno."

caso("C553", "El molino de arroz",
     "En 11.° de una institución oficial de Yopal, la docente de Tecnología visita con sus estudiantes un molino de arroz de la región. El ingeniero de la planta les cuenta que durante varios años ensayaron distintas velocidades y ajustes en las máquinas descascaradoras con un objetivo concreto: reducir el porcentaje de granos partidos. La docente quiere que la actividad posterior a la visita responda a la Guía 30.")
item("caso", "Q679", "C553", "DIS-INNOV", 2, "Describir cómo la innovación y la experimentación producen avances",
     "La actividad más coherente con el desempeño de 10.° y 11.° de la Guía 30 sobre innovación y experimentación es",
     [("A", "que elaboren una línea de tiempo con las fechas y los nombres de los inventores de las máquinas del molino.",
       "Es incorrecta. Una línea de tiempo ubica hechos históricos, pero no describe cómo la experimentación guiada por un objetivo produjo el avance. Sería más útil para un desempeño sobre la evolución histórica de la tecnología."),
      ("B", "que construyan una réplica a escala de la máquina descascaradora, con materiales reciclados del colegio.",
       "Es incorrecta. Construir una réplica desarrolla habilidades de modelado y uso de herramientas, pero no explica el proceso de ensayos que produjo la mejora. El desempeño pide describir cómo la experimentación guiada por objetivos genera avances."),
      ("C", "que describan cómo los ensayos guiados por el objetivo de reducir granos partidos mejoraron las máquinas.",
       "Es correcta. Describir cómo los ensayos, guiados por el objetivo de reducir los granos partidos, llevaron a mejorar las máquinas es exactamente describir cómo la experimentación guiada por objetivos produce avances tecnológicos.")],
     "C",
     "Entre los desempeños de 10.° y 11.° del componente Naturaleza y evolución de la tecnología, la Guía 30 incluye: «Describo cómo los procesos de innovación, investigación, desarrollo y experimentación guiados por objetivos, producen avances tecnológicos». El caso ofrece el ejemplo perfecto: en el molino ensayaron velocidades y ajustes con un objetivo concreto, reducir los granos partidos, y así mejoraron las máquinas. La opción C pide describir ese proceso. La A se queda en datos históricos y la B en la construcción de un modelo. En la CNSC, busque la actividad cuyo verbo y cuyo objeto coinciden con los del desempeño citado.",
     U_G30_1011N, "Innovación: describir cómo la experimentación guiada por un objetivo produce el avance tecnológico.",
     [(G30, T_INNOV, U_G30_1011N)])

caso("C554", "Vacaciones sin riego",
     "Los estudiantes de 7.° de una institución de Yopal construyeron el semestre pasado un sistema de riego por goteo con botellas plásticas para la huerta escolar. Ahora el problema es otro: las matas del salón se secan durante las vacaciones de mitad de año, cuando nadie puede regarlas durante tres semanas. El docente de Tecnología quiere aprovechar lo aprendido.")
item("caso", "Q680", "C554", "DIS-DISENO", 3, "Adaptar soluciones tecnológicas a nuevos contextos",
     "La propuesta más coherente con el desempeño de 6.° y 7.° de la Guía 30 sobre adaptar soluciones es",
     [("A", "instalar en las matas del salón el mismo sistema de la huerta, con el mismo número de botellas y goteros.",
       "Es incorrecta. Reutilizar la solución es un buen punto de partida, pero instalarla igual no la adapta al nuevo contexto. Las matas del salón y un periodo de tres semanas plantean condiciones distintas a las de la huerta."),
      ("B", "diseñar desde cero un sistema electrónico con sensores de humedad, sin tener en cuenta lo hecho en la huerta.",
       "Es incorrecta. Diseñar una solución nueva es valioso, pero no es lo que pide el desempeño. Al descartar el riego por goteo, el grupo deja de adaptar una solución conocida, que es la habilidad específica que se quiere desarrollar."),
      ("C", "ajustar el goteo con botellas al tamaño de las matas y a las tres semanas, y probarlo antes de salir.",
       "Es correcta. Ajustar la solución conocida a las nuevas condiciones, el tamaño de las matas y la duración de las vacaciones, y probarla, es adaptar una solución tecnológica a un nuevo contexto y problema, como dice la Guía 30.")],
     "C",
     "Entre los desempeños de 6.° y 7.° del componente Solución de problemas con tecnología, la Guía 30 incluye: «Adapto soluciones tecnológicas a nuevos contextos y problemas». Adaptar implica dos cosas a la vez: partir de una solución conocida y modificarla según las condiciones del nuevo problema. La opción A conserva la solución pero no la modifica, y la B modifica tanto que abandona la solución conocida. Solo la C cumple ambas condiciones, porque ajusta el goteo al nuevo contexto y lo prueba. En la CNSC, cuando dos opciones parecen buenas, revise si cumplen el verbo exacto del desempeño, en este caso «adapto».",
     U_G30_67S, "Adaptar: partir de una solución conocida y ajustarla a las condiciones del nuevo problema.",
     [(G30, T_ADAPTO, U_G30_67S)])

caso("C555", "La vereda sin acueducto",
     "En una vereda de Yopal, las familias de los estudiantes de 6.° no tienen acueducto y compran agua a carrotanques, mientras que en el casco urbano el servicio llega a las casas. La docente de Tecnología quiere planear una actividad desde el componente Tecnología y sociedad que responda a esta situación de la comunidad.")
item("caso", "Q681", "C555", "DIS-CTS", 2, "Reconocer y divulgar el derecho de las comunidades a acceder a servicios",
     "La actividad más coherente con el desempeño de 6.° y 7.° de la Guía 30 sobre los derechos de las comunidades es",
     [("A", "que construyan un filtro de agua con arena y carbón para mejorar el agua que compran a los carrotanques.",
       "Es incorrecta. Construir un filtro es una actividad valiosa de solución de problemas con tecnología, pero no trabaja el desempeño citado, que pide reconocer y divulgar los derechos de las comunidades a acceder a servicios como el agua."),
      ("B", "que indaguen sobre el derecho de su comunidad al acceso al agua y lo divulguen en una cartilla para la vereda.",
       "Es correcta. Indagar sobre el derecho de la comunidad al agua y divulgarlo en una cartilla corresponde al desempeño de la Guía 30 que pide reconocer y divulgar los derechos de las comunidades para acceder a bienes y servicios, como los recursos hídricos."),
      ("C", "que calculen el consumo de agua de cada familia y lo comparen con el costo total de los viajes de los carrotanques.",
       "Es incorrecta. Calcular consumos y costos integra bien las matemáticas y sirve para tomar decisiones, pero no lleva a reconocer ni a divulgar el derecho de la comunidad a acceder al servicio, que es lo que pide el desempeño citado.")],
     "B",
     "Entre los desempeños de 6.° y 7.° del componente Tecnología y sociedad, la Guía 30 incluye: «Reconozco y divulgo los derechos de las comunidades para acceder a bienes y servicios (como por ejemplo, los recursos energéticos e hídricos)». El desempeño tiene dos verbos: reconocer y divulgar. La opción B cumple ambos, porque los estudiantes indagan sobre el derecho al agua y lo dan a conocer en la vereda. Las opciones A y C son buenas actividades de Tecnología, pero responden a otros desempeños: la A a la solución de problemas y la C al análisis de costos. En la CNSC, identifique el componente y los verbos del desempeño antes de elegir la actividad.",
     U_G30_67T, "Tecnología y sociedad: reconocer y divulgar el derecho de las comunidades a acceder a bienes y servicios.",
     [(G30, T_DERECH, U_G30_67T)])

caso("C556", "El plan de mantenimiento de la sala",
     "Los estudiantes de 10.° de una institución oficial de Yopal elaboran, con la docente de Tecnología, un plan de mantenimiento para los computadores y las impresoras de la sala de informática: definen tareas de limpieza y revisión, establecen una frecuencia para cada una, llevan un registro y lo aplican durante todo el año escolar.")
item("caso", "Q682", "C556", "DIS-COMP", 2, "Ubicar un desempeño en su componente y grupo de grados",
     "Según la Guía 30, esta actividad desarrolla principalmente el componente",
     [("A", "Solución de problemas con tecnología, porque los estudiantes detectan fallas y proponen cómo repararlas.",
       "Es incorrecta. Detectar fallas y proponer reparaciones sí pertenece a Solución de problemas con tecnología, pero el caso no describe eso: describe diseñar y aplicar un plan sistemático de mantenimiento, que la Guía 30 ubica en Apropiación y uso."),
      ("B", "Apropiación y uso de la tecnología, porque diseñan y aplican un plan de mantenimiento de los equipos.",
       "Es correcta. Para 10.° y 11.°, la Guía 30 ubica en Apropiación y uso de la tecnología el desempeño de diseñar y aplicar planes sistemáticos de mantenimiento de artefactos tecnológicos utilizados en la vida cotidiana."),
      ("C", "Tecnología y sociedad, porque los estudiantes cuidan los bienes públicos que la institución pone a su servicio.",
       "Es incorrecta. Cuidar los bienes públicos tiene una dimensión ética, que se relaciona con Tecnología y sociedad, pero la actividad se centra en diseñar y aplicar un plan de mantenimiento, que es un desempeño de Apropiación y uso de la tecnología.")],
     "B",
     "La Guía 30 organiza los desempeños de 10.° y 11.° en cuatro componentes. En Apropiación y uso de la tecnología, cuyo estándar habla de tener en cuenta principios de funcionamiento y criterios de selección para la utilización eficiente y segura de artefactos, incluye el desempeño «Diseño y aplico planes sistemáticos de mantenimiento de artefactos tecnológicos utilizados en la vida cotidiana». El caso describe justamente eso: definir tareas, frecuencias y registros, y aplicarlos todo el año. Las opciones A y C nombran componentes reales con argumentos plausibles, pero no corresponden a la actividad. En la CNSC, ubique primero la acción principal del caso y luego el componente donde la Guía 30 la sitúa.",
     U_G30_1011A, "Mantenimiento planificado de artefactos: componente Apropiación y uso de la tecnología (10.° y 11.°).",
     [(G30, T_MANT, U_G30_1011A), (G30, T_EST_A1011, U_G30_1011A)])

lote = {"id": "2026-12-14", "fecha": "2026-12-14", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-14.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
