"""Lote 2026-12-15 (lecturas L167, L168, L169, L170; ficha F58 sobre L170; NOR-CONV-TIPO, DIS-SEG, DIS-DIDAC, DIS-SIST)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"
G30 = "guia30_mineducacion_2008"; D1965 = "decreto_1965_2013"; OC = "orientaciones_tecnologia_2022"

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


# ---------------- L167 · Decreto 1278 de 2002, arts. 43 a 46 ----------------
U43 = "Decreto 1278 de 2002, art. 43"; U44 = "Decreto 1278 de 2002, art. 44"; U45 = "Decreto 1278 de 2002, art. 45"
T43_tras = "cuando no asume el cargo dentro de los cinco (5) días hábiles siguientes a la fecha en que se le comunique un traslado."
T43_ren = "cuando en caso de renuncia, hace dejación del cargo antes de que se le autorice para separarse del mismo o antes de transcurrido un mes después de presentada"
T43_cons = "El abandono del cargo conlleva la declaratoria de vacancia del mismo previo un proceso sumario en el que se garantice el derecho a la defensa. A su vez, la autoridad debe iniciar el correspondiente proceso disciplinario y proceder a la exclusión del Escalafón Docente."
T44_enf = "Los educadores que padezcan enfermedad infecto contagiosa u otra que, previa valoración médica de la correspondiente entidad de previsión social, represente grave peligro para los educandos o les imposibilite para la docencia."
T45_inc = "el ejercicio de cargos en el sector educativo estatal es incompatible con"
T45_pen = "El goce de la pensión de jubilación, vejez, gracia o similares."

caso("C557", "El traslado que puede esperar",
     "A Hernán, docente de Tecnología en propiedad de una institución oficial de Yopal, le comunicaron el lunes un traslado a una sede rural. Él decide seguir asistiendo a su sede urbana durante dos semanas más mientras organiza su mudanza y no presenta ninguna justa causa ni solicitud. La sede rural lleva esos días sin docente de Tecnología.")
item("caso", "Q683", "C557", "NOR-ESTATUTO", 2, "Abandono del cargo por no asumir un traslado",
     "De acuerdo con el artículo 43 del Decreto 1278 de 2002, la situación de Hernán",
     [("A", "no configura abandono, porque siguió asistiendo a trabajar a su sede anterior mientras se organizaba.",
       "Es incorrecta. Seguir asistiendo a la sede anterior no lo protege. El artículo 43 define como abandono no asumir el cargo dentro de los cinco días hábiles siguientes a la comunicación del traslado, y Hernán dejó pasar dos semanas sin justa causa."),
      ("B", "configura abandono, porque no asumió el cargo dentro de los cinco días hábiles siguientes al traslado.",
       "Es correcta. El artículo 43 establece que el abandono del cargo se produce cuando el docente no asume el cargo dentro de los cinco días hábiles siguientes a la fecha en que se le comunique un traslado. Hernán superó ese plazo sin justa causa."),
      ("C", "configura abandono solo si la secretaría le inició antes un proceso disciplinario por esa demora.",
       "Es incorrecta. Invierte el orden de la norma. El abandono se configura por el hecho de no asumir el cargo en el plazo; el proceso disciplinario es una consecuencia posterior que la autoridad debe iniciar, no una condición previa del abandono.")],
     "B",
     "El artículo 43 del Decreto 1278 de 2002 enumera las conductas que constituyen abandono del cargo; una de ellas es no asumir el cargo dentro de los cinco días hábiles siguientes a la fecha en que se le comunique un traslado. Hernán recibió la comunicación y dejó pasar dos semanas sin justa causa, así que su conducta encaja en la norma, aunque haya seguido trabajando en la sede anterior. El proceso disciplinario no es requisito previo: es una de las consecuencias del abandono. En la CNSC, cuando el caso trae un plazo, compárelo con el plazo exacto del artículo y revise si hay justa causa.",
     U43, "Traslado comunicado: hay cinco días hábiles para asumir el cargo; si no, es abandono.",
     [(D1278, T43_tras, U43)])

caso("C558", "Renuncia de un día para otro",
     "Liliana, docente de Tecnología en propiedad de una institución oficial de Yopal, recibe una oferta de una empresa privada. Presenta su renuncia el martes ante la secretaría de educación y desde el miércoles deja de ir al colegio, sin esperar respuesta. Tres semanas después, la secretaría aún no le ha autorizado separarse del cargo.")
item("caso", "Q684", "C558", "NOR-ESTATUTO", 3, "Abandono por dejar el cargo antes de aceptada la renuncia y sus consecuencias",
     "Según el artículo 43 del Decreto 1278 de 2002, lo que corresponde frente a la conducta de Liliana es",
     [("A", "declarar la vacancia del cargo de inmediato y sin proceso, porque su renuncia ya expresó su voluntad de retirarse.",
       "Es incorrecta. Es cierto que hay abandono, pero la norma no permite declarar la vacancia sin más. El artículo 43 exige un proceso sumario en el que se garantice el derecho a la defensa antes de declarar la vacancia del cargo."),
      ("B", "tramitar la renuncia como cualquier otra y solo descontarle de su salario los días que no ha trabajado.",
       "Es incorrecta. Reduce el caso a un asunto de nómina. Dejar el cargo antes de que se autorice la separación o antes de un mes de presentada la renuncia es abandono, y el artículo 43 le asigna consecuencias más amplias que un descuento."),
      ("C", "declarar la vacancia previo proceso sumario con defensa, abrir proceso disciplinario y excluirla del escalafón.",
       "Es correcta. Liliana hizo dejación del cargo antes de que se le autorizara y antes de un mes de presentada la renuncia. El artículo 43 dispone vacancia previo proceso sumario con derecho a la defensa, proceso disciplinario y exclusión del Escalafón Docente.")],
     "C",
     "El caso exige dos pasos. Primero, identificar la conducta: el artículo 43 del Decreto 1278 de 2002 dice que hay abandono cuando, en caso de renuncia, el docente hace dejación del cargo antes de que se le autorice para separarse o antes de transcurrido un mes después de presentada. Liliana se fue al día siguiente. Segundo, aplicar la consecuencia: la declaratoria de vacancia previo un proceso sumario con derecho a la defensa, el proceso disciplinario y la exclusión del Escalafón Docente. En la CNSC, desconfíe de las opciones que eliminan el debido proceso, aunque la conducta del docente sea clara.",
     U43, "Renunciar no basta: irse antes de la autorización o del mes es abandono, con vacancia previo proceso sumario.",
     [(D1278, T43_ren, U43), (D1278, T43_cons, U43)])

caso("C559", "Pensionada y en el aula",
     "Rosa es docente oficial de Tecnología en una institución de Yopal. Este año obtuvo su pensión de vejez y quiere seguir dictando clase en la misma plaza mientras recibe la mesada, porque dice que la pensión proviene de sus propios aportes y que los estudiantes la necesitan.")
item("caso", "Q685", "C559", "NOR-ESTATUTO", 2, "Incompatibilidad entre el cargo docente estatal y el goce de pensión",
     "Con base en el artículo 45 del Decreto 1278 de 2002, la pretensión de Rosa",
     [("A", "es incompatible, porque un cargo del sector educativo estatal no puede coexistir con el goce de la pensión.",
       "Es correcta. El artículo 45 dice que el ejercicio de cargos en el sector educativo estatal es incompatible con el goce de la pensión de jubilación, vejez, gracia o similares. Rosa no puede recibir la pensión y seguir en el cargo."),
      ("B", "es compatible, porque la pensión de vejez proviene de sus aportes y no constituye un segundo pago del Estado.",
       "Es incorrecta. El origen de los recursos de la pensión no es un criterio que contemple la norma. El artículo 45 menciona expresamente la pensión de vejez entre las incompatibilidades con el ejercicio de cargos en el sector educativo estatal."),
      ("C", "es compatible solo hasta que termine el año escolar, para no interrumpir el proceso de sus estudiantes.",
       "Es incorrecta. La continuidad del año escolar es una preocupación razonable, pero el artículo 45 no prevé un periodo de transición. La incompatibilidad existe desde que se goza de la pensión; la institución debe gestionar el reemplazo del cargo.")],
     "A",
     "El artículo 45 del Decreto 1278 de 2002 dice que, además de las incompatibilidades de la Constitución y la ley para todos los servidores públicos, el ejercicio de cargos en el sector educativo estatal es incompatible con el desempeño de cualquier otro cargo o servicio público retribuido y con el goce de la pensión de jubilación, vejez, gracia o similares. Rosa goza de pensión de vejez, que aparece literalmente en la norma, así que no puede seguir en el cargo. Los argumentos sobre el origen de los aportes o sobre el año escolar no son excepciones previstas. En la CNSC, ubique la palabra exacta del caso dentro de la lista de la norma.",
     U45, "Cargo docente estatal y pensión de jubilación, vejez o gracia son incompatibles.",
     [(D1278, T45_inc, U45), (D1278, T45_pen, U45)])

caso("C560", "El rumor en la sala de profesores",
     "En una institución oficial de Yopal circula el rumor de que un docente de Tecnología padece una enfermedad contagiosa. Varios padres de familia piden al rector que lo retire del aula de inmediato. El docente no ha sido valorado por ningún médico y sigue trabajando con normalidad.")
item("caso", "Q686", "C560", "NOR-ESTATUTO", 2, "Inhabilidad por enfermedad: requiere valoración médica de la entidad de previsión social",
     "De acuerdo con el artículo 44 del Decreto 1278 de 2002, para que la enfermedad del docente constituya una inhabilidad para ejercer la docencia se requiere",
     [("A", "que el rector, con base en la información que recibe, considere que existe un peligro serio para los educandos.",
       "Es incorrecta. El artículo 44 no deja la decisión al criterio del rector. Exige una valoración médica de la correspondiente entidad de previsión social; un rumor o la percepción del directivo no son suficientes para declarar una inhabilidad."),
      ("B", "que la mayoría de los padres de familia de la institución solicite por escrito el retiro del docente.",
       "Es incorrecta. La presión o la solicitud de los padres no es el mecanismo de la norma. Hacerlo así vulneraría los derechos del docente; el artículo 44 exige una valoración médica de la entidad de previsión social que determine el grave peligro."),
      ("C", "una valoración médica previa de la entidad de previsión social que establezca grave peligro para los alumnos.",
       "Es correcta. El artículo 44 señala que no podrán ejercer la docencia quienes padezcan una enfermedad que, previa valoración médica de la correspondiente entidad de previsión social, represente grave peligro para los educandos o les imposibilite para la docencia.")],
     "C",
     "El artículo 44 del Decreto 1278 de 2002 establece como inhabilidad padecer una enfermedad infectocontagiosa u otra que, previa valoración médica de la correspondiente entidad de previsión social, represente grave peligro para los educandos o imposibilite para la docencia. La palabra clave es «previa valoración médica»: sin ese concepto técnico no hay inhabilidad, por mucho que circulen rumores o que los padres presionen. Actuar sin ese requisito expondría al docente a una decisión arbitraria. En la CNSC, cuando una medida afecta los derechos de un servidor, busque el requisito técnico o procedimental que la norma exige antes de actuar.",
     U44, "Inhabilidad por enfermedad: solo previa valoración médica de la entidad de previsión social.",
     [(D1278, T44_enf, U44)])

# ---------------- L168 · Ley 1098 de 2006, arts. 42 y 43 ----------------
U42 = "Ley 1098 de 2006, art. 42"; U43L = "Ley 1098 de 2006, art. 43"
T42_6 = "Organizar programas de nivelación de los niños y niñas que presenten dificultades de aprendizaje o estén retrasados en el ciclo escolar y establecer programas de orientación psicopedagógica y psicológica."
T42_1 = "Facilitar el acceso de los niños, niñas y adolescentes al sistema educativo y garantizar su permanencia."
T42_9 = "Garantizar la utilización de los medios tecnológicos de acceso y difusión de la cultura y dotar al establecimiento de una biblioteca adecuada."
T42_12 = "Evitar cualquier conducta discriminatoria por razones de sexo, etnia, credo, condición socio-económica o cualquier otra que afecte el ejercicio de sus derechos."
T43_2 = "Proteger eficazmente a los niños, niñas y adolescentes contra toda forma de maltrato, agresión física o sicológica, humillación, discriminación o burla de parte de los demás compañeros y de los profesores."
T43_3 = "Establecer en sus reglamentos los mecanismos adecuados de carácter disuasivo, correctivo y reeducativo para impedir la agresión física o psicológica, los comportamientos de burla, desprecio y humillación hacia niños y adolescentes con dificultades en el aprendizaje, en el lenguaje o hacia niños y adolescentes con capacidades sobresalientes o especiales."

caso("C561", "Dos años fuera del colegio",
     "Mateo, de 13 años, regresa a una institución oficial de Yopal después de dos años sin estudiar porque su familia trabajó en una finca lejana. Lo matriculan en 6.°, pero en Tecnología y en las demás áreas tiene vacíos importantes frente a sus compañeros. Algunos docentes sugieren que lo mejor es esperar a que repita el grado.")
item("caso", "Q687", "C561", "NOR-DERECHOS", 2, "Programas de nivelación para estudiantes retrasados en el ciclo escolar",
     "Según el artículo 42 de la Ley 1098 de 2006, la obligación especial de la institución frente a Mateo es",
     [("A", "organizar programas de nivelación y de orientación psicopedagógica, porque está retrasado en el ciclo escolar.",
       "Es correcta. El numeral 6 del artículo 42 obliga a organizar programas de nivelación para quienes presenten dificultades de aprendizaje o estén retrasados en el ciclo escolar y a establecer programas de orientación psicopedagógica. Mateo encaja en ese supuesto."),
      ("B", "evaluarlo con los mismos criterios del grupo, porque cualquier diferencia de trato sería una forma de discriminación.",
       "Es incorrecta. Confunde igualdad con trato idéntico. La norma prohíbe la discriminación, pero exige expresamente apoyos de nivelación para quienes están retrasados en el ciclo escolar; ofrecerlos no es discriminar, sino garantizar su permanencia."),
      ("C", "remitirlo a otra institución con un modelo flexible, porque el aula regular no está diseñada para su situación.",
       "Es incorrecta. Remitirlo como primera respuesta traslada la obligación a otro. El artículo 42 pide a la institución facilitar el acceso, garantizar la permanencia y organizar programas de nivelación; enviarlo a otro lugar sin intentarlo desconoce ese deber.")],
     "A",
     "El artículo 42 de la Ley 1098 de 2006 enumera las obligaciones especiales de las instituciones educativas. El numeral 6 les ordena organizar programas de nivelación de los niños y niñas que presenten dificultades de aprendizaje o estén retrasados en el ciclo escolar y establecer programas de orientación psicopedagógica y psicológica. El numeral 1, además, les pide garantizar la permanencia. Mateo está retrasado por haber estado dos años fuera, así que la respuesta institucional es la nivelación, no esperar a que repita ni remitirlo. En la CNSC, ante un estudiante con rezago, la respuesta correcta suele ser el apoyo dentro de la institución que garantiza su permanencia.",
     U42, "Rezago escolar: nivelación y orientación psicopedagógica dentro de la institución.",
     [(L1098, T42_6, U42), (L1098, T42_1, U42)])

caso("C562", "Las tabletas en las cajas",
     "Una institución oficial de Yopal recibió en donación treinta tabletas con contenidos educativos y culturales. Para evitar daños, el rector decide guardarlas en sus cajas en la rectoría. La docente de Tecnología propone usarlas en clase, y un directivo responde que, si se usan, que sea solo con los diez estudiantes de mejor promedio, porque las cuidarán mejor.")
item("caso", "Q688", "C562", "NOR-DERECHOS", 3, "Garantizar el uso de medios tecnológicos sin discriminación",
     "Con base en el artículo 42 de la Ley 1098 de 2006, la decisión más ajustada a las obligaciones de la institución es",
     [("A", "guardar las tabletas hasta contar con un seguro, porque proteger los bienes públicos también es una obligación del colegio.",
       "Es incorrecta. Cuidar los bienes es razonable, pero dejarlos guardados contradice la obligación del numeral 9 del artículo 42: garantizar la utilización de los medios tecnológicos de acceso y difusión de la cultura. El cuidado se resuelve con normas de uso, no con el encierro."),
      ("B", "usar las tabletas con todos los estudiantes y acordar normas de cuidado, porque se debe garantizar su utilización sin discriminar.",
       "Es correcta. El numeral 9 obliga a garantizar la utilización de los medios tecnológicos de acceso y difusión de la cultura, y el numeral 12 obliga a evitar cualquier conducta discriminatoria. Usarlas con todos, con normas de cuidado, cumple ambas obligaciones."),
      ("C", "prestar las tabletas solo a los estudiantes de mejor promedio, porque así se estimula el rendimiento y se reducen los daños.",
       "Es incorrecta. Restringir el acceso por promedio excluye a la mayoría por una condición que no justifica la diferencia de trato. El numeral 12 del artículo 42 obliga a evitar cualquier conducta discriminatoria que afecte el ejercicio de los derechos.")],
     "B",
     "El caso combina dos obligaciones del artículo 42 de la Ley 1098 de 2006. El numeral 9 pide garantizar la utilización de los medios tecnológicos de acceso y difusión de la cultura, de modo que guardar las tabletas en cajas incumple ese deber. El numeral 12 obliga a evitar cualquier conducta discriminatoria que afecte el ejercicio de los derechos, de modo que reservarlas para los mejores promedios tampoco es aceptable. La única opción que cumple ambas condiciones es usarlas con todos y acordar normas de cuidado. En la CNSC, cuando dos opciones parezcan prudentes, revise si alguna excluye a una parte de los estudiantes.",
     U42, "Medios tecnológicos: se garantiza su uso, y para todos, sin discriminar.",
     [(L1098, T42_9, U42), (L1098, T42_12, U42)])

caso("C563", "«El lento del salón»",
     "En la clase de programación de 8.° de una institución oficial de Yopal, un estudiante se equivoca varias veces al armar un algoritmo. El docente comenta en voz alta: «Ya llegó el lento del salón, como siempre». Varios compañeros se ríen. La madre del estudiante lo cuenta al coordinador, quien piensa que es un asunto entre adultos y que la Ley 1098 solo protege a los estudiantes de sus compañeros.")
item("caso", "Q689", "C563", "NOR-DERECHOS", 2, "Protección contra la burla de los profesores",
     "Según el artículo 43 de la Ley 1098 de 2006, la interpretación del coordinador",
     [("A", "es acertada, porque la conducta del docente es un asunto laboral que se resuelve solo por vía disciplinaria.",
       "Es incorrecta. Que la conducta pueda tener consecuencias disciplinarias no elimina la obligación de la institución hacia el estudiante. El artículo 43 incluye expresamente la protección contra la burla de parte de los profesores."),
      ("B", "es acertada, porque la obligación de proteger contra la burla se aplica solo cuando la agresión es entre compañeros.",
       "Es incorrecta. Es justamente el error del coordinador. El numeral 2 del artículo 43 dice que la protección es contra la humillación, discriminación o burla de parte de los demás compañeros y de los profesores."),
      ("C", "es equivocada, porque debe protegerse al estudiante de la humillación y la burla también de los profesores.",
       "Es correcta. El numeral 2 del artículo 43 obliga a proteger eficazmente a los niños, niñas y adolescentes contra toda forma de humillación, discriminación o burla de parte de los demás compañeros y de los profesores. El coordinador debe actuar.")],
     "C",
     "El artículo 43 de la Ley 1098 de 2006 establece la obligación ética fundamental de los establecimientos educativos: garantizar el pleno respeto a la dignidad, vida e integridad física y moral de los estudiantes dentro de la convivencia escolar. Su numeral 2 obliga a protegerlos eficazmente contra toda forma de maltrato, humillación, discriminación o burla de parte de los demás compañeros y de los profesores. El comentario del docente es una burla pública, así que la institución tiene el deber de actuar, además de lo disciplinario que corresponda. En la CNSC, recuerde que la protección de los estudiantes incluye las conductas de los adultos de la institución.",
     U43L, "La protección contra la burla cubre la que viene de compañeros y de profesores.",
     [(L1098, T43_2, U43L)])

caso("C564", "El manual y el programador del curso",
     "En 9.° de una institución oficial de Yopal, Julián tiene capacidades sobresalientes en programación y sus compañeros lo llaman con apodos, le esconden el cuaderno y se burlan cada vez que participa. Al revisar el manual de convivencia, un docente propone incluir solo la expulsión como sanción, y otro opina que el manual no tiene por qué ocuparse de él, porque la norma protege a los estudiantes con dificultades, no a los aventajados.")
item("caso", "Q690", "C564", "NOR-DERECHOS", 3, "Mecanismos disuasivos, correctivos y reeducativos en los reglamentos",
     "De acuerdo con el artículo 43 de la Ley 1098 de 2006, lo que debe incluir el manual de convivencia es",
     [("A", "mecanismos disuasivos, correctivos y reeducativos frente a la burla, que incluyan a quienes tienen capacidades sobresalientes.",
       "Es correcta. El numeral 3 del artículo 43 pide mecanismos de carácter disuasivo, correctivo y reeducativo para impedir la burla hacia estudiantes con dificultades en el aprendizaje o con capacidades sobresalientes. Responde a los dos errores planteados."),
      ("B", "la expulsión como única sanción frente a la burla, porque la severidad de la medida es lo que mejor disuade a los demás.",
       "Es incorrecta. La norma no se limita a sancionar. El artículo 43 exige mecanismos disuasivos, pero también correctivos y reeducativos; una sola sanción máxima deja por fuera la dimensión formativa que pide la ley."),
      ("C", "mecanismos para proteger a estudiantes con dificultades en el aprendizaje, porque los demás casos se tratan como conflictos comunes.",
       "Es incorrecta. Es una verdad a medias. El numeral 3 sí protege a quienes tienen dificultades en el aprendizaje, pero también menciona expresamente a los niños y adolescentes con capacidades sobresalientes o especiales, como Julián.")],
     "A",
     "El numeral 3 del artículo 43 de la Ley 1098 de 2006 obliga a los establecimientos a establecer en sus reglamentos mecanismos adecuados de carácter disuasivo, correctivo y reeducativo para impedir la agresión, la burla, el desprecio y la humillación hacia niños y adolescentes con dificultades en el aprendizaje, en el lenguaje o con capacidades sobresalientes o especiales. El caso tiene dos errores: reducir todo a la expulsión y excluir a los estudiantes sobresalientes. La opción correcta corrige ambos. En la CNSC, cuando una norma enumera tres tipos de mecanismos o varios grupos protegidos, desconfíe de las opciones que dejan uno por fuera.",
     U43L, "Reglamentos: mecanismos disuasivos, correctivos y reeducativos; protegen también a los de capacidades sobresalientes.",
     [(L1098, T43_3, U43L)])

# ---------------- L169 · Ley 115 de 1994, arts. 74 a 78 ----------------
U75 = "Ley 115 de 1994, art. 75"; U77 = "Ley 115 de 1994, art. 77"; U78 = "Ley 115 de 1994, art. 78"
T75a = "Divulgar información para orientar a la comunidad sobre la calidad, cantidad y características de las instituciones"
T75b = "Servir como factor para la administración y planeación de la educación y para la determinación de políticas educativas a nivel nacional y territorial."
T77 = "las instituciones de educación formal gozan de autonomía para organizar las áreas fundamentales de conocimientos definidas para cada nivel, introducir asignaturas optativas dentro de las áreas establecidas en la ley, adaptar algunas áreas a las necesidades y características regionales"
T77b = "Dentro de los límites fijados por la presente ley y el proyecto educativo institucional"
T78a = "El Ministerio de Educación Nacional diseñará los lineamientos generales de los procesos curriculares y, en la educación formal establecerá los indicadores de logros para cada grado de los niveles educativos"
T78b = "establecerán su plan de estudios particular que determine los objetivos por niveles, grados y áreas, la metodología, la distribución del tiempo y los criterios de evaluación y administración."
T78c = "Cuando haya cambios significativos en el currículo, el rector de la institución educativa oficial o privada lo presentará a la Secretaría de Educación Departamental o Distrital o a los organismos que hagan sus veces, para que ésta verifique el cumplimiento de los requisitos establecidos en la presente ley."

caso("C565", "Robótica como asignatura",
     "El consejo académico de una institución oficial de Yopal propone crear en 9.° una asignatura optativa de robótica dentro del área de Tecnología e Informática, coherente con el PEI. Un docente se opone: dice que las áreas y asignaturas vienen fijadas por la ley y que el colegio no puede cambiar nada sin que el Ministerio lo autorice primero.")
item("caso", "Q691", "C565", "PED-CURR", 2, "Autonomía escolar para introducir asignaturas optativas",
     "Según el artículo 77 de la Ley 115 de 1994, la propuesta del consejo académico",
     [("A", "no es viable, porque las asignaturas de cada área las define el Ministerio y el colegio solo las aplica.",
       "Es incorrecta. Es la objeción del docente. El artículo 77 reconoce autonomía a las instituciones para introducir asignaturas optativas dentro de las áreas establecidas en la ley; el Ministerio fija lineamientos, pero no define cada asignatura."),
      ("B", "es viable, porque las instituciones pueden introducir asignaturas optativas dentro de las áreas establecidas en la ley.",
       "Es correcta. El artículo 77 dice que, dentro de los límites de la ley y del PEI, las instituciones gozan de autonomía para introducir asignaturas optativas dentro de las áreas establecidas en la ley. La robótica se propone dentro del área de Tecnología."),
      ("C", "es viable solo si reemplaza una de las áreas obligatorias, porque el plan de estudios no admite más asignaturas.",
       "Es incorrecta. La norma no condiciona la asignatura optativa a sustituir un área obligatoria. El artículo 77 habla de introducirlas dentro de las áreas establecidas en la ley, no de eliminar áreas fundamentales para darles espacio.")],
     "B",
     "El artículo 77 de la Ley 115 de 1994 consagra la autonomía escolar: dentro de los límites fijados por la ley y el proyecto educativo institucional, las instituciones de educación formal pueden organizar las áreas fundamentales, introducir asignaturas optativas dentro de las áreas establecidas en la ley, adaptar algunas áreas a las necesidades regionales, adoptar métodos de enseñanza y organizar actividades formativas, siempre dentro de los lineamientos del Ministerio. La propuesta de robótica está dentro del área de Tecnología y es coherente con el PEI, así que es viable. En la CNSC, la autonomía escolar es amplia, pero siempre aparece con sus dos límites: la ley y el PEI.",
     U77, "Autonomía escolar: se pueden introducir asignaturas optativas dentro de las áreas de la ley, según el PEI.",
     [(L115, T77, U77), (L115, T77b, U77)])

caso("C566", "La nueva media técnica",
     "Una institución oficial de Yopal rediseñó por completo su currículo de la media para ofrecer una especialidad en sistemas agropecuarios: cambió objetivos, áreas, intensidades horarias y criterios de evaluación. El rector piensa que, como el colegio tiene autonomía, basta con aprobarlo en el consejo directivo y aplicarlo desde enero.")
item("caso", "Q692", "C566", "PED-CURR", 2, "Presentación de cambios significativos del currículo a la secretaría",
     "De acuerdo con el artículo 78 de la Ley 115 de 1994, frente a este cambio el rector debe",
     [("A", "aplicarlo directamente, porque la autonomía escolar permite a cada institución modificar su currículo sin informar a nadie.",
       "Es incorrecta. La autonomía existe, pero no elimina el control. El artículo 78 dice que, cuando haya cambios significativos en el currículo, el rector debe presentarlos a la secretaría de educación para que verifique los requisitos legales."),
      ("B", "enviarlo al Ministerio de Educación Nacional, porque solo este puede aprobar una nueva especialidad en la media técnica.",
       "Es incorrecta. Equivoca la instancia. El artículo 78 indica que los cambios significativos se presentan a la secretaría de educación o al organismo que haga sus veces; el Ministerio diseña los lineamientos generales, no revisa cada currículo."),
      ("C", "presentarlo a la secretaría de educación, para que verifique que el cambio cumple los requisitos establecidos en la ley.",
       "Es correcta. El artículo 78 dice que, cuando haya cambios significativos en el currículo, el rector lo presentará a la secretaría de educación o al organismo que haga sus veces, para que esta verifique el cumplimiento de los requisitos de la ley.")],
     "C",
     "El artículo 78 de la Ley 115 de 1994 combina autonomía y control. Los establecimientos definen su plan de estudios con base en los lineamientos del Ministerio y su PEI, pero cuando hay cambios significativos en el currículo, el rector debe presentarlos a la secretaría de educación o a los organismos que hagan sus veces, para que esta verifique el cumplimiento de los requisitos legales. Rediseñar la media completa es un cambio significativo, así que no basta con aprobarlo internamente ni corresponde enviarlo al Ministerio. En la CNSC, identifique la palabra clave «cambios significativos» y la instancia exacta que la norma nombra.",
     U78, "Cambios significativos del currículo: el rector los presenta a la secretaría de educación para verificación.",
     [(L115, T78c, U78)])

caso("C567", "¿Quién hace el plan de estudios?",
     "Una docente recién nombrada en una institución oficial de Yopal pregunta en la reunión de área de Tecnología cuándo llegará del Ministerio el plan de estudios de su área, porque cree que este documento viene listo, con objetivos, metodología, tiempos y criterios de evaluación iguales para todo el país. El jefe de área le explica cómo se reparten las responsabilidades.")
item("caso", "Q693", "C567", "PED-CURR", 3, "Lineamientos del Ministerio y plan de estudios de cada establecimiento",
     "Según el artículo 78 de la Ley 115 de 1994, la explicación correcta del jefe de área es que",
     [("A", "el Ministerio expide el plan de estudios de cada área y las instituciones lo adoptan sin cambios para garantizar la equidad.",
       "Es incorrecta. Es la creencia de la docente. El artículo 78 asigna al Ministerio los lineamientos generales y los indicadores de logros, pero el plan de estudios particular lo establece cada establecimiento conforme a su PEI."),
      ("B", "el Ministerio diseña los lineamientos y cada establecimiento, según su PEI, fija su plan de estudios particular.",
       "Es correcta. El artículo 78 dice que el Ministerio diseña los lineamientos generales de los procesos curriculares, y que los establecimientos, con su PEI y atendiendo esos lineamientos, establecen su plan de estudios particular."),
      ("C", "cada docente construye el plan de estudios de su asignatura, sin referentes nacionales, según lo que considere mejor.",
       "Es incorrecta. Se va al otro extremo. El plan de estudios es del establecimiento, no de cada docente de forma aislada, y se construye atendiendo los lineamientos generales que diseña el Ministerio de Educación Nacional.")],
     "B",
     "El artículo 78 de la Ley 115 de 1994 reparte las responsabilidades del currículo. Al Ministerio de Educación Nacional le corresponde diseñar los lineamientos generales de los procesos curriculares y establecer los indicadores de logros por grado. Los establecimientos, de conformidad con su Proyecto Educativo Institucional y atendiendo esos lineamientos, establecen su plan de estudios particular, con objetivos por niveles, grados y áreas, metodología, distribución del tiempo y criterios de evaluación. Las dos opciones incorrectas son extremos: todo centralizado o todo individual. En la CNSC, recuerde la secuencia: lineamientos nacionales, PEI y plan de estudios de la institución.",
     U78, "MEN: lineamientos e indicadores. Establecimiento: su plan de estudios, según el PEI.",
     [(L115, T78a, U78), (L115, T78b, U78)])

caso("C568", "Datos que alguien usa",
     "En una jornada pedagógica de una institución oficial de Yopal, varios docentes se quejan de tener que reportar cada año datos sobre matrícula, docentes y resultados para el sistema de información del sector educativo. Dicen que nadie usa esa información. El rector les recuerda lo que dice la Ley 115 sobre el Sistema Nacional de Información.")
item("caso", "Q694", "C568", "NOR-SERV", 1, "Objetivos del Sistema Nacional de Información de la educación",
     "Según el artículo 75 de la Ley 115 de 1994, uno de los objetivos fundamentales del Sistema Nacional de Información es",
     [("A", "clasificar a las instituciones según sus resultados para sancionar a las que obtengan los puntajes más bajos.",
       "Es incorrecta. El artículo 75 no le asigna al sistema una función sancionatoria. Sus objetivos son divulgar información para orientar a la comunidad y servir para la administración, la planeación y la determinación de políticas educativas."),
      ("B", "reemplazar la autoevaluación institucional, para que las decisiones del colegio se tomen con datos nacionales.",
       "Es incorrecta. La norma no dice que el sistema sustituya los procesos internos de la institución. Su propósito es orientar a la comunidad y apoyar la administración, la planeación y la definición de políticas a nivel nacional y territorial."),
      ("C", "servir para la administración y planeación de la educación y para la determinación de políticas educativas.",
       "Es correcta. El literal b del artículo 75 dice que el sistema debe servir como factor para la administración y planeación de la educación y para la determinación de políticas educativas a nivel nacional y territorial.")],
     "C",
     "El artículo 75 de la Ley 115 de 1994 ordena al Ministerio, con la asesoría de la Junta Nacional de Educación, establecer un Sistema Nacional de Información de la educación formal, no formal e informal, que opera de manera descentralizada. Sus objetivos fundamentales son dos: divulgar información para orientar a la comunidad sobre la calidad, cantidad y características de las instituciones, y servir como factor para la administración y planeación de la educación y para la determinación de políticas educativas. Por eso los datos que reporta el colegio sí tienen un uso. En la CNSC, los sistemas de información se asocian con orientar y planear, no con sancionar.",
     U75, "Sistema Nacional de Información: orientar a la comunidad y servir a la planeación y a las políticas.",
     [(L115, T75b, U75), (L115, T75a, U75)])

# ---------------- L170 · Decreto 1278 de 2002, arts. 47 a 53 ----------------
U48 = "Decreto 1278 de 2002, art. 48"; U49 = "Decreto 1278 de 2002, art. 49"; U50 = "Decreto 1278 de 2002, art. 50"; U53 = "Decreto 1278 de 2002, art. 53"
T48 = "podrán estimularse las investigaciones o escritos que interesen al sector educativo, innovaciones educativas o experiencias significativas en el aula que contribuyan al mejoramiento de la calidad de la educación."
T49 = "que en ningún caso constituirán factor salarial para ningún efecto legal"
T49b = "y sólo podrán concederse si tienen las correspondientes apropiaciones presupuestales."
T50a = "En servicio activo, que comprende el desempeño de sus funciones, el encargo y la comisión de servicios."
T50b = "Separados temporalmente del servicio o de sus funciones, esto es, en comisión de estudios, en comisión de estudios no remunerada, en comisión para ocupar cargo de libre nombramiento o remoción, en licencia"
T53a = "que los traslados prevalecerán sobre los listados de elegibles del concurso dentro de la respectiva entidad territorial certificada"
T53b = "y que el traslado por razones de seguridad debe prevalecer sobre cualquier otra modalidad de provisión de los empleos de carrera docente."

ficha = {
    "id": "F58", "familia": "NOR-ESTATUTO",
    "titulo": "Estímulos, situaciones administrativas y traslados (Decreto 1278, arts. 47 a 53)",
    "lectura": "El Decreto 1278 de 2002 prevé estímulos y compensaciones para los docentes. Donde falten docentes especializados, pueden concederse estímulos para estudios de profesionalización o especialización mediante comisiones de estudio o pasantías, y también pueden estimularse investigaciones, innovaciones educativas o experiencias significativas en el aula que mejoren la calidad. El Gobierno reglamenta estos estímulos, que en ningún caso constituyen factor salarial y solo pueden concederse si hay apropiaciones presupuestales. El capítulo de situaciones administrativas distingue tres situaciones: servicio activo (desempeño de funciones, encargo y comisión de servicios), separación temporal (comisión de estudios, comisión para cargo de libre nombramiento, licencia, permiso, vacaciones, suspensión o servicio militar) y retiro. Los traslados proceden discrecionalmente por necesidad del servicio, por razones de seguridad debidamente comprobadas o por solicitud propia; prevalecen sobre los listados de elegibles, y el traslado por seguridad prevalece sobre cualquier otra modalidad de provisión.",
    "puntos": [
        "Estímulos (art. 48): estudios en áreas con carencia de docentes especializados; investigaciones, innovaciones y experiencias significativas.",
        "Reglamentación (art. 49): los estímulos no son factor salarial y requieren apropiaciones presupuestales.",
        "Servicio activo (art. 50): desempeño de funciones, encargo y comisión de servicios; la comisión de estudios y la licencia son separación temporal.",
        "Traslados (art. 53): discrecionales, por seguridad o por solicitud propia; prevalecen sobre la lista de elegibles y el de seguridad prevalece sobre todo.",
    ],
    "citas": [
        {"doc": D1278, "texto": T49, "ubicacion": U49},
        {"doc": D1278, "texto": T50a, "ubicacion": U50},
    ],
}

item("conocimiento", "K115", "F58", "NOR-ESTATUTO", 1, "Los estímulos no constituyen factor salarial",
     "Según el artículo 49 del Decreto 1278 de 2002, los estímulos, incentivos y compensaciones que reglamente el Gobierno Nacional",
     [("A", "se suman al salario básico del docente y se tienen en cuenta para liquidar sus prestaciones sociales.",
       "Es incorrecta. Es justamente lo que la norma descarta. El artículo 49 dice que estos estímulos, incentivos y compensaciones en ningún caso constituirán factor salarial para ningún efecto legal, así que no se suman para prestaciones."),
      ("B", "se conceden aunque no haya apropiación presupuestal, porque son un derecho adquirido de los docentes.",
       "Es incorrecta. El artículo 49 dice lo contrario: los estímulos solo podrán concederse si tienen las correspondientes apropiaciones presupuestales. No son un derecho automático, sino un beneficio sujeto a disponibilidad."),
      ("C", "nunca constituyen factor salarial y solo se conceden si existen las apropiaciones presupuestales.",
       "Es correcta. El artículo 49 dice que los estímulos, incentivos y compensaciones en ningún caso constituirán factor salarial para ningún efecto legal y que solo podrán concederse si tienen las correspondientes apropiaciones presupuestales.")],
     "C",
     "El artículo 49 del Decreto 1278 de 2002 ordena al Gobierno Nacional reglamentar los estímulos, incentivos y compensaciones del estatuto, estableciendo periodicidades, cuantías, número de beneficiarios y condiciones, con base en los principios de igualdad, transparencia, objetividad, méritos y buen servicio. Fija dos reglas que la CNSC suele preguntar: estos beneficios en ningún caso constituyen factor salarial para ningún efecto legal y solo pueden concederse si existen las apropiaciones presupuestales correspondientes. Por eso las opciones que los suman al salario o los vuelven obligatorios sin presupuesto son incorrectas. Recuerde la fórmula: estímulo sí, factor salarial no, y siempre con presupuesto.",
     U49, "Estímulos: nunca factor salarial y solo con apropiación presupuestal.",
     [(D1278, T49, U49), (D1278, T49b, U49)])

item("conocimiento", "K116", "F58", "NOR-ESTATUTO", 1, "Qué comprende el servicio activo",
     "De acuerdo con el artículo 50 del Decreto 1278 de 2002, un docente se encuentra en servicio activo cuando está",
     [("A", "en comisión de estudios, porque se forma para mejorar el servicio educativo que presta en su institución.",
       "Es incorrecta. Aunque la formación beneficia al servicio, el artículo 50 ubica la comisión de estudios entre las situaciones de separación temporal del servicio o de sus funciones, no en el servicio activo."),
      ("B", "en comisión de servicios, porque esta situación hace parte del servicio activo junto con el encargo.",
       "Es correcta. El artículo 50 dice que el servicio activo comprende el desempeño de sus funciones, el encargo y la comisión de servicios. El artículo 51 lo confirma al describir cuándo el educador está en servicio activo."),
      ("C", "en licencia, porque conserva su vínculo con la entidad y su cargo no queda vacante mientras dura.",
       "Es incorrecta. Conservar el vínculo no significa estar en servicio activo. El artículo 50 incluye la licencia entre las situaciones de separación temporal del servicio, junto con la comisión de estudios y los permisos.")],
     "B",
     "El artículo 50 del Decreto 1278 de 2002 distingue tres situaciones administrativas: en servicio activo, separados temporalmente del servicio y retirados. El servicio activo comprende el desempeño de sus funciones, el encargo y la comisión de servicios. En cambio, la comisión de estudios, la comisión para ocupar cargo de libre nombramiento y remoción, la licencia, el permiso y las vacaciones son formas de separación temporal. La trampa típica es confundir las dos comisiones: la de servicios es servicio activo; la de estudios es separación temporal. En la CNSC, memorice las tres que forman el servicio activo: funciones, encargo y comisión de servicios.",
     U50, "Servicio activo = funciones + encargo + comisión de servicios. Comisión de estudios y licencia = separación temporal.",
     [(D1278, T50a, U50), (D1278, T50b, U50)])

caso("C569", "La vacante de la sede urbana",
     "En Yopal queda una vacante definitiva de docente de Tecnología en una sede urbana. Para proveerla hay tres posibilidades: un docente en propiedad de una sede rural con amenazas debidamente comprobadas por las autoridades, que pidió traslado por razones de seguridad; una aspirante que ocupa el primer lugar en la lista de elegibles del concurso; y otro docente que presentó antes una solicitud de traslado por razones personales.")
item("caso", "Q695", "C569", "NOR-ESTATUTO", 3, "Prevalencia del traslado por razones de seguridad",
     "Según el parágrafo del artículo 53 del Decreto 1278 de 2002, la vacante debe proveerse primero con",
     [("A", "el traslado del docente amenazado, porque el traslado por razones de seguridad prevalece sobre cualquier otra modalidad.",
       "Es correcta. El parágrafo del artículo 53 dice que los traslados prevalecen sobre los listados de elegibles y que el traslado por razones de seguridad debe prevalecer sobre cualquier otra modalidad de provisión de los empleos de carrera docente."),
      ("B", "el nombramiento de la primera de la lista de elegibles, porque el concurso de méritos tiene prioridad sobre los traslados.",
       "Es incorrecta. Invierte la regla. El parágrafo del artículo 53 dice que los traslados prevalecerán sobre los listados de elegibles del concurso dentro de la respectiva entidad territorial certificada, de modo que la lista no va primero."),
      ("C", "el traslado del docente que lo pidió primero, porque las solicitudes de traslado se atienden en el orden en que llegan.",
       "Es incorrecta. Es un criterio razonable entre solicitudes del mismo tipo, pero aquí concurre un traslado por razones de seguridad debidamente comprobadas, que según el artículo 53 prevalece sobre cualquier otra modalidad de provisión.")],
     "A",
     "El caso exige ordenar tres posibilidades con el parágrafo del artículo 53 del Decreto 1278 de 2002. Primero, los traslados prevalecen sobre los listados de elegibles del concurso dentro de la entidad territorial certificada, así que la lista de elegibles queda detrás. Segundo, entre los traslados, el que se hace por razones de seguridad debe prevalecer sobre cualquier otra modalidad de provisión de los empleos de carrera. Como las amenazas están debidamente comprobadas, el docente amenazado va primero. En la CNSC, cuando aparezcan varias formas de proveer un cargo, recuerde la jerarquía: seguridad, luego otros traslados y luego la lista de elegibles.",
     U53, "Provisión de vacantes: traslado por seguridad, luego otros traslados, luego lista de elegibles.",
     [(D1278, T53a, U53), (D1278, T53b, U53)])

caso("C570", "La app de la huerta escolar",
     "Andrea, docente de Tecnología de una institución oficial de Yopal, desarrolló con sus estudiantes de 10.° una aplicación para registrar el riego y la cosecha de la huerta escolar. La experiencia mejoró la comprensión de los datos y la asistencia a clase. Un colega le dice que el estatuto docente solo da estímulos para posgrados y que, si recibiera alguno, se sumaría a su salario para la pensión.")
item("caso", "Q696", "C570", "NOR-ESTATUTO", 3, "Estímulos a innovaciones y experiencias significativas en el aula",
     "Con base en los artículos 48 y 49 del Decreto 1278 de 2002, la afirmación del colega",
     [("A", "es correcta en las dos partes, porque los estímulos son para posgrados y, cuando se conceden, se suman al salario.",
       "Es incorrecta. Las dos partes fallan. El artículo 48 prevé estímulos también para innovaciones y experiencias significativas, y el artículo 49 dice que los estímulos en ningún caso constituirán factor salarial para ningún efecto legal."),
      ("B", "es correcta solo en la segunda parte, porque los estímulos que se conceden sí se suman al salario del docente.",
       "Es incorrecta. Acierta al descartar la primera parte, pero falla en la segunda. El artículo 49 dice que los estímulos, incentivos y compensaciones en ningún caso constituirán factor salarial para ningún efecto legal."),
      ("C", "es errada en ambas partes, porque se estimulan experiencias significativas y ningún estímulo es factor salarial.",
       "Es correcta. El artículo 48 dice que podrán estimularse innovaciones educativas o experiencias significativas en el aula que mejoren la calidad, y el artículo 49 dice que esos estímulos en ningún caso constituirán factor salarial.")],
     "C",
     "El caso pide revisar dos afirmaciones. La primera dice que solo hay estímulos para posgrados, pero el artículo 48 del Decreto 1278 de 2002 prevé estímulos para estudios en áreas con carencia de docentes especializados y, además, para investigaciones, innovaciones educativas o experiencias significativas en el aula que contribuyan al mejoramiento de la calidad, como la de Andrea. La segunda dice que el estímulo se suma al salario, pero el artículo 49 establece que estos beneficios en ningún caso constituirán factor salarial para ningún efecto legal. En la CNSC, cuando una afirmación tiene dos partes, verifique cada una por separado contra la norma.",
     U48, "Se pueden estimular experiencias significativas en el aula; ningún estímulo es factor salarial.",
     [(D1278, T48, U48), (D1278, T49, U49)])

# ---------------- Familias priorizadas por los intentos de la semana ----------------
U40 = "Decreto 1965 de 2013, art. 40"
T40_I = "Corresponden a este tipo los conflictos manejados inadecuadamente y aquellas situaciones esporádicas que inciden negativamente en el clima escolar, y que en ningún caso generan daños al cuerpo o a la salud."
T40_II = "Corresponden a esta tipo las situaciones de agresión escolar, acoso escolar (bullying) y ciberacoso (Ciberbullying), que no revistan las características de la comisión de un delito y que cumplan con cualquiera de las siguientes características:"
T40_IIa = "Que se presenten de manera repetida o sistemática."

caso("C571", "El acento de Yeison",
     "Yeison llegó a 7.° desde otra región. Desde hace seis semanas, en casi todas las clases de Tecnología, dos compañeros imitan su acento cuando participa, le cambian el nombre en los archivos del grupo y lo excluyen de los equipos de trabajo. Nunca lo han golpeado ni le han causado lesiones, y la situación no constituye un delito. Yeison ya no quiere participar en clase.")
item("caso", "Q697", "C571", "NOR-CONV-TIPO", 3, "Tipo II por agresión repetida o sistemática sin daño al cuerpo",
     "De acuerdo con el artículo 40 del Decreto 1965 de 2013, la situación de Yeison se clasifica como",
     [("A", "Tipo I, porque no hay daño al cuerpo o a la salud y se trata de comportamientos que afectan el clima escolar.",
       "Es incorrecta. Es el distractor más cercano. La Tipo I comprende conflictos manejados inadecuadamente y situaciones esporádicas; aquí la agresión se repite desde hace seis semanas, lo cual la saca de lo esporádico aunque no haya daño físico."),
      ("B", "Tipo II, porque es una agresión que se presenta de manera repetida o sistemática y no constituye un delito.",
       "Es correcta. El artículo 40 clasifica como Tipo II las situaciones de agresión escolar o acoso escolar que no revistan las características de un delito y que se presenten de manera repetida o sistemática. Basta con esa característica."),
      ("C", "Tipo III, porque el acoso escolar sostenido en el tiempo se remite siempre a las autoridades como un presunto delito.",
       "Es incorrecta. La Tipo III exige que la agresión sea constitutiva de un presunto delito, y el caso aclara que no lo es. Que el acoso sea sostenido lo convierte en Tipo II, no en Tipo III.")],
     "B",
     "El artículo 40 del Decreto 1965 de 2013 clasifica las situaciones en tres tipos. La Tipo I corresponde a conflictos manejados inadecuadamente y a situaciones esporádicas que en ningún caso generan daños al cuerpo o a la salud. La Tipo II abarca la agresión escolar, el acoso escolar y el ciberacoso que no constituyan delito y que cumplan cualquiera de estas características: presentarse de manera repetida o sistemática, o causar daños al cuerpo o a la salud sin incapacidad. Las burlas a Yeison se repiten desde hace seis semanas, así que es Tipo II aunque no haya lesiones. En la CNSC, la ausencia de daño físico no basta para clasificar como Tipo I: revise si la conducta es esporádica.",
     U40, "Sin daño físico pero repetida o sistemática = Tipo II. Tipo I exige que sea esporádica.",
     [(D1965, T40_II, U40), (D1965, T40_IIa, U40), (D1965, T40_I, U40)])

U_G30_67A = "Guía 30 MEN, desempeños de 6.° a 7.°, Apropiación y uso de la tecnología"
T_SEG67 = "Analizo y aplico las normas de seguridad que se deben tener en cuenta para el uso de algunos artefactos, productos y sistemas tecnológicos."

caso("C572", "La regleta de la sala",
     "En la sala de informática de una institución oficial de Yopal, los estudiantes de 7.° conectan cada día varios computadores, un videobeam y los cargadores de sus celulares a una sola regleta, que se calienta. El empaque de la regleta trae advertencias del fabricante sobre la carga máxima y las condiciones de uso. La docente de Tecnología quiere aprovechar la situación para trabajar el desempeño de la Guía 30 relacionado con la seguridad.")
item("caso", "Q698", "C572", "DIS-SEG", 2, "Analizar y aplicar normas de seguridad en el uso de artefactos",
     "La actividad más coherente con el desempeño de la Guía 30 para 6.° y 7.° es que los estudiantes",
     [("A", "lean las advertencias del fabricante, identifiquen qué usos de la sala las incumplen y reorganicen las conexiones.",
       "Es correcta. El desempeño pide analizar y aplicar las normas de seguridad para el uso de artefactos. Leer las advertencias, contrastarlas con la situación real y reorganizar las conexiones integra el análisis y la aplicación."),
      ("B", "dejen de manipular las conexiones y que la docente se encargue de conectar los equipos al iniciar cada clase.",
       "Es incorrecta. Reduce el riesgo inmediato, pero los estudiantes no analizan ni aplican ninguna norma de seguridad. Sería una medida administrativa válida, no una actividad que desarrolle el desempeño de la Guía 30."),
      ("C", "copien en el cuaderno una lista de reglas generales de seguridad eléctrica y la expongan en una cartelera del aula.",
       "Es incorrecta. Copiar y exponer reglas generales se queda en el reconocimiento. El desempeño pide analizar y aplicar normas de seguridad sobre artefactos concretos, y la cartelera no conecta las reglas con la regleta de la sala.")],
     "A",
     "La Guía 30 incluye, para 6.° y 7.°, en el componente de apropiación y uso de la tecnología, el desempeño: «Analizo y aplico las normas de seguridad que se deben tener en cuenta para el uso de algunos artefactos, productos y sistemas tecnológicos». Tiene dos verbos: analizar y aplicar. La opción correcta pone a los estudiantes a leer las advertencias reales del fabricante, contrastarlas con lo que pasa en la sala y corregir las conexiones. Prohibir el uso evita el riesgo pero no enseña, y la cartelera no llega a la aplicación. En la CNSC, revise que la actividad cumpla todos los verbos del desempeño y que trabaje sobre el artefacto real del caso.",
     U_G30_67A, "Seguridad en la Guía 30: los estudiantes analizan y aplican las normas sobre el artefacto real.",
     [(G30, T_SEG67, U_G30_67A)])

U_OC_CTS = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), 4.2.4"
T_CTS1 = "De otro lado, se puede comenzar desde la evaluación de un producto tecnológico cuyos efectos aún no son visibles en la sociedad o el ambiente"
T_CTS2 = "Promover la alfabetización tecnológica y científica, a partir de la búsqueda de información en fuentes válidas y no tan válidas que permitan contrastar las creencias y verdades en relación con la problemática abordada."
T_CTS3 = "a partir de la confrontación argumentada de sus posiciones en función de la búsqueda de un consenso y solución factible para el problema"

caso("C573", "La inteligencia artificial en las tareas",
     "En 10.° de una institución oficial de Yopal, los estudiantes discuten si usar herramientas de inteligencia artificial para hacer las tareas es bueno o malo. Unos dicen que es trampa y otros que es el futuro. La docente de Tecnología quiere abordar el tema con la estrategia didáctica de enfoque CTS que proponen las Orientaciones Curriculares.")
item("caso", "Q699", "C573", "DIS-DIDAC", 3, "Diseñar una deliberación con enfoque CTS sobre un producto de efectos aún no visibles",
     "La secuencia más coherente con la estrategia de enfoque CTS de las Orientaciones Curriculares es que la docente",
     [("A", "explique los riesgos de la inteligencia artificial, prohíba su uso en las tareas y pida un ensayo que justifique la norma.",
       "Es incorrecta. El tema es pertinente, pero la docente impone una postura en lugar de favorecer la construcción propia de argumentos. La estrategia CTS busca independencia de juicio mediante la búsqueda de información y la confrontación argumentada."),
      ("B", "plantee la pregunta por sus efectos, oriente búsquedas en fuentes válidas y no tan válidas, y promueva un debate argumentado.",
       "Es correcta. Las Orientaciones proponen iniciar desde la evaluación de un producto cuyos efectos aún no son visibles, buscar información en fuentes válidas y no tan válidas para contrastar creencias y confrontar posiciones buscando un consenso."),
      ("C", "enseñe a escribir buenas instrucciones para la inteligencia artificial, de modo que los estudiantes la usen con mayor eficacia.",
       "Es incorrecta. Desarrollar el uso eficiente de una herramienta corresponde al componente de apropiación y uso, no a la reflexión crítica que persigue el enfoque CTS. Sería pertinente para otro propósito, pero no responde al planteado.")],
     "B",
     "Las Orientaciones Curriculares (2022) describen el enfoque CTS como una estrategia de reflexión crítica sobre los impactos de la tecnología. Una de sus formas de inicio es la evaluación de un producto tecnológico cuyos efectos aún no son visibles en la sociedad, como la inteligencia artificial en las tareas. Luego proponen promover la búsqueda de información en fuentes válidas y no tan válidas para contrastar creencias, y estimular la independencia de juicio mediante la confrontación argumentada de posiciones en busca de un consenso. Imponer una postura o enseñar a usar mejor la herramienta no cumplen ese propósito. En la CNSC, el enfoque CTS se reconoce por deliberar con argumentos, no por transmitir conclusiones.",
     U_OC_CTS, "Enfoque CTS: problema o producto de efectos inciertos, búsqueda contrastada de información y deliberación argumentada.",
     [(OC, T_CTS1, U_OC_CTS), (OC, T_CTS2, U_OC_CTS), (OC, T_CTS3, U_OC_CTS)])

U_G30_89N = "Guía 30 MEN, desempeños de 8.° a 9.°, Naturaleza y evolución de la tecnología"
T_REAL89 = "Identifico artefactos que contienen sistemas de control con realimentación."

caso("C574", "Artefactos de la cocina",
     "En 8.° de una institución oficial de Yopal, la docente de Tecnología pide a los estudiantes que elijan un artefacto de su casa y expliquen si contiene un sistema de control con realimentación. Tres estudiantes presentan estas respuestas: uno elige la nevera, otro la licuadora y otro un bombillo con temporizador que se apaga solo después de un tiempo programado.")
item("caso", "Q700", "C574", "DIS-SIST", 3, "Identificar artefactos con sistemas de control con realimentación",
     "La respuesta que evidencia el desempeño de la Guía 30 para 8.° y 9.° es la del estudiante que afirma:",
     [("A", "«La licuadora, porque el usuario elige la velocidad con un selector y el motor la mantiene mientras está encendida».",
       "Es incorrecta. En la licuadora el usuario fija la orden y el motor la ejecuta, pero ningún elemento mide el resultado para corregir el funcionamiento. Es un control manual en lazo abierto, sin realimentación."),
      ("B", "«El bombillo con temporizador, porque se apaga solo después del tiempo programado, sin que nadie lo tenga que tocar».",
       "Es incorrecta. Es el distractor más cercano: funciona de forma automática, pero el temporizador solo cuenta tiempo y no mide la salida. Automático no es lo mismo que realimentado; se trata de un control en lazo abierto."),
      ("C", "«La nevera, porque su termostato mide la temperatura interior y enciende o apaga el compresor según lo que mide».",
       "Es correcta. En la nevera, el termostato mide la temperatura, que es el resultado del funcionamiento, y con esa información enciende o apaga el compresor. Esa información de la salida que vuelve al control es la realimentación.")],
     "C",
     "La Guía 30 incluye para 8.° y 9.° el desempeño «Identifico artefactos que contienen sistemas de control con realimentación». Hay realimentación cuando el sistema mide su propio resultado y usa esa información para corregir su funcionamiento: la nevera mide la temperatura con el termostato y, según lo que mide, enciende o apaga el compresor. La licuadora depende de la orden del usuario, y el bombillo con temporizador es automático pero no mide la salida, solo cuenta tiempo. Ese es el error típico: confundir automático con realimentado. En la CNSC, busque siempre el elemento que mide la salida y la información que vuelve al control.",
     U_G30_89N, "Realimentación = el sistema mide su salida y corrige. Automático no siempre es realimentado.",
     [(G30, T_REAL89, U_G30_89N)])

lote = {"id": "2026-12-15", "fecha": "2026-12-15", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-15.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems")
