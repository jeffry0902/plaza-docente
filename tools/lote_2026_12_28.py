"""Lote 2026-12-28 (lecturas L229, L230, L231, L232; ficha F72 sobre L232; PED-INCL, NOR-SIST, DIS-CTS).

Siguen omitidas por vigencia las lecturas L210, L212-L215, L217 y L219 (ver lotes anteriores) y, desde hoy, L226 y L228
(Ley 1098, arts. 120-126: proceso judicial de adopción; los arts. 124 y 126 fueron modificados por la Ley 1878 de 2018
y el texto de fuentes/ es el original). De la L230 no se pregunta la licencia de los adoptantes (art. 127, inciso 1),
cuyo régimen cambió con normas posteriores, ni el aviso al DAS del art. 129 (entidad suprimida).
Prioridad por fallos de la aspirante (últimos 7 días): NOR-SIST, PED-INCL, LC-LIT.
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; L1098 = "ley_1098_2006"; D1421 = "decreto_1421_2017"; D1965 = "decreto_1965_2013"
OC = "orientaciones_tecnologia_2022"
FECHA = "2026-12-28"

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


# ======================= L229 · Ley 115, arts. 220 a 222 =======================
T220 = "El Gobierno Nacional, en el plazo de seis (6) meses a partir de la expedición de la presente Ley, adaptará la estructura y procedimientos administrativos del Ministerio de Educación Nacional y de sus entidades adscritas o vinculadas y hará las modificaciones presupuestales necesarias para dar cumplimiento a lo dispuesto en esta Ley."
T221 = "El Gobierno Nacional, a través del Ministerio de Educación Nacional coordinará la realización de foros, seminarios, debates y encuentros de discusión académica que permitan dar a conocer a todo el país, la naturaleza y alcances de la presente Ley."
T222 = "Esta Ley rige a partir de su promulgación y deroga las normas que le sean contrarias."

caso("C791", "¿Quién debía reorganizarse en seis meses?",
     "En el grupo de estudio para el concurso, la docente de Tecnología lee en voz alta el artículo 220 de la Ley 115 de 1994. Un compañero afirma que ese artículo ordenó a las secretarías de educación reorganizarse en seis meses; otro cree que se refería a que los colegios ajustaran su proyecto educativo institucional.")
item("caso", "Q920", "C791", "LC-LIT", 1, "Ubicar el sujeto y el objeto de una disposición",
     "Según el artículo 220 de la Ley 115 de 1994, en el plazo de seis meses a partir de la expedición de la ley",
     [("el Gobierno Nacional adaptaría la estructura y procedimientos del Ministerio y sus entidades adscritas.",
       "Es correcta. El artículo 220 dice que el Gobierno Nacional adaptará la estructura y procedimientos administrativos del Ministerio de Educación Nacional y de sus entidades adscritas o vinculadas. El sujeto es el Gobierno y el objeto es el Ministerio."),
      ("las secretarías de educación adaptarían su estructura y sus procedimientos administrativos a la nueva ley.",
       "Es incorrecta. Cambia el sujeto de la disposición. El artículo 220 no menciona a las secretarías de educación: la obligación es del Gobierno Nacional y recae sobre el Ministerio de Educación y sus entidades adscritas o vinculadas, que es la idea del primer compañero."),
      ("los establecimientos educativos adaptarían su proyecto educativo institucional a lo dispuesto en la ley.",
       "Es incorrecta. Cambia el objeto de la disposición. El artículo 220 habla de la estructura administrativa del Ministerio y de modificaciones presupuestales, no del proyecto educativo de los colegios; esta es la lectura equivocada del segundo compañero.")],
     "C",
     "En lectura literal, la CNSC pregunta quién hace qué. El artículo 220 de la Ley 115 de 1994 responde las dos cosas: el Gobierno Nacional, en el plazo de seis meses a partir de la expedición de la ley, adaptará la estructura y procedimientos administrativos del Ministerio de Educación Nacional y de sus entidades adscritas o vinculadas, y hará las modificaciones presupuestales necesarias. Las opciones incorrectas conservan el plazo de seis meses, que es el dato que más se recuerda, pero cambian el sujeto (secretarías) o el objeto (proyecto educativo institucional). Antes de elegir, subraye en la cita el sujeto, el verbo y el complemento, y compárelos uno por uno con cada opción.",
     "Ley 115 de 1994, art. 220", "Art. 220: el Gobierno adapta la estructura del Ministerio y sus entidades en seis meses.",
     [(L115, T220, "Ley 115 de 1994, art. 220")])

caso("C792", "La infografía de la Ley General",
     "Para la semana de la convivencia, la rectora pide a la docente de Tecnología que sus estudiantes de once diseñen una infografía digital sobre la Ley 115 de 1994. Un grupo debe resumir en una sola frase lo que ordenó el artículo 221 y pide a la docente revisar cuál de sus borradores es fiel al texto.")
item("caso", "Q921", "C792", "LC-LIT", 2, "Reconocer un resumen fiel de un artículo",
     "Según el artículo 221 de la Ley 115 de 1994, el borrador que resume con fidelidad lo que ordenó es:",
     [("El Gobierno, a través del Ministerio, coordinaría foros y debates académicos para dar a conocer la ley.",
       "Es correcta. El artículo 221 dice que el Gobierno Nacional, a través del Ministerio de Educación Nacional, coordinará foros, seminarios, debates y encuentros de discusión académica que permitan dar a conocer a todo el país la naturaleza y alcances de la ley."),
      ("Cada institución educativa del país organizaría foros y debates académicos para dar a conocer la ley.",
       "Es incorrecta. Conserva la finalidad, dar a conocer la ley, pero cambia el responsable. El artículo 221 asigna la coordinación al Gobierno Nacional a través del Ministerio de Educación, no a cada institución educativa, aunque estas puedan participar en esos espacios."),
      ("El Gobierno, a través del Ministerio, coordinaría foros y debates académicos para reformar la ley.",
       "Es incorrecta. Conserva el responsable, pero cambia la finalidad. Los foros, seminarios y debates del artículo 221 son para dar a conocer la naturaleza y alcances de la ley, no para reformarla; la divulgación no es un procedimiento de reforma legal.")],
     "A",
     "Un resumen fiel conserva el sujeto, la acción y la finalidad del texto original. El artículo 221 de la Ley 115 de 1994, titulado «Divulgación de esta Ley», dice que el Gobierno Nacional, a través del Ministerio de Educación Nacional, coordinará la realización de foros, seminarios, debates y encuentros de discusión académica que permitan dar a conocer a todo el país la naturaleza y alcances de la ley. Cada borrador incorrecto cambia un solo elemento: uno el responsable y otro la finalidad. Esa es una trampa frecuente en lectura crítica: una opción casi idéntica al texto con una palabra clave cambiada. Compare palabra por palabra el sujeto y el «para qué».",
     "Ley 115 de 1994, art. 221", "Art. 221: el Gobierno, por medio del Ministerio, coordina foros y debates para dar a conocer la ley.",
     [(L115, T221, "Ley 115 de 1994, art. 221")])

caso("C793", "Dos normas viejas en el archivo",
     "Al organizar el archivo digital del colegio, la docente de Tecnología encuentra dos normas anteriores a 1994 que aún se citan en algunos documentos institucionales: una dispone algo contrario a la Ley 115 de 1994 y la otra regula un asunto que la Ley 115 no contradice. Un colega sostiene que la Ley 115 dejó sin efecto todo lo anterior.")
item("caso", "Q922", "C793", "LC-INF", 2, "Inferir el alcance de una cláusula de derogatoria",
     "Según el artículo 222 de la Ley 115 de 1994, sobre esas dos normas anteriores se concluye que la Ley 115",
     [("derogó la norma que le era contraria, pero no la compatible con ella.",
       "Es correcta. El artículo 222 dice que la ley deroga las normas que le sean contrarias. La derogatoria alcanza a la norma que la contradice; la que regula un asunto compatible no queda derogada por esa cláusula."),
      ("derogó las dos normas, porque ambas eran anteriores a su promulgación.",
       "Es incorrecta. Es la idea del colega: confunde una derogatoria tácita de lo contrario con una derogatoria total. El artículo 222 no deroga todo lo anterior, sino solo las normas que le sean contrarias; ser anterior a la ley no basta."),
      ("no derogó ninguna, porque no las mencionó expresamente en su texto.",
       "Es incorrecta. El artículo 222 no exige mencionar cada norma: dice en forma general que la ley deroga las normas que le sean contrarias. Por eso la norma contraria sí quedó derogada aunque la ley no la nombre de manera expresa.")],
     "B",
     "El artículo 222 de la Ley 115 de 1994 dice: «Esta Ley rige a partir de su promulgación y deroga las normas que le sean contrarias». La expresión «que le sean contrarias» limita el alcance de la derogatoria: solo cae lo que contradice a la ley. Por eso la norma contraria queda derogada y la compatible no se afecta por esta cláusula. Los distractores exageran en sentidos opuestos: uno amplía la derogatoria a todo lo anterior y el otro la niega por falta de mención expresa. En lectura crítica, una oración subordinada como «que le sean contrarias» restringe al sustantivo que acompaña; si se ignora, la conclusión se generaliza de más.",
     "Ley 115 de 1994, art. 222", "Art. 222: la ley rige desde su promulgación y deroga solo lo que le sea contrario.",
     [(L115, T222, "Ley 115 de 1994, art. 222")])

caso("C794", "Promulgación y seis meses",
     "En un taller sobre la Ley 115 de 1994, un estudiante de licenciatura afirma: «Como la ley rigió desde su promulgación, el Ministerio de Educación debió tener lista su nueva estructura ese mismo día». Otro responde: «No; la ley solo empezó a regir cuando el Ministerio terminó de adaptarse, seis meses después». La docente de Tecnología, que coordina el taller, pide revisar los artículos 220 y 222.")
item("caso", "Q923", "C794", "LC-INF", 3, "Relacionar dos disposiciones de un mismo texto",
     "A partir de los artículos 220 y 222 de la Ley 115 de 1994, la lectura correcta es que la ley",
     [("rigió desde su promulgación, y el Gobierno tuvo seis meses para adaptar el Ministerio.",
       "Es correcta. El artículo 222 dice que la ley rige a partir de su promulgación, y el artículo 220 da al Gobierno Nacional un plazo de seis meses desde la expedición para adaptar la estructura del Ministerio. Son dos reglas compatibles: vigencia inmediata y plazo para adaptarse."),
      ("rigió desde su promulgación, y el Ministerio debió adaptar su estructura ese mismo día.",
       "Es incorrecta. Acierta en la vigencia, pero ignora el artículo 220, que concede expresamente un plazo de seis meses para la adaptación. Es la conclusión del primer estudiante: deduce de la vigencia inmediata una obligación inmediata que la ley no impone."),
      ("rigió seis meses después, cuando el Gobierno terminó de adaptar la estructura del Ministerio.",
       "Es incorrecta. Acierta en el plazo, pero lo convierte en condición de vigencia. El artículo 222 dice que la ley rige a partir de su promulgación; los seis meses del artículo 220 son para adaptar el Ministerio, no para que la ley empiece a regir.")],
     "A",
     "Este ítem exige leer dos artículos a la vez. El artículo 222 de la Ley 115 de 1994 fija la vigencia: la ley rige a partir de su promulgación. El artículo 220 fija una tarea con plazo: el Gobierno Nacional, en seis meses a partir de la expedición de la ley, adaptará la estructura y procedimientos del Ministerio de Educación y de sus entidades. Una norma puede estar vigente y, al mismo tiempo, dar un plazo para que la administración se ajuste. Cada distractor toma bien uno de los dos artículos y descarta el otro. En la prueba, cuando el enunciado nombra dos disposiciones, la respuesta correcta suele ser la que las hace compatibles.",
     "Ley 115 de 1994, arts. 220 y 222", "Vigencia (art. 222): desde la promulgación. Adaptación del Ministerio (art. 220): seis meses.",
     [(L115, T222, "Ley 115 de 1994, art. 222"), (L115, T220, "Ley 115 de 1994, art. 220")])

# ======================= L230 · Ley 1098, arts. 127 a 129 =======================
T127 = "Los menores adoptivos tendrán derecho a ser afiliados a la correspondiente EPS o ARS, desde el momento mismo de su entrega a los padres adoptantes por parte del Instituto Colombiano de Bienestar Familiar."
T128 = "El niño, la niña o el adolescente adoptado sólo podrá salir del país cuando la sentencia que decrete la adopción esté ejecutoriada."
T129p = "En el auto que corre traslado de la demanda o del informe del defensor de familia, el juez fijará cuota provisional de alimentos, siempre que haya prueba del vínculo que origina la obligación alimentaria."
T129s = "Si no tiene la prueba sobre la solvencia económica del alimentante, el juez podrá establecerlo tomando en cuenta su patrimonio, posición social, costumbres y en general todos los antecedentes y circunstancias que sirvan para evaluar su capacidad económica. En todo caso se presumirá que devenga al menos el salario mínimo legal."
T129i = "La cuota alimentaria fijada en providencia judicial, en audiencia de conciliación o en acuerdo privado se entenderá reajustada a partir del primero de enero siguiente y anualmente en la misma fecha, en porcentaje igual al índice de precios al consumidor, sin perjuicio de que el juez, o las partes de común acuerdo, establezcan otra fórmula de reajuste periódico."

caso("C795", "La afiliación de Tomás",
     "Tomás, de nueve años, ingresa a grado cuarto. Hace dos semanas el Instituto Colombiano de Bienestar Familiar lo entregó a sus padres adoptantes, y el proceso de adopción sigue en el juzgado. Al diligenciar la ficha de matrícula, la madre adoptante comenta a la docente directora de grupo que no lo han afiliado a la EPS porque les dijeron que debían esperar la sentencia.")
item("caso", "Q924", "C795", "NOR-DERECHOS", 3, "Seguridad social de niños adoptivos",
     "Según el artículo 127 de la Ley 1098 de 2006, la docente puede orientar a la familia en que Tomás tiene derecho a ser afiliado a la EPS desde",
     [("su entrega a los padres adoptantes por parte del Instituto Colombiano de Bienestar Familiar.",
       "Es correcta. El artículo 127 dice que los menores adoptivos tendrán derecho a ser afiliados a la correspondiente EPS desde el momento mismo de su entrega a los padres adoptantes por parte del ICBF. Tomás ya fue entregado, así que no hay que esperar la sentencia."),
      ("el día en que quede ejecutoriada la sentencia que decreta la adopción en el juzgado de familia.",
       "Es incorrecta. Traslada al caso la condición del artículo 128, que exige la sentencia ejecutoriada para que el niño salga del país. Para la afiliación a la EPS, el artículo 127 fija un momento anterior: la entrega a los padres adoptantes por parte del ICBF."),
      ("la inscripción de la sentencia de adopción en el registro civil de nacimiento del niño.",
       "Es incorrecta. La inscripción de la sentencia en el registro civil tiene otros efectos en el proceso de adopción, pero el artículo 127 no condiciona la afiliación a ese trámite: el derecho existe desde la entrega del niño a los padres adoptantes por el ICBF.")],
     "B",
     "El artículo 127 de la Ley 1098 de 2006 protege la salud del niño adoptivo desde el primer momento: los menores adoptivos tendrán derecho a ser afiliados a la correspondiente EPS desde el momento mismo de su entrega a los padres adoptantes por parte del Instituto Colombiano de Bienestar Familiar. La trampa del caso es esperar la sentencia, porque el artículo siguiente, el 128, sí exige la sentencia ejecutoriada, pero para otra cosa: la salida del país. En la CNSC, cuando dos artículos vecinos fijan momentos distintos, pregunte a qué efecto se refiere cada uno. Orientar a la familia sobre un derecho del niño es coherente con el principio de interés superior.",
     "Ley 1098 de 2006, art. 127, inciso 2", "Niño adoptivo: afiliación a la EPS desde la entrega por el ICBF; salir del país, solo con sentencia ejecutoriada.",
     [(L1098, T127, "Ley 1098 de 2006, art. 127, inciso 2")])

caso("C796", "El torneo en Panamá",
     "El semillero de robótica de la institución clasificó a un torneo internacional en Ciudad de Panamá. Una de sus integrantes, Valeria, está en proceso de adopción: el juez ya dictó la sentencia que decreta la adopción, pero todavía no está ejecutoriada. Los padres adoptantes firmaron el permiso de viaje y el rector lo avaló. La docente de Tecnología organiza los documentos del viaje.")
item("caso", "Q925", "C796", "NOR-DERECHOS", 2, "Requisito para la salida del país de un niño adoptado",
     "De acuerdo con el artículo 128 de la Ley 1098 de 2006, la docente debe tener en cuenta que Valeria",
     [("solo podrá salir del país cuando la sentencia que decreta la adopción esté ejecutoriada.",
       "Es correcta. El artículo 128 dice que el niño, la niña o el adolescente adoptado solo podrá salir del país cuando la sentencia que decrete la adopción esté ejecutoriada. Como la sentencia de Valeria aún no lo está, el viaje no puede hacerse todavía."),
      ("podrá salir del país con el permiso firmado por sus padres adoptantes y el aval del rector.",
       "Es incorrecta. El permiso de los padres y el aval del rector son trámites razonables para un viaje escolar, pero no reemplazan la condición del artículo 128. Para un niño adoptado, la norma exige que la sentencia de adopción esté ejecutoriada."),
      ("podrá salir del país porque el juez ya dictó la sentencia que decreta la adopción.",
       "Es incorrecta. Es una verdad a medias: la sentencia existe, pero el artículo 128 exige que esté ejecutoriada, y las autoridades de emigración pedirán la copia con la constancia de ejecutoria. Dictar la sentencia no es lo mismo que estar en firme.")],
     "C",
     "El artículo 128 de la Ley 1098 de 2006 fija un requisito preciso: el niño, la niña o el adolescente adoptado solo podrá salir del país cuando la sentencia que decrete la adopción esté ejecutoriada, y las autoridades de emigración exigirán copia de la providencia con la constancia de ejecutoria. En el caso hay dos tentaciones: dar por suficientes los permisos que normalmente pide un viaje escolar o creer que basta con que la sentencia se haya dictado. La palabra clave es «ejecutoriada», es decir, en firme. En la CNSC, el docente que organiza una salida verifica los requisitos legales del estudiante y no los sustituye con avales internos.",
     "Ley 1098 de 2006, art. 128", "Niño adoptado: sale del país solo con la sentencia de adopción ejecutoriada.",
     [(L1098, T128, "Ley 1098 de 2006, art. 128")])

caso("C797", "«No tengo cómo probar ingresos»",
     "La madre de un estudiante de séptimo cuenta a la orientadora y a la docente de Tecnología que demandó por alimentos al padre del niño. La paternidad está probada con el registro civil. En el juzgado, el padre alega que trabaja como independiente, que no tiene cómo probar sus ingresos y que, por eso, no se le puede fijar ninguna cuota.")
item("caso", "Q926", "C797", "NOR-DERECHOS", 3, "Fijación de la cuota de alimentos sin prueba de ingresos",
     "Según el artículo 129 de la Ley 1098 de 2006, frente a lo que alega el padre, el juez",
     [("puede evaluar su capacidad con sus antecedentes, y se presume que devenga al menos el salario mínimo.",
       "Es correcta. El artículo 129 dice que, sin prueba de la solvencia del alimentante, el juez podrá establecerla con su patrimonio, posición social, costumbres y demás antecedentes, y que en todo caso se presumirá que devenga al menos el salario mínimo legal."),
      ("debe esperar a que el padre aporte una prueba de sus ingresos antes de fijar la cuota provisional.",
       "Es incorrecta. Acepta el argumento del padre. El artículo 129 prevé justamente el caso en que no hay prueba de la solvencia: el juez la establece por otros antecedentes y presume al menos el salario mínimo. La falta de certificados no paraliza la cuota."),
      ("puede fijar la cuota solo si la madre prueba los ingresos del padre con certificados laborales.",
       "Es incorrecta. Traslada a la madre una carga que la norma no le impone. El artículo 129 permite al juez evaluar la capacidad económica con el patrimonio, la posición social y las costumbres del alimentante, además de presumir que devenga al menos el salario mínimo.")],
     "A",
     "El artículo 129 de la Ley 1098 de 2006 evita que la falta de pruebas deje sin alimentos al niño. Primero, el juez fija una cuota provisional siempre que haya prueba del vínculo, y aquí la paternidad está probada. Segundo, si no hay prueba de la solvencia del alimentante, el juez puede establecerla con su patrimonio, posición social, costumbres y demás antecedentes. Tercero, en todo caso se presume que devenga al menos el salario mínimo legal. Los distractores aceptan el argumento del padre o trasladan la carga a la madre. En la CNSC, ante un caso de derechos del niño, desconfíe de las opciones en las que un obstáculo formal deja sin protección al menor.",
     "Ley 1098 de 2006, art. 129", "Sin prueba de ingresos: el juez evalúa antecedentes y presume al menos el salario mínimo.",
     [(L1098, T129s, "Ley 1098 de 2006, art. 129, inciso 1"), (L1098, T129p, "Ley 1098 de 2006, art. 129, inciso 1")])

caso("C798", "El reajuste de la cuota",
     "En una clase de hoja de cálculo, la docente de Tecnología propone un problema con datos hipotéticos: una cuota alimentaria quedó fijada en audiencia de conciliación en $400.000 mensuales y no se pactó otra fórmula de reajuste. En el año, el índice de precios al consumidor fue 5 % y el salario mínimo subió 9 %. Los estudiantes deben calcular la cuota que rige desde el primero de enero siguiente.")
item("caso", "Q927", "C798", "RC-FORM", 2, "Aplicar un porcentaje de reajuste definido por una norma",
     "Con base en el artículo 129 de la Ley 1098 de 2006 y los datos hipotéticos, desde el primero de enero la cuota es",
     [("$420.000, porque se reajusta en un porcentaje igual al índice de precios al consumidor.",
       "Es correcta. El artículo 129 dice que la cuota fijada en audiencia de conciliación se entenderá reajustada desde el primero de enero siguiente en porcentaje igual al índice de precios al consumidor. El 5 % de $400.000 es $20.000, y la cuota pasa a $420.000."),
      ("$400.000, porque las cuotas conciliadas solo se reajustan cuando el juez lo ordena.",
       "Es incorrecta. El reajuste es automático: la cuota fijada en providencia judicial, en conciliación o en acuerdo privado «se entenderá reajustada» cada primero de enero. El juez o las partes pueden pactar otra fórmula, pero aquí no se pactó ninguna."),
      ("$436.000, porque se reajusta en el mismo porcentaje en que aumentó el salario mínimo.",
       "Es incorrecta. El 9 % de $400.000 es $36.000, y el cálculo está bien hecho, pero con el indicador equivocado. El artículo 129 usa el índice de precios al consumidor, no el aumento del salario mínimo, salvo que el juez o las partes fijen otra fórmula.")],
     "C",
     "El problema tiene dos pasos. Primero se identifica el indicador que fija la norma: el artículo 129 de la Ley 1098 de 2006 dice que la cuota fijada en providencia judicial, en audiencia de conciliación o en acuerdo privado se entenderá reajustada desde el primero de enero siguiente en porcentaje igual al índice de precios al consumidor, salvo que el juez o las partes establezcan otra fórmula. Después se calcula: el 5 % de $400.000 es $20.000, y la nueva cuota es $420.000. El dato del salario mínimo es un distractor deliberado. En razonamiento cuantitativo, antes de operar, decida qué dato del enunciado pide la regla y descarte los demás.",
     "Ley 1098 de 2006, art. 129", "Cuota alimentaria: se reajusta cada 1 de enero con el IPC, salvo otra fórmula pactada.",
     [(L1098, T129i, "Ley 1098 de 2006, art. 129")])

# ======================= L231 · Ley 1098, arts. 130 a 133 =======================
T130a = "Cuando el obligado a suministrar alimentos fuere asalariado, el Juez podrá ordenar al respectivo pagador o al patrono descontar y consignar a órdenes del juzgado, hasta el cincuenta por ciento (50%) de lo que legalmente compone el salario mensual del demandado, y hasta el mismo porcentaje de sus prestaciones sociales, luego de las deducciones de ley."
T130b = "El incumplimiento de la orden anterior, hace al empleador o al pagador en su caso, responsable solidario de las cantidades no descontadas."
T132a = "Cuando a los padres se imponga la sanción de suspensión o pérdida de"
T132 = "la patria potestad, no por ello cesará la obligación alimentaria. Esta obligación termina cuando el niño, la niña o el adolescente es entregado en adopción."
T133a = "El derecho de pedir alimentos no puede transmitirse por causa de muerte, ni venderse o cederse de modo alguno, ni renunciarse. El que debe alimentos no puede oponer al demandante en compensación lo que el demandante le deba a él."
T133b = "No obstante lo anterior, las pensiones alimentarias atrasadas podrán renunciarse o compensarse"

caso("C799", "Las prestaciones de diciembre",
     "El padre de un estudiante trabaja como técnico de soporte en una empresa de Yopal. El juez de familia ordenó a la empresa descontar el máximo que permite la ley para la cuota alimentaria. En diciembre, al padre le corresponden prestaciones sociales por $1.600.000 después de las deducciones de ley (valor hipotético). La docente usa el caso en un ejercicio de porcentajes.")
item("caso", "Q928", "C799", "RC-FORM", 2, "Calcular un límite porcentual fijado por una norma",
     "Según el artículo 130 de la Ley 1098 de 2006, sobre esas prestaciones sociales el juez puede ordenar descontar",
     [("hasta $800.000, porque el límite del 50 % se aplica también a las prestaciones sociales.",
       "Es correcta. El numeral 1 del artículo 130 permite descontar hasta el cincuenta por ciento del salario mensual y hasta el mismo porcentaje de las prestaciones sociales, luego de las deducciones de ley. El 50 % de $1.600.000 es $800.000."),
      ("nada, porque el límite del 50 % se aplica al salario mensual y no a las prestaciones.",
       "Es incorrecta. Lee solo la primera parte del numeral. El artículo 130 agrega expresamente «y hasta el mismo porcentaje de sus prestaciones sociales», de modo que las prestaciones también pueden descontarse, con el mismo tope del cincuenta por ciento."),
      ("hasta $1.600.000, porque las prestaciones sociales pueden descontarse completas para alimentos.",
       "Es incorrecta. Ignora el tope. El artículo 130 fija para las prestaciones sociales el mismo porcentaje del salario: hasta el cincuenta por ciento. Descontar el total excedería el límite que la norma establece para proteger también al trabajador.")],
     "B",
     "El numeral 1 del artículo 130 de la Ley 1098 de 2006 dice que, si el obligado a dar alimentos es asalariado, el juez puede ordenar al pagador o al patrono descontar y consignar hasta el cincuenta por ciento de lo que legalmente compone el salario mensual, y hasta el mismo porcentaje de sus prestaciones sociales, luego de las deducciones de ley. El cálculo es directo: 50 % de $1.600.000 = $800.000. Los distractores cometen errores de lectura: uno omite la parte de las prestaciones y el otro omite el tope. En razonamiento cuantitativo con normas, lea la frase completa antes de operar: las expresiones «y hasta el mismo porcentaje» extienden la regla a otro valor.",
     "Ley 1098 de 2006, art. 130, num. 1", "Descuento por alimentos: hasta 50 % del salario y hasta 50 % de las prestaciones, luego de deducciones.",
     [(L1098, T130a, "Ley 1098 de 2006, art. 130, num. 1")])

caso("C800", "La nómina que no descontó",
     "Un colegio privado de Yopal recibió la orden judicial de descontar del salario de uno de sus docentes la cuota alimentaria de su hija y consignarla a órdenes del juzgado. Por un descuido de la oficina de nómina, durante tres meses no hizo los descuentos. La madre de la niña pregunta a la docente de Tecnología, que es su vecina, qué consecuencias tiene eso para el colegio.")
item("caso", "Q929", "C800", "NOR-DERECHOS", 2, "Responsabilidad del empleador ante la orden de descuento",
     "De acuerdo con el artículo 130 de la Ley 1098 de 2006, por no cumplir la orden de descuento el colegio",
     [("responde solidariamente por las cantidades que dejó de descontar en esos tres meses.",
       "Es correcta. El artículo 130 dice que el incumplimiento de la orden de descuento hace al empleador o al pagador responsable solidario de las cantidades no descontadas. El colegio, como empleador, responde junto con el docente por esos tres meses."),
      ("no tiene responsabilidad, porque la obligación alimentaria es solo del docente demandado.",
       "Es incorrecta. Antes de la orden de descuento, la obligación era solo del padre; pero el artículo 130 hace responsable solidario al empleador que incumple la orden. El descuido de la nómina no excusa al colegio frente a las cantidades no descontadas."),
      ("asume toda la deuda alimentaria, y el docente queda liberado de pagar esos tres meses.",
       "Es incorrecta. «Responsable solidario» no significa que la deuda cambie de dueño: el colegio responde junto con el docente, no en su lugar. El padre sigue obligado a pagar los alimentos de su hija; la ley suma un responsable, no libera al primero.")],
     "A",
     "El inciso final del numeral 1 del artículo 130 de la Ley 1098 de 2006 dice que el incumplimiento de la orden de descuento hace al empleador o al pagador responsable solidario de las cantidades no descontadas, y que, previo incidente dentro del mismo proceso, se extenderá contra él la orden de pago. La responsabilidad solidaria suma un deudor: el colegio responde por lo que dejó de descontar, pero el padre no queda liberado. Los distractores van a los extremos: uno elimina la responsabilidad del empleador y el otro le traslada toda la deuda. En la CNSC, cuando la norma usa un término técnico como «solidario», la respuesta correcta conserva su sentido exacto.",
     "Ley 1098 de 2006, art. 130", "Empleador que no descuenta: responsable solidario de lo no descontado; el padre sigue obligado.",
     [(L1098, T130b, "Ley 1098 de 2006, art. 130, num. 1, inciso 2")])

caso("C801", "«Ya no tengo obligaciones con él»",
     "En una reunión con la orientadora y la docente directora de grupo, la abuela de un estudiante de octavo cuenta que, por decisión judicial, el padre del niño perdió la patria potestad. Desde entonces el padre dejó de pagar la cuota alimentaria, porque asegura que ya no tiene obligaciones con su hijo. La abuela pregunta si eso es cierto.")
item("caso", "Q930", "C801", "NOR-DERECHOS", 3, "Continuidad de la obligación alimentaria",
     "Según el artículo 132 de la Ley 1098 de 2006, la obligación alimentaria de ese padre",
     [("continúa pese a la pérdida de la patria potestad y termina si el niño es entregado en adopción.",
       "Es correcta. El artículo 132 dice que la suspensión o pérdida de la patria potestad no hace cesar la obligación alimentaria, y que esta termina cuando el niño, la niña o el adolescente es entregado en adopción. Las dos partes de la opción coinciden con la norma."),
      ("terminó con la pérdida de la patria potestad, porque el padre perdió sus derechos sobre el hijo.",
       "Es incorrecta. Es justamente el argumento del padre, y el artículo 132 lo descarta: «no por ello cesará la obligación alimentaria». Perder derechos como la patria potestad no libera de los deberes con el hijo, entre ellos dar alimentos."),
      ("continúa pese a la pérdida de la patria potestad y sigue aunque el niño sea entregado en adopción.",
       "Es incorrecta. Acierta en la primera parte, pero falla en la segunda. El artículo 132 fija un momento en que la obligación termina: cuando el niño es entregado en adopción. Desde ese momento, el deber de alimentos corresponde a los padres adoptantes.")],
     "C",
     "El artículo 132 de la Ley 1098 de 2006 contiene dos reglas. La primera: cuando a los padres se imponga la sanción de suspensión o pérdida de la patria potestad, no por ello cesará la obligación alimentaria. La segunda: esa obligación termina cuando el niño, la niña o el adolescente es entregado en adopción. Las dos opciones que comienzan igual, «continúa pese a la pérdida», solo se distinguen por la segunda regla, y ahí está la clave. Es un ítem de nivel 3 porque exige verificar todas las partes de la opción, no solo la primera. En la CNSC, cuando dos opciones arrancan igual, la diferencia está al final: léalas completas.",
     "Ley 1098 de 2006, art. 132", "Perder la patria potestad no acaba los alimentos; la adopción del niño sí los termina.",
     [(L1098, T132a, "Ley 1098 de 2006, art. 132"), (L1098, T132, "Ley 1098 de 2006, art. 132")])

caso("C802", "El documento firmado",
     "La madre de una estudiante de quinto le muestra a la docente de Tecnología un documento que firmó con el padre de la niña: ella renuncia a pedir alimentos para su hija en el futuro y, a cambio, él le perdona una deuda personal que ella tenía con él. La madre pregunta si ese documento es válido, porque ahora necesita la cuota para los útiles escolares.")
item("caso", "Q931", "C802", "NOR-DERECHOS", 3, "Prohibiciones sobre el derecho de alimentos",
     "Según el artículo 133 de la Ley 1098 de 2006, sobre ese documento se debe concluir que la renuncia",
     [("no vale, porque el derecho a pedir alimentos futuros no se renuncia ni se compensa con deudas.",
       "Es correcta. El artículo 133 dice que el derecho de pedir alimentos no puede renunciarse, y que quien debe alimentos no puede oponer en compensación lo que el demandante le deba. El acuerdo intenta ambas cosas con las cuotas futuras de la niña."),
      ("vale, porque ambos padres la firmaron de manera libre y voluntaria en un mismo documento.",
       "Es incorrecta. La voluntad de las partes no basta cuando la ley prohíbe el acto. El artículo 133 dice que el derecho de pedir alimentos no puede renunciarse, y ese derecho protege a la niña, no a los padres que firmaron el documento."),
      ("vale para las cuotas futuras, porque la ley solo prohíbe renunciar a las cuotas atrasadas.",
       "Es incorrecta. Invierte la regla. El artículo 133 permite renunciar o compensar las pensiones alimentarias atrasadas; lo que prohíbe es renunciar al derecho de pedir alimentos, que es lo que busca el documento respecto de las cuotas futuras.")],
     "B",
     "El artículo 133 de la Ley 1098 de 2006 protege el derecho de alimentos con varias prohibiciones: no puede transmitirse por causa de muerte, ni venderse, cederse ni renunciarse, y quien debe alimentos no puede oponer en compensación lo que el demandante le deba. Como excepción, las pensiones alimentarias atrasadas sí pueden renunciarse o compensarse. El documento del caso renuncia a las cuotas futuras a cambio de perdonar una deuda: choca con las dos prohibiciones. El distractor más peligroso invierte la regla y la excepción. En la CNSC, cuando una norma tiene regla y excepción, identifique cuál se aplica a lo futuro y cuál a lo ya causado.",
     "Ley 1098 de 2006, art. 133", "El derecho a pedir alimentos no se renuncia ni se compensa; solo las cuotas atrasadas admiten renuncia.",
     [(L1098, T133a, "Ley 1098 de 2006, art. 133, inciso 1"), (L1098, T133b, "Ley 1098 de 2006, art. 133, inciso 2")])

# ======================= L232 · Ley 1098, arts. 134 a 138 =======================
T134 = "Los créditos por alimentos a favor de los niños, las niñas y los adolescentes gozan de prelación sobre todos los demás."
T135 = "Con el propósito de hacer efectivo el pago de la cuota alimentaria, cualquiera de los representantes legales del niño, niña o adolescente o el defensor de familia podrán promover, ante los jueces competentes, los procesos que sean necesarios, inclusive los encaminados a la revocación o declaración de la simulación de actos de disposición de bienes del alimentante."
T136 = "En el proceso para la privación de la administración de los bienes del niño, niña o adolescente, el juez podrá decretar la suspensión provisional de las facultades de disposición y de administración de los bienes y la designación de un tutor o un curador, según se trate."
T137a = "Con el informe del defensor de familia sobre el desacuerdo para la restitución internacional del niño, niña o adolescente, el juez de familia iniciará el proceso."
T137b = "El defensor de familia intervendrá en representación del interés del niño, niña o adolescente retenido ilícitamente, sin perjuicio de la actuación del apoderado de la parte interesada."
T138 = "En todos los casos y de manera inmediata a su conocimiento, la autoridad competente"
T138b = "realizar la verificación de la garantía de derechos ordenada en el artículo 51 de esta ley."

caso("C803", "Tres acreedores y un hijo",
     "El padre de un estudiante de noveno debe varios meses de cuota alimentaria y, además, tiene una deuda con un banco y otra con un proveedor de su taller de reparación de computadores. Un juez remató algunos bienes del padre y debe decidir en qué orden se pagan esas deudas con el dinero obtenido.")
item("caso", "Q932", "C803", "NOR-DERECHOS", 2, "Prelación de los créditos por alimentos",
     "Según el artículo 134 de la Ley 1098 de 2006, la deuda que se paga primero es",
     [("la de alimentos del hijo, porque ese crédito tiene prelación sobre todos los demás créditos.",
       "Es correcta. El artículo 134 dice que los créditos por alimentos a favor de los niños, las niñas y los adolescentes gozan de prelación sobre todos los demás. Por eso la cuota alimentaria del estudiante se paga antes que las deudas con el banco y el proveedor."),
      ("la del banco, porque es la deuda más antigua y suele estar respaldada con una garantía.",
       "Es incorrecta. La antigüedad o las garantías ordenan créditos entre adultos en otras normas, pero el artículo 134 pone por encima de todos los créditos por alimentos a favor de los niños. Es un criterio razonable aplicado donde la ley fijó otro."),
      ("ninguna en especial, porque todas las deudas se pagan en proporción a su valor total.",
       "Es incorrecta. Pagar a prorrata trataría igual a todos los acreedores, y el artículo 134 dice lo contrario: los créditos por alimentos de niños, niñas y adolescentes gozan de prelación sobre todos los demás, así que se pagan primero.")],
     "A",
     "El artículo 134 de la Ley 1098 de 2006 es corto y contundente: los créditos por alimentos a favor de los niños, las niñas y los adolescentes gozan de prelación sobre todos los demás. «Prelación» significa que se pagan primero. En el caso, el dinero del remate cubre antes la cuota alimentaria del estudiante y después las deudas con el banco y con el proveedor. Los distractores proponen criterios que existen en otros contextos, como la antigüedad, las garantías o el pago proporcional, pero la ley de infancia los desplaza cuando hay alimentos de un niño. Esta norma concreta el principio de prevalencia de los derechos de los niños, que la CNSC evalúa con frecuencia.",
     "Ley 1098 de 2006, art. 134", "Alimentos de niños: prelación sobre todos los demás créditos.",
     [(L1098, T134, "Ley 1098 de 2006, art. 134")])

caso("C804", "La verificación puede esperar",
     "Siguiendo la ruta institucional, la docente de Tecnología reportó que un estudiante de sexto llega sin alimentarse y con señales de descuido grave. La comisaría de familia recibió el reporte el lunes. El funcionario que lo atendió dijo que hará la verificación de derechos cuando el colegio le envíe, en unos quince días, un informe completo del caso.")
item("caso", "Q933", "C804", "NOR-DERECHOS", 2, "Oportunidad de la verificación de la garantía de derechos",
     "De acuerdo con el artículo 138 de la Ley 1098 de 2006, la verificación de la garantía de derechos debe hacerse",
     [("de manera inmediata al conocimiento del caso, sin esperar el informe completo del colegio.",
       "Es correcta. El artículo 138 dice que, en todos los casos y de manera inmediata a su conocimiento, la autoridad competente deberá realizar la verificación de la garantía de derechos. La autoridad ya conoce el caso desde el lunes; no debe esperar quince días."),
      ("cuando el colegio entregue el informe completo, para contar con toda la información del caso.",
       "Es incorrecta. Es la postura del funcionario. Contar con más información es útil, pero el artículo 138 fija el momento: de manera inmediata a su conocimiento. El informe del colegio puede complementar el proceso, no aplazar la verificación."),
      ("solo si un dictamen médico confirma el descuido, para no actuar sin una prueba suficiente.",
       "Es incorrecta. Agrega una condición que la norma no exige. El artículo 138 ordena la verificación «en todos los casos» y de manera inmediata; justamente la verificación sirve para establecer si los derechos del niño están garantizados.")],
     "C",
     "El artículo 138 de la Ley 1098 de 2006 usa dos expresiones que no dejan margen: «en todos los casos» y «de manera inmediata a su conocimiento». Por eso la autoridad competente, en este caso la comisaría de familia, debe verificar la garantía de derechos del estudiante en cuanto conoce el reporte, sin esperar informes adicionales ni dictámenes. Los distractores proponen condiciones que suenan prudentes, pero aplazan la protección de un niño que llega sin alimentarse. Para la docente, la lógica es la misma: activa la ruta sin esperar certezas. En la CNSC, toda opción que aplace la protección de un menor mientras se reúne información es sospechosa.",
     "Ley 1098 de 2006, art. 138", "Verificación de derechos: en todos los casos y de manera inmediata al conocimiento.",
     [(L1098, T138, "Ley 1098 de 2006, art. 138"), (L1098, T138b, "Ley 1098 de 2006, art. 138")])

ficha = {"id": "F72", "familia": "NOR-DERECHOS", "titulo": "Garantías del crédito alimentario y restitución internacional (Ley 1098, arts. 134 a 137)",
         "lectura": "Los artículos 134 a 137 de la Ley 1098 de 2006 cierran las reglas procesales sobre alimentos y otros asuntos de familia. El artículo 134 da a los créditos por alimentos de niños, niñas y adolescentes prelación sobre todos los demás créditos. El artículo 135 crea una legitimación especial: para hacer efectivo el pago de la cuota alimentaria, cualquiera de los representantes legales del niño o el defensor de familia pueden promover ante los jueces los procesos necesarios, incluso los que buscan revocar o declarar simulados los actos con los que el alimentante se deshace de sus bienes. El artículo 136 permite al juez, en el proceso para privar a alguien de la administración de los bienes del niño, suspender provisionalmente esas facultades y designar un tutor o un curador. El artículo 137 regula la restitución internacional: con el informe del defensor de familia sobre el desacuerdo, el juez de familia inicia el proceso, y el defensor interviene en representación del interés del niño retenido ilícitamente, sin perjuicio del apoderado de la parte interesada.",
         "puntos": ["Prelación (art. 134): los alimentos de los niños se pagan antes que cualquier otro crédito.",
                    "Legitimación (art. 135): cualquier representante legal o el defensor de familia promueven los procesos para cobrar la cuota.",
                    "Bienes del niño (art. 136): el juez puede suspender provisionalmente su administración y designar tutor o curador.",
                    "Restitución internacional (art. 137): el juez de familia inicia el proceso con el informe del defensor de familia."],
         "citas": [{"doc": L1098, "texto": T134, "ubicacion": "Ley 1098 de 2006, art. 134"},
                   {"doc": L1098, "texto": T135, "ubicacion": "Ley 1098 de 2006, art. 135"},
                   {"doc": L1098, "texto": T136, "ubicacion": "Ley 1098 de 2006, art. 136"},
                   {"doc": L1098, "texto": T137a, "ubicacion": "Ley 1098 de 2006, art. 137, inciso 1"},
                   {"doc": L1098, "texto": T137b, "ubicacion": "Ley 1098 de 2006, art. 137, inciso 2"}]}

item("conocimiento", "K143", "F72", "NOR-DERECHOS", 1, "Legitimación para cobrar la cuota alimentaria",
     "Según el artículo 135 de la Ley 1098 de 2006, para hacer efectivo el pago de la cuota alimentaria pueden promover los procesos necesarios",
     [("cualquiera de los representantes legales del niño o el defensor de familia.",
       "Es correcta. El artículo 135 dice que cualquiera de los representantes legales del niño, niña o adolescente o el defensor de familia podrán promover ante los jueces competentes los procesos necesarios para hacer efectivo el pago de la cuota alimentaria."),
      ("solo el defensor de familia, en representación del interés superior del niño.",
       "Es incorrecta. El defensor de familia sí está legitimado, pero no es el único. El artículo 135 usa la conjunción «o» para sumar a cualquiera de los representantes legales del niño; la palabra «solo» excluye a quienes la norma incluye."),
      ("solo el representante legal que tenga el cuidado personal del niño.",
       "Es incorrecta. El artículo 135 habla de «cualquiera de los representantes legales», sin exigir que tenga el cuidado personal, y además legitima al defensor de familia. Restringir la acción a un solo representante va contra el propósito de facilitar el cobro.")],
     "B",
     "El artículo 135 de la Ley 1098 de 2006 se titula «Legitimación especial» porque amplía quiénes pueden actuar para cobrar la cuota alimentaria: cualquiera de los representantes legales del niño, niña o adolescente o el defensor de familia. Pueden promover ante los jueces competentes los procesos necesarios, incluso los que buscan revocar o declarar la simulación de actos con los que el alimentante dispone de sus bienes para evadir el pago. Los dos distractores comparten la misma trampa: la palabra «solo», que reduce una lista abierta a un único actor. En la prueba, cuando la norma dice «cualquiera de… o…», desconfíe de las opciones que restringen con «solo».",
     "Ley 1098 de 2006, art. 135", "Cobrar la cuota: cualquier representante legal o el defensor de familia.",
     [(L1098, T135, "Ley 1098 de 2006, art. 135")])

item("conocimiento", "K144", "F72", "NOR-DERECHOS", 2, "Inicio del proceso de restitución internacional",
     "De acuerdo con el artículo 137 de la Ley 1098 de 2006, en la restitución internacional de un niño retenido ilícitamente",
     [("el juez de familia inicia el proceso con el informe del defensor de familia sobre el desacuerdo.",
       "Es correcta. El artículo 137 dice que, con el informe del defensor de familia sobre el desacuerdo para la restitución internacional, el juez de familia iniciará el proceso. Después, el defensor interviene en representación del interés del niño retenido ilícitamente."),
      ("el defensor de familia inicia el proceso con el informe del juez de familia sobre el desacuerdo.",
       "Es incorrecta. Invierte los papeles. Quien inicia el proceso es el juez de familia; el defensor de familia aporta el informe sobre el desacuerdo y luego interviene en representación del interés del niño retenido ilícitamente."),
      ("el juez de familia inicia el proceso solo cuando el apoderado de la parte interesada lo pide.",
       "Es incorrecta. El artículo 137 menciona al apoderado de la parte interesada, pero no como condición para iniciar: el proceso empieza con el informe del defensor de familia, y la actuación del apoderado se da sin perjuicio de la intervención del defensor.")],
     "A",
     "El artículo 137 de la Ley 1098 de 2006 distribuye funciones en la restitución internacional de niños. El defensor de familia rinde un informe sobre el desacuerdo para la restitución; con ese informe, el juez de familia inicia el proceso. Luego, el defensor de familia interviene en representación del interés del niño, niña o adolescente retenido ilícitamente, sin perjuicio de la actuación del apoderado de la parte interesada. Un distractor invierte los papeles del juez y del defensor; el otro convierte al apoderado en condición para iniciar. En la CNSC son frecuentes estas preguntas de «quién hace qué»: identifique el verbo de cada actor en la norma (informa, inicia, interviene).",
     "Ley 1098 de 2006, art. 137", "Restitución internacional: el defensor informa, el juez de familia inicia, el defensor interviene por el niño.",
     [(L1098, T137a, "Ley 1098 de 2006, art. 137, inciso 1"), (L1098, T137b, "Ley 1098 de 2006, art. 137, inciso 2")])

# ======================= PED-INCL · Decreto 1421 de 2017 =======================
TEXT = "En el evento en que un estudiante se vincule al sistema educativo de manera extemporánea, se contemplará un término no mayor a treinta (30) días para la elaboración de los PIAR y la firma del acta de acuerdo en la institución educativa y la familia"
TTRIM = "Se deberá elaborar durante el primer trimestre del año escolar, se actualizará anualmente y facilitará la entrega pedagógica entre grados."
TINF1 = "Los estudiantes con discapacidad recibirán los mismos informes de seguimiento y retroalimentación que el establecimiento educativo fije en el sistema institucional de evaluación de todos los estudiantes."
TINF2 = "Para aquellos estudiantes en cuyo PIAR se hayan identificado ajustes particulares en el proceso de evaluación de los aprendizajes, al finalizar cada año académico se anexará un informe anual de proceso pedagógico para los estudiantes de preescolar, o de competencias para los estudiantes de básica y media."

caso("C805", "Samuel llega en agosto",
     "En agosto se matricula en grado octavo Samuel, un estudiante con discapacidad auditiva que no estaba escolarizado. La docente de Tecnología, directora de grupo, propone al equipo esperar a enero para elaborar su PIAR, porque la norma dice que se elabora durante el primer trimestre del año escolar. La docente de apoyo no está de acuerdo.")
item("caso", "Q934", "C805", "PED-INCL", 3, "Plazo del PIAR para vinculación extemporánea",
     "Según el Decreto 1421 de 2017 (art. 2.3.3.5.2.3.5 del Decreto 1075 de 2015), con Samuel lo que corresponde es",
     [("elaborar el PIAR y firmar el acta de acuerdo con la familia en un término no mayor a treinta días.",
       "Es correcta. El parágrafo 1 del artículo dice que, si un estudiante se vincula de manera extemporánea, se contemplará un término no mayor a treinta días para elaborar el PIAR y firmar el acta de acuerdo entre la institución y la familia."),
      ("elaborar el PIAR durante el primer trimestre del próximo año escolar, como dice la regla general.",
       "Es incorrecta. Es la propuesta de la directora de grupo: aplica la regla general del primer trimestre a un caso que tiene regla especial. Esperar a enero dejaría a Samuel casi medio año sin apoyos ni ajustes, y el parágrafo 1 fija treinta días."),
      ("elaborar el PIAR en un término no mayor a treinta días y firmar el acta al terminar el año escolar.",
       "Es incorrecta. Acierta en el plazo del PIAR, pero separa la firma del acta. El parágrafo 1 incluye en el mismo término de treinta días la elaboración del PIAR y la firma del acta de acuerdo entre la institución educativa y la familia.")],
     "C",
     "El Decreto 1421 de 2017 fija dos momentos para el PIAR. La regla general dice que se elabora durante el primer trimestre del año escolar y se actualiza anualmente. La regla especial, del parágrafo 1, dice que si el estudiante se vincula al sistema educativo de manera extemporánea, como Samuel en agosto, hay un término no mayor a treinta días para elaborar el PIAR y firmar el acta de acuerdo con la familia. La CNSC suele construir este caso con un docente que aplica la regla general de buena fe. Cuando el caso trae un dato atípico, como una matrícula a mitad de año, busque si la norma tiene una regla especial para él.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.5, parágrafo 1 (Decreto 1421 de 2017)", "Matrícula extemporánea: PIAR y acta de acuerdo en máximo 30 días, no hasta el siguiente año.",
     [(D1421, TEXT, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.5, parágrafo 1 (Decreto 1421 de 2017)"),
      (D1421, TTRIM, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.5 (Decreto 1421 de 2017)")])

caso("C806", "Dos PIAR distintos en décimo",
     "En grado décimo hay dos estudiantes con discapacidad. El PIAR de Laura incluye ajustes en la evaluación de los aprendizajes: lectura en voz alta de las pruebas y más tiempo para resolverlas. El PIAR de Andrés solo incluye ajustes de acceso físico al aula de informática, sin ajustes en la evaluación. Al cierre del año, la docente de Tecnología pregunta qué informes debe preparar para cada uno.")
item("caso", "Q935", "C806", "PED-INCL", 3, "Informe anual de competencias",
     "De acuerdo con el Decreto 1421 de 2017 (art. 2.3.3.5.2.3.7 del Decreto 1075 de 2015), al finalizar el año académico",
     [("ambos reciben los informes del SIEE, y solo Laura lleva el anexo del informe anual de competencias.",
       "Es correcta. El artículo dice que los estudiantes con discapacidad reciben los mismos informes del sistema institucional de evaluación, y que el informe anual de competencias se anexa para quienes tengan en el PIAR ajustes particulares en la evaluación, como Laura."),
      ("ambos reciben los informes del SIEE, y los dos llevan el anexo del informe anual de competencias.",
       "Es incorrecta. Acierta en la primera parte, pero generaliza el anexo. El informe anual de competencias es para los estudiantes en cuyo PIAR se identificaron ajustes particulares en el proceso de evaluación; el PIAR de Andrés solo tiene ajustes de acceso."),
      ("solo Laura recibe los informes del SIEE con el anexo, y Andrés recibe un informe cualitativo aparte.",
       "Es incorrecta. Excluye a Andrés de los informes comunes. El artículo dice que los estudiantes con discapacidad reciben los mismos informes de seguimiento y retroalimentación que el SIEE fije para todos; el anexo se suma, no reemplaza esos informes.")],
     "B",
     "El Decreto 1421 de 2017 combina igualdad y ajuste. Igualdad: los estudiantes con discapacidad reciben los mismos informes de seguimiento y retroalimentación que el sistema institucional de evaluación fije para todos. Ajuste: solo para aquellos en cuyo PIAR se identificaron ajustes particulares en la evaluación de los aprendizajes, al finalizar el año se anexa un informe anual de competencias (o de proceso pedagógico en preescolar). Laura cumple la condición; Andrés no, porque sus ajustes son de acceso. Es nivel 3 porque hay que aplicar la condición a dos estudiantes distintos. En la CNSC, el anexo se suma al informe común; nunca lo reemplaza.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.7 (Decreto 1421 de 2017)", "Informe anual de competencias: solo si el PIAR tiene ajustes en la evaluación; se suma al informe del SIEE.",
     [(D1421, TINF1, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.7, inciso 1 (Decreto 1421 de 2017)"),
      (D1421, TINF2, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.7, inciso 2 (Decreto 1421 de 2017)")])

# ======================= NOR-SIST · Decreto 1965 de 2013, art. 19 =======================
T19 = "De todas las sesiones que adelanten los Comités municipales, distritales y departamentales de Convivencia Escolar se deberá elaborar un acta, la cual deberá contener como mínimo los requisitos establecidos en el artículo 10 del presente Decreto."
T19p = "Los Comités municipales, distritales y departamentales de Convivencia Escolar deberán garantizar el derecho a la intimidad y a la confidencialidad de los datos personales que sean tratados en el marco de las actuaciones que éstos adelanten"

caso("C807", "El acta del comité municipal",
     "La docente de Tecnología fue invitada a una sesión extraordinaria del Comité Municipal de Convivencia Escolar de Yopal para presentar un proyecto de ciudadanía digital. En la sesión se analizaron casos de ciberacoso con nombres de estudiantes. Un integrante propone no elaborar acta porque la sesión fue extraordinaria; otro propone publicar el acta completa en la página de la Secretaría para que la comunidad la conozca.")
item("caso", "Q936", "C807", "NOR-SIST", 3, "Actas y confidencialidad en los comités territoriales de convivencia",
     "Según el artículo 19 del Decreto 1965 de 2013, lo que corresponde es",
     [("elaborar el acta de la sesión y garantizar la confidencialidad de los datos personales de los estudiantes.",
       "Es correcta. El artículo 19 exige elaborar un acta de todas las sesiones de los comités municipales, y su parágrafo les ordena garantizar la intimidad y la confidencialidad de los datos personales tratados. Las dos propuestas del caso desconocen una de estas reglas."),
      ("omitir el acta por tratarse de una sesión extraordinaria y proteger los datos personales de los estudiantes.",
       "Es incorrecta. Acierta en proteger los datos, pero omite el acta. El artículo 19 dice «de todas las sesiones», sin distinguir entre ordinarias y extraordinarias; la confidencialidad se garantiza dentro del acta, no eliminándola."),
      ("elaborar el acta de la sesión y publicarla completa para garantizar la transparencia ante la comunidad.",
       "Es incorrecta. Acierta en elaborar el acta, pero publicarla completa expondría los nombres de estudiantes en casos de ciberacoso. El parágrafo del artículo 19 obliga al comité a garantizar la intimidad y la confidencialidad de los datos personales.")],
     "A",
     "El artículo 19 del Decreto 1965 de 2013 fija dos deberes para los comités municipales, distritales y departamentales de convivencia escolar. Primero, de todas sus sesiones se debe elaborar un acta con, como mínimo, los requisitos del artículo 10 del mismo decreto. Segundo, su parágrafo los obliga a garantizar el derecho a la intimidad y a la confidencialidad de los datos personales tratados en sus actuaciones. Cada propuesta del caso cumple un deber y viola el otro; por eso es nivel 3. La palabra «todas» descarta la excepción de la sesión extraordinaria. En la CNSC, la transparencia nunca justifica exponer datos de estudiantes involucrados en situaciones de convivencia.",
     "Decreto 1965 de 2013, art. 19", "Comités territoriales: acta de todas las sesiones y confidencialidad de los datos personales.",
     [(D1965, T19, "Decreto 1965 de 2013, art. 19"), (D1965, T19p, "Decreto 1965 de 2013, art. 19, parágrafo")])

# ======================= DIS-CTS · Orientaciones Curriculares, formas de pensar =======================
TPC1 = "El pensamiento crítico entendido como un proceso de juicio intencional, autorregulado que tiene como propósito la búsqueda de la verdad, la objetividad, la integridad y la imparcialidad"
TPC2 = "desarrollar habilidades para confiar en la razón y estar bien informado, pero a la vez, ser inquisitivo, de mente abierta y flexible, justo a la hora de evaluar, confrontar los sesgos personales con honestidad, emitir juicios con prudencia"

caso("C808", "El cargador milagroso",
     "En grado décimo circula un video viral que promete que un cargador solar de bolsillo carga un celular en cinco minutos. La docente de Tecnología pide a los estudiantes buscar fuentes confiables sobre el producto, contrastar los datos técnicos con lo que afirma el anuncio, reconocer si su preferencia por la marca influye en su opinión y emitir un juicio prudente sobre la promesa.")
item("caso", "Q937", "C808", "DIS-CTS", 2, "Formas de pensar en Tecnología e Informática",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), la actividad desarrolla principalmente el",
     [("pensamiento crítico, porque los estudiantes evalúan la promesa bien informados y confrontan sus sesgos.",
       "Es correcta. Las Orientaciones describen el pensamiento crítico como un juicio intencional y autorregulado que busca la verdad y la objetividad, y piden desarrollar habilidades para estar bien informado, confrontar los sesgos personales y emitir juicios con prudencia, como en la actividad."),
      ("pensamiento de diseño, porque los estudiantes se ponen en la piel del usuario final del cargador.",
       "Es incorrecta. Empatizar con el usuario final es la primera fase del pensamiento de diseño, que sigue con definir, idear, prototipar y evaluar una solución. En la actividad no se diseña ni se prototipa nada: se evalúa la veracidad de una afirmación."),
      ("pensamiento sistémico, porque los estudiantes analizan el cargador como sistema de entradas y salidas.",
       "Es incorrecta. El pensamiento sistémico analiza las partes de un todo y sus relaciones, como entradas, procesos y salidas. Sería la respuesta si la actividad pidiera explicar cómo funciona el cargador, pero aquí el foco es juzgar con objetividad una promesa publicitaria.")],
     "C",
     "Las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) proponen cinco formas de pensar: tecnológico, de diseño, computacional, crítico y sistémico. El pensamiento crítico se entiende como un proceso de juicio intencional y autorregulado que busca la verdad, la objetividad, la integridad y la imparcialidad; en el área implica estar bien informado, ser inquisitivo, confrontar los sesgos personales con honestidad y emitir juicios con prudencia. La actividad reúne esos rasgos: buscar fuentes, contrastar datos, reconocer la preferencia por la marca y juzgar con prudencia. Para la prueba, identifique el verbo central de la actividad: evaluar una afirmación es crítico; diseñar una solución es diseño; explicar un funcionamiento es sistémico.",
     "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 3.2.1, formas de pensar en T&I",
     "Evaluar una promesa con fuentes y controlando los propios sesgos = pensamiento crítico.",
     [(OC, TPC1, "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), formas de pensar en T&I: pensamiento crítico"),
      (OC, TPC2, "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), formas de pensar en T&I: pensamiento crítico")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
MOTIVO = ""
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F72" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F72" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
