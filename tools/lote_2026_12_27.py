"""Lote 2026-12-27 (lecturas L218, L220, L222, L225, L227; ficha F71 sobre L222, regímenes de tarifas de la Ley 115).

Siguen omitidas por vigencia las lecturas L210, L212-L215 (Ley 1878 de 2018, Ley 715 de 2001), L217 y L219
(Ley 1098, arts. 108-112, trámite de adopción y alimentos modificado por la Ley 1878 de 2018).
De la L220 no se pregunta el art. 200 (remite al art. 8 de la Ley 60 de 1993, derogada por la Ley 715 de 2001).
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"
FECHA = "2026-12-27"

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


# ======================= L218 · Ley 115, arts. 193 a 197 =======================
T193p = "Los funcionarios del Ministerio de Educación Nacional, de las secretarías de Educación departamentales, distritales y municipales o de los organismos que hagan sus veces, que ejerzan funciones de carácter administrativo, de inspección y de vigilancia, no podrán crear establecimientos educativos de carácter privado ni desempeñarse como directivos de ellos mientras ocupen un cargo en la administración educativa estatal."
T193a = "Tener licencia de funcionamiento que autorice la prestación del servicio educativo, expedida por la Secretaría de Educación departamental o distrital, o el organismo que haga sus veces, según el caso"
T193b = "Presentar ante la Secretaría de Educación respectiva un proyecto educativo institucional que responda a las necesidades de la comunidad educativa de la región"
T194 = "Todos los establecimientos educativos privados aprobados con antelación a la presente Ley, podrán continuar funcionando y tendrán un plazo de tres (3) años para elaborar y comenzar a aplicar su proyecto educativo institucional."
T196 = "El régimen laboral legal aplicable a las relaciones laborales y a las prestaciones sociales de los educadores de establecimientos educativos privados será el del Código Sustantivo del Trabajo."
T197 = "El salario que devenguen los educadores en establecimientos privados no podrá ser inferior al ochenta por ciento (80%) del señalado para igual categoría a quienes laboren en el sector oficial. La misma proporción regirá para los educadores por horas."

caso("C773", "Un funcionario quiere abrir un colegio de robótica",
     "Un profesional de la Secretaría de Educación de Yopal que ejerce funciones de inspección y vigilancia le cuenta a la docente de Tecnología que quiere fundar un colegio privado con énfasis en robótica mientras sigue en su cargo. Dice que tramitará la licencia de funcionamiento y presentará el proyecto educativo institucional, y que, para evitar problemas, nombrará a otra persona como rectora.")
item("caso", "Q902", "C773", "NOR-SERV", 3, "Prohibición para funcionarios de la administración educativa",
     "Según el artículo 193 de la Ley 115 de 1994, lo que corresponde decirle al funcionario es que",
     [("no puede crear el colegio privado mientras ocupe ese cargo en la administración educativa estatal.",
       "Es correcta. El parágrafo del artículo 193 prohíbe a los funcionarios de las secretarías que ejercen inspección y vigilancia crear establecimientos privados mientras ocupen el cargo. La prohibición cubre la creación del colegio, no solo el cargo de directivo."),
      ("puede crear el colegio si cumple los requisitos, siempre que no sea él quien ocupe la rectoría.",
       "Es incorrecta. Es una verdad a medias: el parágrafo prohíbe dos cosas, crear el establecimiento y desempeñarse como directivo. Nombrar a otra persona como rectora resuelve solo la segunda prohibición; la creación del colegio sigue prohibida mientras ocupe el cargo."),
      ("puede crear el colegio porque la licencia y el proyecto educativo son los únicos requisitos legales.",
       "Es incorrecta. La licencia y el proyecto educativo institucional son los requisitos generales para que los particulares funden establecimientos, pero el parágrafo agrega una prohibición especial para quienes ejercen inspección y vigilancia en la administración educativa estatal.")],
     "C",
     "El artículo 193 de la Ley 115 de 1994 fija dos requisitos para que los particulares funden establecimientos educativos: la licencia de funcionamiento y el proyecto educativo institucional. Su parágrafo, sin embargo, establece una prohibición especial: los funcionarios del Ministerio o de las secretarías que ejerzan funciones administrativas, de inspección y de vigilancia no podrán crear establecimientos privados ni desempeñarse como directivos de ellos mientras ocupen un cargo en la administración educativa estatal. Son dos prohibiciones independientes. La trampa del caso es creer que basta con no ser el rector. En la CNSC, cuando una norma enumera dos conductas prohibidas, evitar una sola no basta.",
     "Ley 115 de 1994, art. 193, parágrafo", "Quien ejerce inspección y vigilancia no crea colegios privados ni los dirige mientras ocupe el cargo.",
     [(L115, T193p, "Ley 115 de 1994, art. 193, parágrafo")])

caso("C774", "Tres ingenieros y un colegio técnico",
     "La docente de Tecnología de una institución oficial de Yopal asesora a tres ingenieros, ninguno vinculado a la administración educativa, que quieren fundar un colegio privado con énfasis en electrónica. Uno cree que basta con registrar el proyecto ante el Ministerio de Educación; otro, que pueden abrir ya y elaborar el proyecto educativo institucional en los tres años siguientes, como hicieron otros colegios.")
item("caso", "Q903", "C774", "NOR-SERV", 3, "Requisitos para fundar un establecimiento educativo privado",
     "De acuerdo con los artículos 193 y 194 de la Ley 115 de 1994, para fundar el nuevo colegio los ingenieros deben",
     [("tener licencia de funcionamiento de la Secretaría de Educación y presentarle allí su proyecto educativo.",
       "Es correcta. El artículo 193 exige a los particulares dos requisitos: la licencia de funcionamiento expedida por la Secretaría de Educación departamental o distrital, o quien haga sus veces, y presentar ante la Secretaría respectiva un proyecto educativo institucional."),
      ("obtener la licencia de la Secretaría de Educación y elaborar el proyecto educativo en los tres años siguientes.",
       "Es incorrecta. El plazo de tres años del artículo 194 es para los establecimientos privados aprobados antes de la Ley 115, no para los que se fundan después. Es la norma correcta aplicada al caso equivocado; un colegio nuevo presenta su proyecto desde el inicio."),
      ("registrar su proyecto educativo ante el Ministerio de Educación y obtener allí la licencia de funcionamiento.",
       "Es incorrecta. El artículo 193 ubica la licencia de funcionamiento y la presentación del proyecto educativo en la Secretaría de Educación departamental o distrital, o el organismo que haga sus veces, no en el Ministerio de Educación Nacional.")],
     "A",
     "Los particulares pueden fundar establecimientos educativos con dos requisitos del artículo 193 de la Ley 115 de 1994: tener licencia de funcionamiento expedida por la Secretaría de Educación departamental o distrital, o el organismo que haga sus veces, y presentar ante la Secretaría respectiva un proyecto educativo institucional que responda a las necesidades de la comunidad educativa de la región. El artículo 194 da un plazo de tres años para elaborar el proyecto, pero solo a los establecimientos privados aprobados antes de la ley. La CNSC suele usar esta trampa: una regla de transición se presenta como si fuera la regla general. Antes de elegir, verifique a quién se dirige cada norma.",
     "Ley 115 de 1994, arts. 193 y 194", "Colegio privado nuevo: licencia de la Secretaría + proyecto educativo ante la Secretaría. Los 3 años eran para los ya aprobados.",
     [(L115, T193a, "Ley 115 de 1994, art. 193, literal a"), (L115, T193b, "Ley 115 de 1994, art. 193, literal b"),
      (L115, T194, "Ley 115 de 1994, art. 194")])

caso("C775", "La oferta del colegio privado",
     "Un colegio privado de Yopal ofrece a un ingeniero, licenciado en Tecnología, dictar clases de programación por horas. Para revisar la oferta, el ingeniero toma como referencia un valor hipotético: un educador oficial de igual categoría recibe $40.000 por hora. El colegio le ofrece $30.000 por hora y afirma que la norma de remuneración mínima no se aplica a quienes trabajan por horas.")
item("caso", "Q904", "C775", "RC-FORM", 2, "Calcular un porcentaje mínimo a partir de una norma",
     "Con base en el artículo 197 de la Ley 115 de 1994 y el valor hipotético del caso, la conclusión correcta es que la oferta",
     [("no cumple, porque el mínimo por hora es $32.000, el 80 % de $40.000.",
       "Es correcta. El artículo 197 fija el mínimo en el ochenta por ciento del salario oficial de igual categoría y aclara que la misma proporción rige para los educadores por horas. El 80 % de $40.000 es $32.000, y $30.000 queda por debajo de ese mínimo."),
      ("sí cumple, porque el mínimo por hora es $8.000, el 20 % de $40.000.",
       "Es incorrecta. Confunde el porcentaje mínimo con la diferencia permitida. El ochenta por ciento es lo mínimo que debe pagarse; el veinte por ciento es lo máximo en que puede quedar por debajo del salario oficial. Calcular el 20 % invierte la operación."),
      ("sí cumple, porque la regla del 80 % no se aplica a los docentes por horas.",
       "Es incorrecta. Acepta el argumento del colegio sin verificarlo. El artículo 197 dice de forma expresa que la misma proporción regirá para los educadores por horas, de modo que el mínimo del ochenta por ciento también se aplica a la oferta.")],
     "B",
     "El artículo 197 de la Ley 115 de 1994 establece que el salario de los educadores en establecimientos privados no podrá ser inferior al ochenta por ciento del señalado para igual categoría en el sector oficial, y que la misma proporción rige para los educadores por horas. Con el valor hipotético del caso, el mínimo es 0,8 × 40.000 = 32.000 pesos por hora. La oferta de 30.000 pesos queda 2.000 pesos por debajo. En razonamiento cuantitativo, el error más frecuente con porcentajes mínimos es calcular la parte que falta en lugar de la parte que se garantiza; antes de operar, identifique a qué cantidad se refiere el porcentaje.",
     "Ley 115 de 1994, art. 197", "Privados: mínimo el 80 % del salario oficial de igual categoría, también por horas (0,8 × valor oficial).",
     [(L115, T197, "Ley 115 de 1994, art. 197")])

caso("C776", "Un colega pasa al sector privado",
     "Un docente de Informática deja su plaza provisional en una institución oficial de Yopal y es contratado por un colegio privado. Le pregunta a la docente de Tecnología qué régimen laboral regirá ahora su contrato y sus prestaciones sociales, porque en la sala de profesores le dijeron cosas distintas.")
item("caso", "Q905", "C776", "LC-LIT", 1, "Identificar información explícita en un texto normativo",
     "Según el artículo 196 de la Ley 115 de 1994, las relaciones laborales y las prestaciones sociales de los educadores privados se rigen por",
     [("el Código Sustantivo del Trabajo.",
       "Es correcta. El artículo 196 dice de manera literal que el régimen laboral legal aplicable a las relaciones laborales y a las prestaciones sociales de los educadores de establecimientos privados será el del Código Sustantivo del Trabajo."),
      ("el Estatuto Docente del sector oficial.",
       "Es incorrecta. El estatuto de profesionalización docente rige a los educadores vinculados al servicio educativo estatal. El artículo 196 remite a otra norma para los educadores de establecimientos privados, por lo que esta opción cambia el dato del texto."),
      ("el contrato de matrícula del colegio.",
       "Es incorrecta. El contrato de matrícula es el que se celebra con los alumnos o educandos, según el artículo 201 de la misma ley. No regula la relación laboral del docente, que el artículo 196 remite al Código Sustantivo del Trabajo.")],
     "A",
     "Esta pregunta evalúa la lectura literal: ubicar un dato que el texto dice de forma explícita. El artículo 196 de la Ley 115 de 1994, en el capítulo sobre régimen laboral y de contratación de los establecimientos privados, dispone que el régimen laboral legal aplicable a las relaciones laborales y a las prestaciones sociales de los educadores privados es el del Código Sustantivo del Trabajo. Las opciones incorrectas traen normas reales pero de otro ámbito: el estatuto de los docentes oficiales y el contrato de matrícula de los estudiantes. En lectura crítica, cuando todas las opciones suenan conocidas, vuelva al texto y busque la palabra exacta que responde la pregunta.",
     "Ley 115 de 1994, art. 196", "Educadores privados: Código Sustantivo del Trabajo.",
     [(L115, T196, "Ley 115 de 1994, art. 196")])

# ======================= L220 · Ley 115, arts. 198, 199 y 201 =======================
T198 = "Los establecimientos educativos privados, salvo las excepciones previstas en la ley, sólo podrán vincular a su planta docente personas de reconocida idoneidad ética y pedagógica, con título en educación, expedido por una universidad o una institución de educación superior."
T198p = "Los establecimientos educativos privados podrán contratar profesionales con título universitario para que dicten cátedras relacionadas con su profesión o especialidad en la educación básica y media, siendo responsabilidad de dichas instituciones la correspondiente preparación pedagógica."
T198e = "También podrán contratar educadores que provengan del exterior, si reúnen las mismas calidades exigidas para el ejercicio de la docencia en el país. Estos últimos no tendrán que homologar el título para ejercer la cátedra."
T199 = "Los establecimientos educativos bilingües privados podrán contratar personas nacionales o extranjeras, que posean título universitario distinto al de profesional en educación para la enseñanza del segundo idioma o de asignaturas en dicho idioma, siempre y cuando el establecimiento educativo se comprometa a proveer los medios para la preparación pedagógica de este personal."
T201a = "Serán parte integrante del contrato, el proyecto educativo institucional y el reglamento interno o manual de convivencia del establecimiento educativo."
T201b = "En ningún caso este contrato podrá incluir condiciones que violen los derechos fundamentales de los educandos"
T201c = "mediante contrato que se regirá por las reglas del derecho privado."

caso("C777", "Una ingeniera para la clase de programación",
     "Un colegio privado de Yopal quiere contratar a una ingeniera de sistemas, sin título en educación, para dictar Programación en la educación media. El rector consulta a la docente de Tecnología de una institución oficial vecina, que conoce la Ley 115. Un miembro del consejo directivo del colegio afirma que la ley solo permite vincular personas con título en educación.")
item("caso", "Q906", "C777", "NOR-SERV", 3, "Contratación de profesionales no licenciados en colegios privados",
     "Según el artículo 198 de la Ley 115 de 1994, la respuesta acertada para el rector es que el colegio",
     [("puede contratarla para esa cátedra y le corresponde al colegio su preparación pedagógica.",
       "Es correcta. El parágrafo del artículo 198 permite a los privados contratar profesionales con título universitario para cátedras relacionadas con su profesión en básica y media, y asigna a la institución la responsabilidad de la preparación pedagógica correspondiente."),
      ("puede contratarla para esa cátedra si ella acredita antes su formación pedagógica.",
       "Es incorrecta. Acierta en que la contratación es posible, pero traslada la carga a la profesional. El parágrafo dice que la preparación pedagógica es responsabilidad de la institución, no un requisito previo que deba acreditar la ingeniera."),
      ("no puede contratarla, porque la ley solo permite vincular docentes con título en educación.",
       "Es incorrecta. Es la regla general del artículo 198, pero el mismo artículo la limita con «salvo las excepciones previstas en la ley» y su parágrafo abre la excepción para profesionales que dicten cátedras de su profesión en básica y media.")],
     "B",
     "El artículo 198 de la Ley 115 de 1994 tiene una regla general y una excepción. La regla: los establecimientos privados solo vinculan a su planta docente personas con título en educación, salvo las excepciones previstas en la ley. La excepción, en el parágrafo: pueden contratar profesionales con título universitario para que dicten cátedras relacionadas con su profesión o especialidad en la educación básica y media, y la preparación pedagógica es responsabilidad de la institución. Programación es una cátedra relacionada con la ingeniería de sistemas. En la CNSC, cuando dos opciones aceptan la contratación, la diferencia está en quién asume la obligación que fija la norma.",
     "Ley 115 de 1994, art. 198 y parágrafo", "Privados: profesional sin título en educación para cátedras de su profesión; la formación pedagógica la asume el colegio.",
     [(L115, T198p, "Ley 115 de 1994, art. 198, parágrafo"), (L115, T198, "Ley 115 de 1994, art. 198")])

caso("C778", "Un docente de robótica que llega del exterior",
     "Un colegio privado de Yopal quiere contratar a un educador venezolano para su programa de robótica. El educador reúne las mismas calidades que se exigen en Colombia para ejercer la docencia. La coordinadora del colegio le pide a la docente de Tecnología, que fue su compañera de maestría, una opinión sobre si debe homologar su título antes de empezar la cátedra.")
item("caso", "Q907", "C778", "NOR-SERV", 2, "Contratación de educadores que provienen del exterior",
     "De acuerdo con el parágrafo del artículo 198 de la Ley 115 de 1994, el colegio privado",
     [("puede contratarlo y él no tiene que homologar el título para ejercer la cátedra.",
       "Es correcta. El parágrafo permite contratar educadores que provengan del exterior si reúnen las mismas calidades exigidas en el país, y precisa que estos no tendrán que homologar el título para ejercer la cátedra. El caso dice que reúne esas calidades."),
      ("puede contratarlo, pero él tiene que homologar el título antes de ejercer la cátedra.",
       "Es incorrecta. Acierta en que el colegio puede contratarlo, pero añade un requisito que el parágrafo excluye de forma expresa: los educadores que provienen del exterior y reúnen las calidades exigidas no tienen que homologar el título."),
      ("solo puede contratarlo si el colegio se declara bilingüe y le ofrece formación pedagógica.",
       "Es incorrecta. Mezcla la regla del artículo 199, propia de los establecimientos bilingües y del personal sin título en educación, con el caso de un educador extranjero que reúne las calidades exigidas, regulado en el parágrafo del artículo 198.")],
     "A",
     "El parágrafo del artículo 198 de la Ley 115 de 1994 regula dos situaciones de los colegios privados. La primera es la contratación de profesionales con título universitario para cátedras relacionadas con su profesión. La segunda es la de educadores que provienen del exterior: pueden ser contratados si reúnen las mismas calidades exigidas para el ejercicio de la docencia en el país, y no tendrán que homologar el título para ejercer la cátedra. La condición que importa es reunir las calidades, y el caso la da por cumplida. En preguntas de la CNSC, identifique primero el supuesto exacto del caso y luego busque la regla que le corresponde, sin traer requisitos de otros artículos.",
     "Ley 115 de 1994, art. 198, parágrafo", "Educador del exterior con las mismas calidades: se contrata sin homologar el título para la cátedra.",
     [(L115, T198e, "Ley 115 de 1994, art. 198, parágrafo")])

caso("C779", "El colegio bilingüe busca profesora de inglés técnico",
     "Un colegio bilingüe privado de Yopal quiere contratar a una ingeniera británica, sin título en educación, para enseñar Tecnología en inglés. En una reunión de área en la que participa como invitada la docente de Tecnología de una institución oficial, se discute qué condición pone la Ley 115 para esa contratación.")
item("caso", "Q908", "C779", "LC-LIT", 2, "Identificar la condición que impone un texto normativo",
     "Según el artículo 199 de la Ley 115 de 1994, el colegio bilingüe puede contratar a la ingeniera siempre y cuando",
     [("se comprometa a proveer los medios para la preparación pedagógica de ese personal.",
       "Es correcta. El artículo 199 permite contratar personas con título universitario distinto al de profesional en educación para asignaturas en el segundo idioma, siempre y cuando el establecimiento se comprometa a proveer los medios para su preparación pedagógica."),
      ("verifique antes que la profesional haya homologado en Colombia su título universitario.",
       "Es incorrecta. El artículo 199 no menciona la homologación del título. Esta opción trae un tema que aparece en el parágrafo del artículo 198, y allí precisamente para decir que ciertos educadores del exterior no tienen que homologar."),
      ("demuestre que en el país no hay licenciados en Tecnología con dominio del inglés.",
       "Es incorrecta. El artículo 199 no condiciona la contratación a la falta de licenciados en el país. Es una condición razonable a primera vista, pero el texto no la contiene; la única condición expresa es el compromiso con la preparación pedagógica.")],
     "C",
     "Esta pregunta evalúa la lectura literal de una condición. El artículo 199 de la Ley 115 de 1994 permite a los establecimientos bilingües privados contratar personas nacionales o extranjeras con título universitario distinto al de profesional en educación, para enseñar el segundo idioma o asignaturas en ese idioma. La expresión «siempre y cuando» introduce la condición: que el establecimiento se comprometa a proveer los medios para la preparación pedagógica de ese personal. Las opciones incorrectas traen condiciones razonables que el texto no contiene. En lectura crítica, ubique el conector que introduce la condición y no agregue requisitos por sentido común.",
     "Ley 115 de 1994, art. 199", "Bilingües privados: profesional no licenciado para asignaturas en el idioma, si el colegio provee su preparación pedagógica.",
     [(L115, T199, "Ley 115 de 1994, art. 199")])

caso("C780", "Una cláusula firmada por los padres",
     "El contrato de matrícula de un colegio privado de Yopal incluye una cláusula, aceptada y firmada por los padres, según la cual el colegio puede revisar sin aviso los celulares de los estudiantes y publicar en su página los mensajes que considere ofensivos. Una madre, invitada a una charla de ciudadanía digital que dicta la docente de Tecnología, pregunta si esa cláusula es válida.")
item("caso", "Q909", "C780", "LC-INF", 3, "Relacionar dos enunciados de un texto para inferir su alcance",
     "A partir del artículo 201 de la Ley 115 de 1994, la inferencia válida sobre esa cláusula es que",
     [("aunque el contrato se rija por el derecho privado, no puede incluir condiciones que violen derechos fundamentales.",
       "Es correcta. El artículo 201 dice que el contrato se rige por las reglas del derecho privado y, en el mismo texto, que en ningún caso podrá incluir condiciones que violen los derechos fundamentales de los educandos. Una cláusula firmada no supera ese límite."),
      ("es válida, porque el contrato se rige por el derecho privado y los padres la aceptaron de forma voluntaria.",
       "Es incorrecta. Toma solo la primera parte del artículo 201, la del derecho privado, y omite el límite expreso: en ningún caso el contrato podrá incluir condiciones que violen derechos fundamentales. La firma de los padres no convierte en válida esa condición."),
      ("solo sería válida si se incluyera en el manual de convivencia, porque ese manual queda por fuera del contrato de matrícula.",
       "Es incorrecta. El artículo 201 dice lo contrario: el proyecto educativo y el manual de convivencia son parte integrante del contrato. Además, trasladar la cláusula al manual no la libraría del límite de los derechos fundamentales de los educandos.")],
     "A",
     "El artículo 201 de la Ley 115 de 1994 tiene tres partes que deben leerse juntas. Primero, la matrícula en los colegios privados se renueva mediante un contrato que se rige por las reglas del derecho privado. Segundo, el proyecto educativo institucional y el manual de convivencia son parte integrante de ese contrato. Tercero, en ningún caso el contrato podrá incluir condiciones que violen los derechos fundamentales de los educandos. La expresión «en ningún caso» funciona como límite a la autonomía de las partes. Esta pregunta evalúa cómo se articulan las partes de un texto: una inferencia válida no puede apoyarse en una oración e ignorar la que la limita.",
     "Ley 115 de 1994, art. 201", "Contrato de matrícula privado: derecho privado + PEI y manual integrados, pero nunca condiciones que violen derechos fundamentales.",
     [(L115, T201b, "Ley 115 de 1994, art. 201"), (L115, T201a, "Ley 115 de 1994, art. 201"), (L115, T201c, "Ley 115 de 1994, art. 201")])

# ======================= L222 · Ley 115, art. 202 (ficha F71 + 2 casos) =======================
T202reg = "Libertad regulada, según el cual los establecimientos que se ajusten a los criterios fijados por el Gobierno Nacional, a través del Ministerio de Educación Nacional, sólo requieren para poner en vigencia las tarifas, comunicarlas a la autoridad competente con sesenta (60) días calendario de anticipación, acompañadas del estudio de costos correspondiente."
T202vig = "Libertad vigilada, según el cual los diferentes servicios que ofrece un establecimiento serán evaluados y clasificados en categorías por el Ministerio de Educación Nacional, en cuyo caso las tarifas entrarán en vigencia sin otro requisito que el de observar los rangos de valores preestablecidos para cada categoría de servicio, por la autoridad competente."
T202con = "Régimen controlado, según el cual la autoridad competente fija las tarifas al establecimiento educativo privado, bien por sometimiento voluntario de éste o por determinación del Ministerio de Educación Nacional, cuando lo considere necesario para evitar abusos del régimen de libertad."
T202a = "Las tarifas no podrán trasladar a los usuarios los costos de una gestión ineficiente"
T202b = "Las tarifas podrán tener en cuenta principios de solidaridad social o redistribución económica para brindar mejores oportunidades de acceso y permanencia en el servicio a los usuarios de menores ingresos"
T202c = "Las tarifas establecidas para matrículas, pensiones y cobros periódicos deberán ser explícitas, simples y con denominación precisa."

ficha = {"id": "F71", "familia": "NOR-SERV", "titulo": "Tarifas de los colegios privados (Ley 115, art. 202)",
         "lectura": "El artículo 202 de la Ley 115 de 1994 regula cómo se fijan las tarifas de matrículas, pensiones y cobros periódicos en los establecimientos educativos privados. Cada colegio debe llevar los registros contables necesarios para establecer sus costos. La ley fija criterios para calcular las tarifas: recuperar los costos del servicio sin trasladar a los usuarios los costos de una gestión ineficiente; la posibilidad de aplicar principios de solidaridad social o redistribución económica a favor de los usuarios de menores ingresos; tarifas explícitas, simples y con denominación precisa, que permitan compararlas con las de otros colegios, y tarifas que permitan usar tecnologías y sistemas administrativos de calidad. Además define tres regímenes: libertad regulada (el colegio comunica las tarifas a la autoridad con sesenta días calendario de anticipación y el estudio de costos), libertad vigilada (el Ministerio clasifica los servicios en categorías y las tarifas solo deben respetar los rangos de cada categoría) y régimen controlado (la autoridad competente fija las tarifas, por sometimiento voluntario del colegio o por decisión del Ministerio para evitar abusos).",
         "puntos": ["Libertad regulada: comunicar las tarifas con 60 días calendario de anticipación, con el estudio de costos.",
                    "Libertad vigilada: el Ministerio clasifica los servicios en categorías; las tarifas respetan los rangos de cada una.",
                    "Régimen controlado: la autoridad fija las tarifas (sometimiento voluntario o decisión del Ministerio para evitar abusos).",
                    "Criterios: no trasladar costos de una gestión ineficiente; solidaridad con usuarios de menores ingresos; tarifas explícitas y comparables."],
         "citas": [{"doc": L115, "texto": T202reg, "ubicacion": "Ley 115 de 1994, art. 202, numeral 1"},
                   {"doc": L115, "texto": T202vig, "ubicacion": "Ley 115 de 1994, art. 202, numeral 2"},
                   {"doc": L115, "texto": T202con, "ubicacion": "Ley 115 de 1994, art. 202, numeral 3"}]}

item("conocimiento", "K141", "F71", "NOR-SERV", 1, "Régimen de libertad regulada",
     "Según el artículo 202 de la Ley 115 de 1994, en el régimen de libertad regulada, para poner en vigencia sus tarifas el colegio privado debe",
     [("comunicarlas a la autoridad competente con sesenta días calendario de anticipación y el estudio de costos.",
       "Es correcta. El numeral 1 del artículo 202 dice que en libertad regulada los establecimientos solo requieren comunicar las tarifas a la autoridad competente con sesenta días calendario de anticipación, acompañadas del estudio de costos correspondiente."),
      ("respetar los rangos de valores que la autoridad preestableció para la categoría de servicio en que fue clasificado.",
       "Es incorrecta. Describe el régimen de libertad vigilada del numeral 2, en el que el Ministerio clasifica los servicios en categorías y las tarifas entran en vigencia observando los rangos preestablecidos para cada categoría."),
      ("esperar a que la autoridad competente le fije las tarifas, por sometimiento voluntario del colegio.",
       "Es incorrecta. Describe el régimen controlado del numeral 3, en el que la autoridad competente fija las tarifas, bien por sometimiento voluntario del establecimiento o por determinación del Ministerio para evitar abusos.")],
     "B",
     "El artículo 202 de la Ley 115 de 1994 define tres regímenes para las tarifas de los colegios privados y cada uno tiene una marca propia. En la libertad regulada, el colegio comunica sus tarifas a la autoridad competente con sesenta días calendario de anticipación, con el estudio de costos, y puede aplicarlas salvo que sean objetadas. En la libertad vigilada, el Ministerio clasifica los servicios en categorías y las tarifas respetan los rangos de cada una. En el régimen controlado, la autoridad fija las tarifas. Para recordarlo: regulada = comunicar; vigilada = categorías y rangos; controlado = la autoridad fija.",
     "Ley 115 de 1994, art. 202, numeral 1", "Regulada: comunicar con 60 días + estudio de costos. Vigilada: rangos por categoría. Controlado: la autoridad fija.",
     [(L115, T202reg, "Ley 115 de 1994, art. 202, numeral 1")])

item("conocimiento", "K142", "F71", "NOR-SERV", 2, "Régimen controlado de tarifas",
     "De acuerdo con el artículo 202 de la Ley 115 de 1994, un colegio privado puede quedar en el régimen controlado",
     [("por sometimiento voluntario o porque el Ministerio lo determine para evitar abusos del régimen de libertad.",
       "Es correcta. El numeral 3 del artículo 202 prevé las dos vías: la autoridad competente fija las tarifas bien por sometimiento voluntario del establecimiento o por determinación del Ministerio, cuando lo considere necesario para evitar abusos del régimen de libertad."),
      ("solo por decisión del Ministerio, cuando este lo considere necesario para evitar abusos en las tarifas de los colegios.",
       "Es incorrecta. Es una verdad a medias: el Ministerio puede determinar el régimen controlado para evitar abusos, pero el numeral 3 también permite que el establecimiento llegue a él por sometimiento voluntario. La palabra «solo» excluye una vía que la ley contempla."),
      ("solo cuando sus servicios han sido clasificados por el Ministerio de Educación en la categoría más baja.",
       "Es incorrecta. La clasificación de los servicios en categorías es la base del régimen de libertad vigilada del numeral 2, no la causa del régimen controlado, que llega por sometimiento voluntario o por decisión del Ministerio para evitar abusos.")],
     "C",
     "El numeral 3 del artículo 202 de la Ley 115 de 1994 define el régimen controlado: la autoridad competente fija las tarifas al establecimiento educativo privado. La norma prevé dos caminos para llegar a ese régimen, unidos por la expresión «bien… o»: el sometimiento voluntario del colegio o la determinación del Ministerio de Educación Nacional cuando lo considere necesario para evitar abusos del régimen de libertad. Los distractores recortan uno de los caminos o lo confunden con la clasificación por categorías, que es propia de la libertad vigilada. En la CNSC, cuando una opción dice «solo», compruebe si la norma ofrece más de una vía.",
     "Ley 115 de 1994, art. 202, numeral 3", "Régimen controlado: por sometimiento voluntario o por decisión del Ministerio para evitar abusos.",
     [(L115, T202con, "Ley 115 de 1994, art. 202, numeral 3")])

caso("C781", "Las tabletas que nadie usó",
     "Un colegio privado de Yopal compró tabletas sin estudio previo y quedaron guardadas porque no eran compatibles con la red del colegio. Para cubrir la pérdida, anunció un cobro periódico llamado «recuperación de la compra de tabletas», con su valor y su periodicidad indicados con claridad en la lista de tarifas. Un padre que trabaja con la docente de Tecnología en la mesa de ciudadanía digital del municipio le pregunta qué criterio de la ley se incumple.")
item("caso", "Q910", "C781", "NOR-SERV", 3, "Criterios para el cálculo de tarifas en colegios privados",
     "De acuerdo con el artículo 202 de la Ley 115 de 1994, el cobro del colegio incumple principalmente el criterio según el cual",
     [("las tarifas no pueden trasladar a los usuarios los costos de una gestión ineficiente.",
       "Es correcta. El literal a del artículo 202 prohíbe que las tarifas trasladen a los usuarios los costos de una gestión ineficiente. Comprar equipos sin estudio previo y luego cobrar la pérdida a las familias es justamente ese traslado."),
      ("las tarifas deben ser explícitas, simples y tener una denominación que sea siempre precisa.",
       "Es incorrecta. El caso aclara que el cobro tiene un nombre que dice con exactitud qué se cobra, y valor y periodicidad indicados con claridad. Ese criterio del literal c se cumple; el problema no está en cómo se presenta el cobro, sino en lo que se pretende recuperar con él."),
      ("las tarifas deben recuperar los gastos de operación, reposición y mantenimiento.",
       "Es incorrecta. Recuperar costos es un criterio válido del literal a, pero el colegio lo usa como argumento. El mismo literal lo limita: la recuperación de costos no puede incluir los de una gestión ineficiente.")],
     "B",
     "El artículo 202 de la Ley 115 de 1994 fija criterios para calcular las tarifas de los colegios privados. El literal a permite recuperar los costos del servicio, pero agrega un límite: las tarifas no podrán trasladar a los usuarios los costos de una gestión ineficiente. El literal c exige tarifas explícitas, simples y con denominación precisa. En el caso, el cobro está bien presentado, de modo que el literal c se cumple, pero lo que se cobra es la pérdida de una compra mal planeada. Esta es una pregunta con dos condiciones: descarte primero lo que el caso dice que sí se cumple y luego ubique el límite que la conducta rebasa.",
     "Ley 115 de 1994, art. 202, literales a y c", "Recuperar costos sí; trasladar a las familias el costo de una gestión ineficiente, no.",
     [(L115, T202a, "Ley 115 de 1994, art. 202, literal a"), (L115, T202c, "Ley 115 de 1994, art. 202, literal c")])

caso("C782", "Una tarifa más baja para familias de menores ingresos",
     "Un colegio privado de Yopal con énfasis en tecnología decide cobrar una pensión menor a las familias de menores ingresos y compensarla con la tarifa de las demás, de modo que más estudiantes puedan entrar y permanecer. En el comité de padres, alguien sostiene que eso va contra la ley porque todas las familias deben pagar igual. La docente de Tecnología, invitada a la reunión, revisa la Ley 115.")
item("caso", "Q911", "C782", "NOR-SERV", 3, "Solidaridad social en las tarifas de colegios privados",
     "Según el artículo 202 de la Ley 115 de 1994, la decisión del colegio",
     [("se ajusta a la ley, porque las tarifas pueden aplicar principios de solidaridad social a favor de los usuarios de menores ingresos.",
       "Es correcta. El literal b del artículo 202 permite que las tarifas tengan en cuenta principios de solidaridad social o redistribución económica para brindar mejores oportunidades de acceso y permanencia a los usuarios de menores ingresos. Es lo que hace el colegio."),
      ("va contra la ley, porque las tarifas deben ser explícitas y permitir una comparación fácil con las de otros colegios.",
       "Es incorrecta. El literal c exige tarifas explícitas y comparables, pero eso se refiere a cómo se presentan, no prohíbe tarifas diferenciadas. Un cobro distinto para familias de menores ingresos puede ser explícito y comparable a la vez."),
      ("va contra la ley, porque los cobros deben igualar exactamente los gastos de operación y las reservas del colegio.",
       "Es incorrecta. Confunde el monto global que deben recuperar las tarifas «en su conjunto», según el literal a, con lo que paga cada familia. Además, el literal b autoriza de forma expresa la redistribución económica entre usuarios.")],
     "A",
     "El artículo 202 de la Ley 115 de 1994 fija varios criterios para calcular las tarifas de los colegios privados. El literal b dice que las tarifas podrán tener en cuenta principios de solidaridad social o redistribución económica para brindar mejores oportunidades de acceso y permanencia a los usuarios de menores ingresos. Es una facultad expresa: no obliga, pero autoriza lo que hizo el colegio. Los distractores toman criterios reales del mismo artículo, el de tarifas explícitas y el de recuperación de costos en su conjunto, y los aplican fuera de su alcance. En la CNSC, cuando una opción invoca una norma real, verifique si esa norma regula de verdad la conducta del caso.",
     "Ley 115 de 1994, art. 202, literal b", "Tarifas privadas: pueden aplicar solidaridad social a favor de usuarios de menores ingresos.",
     [(L115, T202b, "Ley 115 de 1994, art. 202, literal b")])

# ======================= L225 · Ley 115, arts. 208, 209 y 213 =======================
T208 = "Los institutos técnicos y los institutos de educación media diversificada, INEM, existentes en la actualidad, conservarán su carácter y podrán incorporar a la enseñanza en sus establecimientos la educación media técnica, de conformidad con lo establecido en la presente Ley y su reglamentación."
T209a = "En los establecimientos educativos estatales, los bachilleres pedagógicos y demás educadores escalafonados que en la fecha de la promulgación de la presente Ley, no posean el título de licenciado, podrán seguir ejerciendo la docencia, con el solo requisito del Escalafón Nacional Docente."
T209b = "En los establecimientos educativos privados, los docentes que a la promulgación de la presente Ley no posean el título exigido, podrán continuar ejerciendo la docencia, mientras permanezcan vinculados a la misma institución."
T213a = "A los títulos que expidan por los programas ofrecidos se les antepondrá la denominación de \"Técnico Profesional en...\", si se refiere a ocupaciones. Si hacen relación a disciplinas académicas, al título se le antepondrá la denominación de \"Tecnólogo en...\"."
T213b = "Las actuales instituciones tecnológicas y las que se reconozcan con arreglo a la ley son instituciones de educación superior. Estas instituciones están facultadas legalmente para ofrecer programas de formación en ocupaciones, programas de formación académica en disciplinas y programas de especialización en sus respectivos campos de acción."

caso("C783", "El instituto técnico y la nueva ley",
     "La docente de Tecnología prepara una presentación sobre la historia de la educación técnica en Colombia para la semana institucional. Un colega le comenta que, según la Ley 115 de 1994, los institutos técnicos y los INEM que existían entonces debieron convertirse en colegios académicos y dejar la formación técnica.")
item("caso", "Q912", "C783", "NOR-SERV", 2, "Institutos técnicos e INEM en la Ley 115",
     "De acuerdo con el artículo 208 de la Ley 115 de 1994, lo que debe decir la presentación es que esos institutos",
     [("conservaron su carácter y podían incorporar la educación media técnica en sus establecimientos.",
       "Es correcta. El artículo 208 dice que los institutos técnicos y los INEM existentes conservarán su carácter y podrán incorporar a la enseñanza en sus establecimientos la educación media técnica, de conformidad con la ley y su reglamentación."),
      ("conservaron su carácter, pero solo podían ofrecer en adelante la educación media académica.",
       "Es incorrecta. Acierta en que conservaron su carácter, pero invierte lo que el artículo 208 permite: no los limita a la media académica, sino que los autoriza para incorporar la educación media técnica, que es la que se relaciona con su vocación."),
      ("debieron transformarse en colegios académicos e iniciar luego su respectivo proceso de reestructuración.",
       "Es incorrecta. Repite la opinión del colega, que el artículo 208 contradice. Además, la reestructuración en el texto de la Ley 115 se refiere a las normales (artículo 216), no a los institutos técnicos ni a los INEM.")],
     "A",
     "El artículo 208 de la Ley 115 de 1994 es una disposición especial para las instituciones que ya existían cuando se expidió la ley. Dice que los institutos técnicos y los institutos de educación media diversificada, INEM, conservarán su carácter y podrán incorporar a la enseñanza en sus establecimientos la educación media técnica, de conformidad con la ley y su reglamentación. Por eso no hubo una orden de convertirlos en colegios académicos. Para el docente de Tecnología, el artículo es útil para comprender el origen de la oferta de media técnica en muchas instituciones oficiales. En la CNSC, verbos como «conservarán» y «podrán» indican continuidad y facultad, no una obligación de cambiar.",
     "Ley 115 de 1994, art. 208", "Institutos técnicos e INEM: conservan su carácter y pueden incorporar la media técnica.",
     [(L115, T208, "Ley 115 de 1994, art. 208")])

caso("C784", "Dos docentes sin licenciatura desde 1994",
     "En un encuentro de egresados normalistas, la docente de Tecnología conversa con dos educadores mayores que en 1994 no tenían título de licenciado. Uno era bachiller pedagógico escalafonado en un colegio oficial; el otro enseñaba en un colegio privado y quiere ahora trasladarse a otro colegio privado. Ambos creen que su situación frente a la Ley 115 es la misma.")
item("caso", "Q913", "C784", "NOR-SERV", 3, "Docentes sin licenciatura al expedirse la Ley 115",
     "Según el artículo 209 de la Ley 115 de 1994, la diferencia entre las dos situaciones es que",
     [("el oficial sigue con el solo requisito del Escalafón; el privado, mientras permanezca en la misma institución.",
       "Es correcta. El artículo 209 permite al bachiller pedagógico escalafonado del sector estatal seguir ejerciendo con el solo requisito del Escalafón, y al docente privado sin el título exigido continuar mientras permanezca vinculado a la misma institución. El traslado lo deja por fuera."),
      ("el oficial necesita el Escalafón y una licenciatura posterior; el privado puede ejercer en cualquier colegio.",
       "Es incorrecta. Invierte las dos reglas. El artículo 209 dice que el educador estatal escalafonado sigue ejerciendo con el solo requisito del Escalafón, y que el docente privado conserva la posibilidad solo mientras permanezca en la misma institución."),
      ("los dos siguen con el solo requisito del Escalafón, sin importar si cambian de institución educativa.",
       "Es incorrecta. Es la creencia de los dos educadores, y el artículo 209 la desmiente: trata de forma distinta a los establecimientos estatales y a los privados. Para el docente privado la permanencia en la misma institución es una condición.")],
     "B",
     "El artículo 209 de la Ley 115 de 1994 regula la situación de los docentes que no tenían el título exigido cuando se expidió la ley y lo hace en dos incisos distintos. En los establecimientos estatales, los bachilleres pedagógicos y demás educadores escalafonados sin licenciatura podrán seguir ejerciendo la docencia con el solo requisito del Escalafón Nacional Docente. En los privados, los docentes sin el título exigido podrán continuar mientras permanezcan vinculados a la misma institución. Un traslado a otro colegio privado rompe esa condición. En la CNSC, cuando un artículo tiene un inciso para cada sector, compare las condiciones antes de responder.",
     "Ley 115 de 1994, art. 209", "Sin licenciatura en 1994: oficial escalafonado sigue con el Escalafón; privado, solo en la misma institución.",
     [(L115, T209a, "Ley 115 de 1994, art. 209"), (L115, T209b, "Ley 115 de 1994, art. 209")])

caso("C785", "Orientación vocacional en grado 11",
     "En la clase de Tecnología de grado 11, la docente orienta a sus estudiantes sobre programas de educación superior. Un estudiante lee en voz alta el artículo 213 de la Ley 115 de 1994 y pregunta qué denominación lleva el título de un programa de una institución tecnológica que se refiere a una disciplina académica, como el desarrollo de software.")
item("caso", "Q914", "C785", "LC-LIT", 1, "Identificar información explícita en un texto normativo",
     "Según el artículo 213 de la Ley 115 de 1994, a los títulos de programas de instituciones tecnológicas que se refieren a disciplinas académicas se les antepone",
     [("la denominación «Tecnólogo en...».",
       "Es correcta. El artículo 213 dice de forma literal que, si los programas hacen relación a disciplinas académicas, al título se le antepondrá la denominación de «Tecnólogo en...». Es el dato explícito que pide el enunciado."),
      ("la denominación «Técnico Profesional en...».",
       "Es incorrecta. El artículo 213 reserva la denominación «Técnico Profesional en...» para los títulos que se refieren a ocupaciones. El estudiante pregunta por una disciplina académica, que el mismo artículo asocia con otra denominación."),
      ("la denominación «Especialista en...».",
       "Es incorrecta. El artículo 213 menciona los programas de especialización entre los que pueden ofrecer las instituciones tecnológicas, pero no fija para ellos esa denominación ni la asocia con las disciplinas académicas, que llevan otra.")],
     "C",
     "Esta pregunta evalúa la lectura literal de un texto con dos reglas paralelas. El artículo 213 de la Ley 115 de 1994 señala que a los títulos que expidan las instituciones tecnológicas se les antepondrá la denominación «Técnico Profesional en...» si se refieren a ocupaciones, y «Tecnólogo en...» si hacen relación a disciplinas académicas. El estudiante preguntó por una disciplina académica, así que la respuesta está en la segunda regla. El distractor más atractivo es la primera denominación, que aparece en el mismo párrafo. En lectura crítica, cuando un texto empareja condiciones y consecuencias, identifique primero la condición del enunciado y luego busque su pareja exacta.",
     "Ley 115 de 1994, art. 213", "Instituciones tecnológicas: ocupaciones → «Técnico Profesional en...»; disciplinas académicas → «Tecnólogo en...».",
     [(L115, T213a, "Ley 115 de 1994, art. 213")])

caso("C786", "¿Es educación superior?",
     "En la feria de orientación profesional del colegio, la docente de Tecnología escucha a una estudiante de grado 10 decir que las instituciones tecnológicas no son educación superior y que solo ofrecen cursos cortos de capacitación para oficios. Para responderle, la docente lee con el grupo el primer inciso del artículo 213 de la Ley 115 de 1994.")
item("caso", "Q915", "C786", "LC-INF", 2, "Inferir a partir de un texto normativo",
     "A partir del primer inciso del artículo 213 de la Ley 115 de 1994, la conclusión que se sostiene es que las instituciones tecnológicas",
     [("son de educación superior y pueden ofrecer formación en ocupaciones, en disciplinas y especializaciones.",
       "Es correcta. El inciso dice que las instituciones tecnológicas son instituciones de educación superior y que están facultadas para ofrecer programas de formación en ocupaciones, de formación académica en disciplinas y de especialización en sus campos de acción."),
      ("son de educación superior, pero solo pueden ofrecer programas de formación en ocupaciones específicas.",
       "Es incorrecta. Acierta en el carácter de educación superior, pero recorta la oferta. El inciso enumera tres tipos de programas: formación en ocupaciones, formación académica en disciplinas y especialización. Quedarse con el primero no se sostiene en el texto."),
      ("ofrecen formación en ocupaciones y en disciplinas académicas, pero no hacen parte de la educación superior.",
       "Es incorrecta. Contradice la primera oración del inciso, que dice de forma expresa que las instituciones tecnológicas son instituciones de educación superior. Es la idea equivocada de la estudiante con una oferta de programas más amplia.")],
     "B",
     "El primer inciso del artículo 213 de la Ley 115 de 1994 contiene dos afirmaciones que deben leerse juntas. La primera dice qué son: las instituciones tecnológicas son instituciones de educación superior. La segunda dice qué pueden hacer: ofrecer programas de formación en ocupaciones, de formación académica en disciplinas y de especialización en sus campos de acción. Una conclusión válida tiene que respetar las dos. Cada opción incorrecta acierta en una parte y falla en la otra. Para la orientación vocacional en Tecnología, este artículo ayuda a mostrar que la formación tecnológica es una ruta de educación superior. En lectura crítica, compruebe cada parte de una conclusión contra el texto.",
     "Ley 115 de 1994, art. 213", "Instituciones tecnológicas: son educación superior; ofrecen ocupaciones, disciplinas y especializaciones.",
     [(L115, T213b, "Ley 115 de 1994, art. 213")])

# ======================= L227 · Ley 115, arts. 215, 216 y 218 =======================
T215a = "La presente Ley, adicionada con la Ley 30 de 1992, con la ley estatutaria por la cual se desarrolla el derecho a la educación y con las demás disposiciones legales y reglamentarias sobre la materia, constituyen el Código Educativo."
T215b = "Su estructura y organización le compete al Ministro de Educación Nacional con la asesoría del Instituto Colombiano para el Fomento de la Educación Superior, ICFES; del Consejo Nacional de Educación Superior, CESU; de la Junta Nacional de Educación, JUNE, y de dos miembros por cada una de las Cámaras legislativas designados por las Comisiones Sextas del Senado y Cámara de Representantes."
T216 = "Las normales que no sean reestructuradas ajustarán sus programas para ofrecer, de acuerdo con lo dispuesto en el presente artículo, preferiblemente programas de la educación media técnica u otros de la educación por niveles y grados, según las necesidades regionales o locales."
T218 = "Tales nombramientos se harán en estricto orden según el puntaje obtenido en dichos concursos, siempre y cuando se llenen los requisitos del Estatuto Docente."

caso("C787", "Un mapa de la normatividad educativa",
     "Para un taller de inducción de docentes nuevos, la docente de Tecnología diseña en una herramienta digital un mapa que muestra qué normas forman el Código Educativo según el artículo 215 de la Ley 115 de 1994. Antes de publicarlo, revisa cuál de tres versiones del mapa coincide con el texto de la ley.")
item("caso", "Q916", "C787", "LC-LIT", 1, "Identificar información explícita en un texto normativo",
     "Según el artículo 215 de la Ley 115 de 1994, el Código Educativo lo constituyen la Ley 115 y",
     [("la Ley 30 de 1992, la ley estatutaria del derecho a la educación y las demás disposiciones sobre la materia.",
       "Es correcta. El artículo 215 dice que la Ley 115, adicionada con la Ley 30 de 1992, con la ley estatutaria por la cual se desarrolla el derecho a la educación y con las demás disposiciones legales y reglamentarias sobre la materia, constituye el Código Educativo."),
      ("los decretos que expida el Ministro con la asesoría del ICFES, del CESU, de la JUNE y del Congreso.",
       "Es incorrecta. El segundo inciso del artículo 215 menciona al Ministro y a esos asesores, pero para la estructura y organización del Código, no como las normas que lo constituyen. La opción mezcla los dos incisos del mismo artículo."),
      ("la Ley 30 de 1992, excluyendo las disposiciones reglamentarias, que pertenecen a cada entidad territorial.",
       "Es incorrecta. El artículo 215 incluye de forma expresa «las demás disposiciones legales y reglamentarias sobre la materia». Excluir los reglamentos contradice el texto, y la referencia a las entidades territoriales no aparece en el artículo.")],
     "A",
     "Esta pregunta evalúa la lectura literal de una enumeración. El primer inciso del artículo 215 de la Ley 115 de 1994 dice que la Ley 115, adicionada con la Ley 30 de 1992, con la ley estatutaria por la cual se desarrolla el derecho a la educación y con las demás disposiciones legales y reglamentarias sobre la materia, constituye el Código Educativo. El segundo inciso trata de otra cosa: a quién le compete su estructura y organización. Los distractores mezclan los dos incisos o recortan la lista. En lectura crítica, cuando un artículo tiene varios incisos, identifique cuál responde exactamente a la pregunta antes de comparar opciones.",
     "Ley 115 de 1994, art. 215", "Código Educativo: Ley 115 + Ley 30 de 1992 + ley estatutaria del derecho a la educación + demás disposiciones.",
     [(L115, T215a, "Ley 115 de 1994, art. 215")])

caso("C788", "¿Quién organiza el Código Educativo?",
     "En el mismo taller de inducción, un docente nuevo pregunta quién decide la estructura del Código Educativo. Uno de sus compañeros responde que la decide la Junta Nacional de Educación y que el Ministro solo la firma; otro dice que la deciden los congresistas de las Comisiones Sextas. La docente de Tecnología proyecta el segundo inciso del artículo 215.")
item("caso", "Q917", "C788", "LC-INF", 2, "Distinguir funciones de decisión y de asesoría en un texto",
     "De acuerdo con el segundo inciso del artículo 215 de la Ley 115 de 1994, la estructura y organización del Código Educativo",
     [("le compete al Ministro de Educación, con la asesoría de ICFES, CESU, JUNE y miembros del Congreso.",
       "Es correcta. El inciso dice que la estructura y organización del Código le compete al Ministro de Educación Nacional con la asesoría del ICFES, del CESU, de la JUNE y de dos miembros por cada Cámara designados por las Comisiones Sextas."),
      ("le compete a la Junta Nacional de Educación, y el Ministro de Educación se limita a adoptarla.",
       "Es incorrecta. Invierte los papeles. El inciso asigna la competencia al Ministro de Educación Nacional y ubica a la JUNE entre las entidades que lo asesoran. Es la opinión equivocada del primer compañero del caso."),
      ("le compete a los miembros de las Comisiones Sextas del Congreso, con la asesoría del Ministro.",
       "Es incorrecta. El inciso menciona a dos miembros por cada Cámara designados por las Comisiones Sextas, pero como asesores del Ministro, no como titulares de la competencia. La opción convierte a un asesor en quien decide.")],
     "C",
     "El segundo inciso del artículo 215 de la Ley 115 de 1994 distingue dos papeles. La competencia para la estructura y organización del Código Educativo es del Ministro de Educación Nacional. Los demás actores, el ICFES, el CESU, la JUNE y dos miembros por cada Cámara designados por las Comisiones Sextas, intervienen con su asesoría. La expresión «con la asesoría de» marca la diferencia entre quien decide y quien aconseja. Las opciones incorrectas toman a un asesor y lo presentan como titular de la competencia. En lectura crítica y en preguntas normativas de la CNSC, separe siempre quién decide, quién asesora y quién ejecuta.",
     "Ley 115 de 1994, art. 215, inciso 2", "Código Educativo: lo estructura el Ministro; ICFES, CESU, JUNE y congresistas asesoran.",
     [(L115, T215b, "Ley 115 de 1994, art. 215")])

caso("C789", "La normal que no fue reestructurada",
     "En un seminario sobre historia de la formación de maestros, la docente de Tecnología lee el artículo 216 de la Ley 115 de 1994. Una colega concluye que las normales no reestructuradas quedaron obligadas a ofrecer únicamente educación media técnica; otra, que podían seguir formando normalistas superiores sin cambios.")
item("caso", "Q918", "C789", "LC-INF", 3, "Inferir el alcance de un término modalizador en un texto",
     "A partir del artículo 216 de la Ley 115 de 1994, la conclusión válida sobre las normales no reestructuradas es que",
     [("debían ajustar sus programas, de preferencia hacia la media técnica u otra educación por niveles y grados.",
       "Es correcta. El artículo dice que las normales no reestructuradas ajustarán sus programas para ofrecer preferiblemente programas de la educación media técnica u otros de la educación por niveles y grados, según las necesidades regionales o locales. El ajuste es obligatorio; la media técnica es la preferencia."),
      ("debían ajustar sus programas para ofrecer únicamente la educación media técnica que exigiera la región.",
       "Es incorrecta. Convierte «preferiblemente» en «únicamente». El texto admite también «otros de la educación por niveles y grados», de modo que la media técnica es la opción preferida, no la única. Es la conclusión equivocada de la primera colega."),
      ("podían mantener sus programas de normalista superior, siempre que lo justificaran las necesidades regionales.",
       "Es incorrecta. El artículo reserva la formación de normalistas superiores a las normales reestructuradas. Las no reestructuradas «ajustarán» sus programas; las necesidades regionales orientan hacia qué programas se ajustan, no permiten dejar todo igual.")],
     "A",
     "El artículo 216 de la Ley 115 de 1994 distingue dos grupos de normales. Las reestructuradas pueden formar educadores a nivel de normalista superior. Las que no sean reestructuradas ajustarán sus programas para ofrecer preferiblemente programas de la educación media técnica u otros de la educación por niveles y grados, según las necesidades regionales o locales. El texto combina una obligación, «ajustarán», con una preferencia, «preferiblemente». Una conclusión válida conserva ambas: el ajuste es obligatorio y la media técnica es la opción preferida, no la única. En lectura crítica, preste atención a palabras como «preferiblemente», «podrán» o «únicamente», porque cambian el alcance de la afirmación.",
     "Ley 115 de 1994, art. 216", "Normales no reestructuradas: deben ajustarse; preferiblemente hacia media técnica u otra educación por niveles y grados.",
     [(L115, T216, "Ley 115 de 1994, art. 216")])

caso("C790", "Una lista de elegibles de 1993",
     "En un curso de preparación para el concurso docente, el tutor muestra a la docente de Tecnología el artículo 218 de la Ley 115 de 1994, que regulaba los nombramientos de quienes seguían en las listas de elegibles de concursos realizados por el ICFES cuando entró en vigencia la ley. Pide al grupo identificar las condiciones de esos nombramientos.")
item("caso", "Q919", "C790", "LC-INF", 2, "Identificar las condiciones simultáneas de una norma",
     "Según el artículo 218 de la Ley 115 de 1994, esos nombramientos debían hacerse",
     [("en estricto orden de puntaje y siempre que se llenaran los requisitos del Estatuto Docente.",
       "Es correcta. El artículo 218 dice que los nombramientos se harán en estricto orden según el puntaje obtenido en dichos concursos, siempre y cuando se llenen los requisitos del Estatuto Docente. Son dos condiciones que deben cumplirse a la vez."),
      ("en estricto orden de puntaje, aunque no se llenaran los requisitos del Estatuto Docente.",
       "Es incorrecta. Conserva la primera condición, el orden de puntaje, pero elimina la segunda. El artículo 218 la exige con la expresión «siempre y cuando se llenen los requisitos del Estatuto Docente», de modo que estar en la lista no bastaba."),
      ("según la necesidad del servicio, siempre que se llenaran los requisitos del Estatuto Docente.",
       "Es incorrecta. Conserva el requisito del Estatuto, pero cambia el criterio de orden. El artículo 218 no deja el nombramiento a la necesidad del servicio: exige hacerlo en estricto orden según el puntaje obtenido en los concursos.")],
     "B",
     "El artículo 218 de la Ley 115 de 1994 fue una disposición transitoria: ordenó a las entidades territoriales dar prioridad al nombramiento de docentes y directivos que aún figuraran en las listas de elegibles de los concursos del ICFES al entrar en vigencia la ley. Fijó dos condiciones que debían cumplirse a la vez: hacer los nombramientos en estricto orden según el puntaje y que se llenaran los requisitos del Estatuto Docente. Cada opción incorrecta conserva una condición y cambia o elimina la otra. Para la prueba, este tipo de ítem entrena la lectura de condiciones simultáneas: la expresión «siempre y cuando» agrega un requisito, no lo reemplaza.",
     "Ley 115 de 1994, art. 218", "Listas de elegibles (art. 218): estricto orden de puntaje Y requisitos del Estatuto Docente.",
     [(L115, T218, "Ley 115 de 1994, art. 218")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
MOTIVO = ""
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F71" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F71" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
