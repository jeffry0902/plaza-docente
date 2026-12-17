"""Lote 2026-12-17 (lecturas L175, L176, L177, L178; ficha F60 sobre L178; DIS-DIDAC, DIS-COMP, DIS-SEG, NOR-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"; L1620 = "ley_1620_2013"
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


# ---------------- L175 · Ley 115 de 1994, arts. 83 a 86 ----------------
U84 = "Ley 115 de 1994, art. 84"; U85 = "Ley 115 de 1994, art. 85"; U86 = "Ley 115 de 1994, art. 86"
T84a = "En todas las instituciones educativas se llevará a cabo al finalizar cada año lectivo una evaluación de todo el personal docente y administrativo, de sus recursos pedagógicos y de su infraestructura física para propiciar el mejoramiento de la calidad educativa que se imparte."
T84b = "Dicha evaluación será realizada por el Consejo Directivo de la institución, siguiendo criterios y objetivos preestablecidos por el Ministerio de Educación Nacional."
T84c = "las que obtengan resultados negativos, deberán formular un plan remedial, asesorado y supervisado por la Secretaría de Educación, o el organismo que haga sus veces, con prioridad en la asignación de recursos financieros del municipio para su ejecución, si fuere el caso."
T85a = "El servicio público educativo se prestará en las instituciones educativas en una sola jornada diurna. Cuando las necesidades del servicio educativo lo requieran, podrán ofrecer dos jornadas escolares, una diurna y otra nocturna, bajo la responsabilidad de una misma administración."
T85b = "La jornada escolar nocturna se destinará, preferentemente, a la educación de adultos"
T86a = "Los calendarios académicos tendrán la flexibilidad necesaria para adaptarse a las condiciones económicas regionales y a las tradiciones de las instituciones educativas."
T86b = "El calendario académico en la educación básica secundaria y media se organizará por períodos anuales de 40 semanas de duración mínima o semestrales de 20 semanas mínimo."

caso("C595", "¿Quién evalúa la institución?",
     "Termina el año lectivo en una institución oficial de Yopal. El rector anuncia que él mismo hará la evaluación anual de la institución revisando solo los resultados académicos de los estudiantes, porque el personal y la infraestructura «ya los revisa la secretaría». Una docente de Tecnología, miembro del consejo directivo, pregunta si ese procedimiento se ajusta a la Ley General de Educación.")
item("caso", "Q721", "C595", "NOR-SERV", 2, "Responsable, momento y objeto de la evaluación institucional anual",
     "Según el artículo 84 de la Ley 115 de 1994, la evaluación institucional anual debe",
     [("A", "hacerla el rector al terminar el año, con base en los resultados académicos y en criterios definidos por el propio colegio.",
       "Es incorrecta. Describe lo que propone el rector del caso. El artículo 84 asigna la evaluación al Consejo Directivo, no al rector, y ordena seguir criterios y objetivos preestablecidos por el Ministerio, no criterios propios de la institución."),
      ("B", "hacerla la secretaría de educación al terminar el año, revisando el personal docente y la infraestructura de cada sede.",
       "Es incorrecta. Es una verdad a medias: la secretaría asesora y supervisa el plan remedial cuando los resultados son negativos, pero el artículo 84 dice que la evaluación anual la realiza el Consejo Directivo de la propia institución."),
      ("C", "hacerla el consejo directivo al terminar el año, sobre el personal, los recursos pedagógicos y la infraestructura física.",
       "Es correcta. El artículo 84 ordena evaluar, al finalizar cada año lectivo, a todo el personal docente y administrativo, los recursos pedagógicos y la infraestructura física, y precisa que esa evaluación la realiza el Consejo Directivo con criterios del Ministerio.")],
     "C",
     "El artículo 84 de la Ley 115 de 1994 regula la evaluación institucional anual y responde tres preguntas. Cuándo: al finalizar cada año lectivo. Qué se evalúa: todo el personal docente y administrativo, los recursos pedagógicos y la infraestructura física. Quién la hace: el Consejo Directivo de la institución, siguiendo criterios y objetivos preestablecidos por el Ministerio de Educación Nacional. La propuesta del rector falla en el responsable y en el objeto, porque reduce la evaluación a los resultados académicos. En la CNSC, asocie la evaluación institucional con el Consejo Directivo, la instancia de participación de toda la comunidad educativa en el gobierno escolar.",
     U84, "Evaluación institucional anual: la hace el Consejo Directivo, al final del año, sobre personal, recursos e infraestructura.",
     [(L115, T84a, U84), (L115, T84b, U84)])

caso("C596", "Resultados negativos en la evaluación",
     "La evaluación institucional anual de una institución oficial de Yopal arroja resultados negativos: la sala de informática no funciona, faltan recursos pedagógicos y el clima laboral es tenso. En la reunión de cierre, un docente propone esperar al siguiente año para ver si mejora; otro sugiere pedir a la secretaría que sancione a los responsables. La coordinadora recuerda que la Ley General de Educación prevé una consecuencia concreta para este resultado.")
item("caso", "Q722", "C596", "NOR-SERV", 3, "Plan remedial ante resultados negativos de la evaluación institucional",
     "De acuerdo con el artículo 84 de la Ley 115 de 1994, lo que corresponde a la institución es",
     [("A", "formular un plan remedial asesorado y supervisado por la secretaría, con prioridad en recursos del municipio si hace falta.",
       "Es correcta. El artículo 84 dispone que las instituciones con resultados negativos deberán formular un plan remedial, asesorado y supervisado por la Secretaría de Educación, con prioridad en la asignación de recursos financieros del municipio para su ejecución, si fuere el caso."),
      ("B", "pedir a la secretaría que abra un proceso sancionatorio contra los directivos, porque los resultados negativos indican negligencia.",
       "Es incorrecta. Confunde dos normas. El artículo 80 prevé sanciones cuando las deficiencias se derivan de negligencia, pero el caso no la demuestra, y el artículo 84 ordena para los resultados negativos de la evaluación anual un plan remedial."),
      ("C", "repetir la evaluación institucional a mitad del año siguiente para confirmar si los resultados negativos se mantienen.",
       "Es incorrecta. Aplazar la respuesta no cumple la norma. El artículo 84 no pide confirmar los resultados con una nueva evaluación; ordena formular un plan remedial, con asesoría y supervisión de la Secretaría de Educación, para mejorar la calidad.")],
     "A",
     "El artículo 84 de la Ley 115 de 1994 fija las consecuencias de la evaluación institucional anual. Las instituciones en el rango de excelencia reciben estímulos especiales de la Nación; las que obtienen resultados negativos deben formular un plan remedial, asesorado y supervisado por la Secretaría de Educación o el organismo que haga sus veces, con prioridad en la asignación de recursos financieros del municipio para ejecutarlo, si fuere el caso. La lógica es de mejoramiento, no de castigo. El distractor de la sanción toma la idea del artículo 80, que exige negligencia demostrada. En la CNSC, ante resultados negativos de la evaluación institucional, la respuesta es un plan de mejora acompañado.",
     U84, "Evaluación institucional negativa = plan remedial asesorado y supervisado por la secretaría.",
     [(L115, T84c, U84)])

caso("C597", "La jornada para los adultos",
     "En una institución oficial de Yopal, muchos padres de familia no terminaron el bachillerato y piden estudiar en la misma institución. El rector propone abrir una segunda jornada. Un docente sugiere que sea en la tarde para los niños que no alcanzan cupo en la mañana; otro, que sea nocturna para atender a los adultos del barrio. El consejo directivo revisa lo que dice la Ley General de Educación sobre las jornadas.")
item("caso", "Q723", "C597", "NOR-SERV", 2, "Jornada única diurna y destinación preferente de la jornada nocturna",
     "Según el artículo 85 de la Ley 115 de 1994, la decisión que se ajusta a la norma es",
     [("A", "abrir una jornada de la tarde para los niños sin cupo, porque la ley permite dos jornadas diurnas en cada institución.",
       "Es incorrecta. Atribuye a la ley algo que no dice. El artículo 85 establece una sola jornada diurna y, cuando las necesidades lo requieran, permite dos jornadas: una diurna y otra nocturna, no dos jornadas diurnas."),
      ("B", "abrir una jornada nocturna para los adultos, bajo la misma administración, si las necesidades del servicio lo requieren.",
       "Es correcta. El artículo 85 permite ofrecer dos jornadas, una diurna y otra nocturna, bajo una misma administración cuando las necesidades del servicio lo requieran, y señala que la nocturna se destinará preferentemente a la educación de adultos."),
      ("C", "abrir una jornada nocturna para los adultos con una administración distinta, porque es un servicio educativo diferente.",
       "Es incorrecta. Acierta en la jornada nocturna, pero no en la administración. El artículo 85 dispone que las dos jornadas funcionan bajo la responsabilidad de una misma administración, de modo que no se crea una administración aparte para los adultos.")],
     "B",
     "El artículo 85 de la Ley 115 de 1994 establece que el servicio educativo se presta en una sola jornada diurna. Cuando las necesidades del servicio lo requieran, la institución puede ofrecer dos jornadas escolares, una diurna y otra nocturna, bajo la responsabilidad de una misma administración, y la jornada nocturna se destina preferentemente a la educación de adultos. La propuesta de atender a los padres en la noche encaja con la norma, siempre bajo la misma administración. La jornada de la tarde para niños no corresponde a lo que prevé este artículo. En la CNSC, lea con cuidado las condiciones de la norma: tipo de jornada, población y administración.",
     U85, "Una sola jornada diurna; si se necesita, una diurna y una nocturna (preferentemente adultos) con la misma administración.",
     [(L115, T85a, U85), (L115, T85b, U85)])

caso("C598", "El calendario del invierno llanero",
     "Una institución oficial con sedes rurales en Yopal propone ajustar su calendario de básica secundaria y media: iniciar clases después de la temporada de lluvias más fuerte, cuando las vías se cierran, y terminar antes de las fiestas tradicionales de la vereda. Con ese ajuste, el año escolar quedaría de 36 semanas. El consejo académico debe pronunciarse sobre la propuesta.")
item("caso", "Q724", "C598", "NOR-SERV", 3, "Flexibilidad del calendario y duración mínima del año escolar",
     "De acuerdo con el artículo 86 de la Ley 115 de 1994, el pronunciamiento correcto es que",
     [("A", "el calendario puede adaptarse a las condiciones de la región, pero el período anual debe durar mínimo 40 semanas.",
       "Es correcta. El artículo 86 da a los calendarios la flexibilidad necesaria para adaptarse a las condiciones económicas regionales y a las tradiciones, y fija para secundaria y media períodos anuales de 40 semanas de duración mínima o semestrales de 20 semanas mínimo."),
      ("B", "el calendario puede adaptarse a las condiciones de la región y su duración se ajusta a las semanas que esas condiciones permitan.",
       "Es incorrecta. Toma la flexibilidad del artículo 86 y olvida su límite. La adaptación a las condiciones regionales no autoriza reducir el año: para secundaria y media la ley exige períodos anuales de 40 semanas mínimo o semestrales de 20 semanas mínimo."),
      ("C", "el calendario no puede modificarse, porque la fecha de inicio y de cierre del año escolar es igual en todas las sedes del país.",
       "Es incorrecta. Contradice la norma. El artículo 86 establece expresamente que los calendarios académicos tendrán la flexibilidad necesaria para adaptarse a las condiciones económicas regionales y a las tradiciones de las instituciones educativas.")],
     "A",
     "El artículo 86 de la Ley 115 de 1994 combina flexibilidad y mínimos. Por un lado, los calendarios académicos tienen la flexibilidad necesaria para adaptarse a las condiciones económicas regionales y a las tradiciones de las instituciones, lo que respalda la idea de ajustar el año a las lluvias y a las fiestas de la vereda. Por otro, en básica secundaria y media el calendario se organiza en períodos anuales de 40 semanas de duración mínima o semestrales de 20 semanas mínimo. La propuesta de 36 semanas incumple ese mínimo. El caso exige dos pasos: reconocer la flexibilidad y verificar el límite. En la CNSC, flexibilidad nunca significa reducir el tiempo mínimo fijado por la ley.",
     U86, "Calendario flexible según la región, pero secundaria y media: mínimo 40 semanas al año (o 20 por semestre).",
     [(L115, T86a, U86), (L115, T86b, U86)])

# ---------------- L176 · Decreto 1278 de 2002, arts. 58 a 63 ----------------
U59 = "Decreto 1278 de 2002, art. 59"; U61 = "Decreto 1278 de 2002, art. 61"; U62 = "Decreto 1278 de 2002, art. 62"
T59a = "Los docentes y directivos docentes estatales tienen derecho a licencia no remunerada hasta por tres (3) meses por cada año calendario, en forma continua o discontinua, según lo solicite el interesado. Esta licencia no es revocable ni prorrogable por quien la concede, pero es renunciable por el beneficiario."
T59b = "Durante el término de la licencia no se podrá desempeñar otro cargo público retribuido, y el tiempo de servicio no se contabiliza para ningún efecto."
T61a = "disfrutarán de vacaciones colectivas por espacio de siete (7) semanas en el año, las cuales serán distribuidas así: cuatro (4) semanas al finalizar el año escolar; dos (2) semanas durante el receso escolar de mitad de año y una (1) en semana santa."
T61b = "Cuando las vacaciones sean interrumpidas por licencia de maternidad o licencia por enfermedad, podrán ser reanudadas por el tiempo que falte para completar su disfrute y en la fecha que señale el nominador para tal fin."
T62a = "El tiempo de la suspensión no se contabiliza para ningún efecto y se pierde el derecho a la remuneración durante dicho tiempo, a menos que el proceso termine por cesación de procedimiento o por preclusión de la instrucción, o cuando sea absuelto o exonerado, en cuyo caso, el pago debe ser asumido por la entidad que impartió la orden de suspensión."
T62b = "La suspensión en el cargo genera vacancia temporal, y en consecuencia es procedente un nombramiento provisional o un encargo para la atención de las respectivas funciones."

caso("C599", "La licencia de tres meses",
     "Diana, docente de Tecnología nombrada en propiedad en Yopal y regida por el Decreto 1278, obtuvo una licencia no remunerada de tres meses para acompañar a su madre en un tratamiento médico en otra ciudad. Al mes, el tratamiento termina antes de lo previsto y Diana quiere volver a su cargo. Además, pregunta si ese mes de licencia le contará como tiempo de servicio para su ascenso en el escalafón.")
item("caso", "Q725", "C599", "NOR-ESTATUTO", 3, "Renuncia a la licencia no remunerada y efecto sobre el tiempo de servicio",
     "Según el artículo 59 del Decreto 1278 de 2002, la respuesta correcta para Diana es que",
     [("A", "debe cumplir los tres meses concedidos, porque la licencia no es revocable, y ese tiempo no le cuenta para ningún efecto.",
       "Es incorrecta. Acierta en el efecto sobre el tiempo de servicio, pero confunde los conceptos. Que la licencia no sea revocable limita a quien la concede, no a la docente: el artículo 59 dice que la licencia es renunciable por el beneficiario."),
      ("B", "puede renunciar a la licencia y volver a su cargo, y el mes de licencia le cuenta como tiempo de servicio para el ascenso.",
       "Es incorrecta. Acierta en la renuncia, pero no en el tiempo. El artículo 59 establece que durante la licencia no remunerada el tiempo de servicio no se contabiliza para ningún efecto, de modo que ese mes no suma para el ascenso de Diana."),
      ("C", "puede renunciar a la licencia y volver a su cargo, pero el mes de licencia no le cuenta como tiempo de servicio para nada.",
       "Es correcta. El artículo 59 señala que la licencia no es revocable ni prorrogable por quien la concede, pero es renunciable por el beneficiario, y que durante su término el tiempo de servicio no se contabiliza para ningún efecto. Las dos respuestas quedan resueltas.")],
     "C",
     "El artículo 59 del Decreto 1278 de 2002 regula la licencia no remunerada: hasta tres meses por cada año calendario, continua o discontinua. Agrega tres reglas que el caso pone a prueba. Primera: la licencia no es revocable ni prorrogable por quien la concede, pero es renunciable por el beneficiario, así que Diana puede volver. Segunda: durante la licencia no se puede desempeñar otro cargo público retribuido. Tercera: el tiempo de servicio no se contabiliza para ningún efecto, por lo que el mes no le suma. La pregunta tiene dos partes y cada distractor acierta en una sola. En la CNSC, responda todas las preguntas del caso antes de elegir la opción.",
     U59, "Licencia no remunerada: renunciable por el docente, no revocable ni prorrogable por quien la concede, y su tiempo no cuenta.",
     [(D1278, T59a, U59), (D1278, T59b, U59)])

caso("C600", "Vacaciones interrumpidas",
     "Jorge, docente de Tecnología en una institución oficial de Yopal, regido por el Decreto 1278, inicia sus vacaciones colectivas de fin de año. A la segunda semana sufre un accidente y recibe una licencia por enfermedad de diez días. Cuando se recupera, quedan dos semanas para el regreso de los estudiantes y pregunta qué pasa con las vacaciones que no pudo disfrutar.")
item("caso", "Q726", "C600", "NOR-ESTATUTO", 2, "Reanudación de las vacaciones interrumpidas por licencia",
     "De acuerdo con el artículo 61 del Decreto 1278 de 2002, la respuesta correcta para Jorge es que",
     [("A", "las vacaciones se dan por disfrutadas, porque son colectivas y siguen corriendo aunque el docente esté incapacitado.",
       "Es incorrecta. Es lo contrario de lo que dice la norma. El artículo 61 prevé que, cuando las vacaciones se interrumpen por licencia por enfermedad, pueden reanudarse por el tiempo que falte para completar su disfrute."),
      ("B", "puede reanudar el tiempo de vacaciones que le falta, en la fecha que el nominador señale para ese propósito.",
       "Es correcta. El artículo 61 dispone que, cuando las vacaciones son interrumpidas por licencia de maternidad o por enfermedad, podrán reanudarse por el tiempo que falte para completar su disfrute y en la fecha que señale el nominador para tal fin."),
      ("C", "puede reanudar el tiempo de vacaciones que le falta, en la fecha que él escoja según su recuperación médica.",
       "Es incorrecta. Acierta en la reanudación, pero no en quién fija la fecha. El artículo 61 señala que las vacaciones se reanudan en la fecha que señale el nominador, no en la que escoja el docente según su conveniencia.")],
     "B",
     "El artículo 61 del Decreto 1278 de 2002 establece siete semanas de vacaciones colectivas al año: cuatro al finalizar el año escolar, dos en el receso de mitad de año y una en semana santa. Además, prevé una regla para las interrupciones: cuando las vacaciones se interrumpen por licencia de maternidad o licencia por enfermedad, podrán reanudarse por el tiempo que falte para completar su disfrute y en la fecha que señale el nominador para tal fin. Jorge conserva el tiempo que le falta, pero la fecha no la elige él. El distractor más cercano acierta en el derecho y falla en quién decide. En la CNSC, fíjese en quién tiene la competencia dentro de la norma.",
     U61, "Vacaciones interrumpidas por maternidad o enfermedad: se reanudan por el tiempo faltante, en la fecha que señale el nominador.",
     [(D1278, T61b, U61), (D1278, T61a, U61)])

caso("C601", "La suspensión que terminó en absolución",
     "Un docente de una institución oficial de Yopal, regido por el Decreto 1278, fue suspendido provisionalmente en el cargo por orden de la Procuraduría mientras se adelantaba una investigación disciplinaria. Cuatro meses después, el proceso terminó y el docente fue absuelto. Ahora pregunta si recibirá el salario de esos cuatro meses y quién debe pagarlo.")
item("caso", "Q727", "C601", "NOR-ESTATUTO", 3, "Efectos de la suspensión cuando el docente es absuelto",
     "Según el artículo 62 del Decreto 1278 de 2002, la respuesta correcta es que",
     [("A", "no recibe el salario de esos meses, porque el tiempo de la suspensión no se contabiliza para ningún efecto.",
       "Es incorrecta. Aplica la regla general y omite la excepción. El artículo 62 dice que se pierde la remuneración durante la suspensión, a menos que el docente sea absuelto o exonerado, que es justamente lo que ocurrió en este caso."),
      ("B", "recibe el salario de esos meses, y el pago debe asumirlo la secretaría de educación que lo tiene nombrado.",
       "Es incorrecta. Acierta en el derecho al pago, pero no en quién paga. El artículo 62 establece que, cuando el docente es absuelto o exonerado, el pago debe ser asumido por la entidad que impartió la orden de suspensión."),
      ("C", "recibe el salario de esos meses, y el pago debe asumirlo la entidad que impartió la orden de suspensión.",
       "Es correcta. El artículo 62 señala que en la suspensión se pierde la remuneración, a menos que el proceso termine en absolución o exoneración, en cuyo caso el pago debe ser asumido por la entidad que impartió la orden de suspensión, aquí la Procuraduría.")],
     "C",
     "El artículo 62 del Decreto 1278 de 2002 establece que la suspensión en el cargo puede proceder como medida provisional ordenada por autoridad judicial, por la Procuraduría o por control interno disciplinario, o como sanción. La regla general es que el tiempo de suspensión no se contabiliza y se pierde la remuneración. La excepción: si el proceso termina por cesación de procedimiento, por preclusión de la instrucción, o el docente es absuelto o exonerado, el pago debe ser asumido por la entidad que impartió la orden de suspensión. El docente fue absuelto: recibe el salario y lo paga quien ordenó la suspensión. En la CNSC, después de la regla general, busque siempre la excepción.",
     U62, "Suspensión: se pierde el salario, salvo absolución o exoneración; entonces paga la entidad que ordenó suspender.",
     [(D1278, T62a, U62)])

caso("C602", "El aula sin docente",
     "El docente de Tecnología de 9.° y 10.° de una institución oficial de Yopal, regido por el Decreto 1278, fue suspendido en el cargo como sanción disciplinaria. El rector debe garantizar que los estudiantes no se queden sin clase mientras dura la suspensión y consulta a la secretaría de educación cómo se atienden esas funciones.")
item("caso", "Q728", "C602", "NOR-ESTATUTO", 2, "Vacancia temporal generada por la suspensión en el cargo",
     "De acuerdo con el artículo 62 del Decreto 1278 de 2002, la manera de atender las funciones del docente suspendido es",
     [("A", "repartir sus horas entre los demás docentes de la sede, porque la suspensión no genera ninguna vacancia del cargo.",
       "Es incorrecta. Parte de una premisa falsa. El artículo 62 dice expresamente que la suspensión en el cargo genera vacancia temporal, y por eso permite cubrir las funciones con un nombramiento provisional o un encargo."),
      ("B", "mediante un nombramiento provisional o un encargo, porque la suspensión en el cargo genera una vacancia temporal.",
       "Es correcta. El artículo 62 establece que la suspensión en el cargo genera vacancia temporal y que, en consecuencia, es procedente un nombramiento provisional o un encargo para la atención de las respectivas funciones del docente suspendido."),
      ("C", "mediante un concurso de méritos para proveer el cargo, porque la suspensión en el cargo genera una vacancia definitiva.",
       "Es incorrecta. Confunde la vacancia temporal con la definitiva. El concurso provee cargos vacantes de manera definitiva; la suspensión solo genera vacancia temporal, que se atiende con nombramiento provisional o encargo mientras dura.")],
     "B",
     "El artículo 62 del Decreto 1278 de 2002 regula la suspensión en el cargo y su efecto administrativo: la suspensión genera vacancia temporal y, en consecuencia, es procedente un nombramiento provisional o un encargo para la atención de las respectivas funciones. Esto protege el derecho de los estudiantes a recibir clase sin que el cargo se pierda para el docente suspendido, pues la vacancia no es definitiva. Repartir las horas desconoce que la norma prevé un mecanismo propio, y el concurso corresponde a vacantes definitivas. En la CNSC, distinga siempre vacancia temporal (provisional o encargo) de vacancia definitiva (concurso de méritos).",
     U62, "Suspensión = vacancia temporal = nombramiento provisional o encargo.",
     [(D1278, T62b, U62)])

# ---------------- L177 · Ley 1098 de 2006, arts. 48 a 52 ----------------
U49 = "Ley 1098 de 2006, art. 49"; U48 = "Ley 1098 de 2006, art. 48"; U50 = "Ley 1098 de 2006, art. 50"
U51 = "Ley 1098 de 2006, art. 51"; U52 = "Ley 1098 de 2006, art. 52"
T48 = "ceder espacios de su programación para transmitir mensajes de garantía y restablecimiento de derechos que para tal fin determine el Instituto Colombiano de Bienestar Familiar"
T49 = "Así mismo, la Comisión Nacional de Televisión garantizará que en la difusión de programas y materiales emitidos en la franja infantil no se presentaran escenas o mensajes violentos o que hagan apología a la violencia."
T49b = "La Comisión Nacional de Televisión o quien haga sus veces garantizará el interés superior de la niñez y la familia, la preservación y ampliación de las franjas infantiles y juveniles"
T50 = "Se entiende por restablecimiento de los derechos de los niños, las niñas y los adolescentes, la restauración de su dignidad e integridad como sujetos y de la capacidad para hacer un ejercicio efectivo de los derechos que les han sido vulnerados."
T51 = "es responsabilidad del Estado en su conjunto a través de las autoridades públicas, quienes tienen la obligación de informar, oficiar o conducir ante la policía, las defensorías de familia, las comisarías de familia o en su defecto, los inspectores de policía o las personerías municipales o distritales, a todos los niños, las niñas o los adolescentes que se encuentren en condiciones de riesgo o vulnerabilidad."
T52 = "En todos los casos, la autoridad competente deberá, de manera inmediata, verificar el estado de cumplimiento de cada uno de los derechos de los niños, las niñas y los adolescentes"
T52_7 = "7. La vinculación al sistema educativo."

caso("C603", "Solo en casa desde hace semanas",
     "La rectora de una institución oficial de Yopal se entera, por la docente de Tecnología, de que Andrés, estudiante de 11 años de 5.°, vive solo desde hace tres semanas: su madre viajó a trabajar a otra ciudad y lo dejó al cuidado de una vecina que ya no lo atiende. El niño llega sin comer y sin uniforme. En el comité de convivencia algunos proponen esperar a que la madre regrese para hablar con ella.")
item("caso", "Q729", "C603", "NOR-DERECHOS", 2, "Obligación de las autoridades públicas de informar o conducir ante la autoridad competente",
     "Según el artículo 51 de la Ley 1098 de 2006, lo que corresponde a la rectora, como autoridad pública, es",
     [("A", "esperar el regreso de la madre para citarla y acordar con ella un compromiso de cuidado del niño en la institución.",
       "Es incorrecta. Es la propuesta del comité del caso. Esperar mantiene al niño en riesgo; el artículo 51 obliga a las autoridades públicas a informar, oficiar o conducir ante las autoridades competentes a los niños en condiciones de riesgo o vulnerabilidad."),
      ("B", "informar u oficiar a la defensoría o la comisaría de familia, o en su defecto a la policía, sobre la situación de riesgo del niño.",
       "Es correcta. El artículo 51 establece que el restablecimiento es responsabilidad del Estado a través de las autoridades públicas, que deben informar, oficiar o conducir ante la policía, las defensorías o comisarías de familia, o en su defecto, a inspectores o personerías."),
      ("C", "asignar a la docente de Tecnología el seguimiento diario del niño y registrar en el observador su situación familiar.",
       "Es incorrecta. El seguimiento escolar es útil, pero no sustituye la obligación legal. El artículo 51 no deja el caso en manos de la institución: ordena informar, oficiar o conducir al niño ante la autoridad competente para restablecer sus derechos.")],
     "B",
     "El artículo 51 de la Ley 1098 de 2006 dispone que el restablecimiento de los derechos de niños, niñas y adolescentes es responsabilidad del Estado en su conjunto a través de las autoridades públicas, quienes tienen la obligación de informar, oficiar o conducir ante la policía, las defensorías de familia, las comisarías de familia o, en su defecto, los inspectores de policía o las personerías, a todos los niños en condiciones de riesgo o vulnerabilidad. Andrés vive solo, sin alimentación ni cuidado: está en riesgo. Esperar o resolverlo solo dentro de la escuela deja sus derechos sin restablecer. En la CNSC, un niño en riesgo se informa de inmediato a la autoridad competente.",
     U51, "Niño en riesgo: las autoridades públicas informan, ofician o conducen ante defensoría, comisaría o policía.",
     [(L1098, T51, U51)])

caso("C604", "El oficio de la comisaría",
     "La secretaría de una institución oficial de Yopal recibe un oficio de la comisaría de familia que pide, con urgencia, certificar si una estudiante de 8.° está matriculada y asiste a clases. La comisaría inició un proceso de restablecimiento de derechos de la niña. Un docente opina que la institución no debería responder porque la comisaría solo se ocupa de la situación familiar.")
item("caso", "Q730", "C604", "NOR-DERECHOS", 2, "Verificación inmediata de la garantía de derechos, incluida la vinculación educativa",
     "De acuerdo con el artículo 52 de la Ley 1098 de 2006, la solicitud de la comisaría se explica porque",
     [("A", "la autoridad competente debe verificar de inmediato el estado de cada derecho, incluida la vinculación al sistema educativo.",
       "Es correcta. El artículo 52 ordena a la autoridad competente verificar de manera inmediata el estado de cumplimiento de cada uno de los derechos del niño, y su numeral 7 incluye expresamente la vinculación al sistema educativo."),
      ("B", "la autoridad competente debe evaluar el desempeño académico de la niña para definir si la institución vulneró sus derechos.",
       "Es incorrecta. Cambia el objeto de la verificación. El artículo 52 no pide evaluar el desempeño académico ni investigar a la institución; pide verificar el estado de cumplimiento de los derechos, entre ellos la vinculación al sistema educativo."),
      ("C", "la autoridad competente debe verificar solo la situación familiar y pide el certificado como un trámite opcional del proceso.",
       "Es incorrecta. Es el error del docente del caso. El artículo 52 obliga a verificar cada uno de los derechos, como salud, nutrición, registro civil, familia, seguridad social y vinculación al sistema educativo, no solo el entorno familiar.")],
     "A",
     "El artículo 52 de la Ley 1098 de 2006 ordena que, en todos los casos, la autoridad competente verifique de manera inmediata el estado de cumplimiento de cada uno de los derechos de los niños, niñas y adolescentes. La lista incluye el estado de salud física y psicológica, la nutrición y vacunación, el registro civil, la ubicación de la familia de origen, el estudio del entorno familiar, la vinculación al sistema de salud y seguridad social y, en el numeral 7, la vinculación al sistema educativo. Por eso la comisaría necesita el certificado de la institución. En la CNSC, recuerde que la escuela colabora con las autoridades del restablecimiento, porque la educación es uno de los derechos que deben verificarse.",
     U52, "En el restablecimiento se verifican todos los derechos, también la vinculación al sistema educativo.",
     [(L1098, T52, U52), (L1098, T52_7, U52)])

caso("C605", "¿Qué significa restablecer?",
     "En una jornada pedagógica de una institución oficial de Yopal, los docentes analizan el caso de un estudiante de 10.° que fue sometido a trabajo forzado y ya cuenta con una medida de protección. Un docente afirma que «restablecer los derechos» significa castigar a los responsables; otra dice que significa devolver al estudiante a su casa lo antes posible; una tercera recuerda que el Código de la Infancia y la Adolescencia trae una definición expresa.")
item("caso", "Q731", "C605", "NOR-DERECHOS", 2, "Concepto de restablecimiento de los derechos",
     "Según el artículo 50 de la Ley 1098 de 2006, restablecer los derechos del estudiante significa",
     [("A", "sancionar a las personas que vulneraron sus derechos, para que la situación de vulneración no vuelva a repetirse.",
       "Es incorrecta. Confunde el restablecimiento con la responsabilidad de quien vulnera. Sancionar puede ocurrir en otros procesos, pero el artículo 50 define el restablecimiento por lo que se le restaura al niño, no por lo que se impone al agresor."),
      ("B", "reintegrarlo a su hogar de origen lo antes posible, para que retome la vida que tenía antes de la vulneración.",
       "Es incorrecta. Reduce el concepto a una sola medida que no siempre protege al niño. El artículo 50 no habla de regresar al hogar, sino de restaurar su dignidad e integridad y su capacidad para ejercer efectivamente sus derechos."),
      ("C", "restaurar su dignidad e integridad como sujeto y su capacidad para ejercer efectivamente los derechos vulnerados.",
       "Es correcta. El artículo 50 define el restablecimiento de los derechos como la restauración de la dignidad e integridad de los niños como sujetos y de la capacidad para hacer un ejercicio efectivo de los derechos que les han sido vulnerados.")],
     "C",
     "El artículo 50 de la Ley 1098 de 2006 define el restablecimiento de los derechos de los niños, las niñas y los adolescentes como la restauración de su dignidad e integridad como sujetos y de la capacidad para hacer un ejercicio efectivo de los derechos que les han sido vulnerados. El foco está en el niño como sujeto de derechos, no en el castigo al responsable ni en una medida automática como volver al hogar, que podría ser precisamente el lugar de la vulneración. Para la escuela, esto significa acompañar al estudiante para que recupere el ejercicio pleno de sus derechos, incluido el de educarse. En la CNSC, centre la respuesta en el niño y sus derechos.",
     U50, "Restablecer = restaurar dignidad e integridad del niño y su capacidad de ejercer los derechos vulnerados.",
     [(L1098, T50, U50)])

caso("C606", "Violencia en la franja infantil",
     "En un proyecto de lectura crítica de medios, los estudiantes de 7.° analizan con la docente de Tecnología una serie animada que un canal de televisión abierta transmite a las cuatro de la tarde, en franja infantil. Encuentran escenas de violencia extrema presentadas como algo divertido. Un estudiante dice que el ICBF es quien debe garantizar que eso no ocurra, porque «el ICBF decide qué mensajes pasan en televisión».")
item("caso", "Q732", "C606", "NOR-DERECHOS", 3, "Garantía de contenidos sin violencia en la franja infantil",
     "De acuerdo con los artículos 48 y 49 de la Ley 1098 de 2006, la conclusión correcta del análisis es que",
     [("A", "el ICBF debe garantizar que la franja infantil no tenga escenas violentas, porque determina los mensajes de garantía de derechos.",
       "Es incorrecta. Es el error del estudiante. El artículo 48 le asigna al ICBF determinar los mensajes de garantía y restablecimiento que los concesionarios deben transmitir, pero no le asigna la garantía sobre los contenidos de la franja infantil."),
      ("B", "la Comisión Nacional de Televisión, o quien haga sus veces, debe garantizar que la franja infantil no tenga escenas violentas.",
       "Es correcta. El artículo 49 dispone que la Comisión Nacional de Televisión o quien haga sus veces garantizará que en la difusión de programas emitidos en la franja infantil no se presenten escenas o mensajes violentos o que hagan apología a la violencia."),
      ("C", "la familia de cada niño debe garantizar que la franja infantil no tenga escenas violentas, controlando lo que sus hijos ven.",
       "Es incorrecta. El acompañamiento familiar es valioso, pero no es lo que regula el artículo 49. La norma asigna a la Comisión Nacional de Televisión, o a quien haga sus veces, el deber de garantizar que la franja infantil no presente escenas violentas.")],
     "B",
     "Los artículos 48 y 49 de la Ley 1098 de 2006 reparten funciones distintas. El artículo 48 obliga a los concesionarios de radio y televisión a ceder espacios de su programación para transmitir mensajes de garantía y restablecimiento de derechos que determine el ICBF. El artículo 49, en cambio, asigna a la Comisión Nacional de Televisión o quien haga sus veces garantizar el interés superior de la niñez, preservar las franjas infantiles y juveniles, y asegurar que en la franja infantil no se presenten escenas o mensajes violentos o que hagan apología a la violencia. El caso exige distinguir las dos funciones. En la CNSC, identifique qué entidad tiene asignada cada responsabilidad.",
     U49, "Franja infantil sin violencia: la garantiza la Comisión Nacional de Televisión o quien haga sus veces; el ICBF define mensajes de derechos.",
     [(L1098, T49, U49), (L1098, T49b, U49), (L1098, T48, U48)])

# ---------------- L178 · Ley 115 de 1994, arts. 87 a 93 (ficha F60) ----------------
U87 = "Ley 115 de 1994, art. 87"; U91 = "Ley 115 de 1994, art. 91"; U92 = "Ley 115 de 1994, art. 92"; U93 = "Ley 115 de 1994, art. 93"
T87 = "Los establecimientos educativos tendrán un reglamento o manual de convivencia, en el cual se definan los derechos y obligaciones, de los estudiantes. Los padres o tutores y los educandos al firmar la matrícula correspondiente en representación de sus hijos, estarán aceptando el mismo."
T91 = "El alumno o educando es el centro del proceso educativo y debe participar activamente en su propia formación integral. El Proyecto Educativo Institucional reconocerá este carácter."
T92a = "La educación debe favorecer el pleno desarrollo de la personalidad del educando, dar acceso a la cultura, al logro del conocimiento científico y técnico y a la formación de valores éticos, estéticos, morales, ciudadanos y religiosos"
T92b = "Los establecimientos educativos incorporarán en el Proyecto Educativo Institucional acciones pedagógicas para favorecer el desarrollo equilibrado y armónico de las habilidades de los educandos, en especial las capacidades para la toma de decisiones, la adquisición de criterios, el trabajo en equipo, la administración eficiente del tiempo, la asunción de responsabilidades, la solución de conflictos y problemas y las habilidades para la comunicación, la negociación y la participación."
T93 = "En los Consejos Directivos de los establecimientos de educación básica y media del Estado habrá un representante de los estudiantes de los tres (3) últimos grados, escogido por ellos mismos, de acuerdo con el reglamento de cada institución."

ficha = {
    "id": "F60", "familia": "PED-CURR",
    "titulo": "El educando como centro del proceso educativo (Ley 115, arts. 91 y 92)",
    "lectura": "El Título V de la Ley General de Educación se ocupa de los educandos. El artículo 91 afirma que el alumno o educando es el centro del proceso educativo y debe participar activamente en su propia formación integral, y que el Proyecto Educativo Institucional reconocerá este carácter. El artículo 92 señala que la educación debe favorecer el pleno desarrollo de la personalidad del educando, darle acceso a la cultura, al conocimiento científico y técnico y a la formación de valores éticos, estéticos, morales, ciudadanos y religiosos, que le faciliten una actividad útil para el desarrollo socioeconómico del país. Además, ordena a los establecimientos incorporar en el PEI acciones pedagógicas para el desarrollo equilibrado y armónico de las habilidades de los educandos: toma de decisiones, adquisición de criterios, trabajo en equipo, administración eficiente del tiempo, asunción de responsabilidades, solución de conflictos y problemas, y habilidades para la comunicación, la negociación y la participación. En Tecnología, los proyectos en equipo con roles, tiempos y decisiones de diseño son una forma directa de concretar este artículo.",
    "puntos": [
        "Art. 91: el educando es el centro del proceso educativo y participa activamente en su propia formación integral; el PEI reconoce ese carácter.",
        "Art. 92: la educación favorece el pleno desarrollo de la personalidad, el acceso a la cultura, al conocimiento científico y técnico, y la formación en valores.",
        "El PEI incorpora acciones pedagógicas para habilidades: decisiones, criterios, trabajo en equipo, tiempo, responsabilidades, conflictos, comunicación, negociación y participación.",
        "En el aula de Tecnología: proyectos con roles, cronogramas y decisiones argumentadas desarrollan esas habilidades.",
    ],
    "citas": [
        {"doc": L115, "texto": T91, "ubicacion": U91},
        {"doc": L115, "texto": T92b, "ubicacion": U92},
    ],
}

item("conocimiento", "K119", "F60", "PED-CURR", 1, "El educando como centro del proceso educativo",
     "Según el artículo 91 de la Ley 115 de 1994, el alumno o educando",
     [("A", "es el centro del proceso educativo y debe participar activamente en su propia formación integral.",
       "Es correcta. El artículo 91 dice textualmente que el alumno o educando es el centro del proceso educativo y debe participar activamente en su propia formación integral, y agrega que el Proyecto Educativo Institucional reconocerá ese carácter."),
      ("B", "es el destinatario del proceso educativo y debe cumplir las actividades que el docente le asigne.",
       "Es incorrecta. Presenta al estudiante como receptor pasivo de lo que el docente decide. El artículo 91 lo define como centro del proceso educativo y le pide participar activamente en su propia formación integral, no solo cumplir tareas."),
      ("C", "es el centro del proceso educativo y su formación integral depende de lo que decida su familia.",
       "Es incorrecta. Acierta en la primera parte, pero cambia la segunda. El artículo 91 no hace depender la formación de las decisiones de la familia: dice que el educando debe participar activamente en su propia formación integral.")],
     "A",
     "El artículo 91 de la Ley 115 de 1994 abre el título dedicado a los educandos con una afirmación central: el alumno o educando es el centro del proceso educativo y debe participar activamente en su propia formación integral. Además, ordena que el Proyecto Educativo Institucional reconozca este carácter. La norma tiene dos elementos que deben recordarse juntos: el lugar del estudiante, que es el centro, y su papel, que es activo en su propia formación. Por eso las opciones que lo presentan como receptor pasivo o que trasladan su formación a otros no corresponden al texto. En la CNSC, las respuestas que dan protagonismo al estudiante suelen estar alineadas con esta norma.",
     U91, "El educando es el centro del proceso educativo y participa activamente en su propia formación integral.",
     [(L115, T91, U91)])

item("conocimiento", "K120", "F60", "PED-CURR", 1, "Acciones pedagógicas del PEI para el desarrollo de habilidades",
     "De acuerdo con el artículo 92 de la Ley 115 de 1994, los establecimientos educativos deben incorporar en el Proyecto Educativo Institucional",
     [("A", "acciones pedagógicas para favorecer el desarrollo de habilidades como la toma de decisiones y el trabajo en equipo.",
       "Es correcta. El artículo 92 ordena incorporar en el PEI acciones pedagógicas para el desarrollo equilibrado y armónico de las habilidades de los educandos, en especial la toma de decisiones, el trabajo en equipo y la solución de conflictos, entre otras."),
      ("B", "asignaturas independientes y obligatorias para enseñar habilidades como la toma de decisiones y el trabajo en equipo.",
       "Es incorrecta. La norma no ordena crear asignaturas nuevas. El artículo 92 habla de acciones pedagógicas incorporadas en el PEI para favorecer esas habilidades, lo que puede hacerse desde las áreas y proyectos existentes."),
      ("C", "pruebas periódicas institucionales para certificar habilidades como la toma de decisiones y el trabajo en equipo.",
       "Es incorrecta. Cambia el propósito de la norma. El artículo 92 no pide certificar las habilidades con pruebas, sino incorporar en el PEI acciones pedagógicas que favorezcan su desarrollo equilibrado y armónico en los educandos.")],
     "A",
     "El artículo 92 de la Ley 115 de 1994 establece que la educación debe favorecer el pleno desarrollo de la personalidad del educando y su acceso a la cultura, al conocimiento científico y técnico y a la formación en valores. En su segundo inciso ordena a los establecimientos incorporar en el Proyecto Educativo Institucional acciones pedagógicas para favorecer el desarrollo equilibrado y armónico de las habilidades de los educandos: toma de decisiones, adquisición de criterios, trabajo en equipo, administración eficiente del tiempo, asunción de responsabilidades, solución de conflictos y problemas, y habilidades de comunicación, negociación y participación. En la CNSC, recuerde que son acciones pedagógicas dentro del PEI, no asignaturas ni certificaciones.",
     U92, "El PEI incorpora acciones pedagógicas para habilidades: decisiones, criterios, equipo, tiempo, responsabilidad, conflictos y comunicación.",
     [(L115, T92b, U92)])

U88 = "Ley 115 de 1994, art. 88"
T88a = "El título es el reconocimiento expreso de carácter académico otorgado a una persona natural por haber recibido una formación en la educación por niveles y grados y acumulado los saberes definidos por el Proyecto Educativo Institucional. Tal reconocimiento se hará constar en un diploma."
T88b = "El otorgamiento de títulos en la educación es de competencia de las instituciones educativas y de las instituciones del Estado señaladas para verificar, homologar o convalidar conocimientos."

caso("C607", "¿Quién entrega el título de bachiller?",
     "Al cierre del año, un grupo de padres de 11.° de una institución oficial de Yopal pregunta en reunión quién otorga el título de bachiller a sus hijos. Un padre asegura que lo otorga la secretaría de educación, porque «el colegio solo entrega las notas»; otro cree que lo expide el ICFES con base en los resultados de la prueba Saber 11. El rector responde con lo que dice la Ley General de Educación.")
item("caso", "Q733", "C607", "NOR-SERV", 2, "Naturaleza del título académico y competencia para otorgarlo",
     "Según el artículo 88 de la Ley 115 de 1994, la respuesta correcta del rector es que el título",
     [("A", "lo otorga la secretaría de educación, porque solo ella puede reconocer los saberes acumulados por el estudiante.",
       "Es incorrecta. Es la idea del primer padre. El artículo 88 dice que el otorgamiento de títulos es competencia de las instituciones educativas, y reserva a ciertas instituciones del Estado la tarea de verificar, homologar o convalidar conocimientos."),
      ("B", "lo otorga el ICFES, porque reconoce los saberes del estudiante según su resultado en la prueba Saber 11.",
       "Es incorrecta. Es la idea del segundo padre. El artículo 88 no vincula el título a un examen externo: lo define como reconocimiento de la formación recibida y de los saberes definidos por el PEI, otorgado por la institución educativa."),
      ("C", "lo otorga la institución educativa, como reconocimiento de la formación y los saberes definidos en su PEI.",
       "Es correcta. El artículo 88 define el título como el reconocimiento académico por haber recibido una formación por niveles y grados y acumulado los saberes definidos por el PEI, y asigna su otorgamiento a las instituciones educativas.")],
     "C",
     "El artículo 88 de la Ley 115 de 1994 define el título como el reconocimiento expreso de carácter académico otorgado a una persona por haber recibido una formación en la educación por niveles y grados y acumulado los saberes definidos por el Proyecto Educativo Institucional, y dispone que ese reconocimiento consta en un diploma. Además, señala que el otorgamiento de títulos es competencia de las instituciones educativas y de las instituciones del Estado señaladas para verificar, homologar o convalidar conocimientos. Por eso el título de bachiller lo otorga la institución donde el estudiante se formó. En la CNSC, relacione el título con el PEI de la institución, no con una prueba externa.",
     U88, "El título lo otorga la institución educativa: reconoce la formación y los saberes definidos por su PEI.",
     [(L115, T88a, U88), (L115, T88b, U88)])

caso("C608", "«Nosotros no aceptamos ese manual»",
     "Una estudiante de 9.° de una institución oficial de Yopal es citada por incumplir de forma reiterada las normas de uso de la sala de informática previstas en el manual de convivencia. Su acudiente, que firmó la matrícula al inicio del año, afirma que ese manual no los obliga porque «nunca lo leímos ni votamos por él». La coordinadora revisa lo que dice la Ley General de Educación.")
item("caso", "Q734", "C608", "NOR-ORG", 2, "Aceptación del manual de convivencia al firmar la matrícula",
     "De acuerdo con el artículo 87 de la Ley 115 de 1994, la respuesta correcta al acudiente es que",
     [("A", "el manual no los obliga mientras no lo hayan leído, porque la firma de la matrícula solo formaliza el cupo de la estudiante.",
       "Es incorrecta. Reduce la matrícula a un trámite administrativo. El artículo 87 dispone que los padres o tutores y los educandos, al firmar la matrícula, están aceptando el manual de convivencia, aunque luego digan que no lo leyeron."),
      ("B", "el manual solo los obliga si la asamblea de padres lo aprobó por votación, como requisito previo a su aplicación.",
       "Es incorrecta. Agrega un requisito que no está en la norma. El artículo 87 no condiciona la aceptación del manual a una votación de los padres; establece que se acepta al firmar la matrícula correspondiente."),
      ("C", "el manual sí los obliga, porque los padres y los educandos lo aceptan al firmar la matrícula correspondiente.",
       "Es correcta. El artículo 87 establece que los establecimientos tendrán un manual de convivencia que define derechos y obligaciones de los estudiantes, y que los padres o tutores y los educandos, al firmar la matrícula, estarán aceptando el mismo.")],
     "C",
     "El artículo 87 de la Ley 115 de 1994 ordena que los establecimientos educativos tengan un reglamento o manual de convivencia en el que se definan los derechos y obligaciones de los estudiantes. También precisa su fuerza vinculante: los padres o tutores y los educandos, al firmar la matrícula correspondiente, estarán aceptando el manual. Por eso el argumento del acudiente no prospera: la firma de la matrícula implica la aceptación, aunque diga que no lo leyó. Lo anterior no excluye que la institución difunda el manual y garantice el debido proceso al aplicarlo. En la CNSC, recuerde que el manual define derechos y obligaciones y se acepta con la firma de la matrícula.",
     U87, "Manual de convivencia: define derechos y obligaciones; padres y estudiantes lo aceptan al firmar la matrícula.",
     [(L115, T87, U87)])

# ---------------- Casos priorizados por familias falladas ----------------
U_OC_RED = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.4.1"
T_RED_INTRO = "La implementación pedagógica de redes sociales, redes virtuales de aprendizaje y comunidades de práctica, buscan generar la activa participación de las niñas, niños o adolescentes para compartir experiencias, aprender conjuntamente y resolver problemas comunes, respectivamente."
T_COMPRAC = "Las comunidades de práctica buscan resolver problemas que se presentan a partir de intereses comunes, generando compromiso de todos los miembros de la comunidad en el proceso, construyendo metas conjuntas y compartiendo lenguajes y maneras de hacer propias de la comunidad."
T_REDVIRT = "Las redes virtuales de aprendizaje se basan en la producción conjunta de conocimiento colaborativo en situaciones formales de formación, mediante la determinación de los conocimientos previos de las y los estudiantes, el planteamiento de un reto inicial y de preguntas orientadoras"

caso("C609", "El problema del agua en la vereda",
     "Estudiantes de 10.° de varias sedes rurales de una institución oficial de Yopal comparten una misma preocupación: el agua de sus veredas llega turbia en invierno. Con la docente de Tecnología conforman un grupo virtual permanente en el que fijan metas comunes, se comprometen a probar filtros caseros en cada vereda, crean sus propios términos para registrar resultados y van ajustando entre todos una solución para el problema que los une.")
item("caso", "Q735", "C609", "DIS-DIDAC", 3, "Distinguir redes sociales, redes virtuales de aprendizaje y comunidades de práctica",
     "Según las Orientaciones Curriculares de Tecnología e Informática, la estrategia que describe el caso corresponde a",
     [("A", "una red virtual de aprendizaje, porque los estudiantes producen conocimiento colaborativo a partir de un reto propuesto.",
       "Es incorrecta. Es el distractor más cercano. Las redes virtuales de aprendizaje parten de los conocimientos previos, un reto inicial y preguntas orientadoras en situaciones formales; aquí el grupo nace de un problema común y de metas construidas por sus miembros."),
      ("B", "una red social, porque los estudiantes conforman un grupo virtual en el que comparten contenidos y experiencias.",
       "Es incorrecta. Las redes sociales buscan desarrollar la comunicación interactiva para compartir contenidos y experiencias. El caso va más allá: el grupo existe para resolver un problema común, con metas conjuntas y un lenguaje propio."),
      ("C", "una comunidad de práctica, porque los estudiantes resuelven un problema común con metas y maneras de hacer compartidas.",
       "Es correcta. Las Orientaciones explican que las comunidades de práctica buscan resolver problemas que surgen de intereses comunes, con compromiso de todos los miembros, metas conjuntas y lenguajes y maneras de hacer propias, como ocurre con el grupo del agua.")],
     "C",
     "Las Orientaciones Curriculares (2022) presentan tres estrategias basadas en redes y comunidades virtuales, y precisan que buscan, respectivamente, compartir experiencias, aprender conjuntamente y resolver problemas comunes. Las redes sociales desarrollan la comunicación interactiva; las redes virtuales de aprendizaje producen conocimiento colaborativo en situaciones formales, con conocimientos previos, un reto inicial y preguntas orientadoras; las comunidades de práctica buscan resolver problemas a partir de intereses comunes, con compromiso de todos, metas conjuntas y lenguajes y maneras de hacer propias. El grupo del agua reúne estos últimos rasgos. En la CNSC, identifique el propósito central de la estrategia: compartir, aprender juntos o resolver un problema común.",
     U_OC_RED, "Redes sociales: compartir. Redes virtuales de aprendizaje: aprender juntos con un reto. Comunidades de práctica: resolver un problema común.",
     [(OC, T_RED_INTRO, U_OC_RED), (OC, T_COMPRAC, U_OC_RED), (OC, T_REDVIRT, U_OC_RED)])

U_G30_COMP = "Guía 30 MEN, componentes del área"
T_SOC = "La valoración social que el estudiante hace de la tecnología para reconocer el potencial de los recursos, la evaluación de los procesos y el análisis de sus impactos (sociales, ambientales y culturales) así como sus causas y consecuencias"
T_SOLPROB = "Se refiere al manejo de estrategias en y para la identificación, formulación y solución de problemas con tecnología, así como para la jerarquización y comunicación de ideas."

caso("C610", "El pozo petrolero y el caño",
     "En 11.°, la docente de Tecnología organiza una unidad sobre la extracción de petróleo en Casanare. Los estudiantes investigan cómo funciona la perforación, entrevistan a habitantes de una vereda cercana a un pozo, analizan los efectos de la actividad sobre el caño que abastece a la comunidad y sobre la economía local, y debaten las causas y consecuencias de esos efectos. No diseñan ni construyen ninguna solución.")
item("caso", "Q736", "C610", "DIS-COMP", 3, "Ubicar una actividad de análisis de impactos en el componente Tecnología y sociedad",
     "Según la Guía 30, el componente del área que la unidad desarrolla principalmente es",
     [("A", "Solución de problemas con tecnología, porque los estudiantes identifican un problema ambiental del entorno.",
       "Es incorrecta. Es el distractor más cercano. Ese componente se refiere a estrategias para identificar, formular y solucionar problemas con tecnología, hasta el diseño y su evaluación; en la unidad no se formula ni diseña ninguna solución."),
      ("B", "Tecnología y sociedad, porque los estudiantes analizan los impactos de la tecnología, sus causas y consecuencias.",
       "Es correcta. La Guía 30 incluye en Tecnología y sociedad la valoración social de la tecnología mediante la evaluación de los procesos y el análisis de sus impactos sociales, ambientales y culturales, así como sus causas y consecuencias, que es el centro de la unidad."),
      ("C", "Apropiación y uso de la tecnología, porque los estudiantes investigan cómo funciona la perforación de un pozo.",
       "Es incorrecta. Investigar el funcionamiento es un paso de la unidad, pero no su propósito principal. La actividad se centra en los efectos sobre el caño y la economía local y en debatir sus causas y consecuencias, no en utilizar artefactos.")],
     "B",
     "La Guía 30 organiza el área en cuatro componentes. Tecnología y sociedad trata las actitudes hacia la tecnología, la participación social y la valoración social que el estudiante hace de la tecnología para reconocer el potencial de los recursos, evaluar los procesos y analizar sus impactos sociales, ambientales y culturales, así como sus causas y consecuencias. La unidad del pozo se dedica justamente a eso: efectos sobre el caño y la economía, causas y consecuencias. Solución de problemas sería el componente si los estudiantes formularan y diseñaran una solución, cosa que el caso descarta. En la CNSC, ubique la actividad según su propósito principal, no según un paso intermedio.",
     U_G30_COMP, "Analizar impactos de la tecnología, sus causas y consecuencias = Tecnología y sociedad.",
     [(G30, T_SOC, U_G30_COMP), (G30, T_SOLPROB, U_G30_COMP)])

U_G30_89S = "Guía 30 MEN, desempeños de 8.° a 9.°, Solución de problemas con tecnología"
T_ERGO89 = "Considero aspectos relacionados con la seguridad, ergonomía, impacto en el medio ambiente y en la sociedad, en la solución de problemas."

caso("C611", "El soporte para los portátiles",
     "En 8.° de una institución oficial de Yopal, los estudiantes diseñan en grupos un soporte para elevar las pantallas de los portátiles de la sala de informática, porque muchos se quejan de dolor de cuello. Al revisar los bocetos, la docente de Tecnología encuentra una propuesta muy económica con bordes metálicos cortantes y otra muy llamativa que obliga a teclear con los brazos levantados.")
item("caso", "Q737", "C611", "DIS-SEG", 2, "Considerar la seguridad y la ergonomía al solucionar problemas con tecnología",
     "La orientación más coherente con el desempeño de la Guía 30 para 8.° y 9.° sobre la solución de problemas es pedir que los grupos",
     [("A", "valoren sus propuestas también por la seguridad, la ergonomía y su impacto en el ambiente y en la sociedad.",
       "Es correcta. La Guía 30 incluye para 8.° y 9.° el desempeño de considerar aspectos relacionados con la seguridad, la ergonomía y el impacto en el medio ambiente y en la sociedad en la solución de problemas, justo lo que falla en los dos bocetos."),
      ("B", "valoren sus propuestas sobre todo por el costo y la facilidad de construcción con los materiales disponibles.",
       "Es incorrecta. Costo y facilidad son criterios legítimos, pero así elegirían la propuesta con bordes cortantes. El desempeño de la Guía 30 pide considerar también la seguridad y la ergonomía al solucionar problemas con tecnología."),
      ("C", "valoren sus propuestas sobre todo por la estética y la originalidad que tenga el diseño frente a los demás grupos.",
       "Es incorrecta. La originalidad es valiosa en el diseño, pero ese criterio premiaría el soporte que obliga a teclear con los brazos levantados. El desempeño citado exige considerar la seguridad y la ergonomía de la solución.")],
     "A",
     "La Guía 30 incluye para 8.° y 9.°, en el componente de solución de problemas con tecnología, el desempeño «Considero aspectos relacionados con la seguridad, ergonomía, impacto en el medio ambiente y en la sociedad, en la solución de problemas». Los dos bocetos del caso ilustran por qué: uno es barato pero inseguro por sus bordes cortantes, y el otro es atractivo pero poco ergonómico. Orientar a los grupos para que incorporen esos criterios en la evaluación de sus propuestas desarrolla el desempeño y mejora la solución. El costo y la estética no se descartan, pero no bastan. En la CNSC, una buena solución tecnológica también es segura y adecuada al cuerpo de quien la usa.",
     U_G30_89S, "En 8.° y 9.°, al resolver problemas se consideran seguridad, ergonomía e impacto ambiental y social.",
     [(G30, T_ERGO89, U_G30_89S)])

U1620_20 = "Ley 1620 de 2013, art. 20"
T20 = "deberán ser desarrollados en todos los niveles del establecimiento educativo, formulados y gestionados por los docentes de todas las áreas y grados, construidos colectivamente con otros actores de la comunidad educativa, que sin una asignatura específica, respondan a una situación del contexto y que hagan parte del proyecto educativo institucional"

caso("C612", "«Eso le toca a Ética»",
     "Una institución oficial de Yopal decide formular el proyecto pedagógico de educación para el ejercicio de los derechos humanos, a partir de los conflictos que se presentan en los grupos de chat de los estudiantes. El docente de Tecnología se niega a participar: dice que eso le corresponde al área de Ética y Valores y propone que esa área lo desarrolle como una asignatura más, con su propia nota.")
item("caso", "Q738", "C612", "NOR-SIST", 3, "Características de los proyectos pedagógicos de la Ley 1620",
     "Según el artículo 20 de la Ley 1620 de 2013, la posición correcta frente a la propuesta del docente es que el proyecto",
     [("A", "lo formule el área de Ética y Valores como asignatura, y que las demás áreas apoyen con actividades de su plan.",
       "Es incorrecta. Mantiene la propuesta del docente con un matiz. El artículo 20 dispone que los proyectos los formulan y gestionan los docentes de todas las áreas y grados, y que se desarrollan sin una asignatura específica."),
      ("B", "lo formulen los docentes de todas las áreas con la comunidad, sin una asignatura específica y como parte del PEI.",
       "Es correcta. El artículo 20 establece que los proyectos pedagógicos son formulados y gestionados por los docentes de todas las áreas y grados, construidos con otros actores de la comunidad, sin una asignatura específica y como parte del PEI."),
      ("C", "lo formule el comité escolar de convivencia, porque es la instancia del sistema que atiende los conflictos escolares.",
       "Es incorrecta. Confunde la instancia que atiende las situaciones de convivencia con quienes formulan los proyectos pedagógicos. El artículo 20 asigna la formulación y gestión a los docentes de todas las áreas y grados, con la comunidad educativa.")],
     "B",
     "El artículo 20 de la Ley 1620 de 2013 define las características de los proyectos pedagógicos del sistema de convivencia: se desarrollan en todos los niveles del establecimiento, son formulados y gestionados por los docentes de todas las áreas y grados, se construyen colectivamente con otros actores de la comunidad educativa, no corresponden a una asignatura específica, responden a una situación del contexto y hacen parte del PEI. La propuesta del docente de Tecnología contradice al menos dos rasgos: concentra el proyecto en un área y lo convierte en asignatura. Además, el contexto del caso, los chats, hace muy pertinente su aporte. En la CNSC, los proyectos pedagógicos son tarea de todos los docentes.",
     U1620_20, "Proyectos pedagógicos de la Ley 1620: todos los docentes, con la comunidad, sin asignatura específica, en el PEI.",
     [(L1620, T20, U1620_20)])

lote = {"id": "2026-12-17", "fecha": "2026-12-17", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-17.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems")
