"""Lote 2026-12-29 (ficha F73 sobre saber y conocimiento tecnológico; DIS, PED, NOR, LC, RC, CB, PSI).

Plan de lectura: todas las lecturas pendientes de la aspirante (va en L034) ya tienen 4 o más ítems, salvo las
omitidas por vigencia en lotes anteriores (L210, L212-L215, L217, L219, L226, L228). Por eso hoy se refuerzan sus
próximas lecturas de Orientaciones Curriculares (L038, L041, L044) con casos nuevos.
Prioridad por fallos de la aspirante (últimos 7 días): NOR-SIST, PED-INCL, LC-LIT, NOR-ESTATUTO.
"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OC = "orientaciones_tecnologia_2022"; G30 = "guia30_mineducacion_2008"; D1421 = "decreto_1421_2017"
D1075 = "decreto_1075_2015"; D1965 = "decreto_1965_2013"; D1278 = "decreto_1278_2002"
R3842 = "resolucion_3842_2022_ocr"; ANEXO = "anexo_tecnico_2026"
FECHA = "2026-12-29"
OCU = "Orientaciones Curriculares de Tecnología e Informática (MEN, 2022)"

casos, items = [], []


def caso(cid, titulo, texto):
    casos.append({"id": cid, "titulo": titulo, "texto": texto})


def item(tipo, iid, ref, familia, dif, comp, enun, ops, clave, expl, fuente, consejo, citas):
    """ops: la primera opción es la correcta; se ubica en la letra 'clave'."""
    ops = sorted(ops, key=lambda o: not o[1].startswith("Es correcta"))   # la correcta primero
    corr, *otras = ops
    orden = {"A": [corr] + otras, "B": [otras[0], corr, otras[1]], "C": otras + [corr]}[clave]
    it = {"tipo": tipo, "id": iid}
    it["caso" if tipo == "caso" else "ficha"] = ref
    it.update({"familia": familia, "dificultad": dif, "competencia": comp, "enunciado": enun,
               "opciones": [{"l": l, "t": t, "j": j} for l, (t, j) in zip("ABC", orden)], "clave": clave,
               "explicacion": expl, "fuente": fuente, "consejo": consejo,
               "citas": [{"doc": d, "texto": t, "ubicacion": u} for d, t, u in citas]})
    items.append(it)


# ======================= Textos literales =======================
T_INT1 = "La tecnología incluye, tanto los artefactos analógicos tangibles como una jarra o una nave espacial, como artefactos digitales e intangibles como los programas de computador o las organizaciones."
T_INT2 = "También involucra a las personas, la infraestructura y los procesos requeridos para diseñar, manufacturar, operar, reparar y optimizar estos."
T_HAB = "El conocimiento tecnológico nos habilita para adoptar una tecnología sobre otra, adaptar productos tecnológicos a tareas para las que nos estaban pensados, generar nueva tecnología, evaluar y administrar sus usos e impactos con criterios claros sobre sus límites, usos y beneficios"
T_ODS1 = "La actualización aquí realizada vislumbra para las niñas, niños y adolescentes que cursan la educación básica y media un estímulo para la innovación e invención de productos tecnológicos que resuelven algunos de los ODS más cercanos con la realidad de nuestro territorio nacional"
T_ODS2 = "requiere con apremio la reducción de desigualdades sociales entre los centros rurales y urbanos"
T_PC = "Favorece el desarrollo del Pensamiento computacional necesario para la realización de las prácticas tecnológicas asociadas con la formulación de problemas y sus soluciones, mediante la generación de procesos de pensamiento lógico, sistémico y algorítmico que se materializan en secuencias de instrucciones y programas informáticos"
T_MOT = "Se sugiere trabajar la motivación a través del estímulo de la curiosidad científica y tecnológica, para mostrar su pertinencia en la realidad local y su contribución a la satisfacción de necesidades básicas."
T_FLEX = "Por ello es indispensable generar flexibilidad y creatividad en su enseñanza, a lo largo de todos los niveles educativos."
T_TEC1 = "De este origen se rescata la idea de la técnica como el saber-hacer, que surge en forma empírica o artesanal."
T_TEC2 = "La tecnología, en cambio, involucra el conocimiento, o “logos”, es decir, responde al saber cómo hacer y por qué, y, debido a ello, está más vinculada con la ciencia."
T_QUE = "La tecnología representa un cuerpo de conocimientos, de naturaleza fáctica y lógica, que a través del diseño, planeación y elaboración de sistemas materializa la actividad cognitiva de la persona o de una comunidad en procura de establecer soluciones que mejoran la calidad de vida"
T_SAB = "un tipo de saber de orden tanto práctico (cómo y con qué hacer, qué hace y para qué sirve), como un conocimiento de naturaleza declarativa (qué es, qué hace y por qué lo hace, cómo lograrlo) y valorativo (para qué lo hacemos y qué impactos conlleva hacerlo)"
T_PROD = "Es importante, señalar que este saber y conocimiento tecnológico son productos tecnológicos en sí, pues generan algo que no estaba presente en el mundo."
T_EV0 = "Las prácticas encarnan una dificultad, ya que estos conceptos procedimentales en ocasiones no puede ser enunciados en conceptos declarativos sino solamente expresados mediante diversas formas de acción directa sobre el mundo"
T_EV1 = "debe privilegiarse su evaluación a través de prácticas en que el estudiante demuestra y enuncia cómo proceder, realizar un procedimiento, desarrollar un producto, diseñar un artefacto, programar un aplicativo"
T_EV2 = "Su evaluación, implica la observación objetiva de la secuencia de acciones sistemáticas y organizadas que la niña, niño o adolescente realiza para alcanzar un fin"
T_REC = "El PIAR definirá estrategias de trabajo para las familias durante los recesos escolares, en el marco del principio de corresponsabilidad, y para facilitar las transiciones entre grados y niveles."
T_PMI = "El directivo del establecimiento educativo deberá articular en los planes de mejoramiento institucional aquellos ajustes razonables que requieran los estudiantes con discapacidad y que han sido incluidos en los PIAR, con el propósito de garantizar la gestión efectiva de los mismos y generalizar los ajustes que se podrán realizar a manera de diseños universales para todos los estudiantes"
T_BAS = "La denominación desempeño básico se entiende como la superación de los desempeños necesarios en relación con las áreas obligatorias y fundamentales, teniendo como referentes los estándares básicos, las orientaciones y lineamientos expedidos por el Ministerio de Educación Nacional y lo establecido en el proyecto educativo institucional."
T_ESC = "Cada establecimiento educativo definirá y adoptará su escala de valoración de los desempeños de los estudiantes en su sistema de evaluación."
T_NUE = "Informar sobre el sistema de evaluación a los nuevos estudiantes, padres de familia y docentes que ingresen durante cada período escolar."
T_DIV = "Divulgar el sistema institucional de evaluación de los estudiantes a la comunidad educativa."
T45a = "Si en cualquiera de las situaciones a las que hace referencia el artículo 40 del presente Decreto se evidencia una vulneración de los derechos de los niños, niñas y adolescentes involucrados en el hecho, el Presidente del Comité Escolar de Convivencia deberá poner la situación en conocimiento de la autoridad administrativa competente con los soportes de las acciones previas adelantadas"
T45b = "Lo anterior, sin perjuicio de que el establecimiento educativo continúe con el procedimiento necesario para restablecer el clima escolar."
T44s = "Los casos sometidos a este protocolo serán objeto de seguimiento por parte del Comité Escolar de Convivencia, de la autoridad que asuma el conocimiento y del Comité municipal, distrital o departamental de Convivencia Escolar que ejerza jurisdicción sobre el establecimiento educativo en el cual se presentó el hecho."
T_APL = "La aplicación de los protocolos tendrá lugar frente a las situaciones que se presenten de estudiantes hacia otros miembros de la comunidad educativa, o de otros miembros de la comunidad educativa hacia estudiantes."
T_RET = "El docente que sea excluido del Escalafón Docente y retirado del servicio por obtener calificación no satisfactoria en evaluación de desempeño, podrá concursar en la siguiente convocatoria, debiendo someterse de nuevo a período de prueba, y en caso de que la supere, será inscrito nuevamente en el Escalafón Docente, en el grado que le corresponda de acuerdo con el título académico que acredite, pero iniciando en el Nivel Salarial A."
T_COMP = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."
T_BLAN = "Valoración de competencias blandas como liderazgo, ética, trabajo en equipo y ciudadanía"

# ======================= DIS-CONC · L044 =======================
caso("C809", "¿La cooperativa también es tecnología?",
     "En sexto grado, los estudiantes de una sede rural de Yopal hacen una lista de las tecnologías de su vereda: el tractor, el celular y la ordeñadora mecánica. La docente de Tecnología agrega dos ejemplos: la aplicación con la que la cooperativa lechera registra los litros que entrega cada finca y la propia cooperativa como forma de organizar a los productores. Un estudiante protesta: «Eso no es tecnología, porque no se puede tocar».")
item("caso", "Q938", "C809", "DIS-CONC", 2, "Productos tangibles e intangibles de la tecnología",
     f"Según las {OCU}, la docente debe explicar que",
     [("la aplicación y la cooperativa son tecnología, porque esta incluye artefactos intangibles y organizaciones.",
       "Es correcta. Las Orientaciones dicen que la tecnología incluye tanto artefactos tangibles como artefactos digitales e intangibles, y ponen como ejemplo los programas de computador y las organizaciones. La aplicación y la cooperativa entran en esa definición."),
      ("solo la aplicación es tecnología, porque es un artefacto digital, y la cooperativa es un hecho social.",
       "Es incorrecta. Acierta con la aplicación, pero deja por fuera a la cooperativa. El documento nombra expresamente a las organizaciones como artefactos intangibles; una cooperativa organiza personas y procesos para resolver una necesidad de los productores."),
      ("ninguna de las dos es tecnología, porque la tecnología se limita a los artefactos tangibles.",
       "Es incorrecta. Es la idea del estudiante y una concepción común pero restringida. Las Orientaciones dicen que la tecnología incluye artefactos tangibles, como una jarra, y también intangibles, como los programas de computador o las organizaciones.")],
     "C",
     "Las Orientaciones Curriculares (MEN, 2022) amplían la idea de tecnología más allá de los objetos que se tocan. La tecnología incluye artefactos analógicos tangibles, como una jarra o una nave espacial, y artefactos digitales e intangibles, como los programas de computador o las organizaciones. Además, involucra a las personas, la infraestructura y los procesos para diseñar, operar, reparar y optimizar esos artefactos. Por eso tanto la aplicación de registro como la cooperativa lechera son tecnología. La CNSC suele poner en boca de un estudiante la concepción restringida, «tecnología = aparatos», para ver si el docente la corrige con el referente oficial.",
     f"{OCU}, 2.1.1. ¿Qué es tecnología?", "Tecnología no es solo lo que se toca: programas y organizaciones también son artefactos.",
     [(OC, T_INT1, f"{OCU}, 2.1.1"), (OC, T_INT2, f"{OCU}, 2.1.1")])

# ======================= DIS-CTS · L044 =======================
caso("C810", "Un celular viejo vigila el gallinero",
     "En noveno grado, los estudiantes de una vereda de Yopal trabajan un problema real: de noche entra un zorro al gallinero de una familia. Un equipo instala un celular viejo que nadie usaba, con una aplicación gratuita, para que funcione como cámara y envíe una alerta al teléfono de la familia cuando detecta movimiento. La docente pide identificar qué capacidad del conocimiento tecnológico mostró el equipo.")
item("caso", "Q939", "C810", "DIS-CTS", 2, "Capacidades que habilita el conocimiento tecnológico",
     f"De acuerdo con las {OCU}, la solución del equipo muestra principalmente la capacidad de",
     [("adaptar un producto tecnológico a una tarea para la que no estaba pensado.",
       "Es correcta. Las Orientaciones dicen que el conocimiento tecnológico habilita para adaptar productos tecnológicos a tareas para las que no estaban pensados. Un celular fabricado para comunicarse pasa a funcionar como cámara de vigilancia del gallinero."),
      ("adoptar una tecnología sobre otra después de comparar sus ventajas.",
       "Es incorrecta. Adoptar una tecnología sobre otra es otra capacidad que nombra el mismo texto, pero implica elegir entre opciones comparadas. En el caso no se comparan alternativas: el equipo reutiliza un aparato existente para una función nueva."),
      ("generar una tecnología nueva que antes no existía en ningún lugar del mundo.",
       "Es incorrecta. Generar nueva tecnología también es una capacidad del conocimiento tecnológico, pero el equipo no creó un artefacto ni una aplicación nuevos. Usó un celular y una aplicación que ya existían y los puso al servicio de otra tarea.")],
     "A",
     "Las Orientaciones Curriculares dicen que el conocimiento tecnológico habilita para varias acciones: adoptar una tecnología sobre otra, adaptar productos tecnológicos a tareas para las que no estaban pensados, generar nueva tecnología y evaluar y administrar sus usos e impactos. El equipo de noveno toma un celular viejo, pensado para comunicarse, y lo convierte en cámara de vigilancia con alertas: eso es adaptar. Los distractores son capacidades reales del mismo listado, por eso hay que fijarse en la acción concreta del caso. En la CNSC, cuando las opciones vienen de una misma lista oficial, gana la que describe exactamente lo que hicieron los protagonistas.",
     f"{OCU}, 2.1.1 (conocimiento tecnológico)", "Usar un producto para algo distinto de su función original = adaptar.",
     [(OC, T_HAB, f"{OCU}, 2.1.1, conocimiento tecnológico")])

# ======================= DIS-DIDAC · L038 =======================
caso("C811", "¿Qué proyecto para décimo?",
     "El área de Tecnología e Informática de un colegio de Yopal debe escoger el proyecto anual de décimo grado. Hay tres propuestas: diseñar con la junta de acción comunal un filtro de agua de bajo costo para las veredas que no tienen agua potable; reproducir paso a paso un reto internacional de robots de sumo con un kit importado, porque desarrolla habilidades de la cuarta revolución industrial; o imprimir en 3D figuras descargadas de internet para conocer la impresora del colegio.")
item("caso", "Q940", "C811", "DIS-DIDAC", 3, "Proyectos de aula y Objetivos de Desarrollo Sostenible",
     f"La propuesta más coherente con la prospectiva de las {OCU} es la del",
     [("filtro de agua, porque estimula la invención de productos que resuelven un ODS cercano a la región.",
       "Es correcta. Las Orientaciones esperan un estímulo para la innovación e invención de productos tecnológicos que resuelvan los ODS más cercanos a la realidad del territorio, y señalan la urgencia de reducir las desigualdades entre lo rural y lo urbano."),
      ("reto de robots, porque prepara a los estudiantes para los cambios que trae la cuarta revolución industrial.",
       "Es incorrecta. Es el distractor más atractivo: las Orientaciones sí mencionan la cuarta revolución industrial. Pero reproducir paso a paso un reto importado no responde a un problema del territorio ni implica invención; sería mejor si los robots resolvieran una necesidad local."),
      ("taller de impresión 3D, porque acerca a los estudiantes a una tecnología de fabricación digital.",
       "Es incorrecta. Conocer la impresora puede ser una actividad útil de apropiación, pero imprimir figuras descargadas no implica innovar ni inventar, ni responde a un ODS de la región. La impresora sería pertinente como herramienta dentro de un proyecto con propósito.")],
     "B",
     "Las Orientaciones Curriculares (MEN, 2022) vinculan el área con los Objetivos de Desarrollo Sostenible: esperan que los estudiantes reciban un estímulo para la innovación e invención de productos tecnológicos que resuelvan los ODS más cercanos a la realidad del territorio, en un país que requiere con apremio reducir las desigualdades entre los centros rurales y urbanos. El filtro de agua cumple las dos condiciones: inventa una solución y atiende una necesidad de las veredas. Es nivel 3 porque el reto de robots también usa un argumento del documento, la cuarta revolución industrial. En la CNSC, entre dos opciones «modernas», gana la que resuelve un problema real del contexto de los estudiantes.",
     f"{OCU}, 1.3. Prospectiva a 2030", "Proyecto pertinente = invención que resuelve un ODS cercano al territorio.",
     [(OC, T_ODS1, f"{OCU}, 1.3. Prospectiva a 2030"), (OC, T_ODS2, f"{OCU}, 1.3. Prospectiva a 2030")])

# ======================= DIS-ALGO · L041 =======================
caso("C812", "Dos clases con Scratch",
     "En séptimo grado, dos docentes usan Scratch. El primero proyecta un código ya terminado y pide a los estudiantes copiarlo bloque por bloque hasta que el juego funcione. La segunda pide a cada equipo definir primero el problema (cómo debe moverse un personaje para recoger basura sin chocar), diseñar el algoritmo en papel, convertirlo en un programa, probarlo y corregir los errores que encuentren.")
item("caso", "Q941", "C812", "DIS-ALGO", 2, "Qué es desarrollar pensamiento computacional",
     f"Según las {OCU}, desarrolla el pensamiento computacional la clase",
     [("de la segunda docente, porque el equipo formula el problema y lo resuelve con un algoritmo propio.",
       "Es correcta. Las Orientaciones asocian el pensamiento computacional con la formulación de problemas y sus soluciones mediante pensamiento lógico, sistémico y algorítmico que se materializa en instrucciones y programas. La segunda clase recorre todo ese proceso."),
      ("del primer docente, porque los estudiantes terminan con un programa que funciona en un lenguaje real.",
       "Es incorrecta. Tener un programa funcionando no basta: los estudiantes copiaron una solución ajena, sin formular el problema ni diseñar el algoritmo. Sería una buena actividad para conocer la interfaz de Scratch, pero no desarrolla las formas de pensar que pide el documento."),
      ("de los dos docentes por igual, porque ambos usan un entorno de programación por bloques.",
       "Es incorrecta. El pensamiento computacional no depende de la herramienta, sino de los procesos de pensamiento que se ponen en juego. Usar el mismo software no hace equivalentes una clase de copiado y una de formulación, diseño y prueba de soluciones.")],
     "C",
     "Las Orientaciones Curriculares dicen que la informática escolar favorece el desarrollo del pensamiento computacional, necesario para las prácticas tecnológicas asociadas con la formulación de problemas y sus soluciones, mediante procesos de pensamiento lógico, sistémico y algorítmico que se materializan en secuencias de instrucciones y programas informáticos. La clave está en el proceso completo: formular el problema, diseñar la solución y llevarla a un programa. Copiar un código ajeno produce un programa, pero no desarrolla ese pensamiento. En la CNSC, cuando dos actividades usan la misma herramienta, la diferencia está en quién piensa la solución: el estudiante o el docente.",
     f"{OCU}, 2.1, la informática en el contexto escolar", "Pensamiento computacional = formular el problema y diseñar la solución, no copiar código.",
     [(OC, T_PC, f"{OCU}, 2.1, estudio de la informática en el contexto escolar")])

# ======================= DIS-DIDAC · Guía 30 =======================
caso("C813", "Fuentes de energía sin interés",
     "En séptimo grado, la unidad sobre fuentes de energía no despierta interés: los estudiantes copian definiciones y no participan. La docente de Tecnología piensa en tres cambios: partir de cómo se obtiene y usa la energía en las fincas y casas de la región para cocinar, bombear agua o refrigerar; aumentar el porcentaje de la nota de las tareas de la unidad; o proyectar videos de las centrales de energía más avanzadas del mundo para despertar asombro.")
item("caso", "Q942", "C813", "DIS-DIDAC", 3, "Motivación y pertinencia local en la enseñanza de la tecnología",
     "De acuerdo con la Guía 30 del MEN (2008), el cambio más adecuado es",
     [("partir del uso de la energía en la región, porque muestra su pertinencia local y su relación con necesidades básicas.",
       "Es correcta. La Guía 30 sugiere trabajar la motivación estimulando la curiosidad científica y tecnológica para mostrar la pertinencia de la tecnología en la realidad local y su contribución a satisfacer necesidades básicas, como cocinar, bombear agua o refrigerar."),
      ("aumentar el porcentaje de la nota de las tareas, porque un mayor peso en la calificación obliga a participar.",
       "Es incorrecta. Puede aumentar la entrega de tareas, pero no el interés por la tecnología. La Guía 30 propone motivar desde la curiosidad y la pertinencia local; usar la nota como presión confunde cumplimiento con motivación."),
      ("proyectar videos de centrales avanzadas, porque el asombro ante lo nuevo estimula la curiosidad tecnológica.",
       "Es incorrecta. Es el distractor cercano: sí estimula la curiosidad, pero deja por fuera la otra mitad de la sugerencia, la pertinencia en la realidad local y las necesidades básicas. Sería útil como complemento después de partir del contexto de los estudiantes.")],
     "A",
     "La Guía 30 (MEN, 2008) plantea que mantener e incrementar el interés de los estudiantes exige flexibilidad y creatividad en la enseñanza, y sugiere trabajar la motivación con dos elementos juntos: el estímulo de la curiosidad científica y tecnológica y la demostración de su pertinencia en la realidad local y su contribución a la satisfacción de necesidades básicas. Partir de cómo se usa la energía en las fincas y casas de la región reúne ambos. Los videos de centrales avanzadas cumplen solo la curiosidad; la nota no cumple ninguno. En la CNSC, la opción correcta suele conectar el contenido con el contexto cercano del estudiante.",
     "Guía 30 MEN (2008), 2. La alfabetización en tecnología", "Motivar = curiosidad + pertinencia en la realidad local y las necesidades básicas.",
     [(G30, T_MOT, "Guía 30 MEN (2008), La alfabetización en tecnología"), (G30, T_FLEX, "Guía 30 MEN (2008), La alfabetización en tecnología")])

# ======================= DIS-INNOV · Guía 30 =======================
caso("C814", "La silla del talabartero",
     "Para la feria de la ciencia, un grupo de octavo entrevista a un talabartero de Yopal que aprendió de su padre a fabricar sillas de montar a fuerza de práctica, ensayo y error. También entrevista a una estudiante de ingeniería que analiza los materiales y la distribución del peso para explicar por qué algunas sillas lastiman al caballo, y con esa explicación propone un nuevo diseño.")
item("caso", "Q943", "C814", "DIS-INNOV", 2, "Diferencia entre técnica y tecnología",
     "Según la Guía 30 del MEN (2008), los dos testimonios ilustran respectivamente",
     [("la técnica, por un saber-hacer empírico, y la tecnología, por un saber cómo hacer y por qué.",
       "Es correcta. La Guía 30 rescata la idea de la técnica como el saber-hacer que surge en forma empírica o artesanal, como el del talabartero, y dice que la tecnología responde al saber cómo hacer y por qué, como el análisis de la estudiante."),
      ("la tecnología, por fabricar un artefacto útil, y la ciencia, por analizar los materiales y las fuerzas.",
       "Es incorrecta. Fabricar un artefacto útil no convierte un saber empírico en tecnología, y la estudiante no busca solo entender el mundo natural: usa su explicación para rediseñar la silla. Según la Guía 30, eso es tecnología, más vinculada con la ciencia."),
      ("la técnica en los dos casos, porque ambos fabrican sillas con materiales y herramientas.",
       "Es incorrecta. Ignora la diferencia que hace la Guía 30. El talabartero sabe hacer por experiencia; la estudiante además sabe por qué una silla lastima y usa ese conocimiento para diseñar. Ese «por qué» es lo que la Guía asocia con la tecnología.")],
     "B",
     "La Guía 30 distingue técnica y tecnología por el tipo de saber. La técnica, heredera de la «techne» antigua, es el saber-hacer que surge en forma empírica o artesanal: el talabartero aprendió a hacer sillas por práctica, ensayo y error. La tecnología involucra el conocimiento, o «logos»: responde al saber cómo hacer y por qué, y por eso está más vinculada con la ciencia. La estudiante explica por qué algunas sillas lastiman y rediseña con base en esa explicación. En la CNSC, la palabra clave para reconocer la tecnología es el «por qué»; el producto fabricado no basta para distinguirlas.",
     "Guía 30 MEN (2008), 1. La tecnología: conceptos básicos (tecnología y técnica)", "Técnica = saber-hacer empírico; tecnología = saber cómo hacer y por qué.",
     [(G30, T_TEC1, "Guía 30 MEN (2008), Tecnología y técnica"), (G30, T_TEC2, "Guía 30 MEN (2008), Tecnología y técnica")])

# ======================= Ficha F73 · DIS-CONC · L041 y L044 =======================
ficha = {"id": "F73", "familia": "DIS-CONC", "titulo": "Saber y conocimiento tecnológico (Orientaciones Curriculares, 2.1.1)",
         "lectura": "Las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) definen la tecnología como un cuerpo de conocimientos, de naturaleza fáctica y lógica, que a través del diseño, la planeación y la elaboración de sistemas materializa la actividad cognitiva de una persona o de una comunidad para establecer soluciones que mejoran la calidad de vida. Sus productos no se limitan a componentes físicos o lógicos: detrás de cada producto hay un saber de orden práctico (cómo y con qué hacer, qué hace y para qué sirve), un conocimiento declarativo (qué es, qué hace y por qué lo hace, cómo lograrlo) y un conocimiento valorativo (para qué lo hacemos y qué impactos conlleva hacerlo). El documento agrega que ese saber y ese conocimiento tecnológico son productos tecnológicos en sí mismos, porque generan algo que no estaba presente en el mundo. Finalmente, el conocimiento tecnológico habilita para adoptar una tecnología sobre otra, adaptar productos a tareas para las que no fueron pensados, generar nueva tecnología y evaluar y administrar sus usos e impactos.",
         "puntos": ["Tecnología: cuerpo de conocimientos que materializa la actividad cognitiva en soluciones que mejoran la calidad de vida.",
                    "Saber práctico: cómo y con qué hacer, qué hace y para qué sirve.",
                    "Conocimiento declarativo: qué es, qué hace y por qué lo hace; valorativo: para qué lo hacemos y qué impactos conlleva.",
                    "El saber y el conocimiento tecnológico son productos tecnológicos en sí: generan algo que no estaba en el mundo."],
         "citas": [{"doc": OC, "texto": T_QUE, "ubicacion": f"{OCU}, 2.1.1. ¿Qué es tecnología?"},
                   {"doc": OC, "texto": T_SAB, "ubicacion": f"{OCU}, 2.1.1, productos de la tecnología"},
                   {"doc": OC, "texto": T_PROD, "ubicacion": f"{OCU}, 2.1.1, productos de la tecnología"},
                   {"doc": OC, "texto": T_HAB, "ubicacion": f"{OCU}, 2.1.1, conocimiento tecnológico"}]}

item("conocimiento", "K145", "F73", "DIS-CONC", 2, "Tipos de saber detrás de un producto tecnológico",
     "Una docente pide a sus estudiantes que, frente a un dron fumigador, respondan para qué lo usamos en los cultivos y qué impactos conlleva usarlo. Según las Orientaciones Curriculares (MEN, 2022), esas preguntas trabajan el conocimiento de naturaleza",
     [("declarativa, porque se pregunta qué es el dron y por qué funciona como funciona.",
       "Es incorrecta. El conocimiento declarativo responde qué es, qué hace y por qué lo hace, cómo lograrlo. Las preguntas de la docente no piden explicar el funcionamiento del dron, sino su finalidad y sus consecuencias, que el documento ubica en otro tipo de conocimiento."),
      ("valorativa, porque se pregunta para qué se hace algo y qué impactos conlleva hacerlo.",
       "Es correcta. Las Orientaciones dicen que el conocimiento valorativo responde para qué lo hacemos y qué impactos conlleva hacerlo. Preguntar para qué se usa el dron en los cultivos y qué impactos tiene es exactamente esa dimensión."),
      ("práctica, porque se pregunta cómo y con qué se opera el dron durante la fumigación.",
       "Es incorrecta. El saber práctico responde cómo y con qué hacer, qué hace y para qué sirve. Aunque incluye «para qué sirve», no incluye los impactos; además, la docente no pregunta cómo se opera el dron, sino qué consecuencias trae su uso.")],
     "B",
     "Las Orientaciones Curriculares dicen que detrás de cada producto tecnológico hay tres tipos de saber. El práctico responde cómo y con qué hacer, qué hace y para qué sirve. El declarativo responde qué es, qué hace y por qué lo hace, cómo lograrlo. El valorativo responde para qué lo hacemos y qué impactos conlleva hacerlo. Las preguntas sobre el dron fumigador combinan la finalidad y los impactos de su uso: por eso son valorativas. La trampa está en que «para qué sirve» también aparece en el saber práctico; la palabra que decide es «impactos». En la CNSC, busque siempre el elemento que solo una de las opciones puede explicar.",
     f"{OCU}, 2.1.1, productos de la tecnología", "Valorativo = para qué lo hacemos y qué impactos conlleva.",
     [(OC, T_SAB, f"{OCU}, 2.1.1, productos de la tecnología")])

item("conocimiento", "K146", "F73", "DIS-CONC", 1, "El conocimiento tecnológico como producto",
     "Según las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022), el saber y el conocimiento tecnológico",
     [("son productos tecnológicos en sí, porque generan algo que no estaba presente en el mundo.",
       "Es correcta. El documento señala expresamente que el saber y el conocimiento tecnológico son productos tecnológicos en sí, pues generan algo que no estaba presente en el mundo, igual que los artefactos, procesos, sistemas y servicios."),
      ("son insumos previos a la tecnología, porque solo los artefactos y los sistemas son productos.",
       "Es incorrecta. Reduce los productos de la tecnología a lo material. Las Orientaciones incluyen entre los productos de la tecnología el conocimiento tecnológico nuevo y afirman que el saber y el conocimiento tecnológico son productos tecnológicos en sí."),
      ("son aplicaciones de la ciencia, porque todo conocimiento tecnológico depende de ella.",
       "Es incorrecta. Las Orientaciones reconocen una relación potente entre el conocimiento tecnológico y los avances tecnocientíficos, pero aclaran que no es necesariamente dependiente de ellos. Además, la opción no responde a lo que el documento dice que son.")],
     "A",
     "Las Orientaciones Curriculares (MEN, 2022) explican que los productos tecnológicos no se limitan a componentes físicos o lógicos: detrás de cada uno hay un saber práctico, declarativo y valorativo. Luego señalan que ese saber y ese conocimiento tecnológico son productos tecnológicos en sí, pues generan algo que no estaba presente en el mundo. Por eso, cuando un estudiante comprende y explica cómo funciona un sistema, también está produciendo tecnología. Los distractores reproducen dos ideas frecuentes: que solo lo material es producto y que la tecnología es simple ciencia aplicada. En la CNSC, desconfíe de las opciones que reducen la tecnología a aparatos o la subordinan a la ciencia.",
     f"{OCU}, 2.1.1, productos de la tecnología", "El saber y el conocimiento tecnológico también son productos tecnológicos.",
     [(OC, T_PROD, f"{OCU}, 2.1.1, productos de la tecnología")])

# ======================= PED-INCL · Decreto 1421 =======================
caso("C815", "Vacaciones de mitad de año",
     "Julián cursa sexto grado, tiene discapacidad intelectual y cuenta con PIAR. En junio, antes del receso escolar de mitad de año, su madre le dice a la docente de Tecnología que teme que Julián olvide lo que ha avanzado en el manejo del teclado y en la lectura de instrucciones, y pregunta qué puede hacer en casa durante las vacaciones.")
item("caso", "Q944", "C815", "PED-INCL", 2, "Estrategias para las familias durante los recesos escolares",
     "Según el Decreto 1421 de 2017 (art. 2.3.3.5.2.3.6 del Decreto 1075 de 2015), lo que corresponde es",
     [("suspender los apoyos del PIAR durante el receso, porque sus ajustes rigen solo en las semanas de clase.",
       "Es incorrecta. Supone que el PIAR se detiene con el calendario escolar. El decreto dice lo contrario: el PIAR definirá estrategias de trabajo para las familias durante los recesos escolares, justamente para que los avances del estudiante no se pierdan."),
      ("encargar al docente de apoyo de visitar a Julián en su casa durante todo el receso escolar.",
       "Es incorrecta. Traslada al docente de apoyo una tarea que la norma no le asigna. El decreto pone el trabajo durante los recesos en cabeza de las familias, con estrategias definidas en el PIAR, en el marco del principio de corresponsabilidad."),
      ("incluir en el PIAR estrategias de trabajo para la familia en el receso, en el marco de la corresponsabilidad.",
       "Es correcta. El artículo dice que el PIAR definirá estrategias de trabajo para las familias durante los recesos escolares, en el marco del principio de corresponsabilidad. La madre de Julián recibe así orientaciones concretas para acompañarlo en casa.")],
     "C",
     "El Decreto 1421 de 2017, en el artículo sobre el acta de acuerdo, añade una regla poco conocida: el PIAR definirá estrategias de trabajo para las familias durante los recesos escolares, en el marco del principio de corresponsabilidad, y para facilitar las transiciones entre grados y niveles. La preocupación de la madre de Julián se resuelve con esas estrategias, construidas por el colegio y asumidas por la familia. Un distractor detiene los apoyos en vacaciones; el otro traslada la tarea al docente de apoyo. En la CNSC, la educación inclusiva se entiende como corresponsabilidad: el colegio orienta y la familia acompaña, también fuera del calendario escolar.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.6 (Decreto 1421 de 2017)", "Receso escolar: el PIAR define estrategias de trabajo para la familia (corresponsabilidad).",
     [(D1421, T_REC, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.6, inciso 2 (Decreto 1421 de 2017)")])

caso("C816", "El mismo ajuste en siete PIAR",
     "Al revisar los PIAR de fin de año, el equipo de inclusión nota que siete estudiantes con discapacidad, de distintos grados, tienen el mismo ajuste razonable: guías en formato digital compatibles con lectores de pantalla y videos subtitulados. La docente de Tecnología, que hace parte del equipo, debe explicar al rector qué dice la norma sobre estos ajustes repetidos.")
item("caso", "Q945", "C816", "PED-INCL", 3, "Ajustes de los PIAR en el plan de mejoramiento institucional",
     "Según el Decreto 1421 de 2017 (art. 2.3.3.5.2.3.9 del Decreto 1075 de 2015), lo que corresponde es que",
     [("el rector articule esos ajustes en el plan de mejoramiento institucional y los generalice como diseños universales.",
       "Es correcta. El artículo ordena al directivo articular en los planes de mejoramiento institucional los ajustes razonables incluidos en los PIAR, para garantizar su gestión efectiva y generalizar los ajustes que puedan hacerse como diseños universales para todos los estudiantes."),
      ("cada docente mantenga esos ajustes solo en los PIAR, porque los ajustes razonables son siempre individuales.",
       "Es incorrecta. Es una verdad a medias: el ajuste razonable nace de las necesidades de cada estudiante y se registra en su PIAR. Pero el decreto pide además llevarlo al plan de mejoramiento institucional y, cuando sea posible, generalizarlo como diseño universal."),
      ("el rector retire esos ajustes de los PIAR, porque al ser comunes ya no se consideran ajustes razonables.",
       "Es incorrecta. Generalizar un ajuste como diseño universal no autoriza a quitarlo de los PIAR. El artículo dice que el directivo articula en el plan de mejoramiento los ajustes incluidos en los PIAR, no que los elimine de ellos.")],
     "A",
     "El Decreto 1421 de 2017 conecta lo individual con lo institucional. El directivo del establecimiento debe articular en los planes de mejoramiento institucional los ajustes razonables incluidos en los PIAR, con dos propósitos: garantizar su gestión efectiva y generalizar los ajustes que se puedan realizar como diseños universales para todos los estudiantes. Que siete PIAR repitan el mismo ajuste es una señal para hacerlo: guías accesibles y videos subtitulados benefician a todo el grupo. Es nivel 3 porque un distractor parte de una idea verdadera, el carácter individual del ajuste. En la CNSC, lo que se repite en muchos PIAR pasa al plan de mejoramiento y al diseño universal.",
     "Decreto 1075 de 2015, art. 2.3.3.5.2.3.9 (Decreto 1421 de 2017)", "Ajustes de los PIAR → plan de mejoramiento institucional → diseños universales.",
     [(D1421, T_PMI, "Decreto 1075 de 2015, art. 2.3.3.5.2.3.9 (Decreto 1421 de 2017)")])

# ======================= PED-EVAL-NORM · Decreto 1290 =======================
caso("C817", "¿Qué significa «básico»?",
     "En la reunión del área de Tecnología e Informática, un docente afirma que el desempeño básico es sacar la nota mínima aprobatoria que el Ministerio fija para todos los colegios del país. Otra docente responde que básico es cumplir lo que diga el PEI del colegio, sin importar los referentes nacionales. La jefa de área pide revisar el decreto antes de ajustar los criterios de la escala.")
item("caso", "Q946", "C817", "PED-EVAL-NORM", 2, "Definición de desempeño básico",
     "Según el Decreto 1290 de 2009 (art. 2.3.3.3.3.5 del Decreto 1075 de 2015), el desempeño básico se entiende como",
     [("obtener la nota mínima aprobatoria que el Ministerio fija para todos los colegios del país.",
       "Es incorrecta. Es la postura del primer docente. El decreto dice que cada establecimiento define y adopta su escala de valoración; el Ministerio no fija una nota mínima nacional. La escala nacional solo sirve de equivalencia para la movilidad de los estudiantes."),
      ("la superación de los desempeños necesarios en las áreas, con referentes nacionales y el PEI.",
       "Es correcta. El decreto define el desempeño básico como la superación de los desempeños necesarios en las áreas obligatorias y fundamentales, con referentes en los estándares básicos, las orientaciones del Ministerio y lo establecido en el proyecto educativo institucional."),
      ("cumplir únicamente lo que defina el PEI, sin tener en cuenta los referentes nacionales del área.",
       "Es incorrecta. Es la postura de la segunda docente y acierta solo en parte. El PEI es uno de los referentes, pero el decreto también exige tener en cuenta los estándares básicos y las orientaciones y lineamientos expedidos por el Ministerio.")],
     "B",
     "El Decreto 1290 de 2009 deja a cada establecimiento definir y adoptar su escala de valoración, con su equivalencia en la escala nacional: superior, alto, básico y bajo. Además define qué significa básico: la superación de los desempeños necesarios en relación con las áreas obligatorias y fundamentales, con referentes en los estándares básicos, las orientaciones y lineamientos del Ministerio y lo establecido en el PEI. El desempeño bajo es la no superación de esos desempeños. Los distractores toman solo una parte: una nota nacional que no existe o el PEI aislado. En la CNSC, la definición de básico combina referentes nacionales e institucionales; no es una cifra.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.5 (Decreto 1290 de 2009, art. 5)", "Básico = superar los desempeños necesarios con referentes nacionales (estándares, orientaciones) y el PEI.",
     [(D1075, T_BAS, "Decreto 1075 de 2015, art. 2.3.3.3.3.5 (Decreto 1290 de 2009, art. 5)"),
      (D1075, T_ESC, "Decreto 1075 de 2015, art. 2.3.3.3.3.5 (Decreto 1290 de 2009, art. 5)")])

caso("C818", "La docente que llegó en el tercer período",
     "Una docente de Tecnología nombrada por concurso se posesiona en agosto, durante el tercer período académico. Pregunta en coordinación por el sistema institucional de evaluación para saber cómo calificar a sus grupos. El coordinador le responde que el SIEE se socializa solo en la jornada pedagógica de enero y que, mientras tanto, evalúe como le parezca.")
item("caso", "Q947", "C818", "PED-EVAL-NORM", 2, "Información del SIEE a quienes ingresan durante el año",
     "Según el Decreto 1290 de 2009 (art. 2.3.3.3.3.8 del Decreto 1075 de 2015), lo que corresponde es que",
     [("la docente espere la jornada de enero, porque el SIEE se socializa una sola vez al inicio del año escolar.",
       "Es incorrecta. Es la respuesta del coordinador. El procedimiento del decreto no se agota en la socialización inicial: incluye informar sobre el sistema de evaluación a los docentes que ingresen durante cada período escolar, como esta docente en agosto."),
      ("la docente evalúe con sus propios criterios mientras conoce el SIEE, porque llegó a mitad del año escolar.",
       "Es incorrecta. Evaluar con criterios propios rompería la coherencia del sistema institucional que comparten todos los docentes. La norma resuelve el problema de otra forma: el establecimiento debe informar el SIEE a quienes ingresan durante el período."),
      ("el establecimiento le informe sobre el SIEE, porque debe hacerlo con los docentes que ingresen en cada período.",
       "Es correcta. Entre los pasos mínimos del SIEE, el decreto incluye informar sobre el sistema de evaluación a los nuevos estudiantes, padres de familia y docentes que ingresen durante cada período escolar. La docente tiene derecho a conocerlo desde su llegada.")],
     "C",
     "El Decreto 1290 de 2009 fija un procedimiento mínimo para el sistema institucional de evaluación: definirlo, socializarlo, aprobarlo en el consejo directivo, incorporarlo al PEI, divulgarlo, divulgar los mecanismos de reclamación e informar sobre él a los nuevos estudiantes, padres de familia y docentes que ingresen durante cada período escolar. Ese último paso responde al caso: la docente que llega en agosto debe recibir la información del SIEE en ese momento, no en enero. Evaluar con criterios propios tampoco es solución, porque el SIEE es común a todos. En la CNSC, la divulgación del SIEE es permanente y alcanza a quien llega a mitad de año.",
     "Decreto 1075 de 2015, art. 2.3.3.3.3.8 (Decreto 1290 de 2009, art. 8)", "SIEE: se informa también a estudiantes, familias y docentes que ingresan durante cada período.",
     [(D1075, T_NUE, "Decreto 1075 de 2015, art. 2.3.3.3.3.8, num. 7 (Decreto 1290 de 2009, art. 8)"),
      (D1075, T_DIV, "Decreto 1075 de 2015, art. 2.3.3.3.3.8, num. 5 (Decreto 1290 de 2009, art. 8)")])

# ======================= PED-EVAL · Orientaciones Curriculares =======================
caso("C819", "Lo sabe hacer, pero no lo sabe escribir",
     "En octavo grado, la unidad de electricidad termina con el montaje de un circuito en serie con interruptor. La docente de Tecnología planea evaluar solo con una prueba escrita en la que los estudiantes describan los pasos del montaje. Durante las clases, Camilo armó varios circuitos sin errores y ayudó a sus compañeros, pero escribe con dificultad y en la prueba de práctica dejó los pasos incompletos.")
item("caso", "Q948", "C819", "PED-EVAL", 3, "Evaluar las prácticas tecnológicas",
     f"De acuerdo con las {OCU}, para evaluar este aprendizaje la docente debería",
     [("observar de manera objetiva la secuencia de acciones que cada estudiante realiza al montar el circuito.",
       "Es correcta. Las Orientaciones dicen que los conceptos procedimentales a veces no pueden enunciarse de forma declarativa y que su evaluación implica la observación objetiva de la secuencia de acciones sistemáticas y organizadas que el estudiante realiza para alcanzar un fin."),
      ("mantener la prueba escrita y dar a Camilo más tiempo para que describa mejor los pasos del montaje.",
       "Es incorrecta. Dar más tiempo puede ser un ajuste útil en otras situaciones, pero no corrige el problema de fondo: una prueba escrita mide la capacidad de describir, no la de proceder. El documento pide privilegiar prácticas en que el estudiante demuestra cómo proceder."),
      ("valorar únicamente si el circuito final enciende, sin detenerse en el procedimiento que siguió cada uno.",
       "Es incorrecta. Es el distractor cercano: evalúa con la práctica, pero solo mira el resultado. Las Orientaciones piden observar la secuencia de acciones sistemáticas y organizadas, desde el diseño y el proceso hasta la funcionalidad, no solo si el producto funciona.")],
     "A",
     "Las Orientaciones Curriculares reconocen una dificultad: los conceptos procedimentales en ocasiones no pueden enunciarse en conceptos declarativos, sino solo expresarse mediante acciones directas sobre el mundo. Por eso piden privilegiar la evaluación a través de prácticas en que el estudiante demuestra cómo proceder, y precisan que esa evaluación implica la observación objetiva de la secuencia de acciones sistemáticas y organizadas que realiza para alcanzar un fin. El caso de Camilo muestra el riesgo de la prueba escrita. Es nivel 3 porque la opción del circuito que enciende también es práctica, pero ignora el proceso. En la CNSC, evaluar un saber hacer exige observar el hacer, no solo su resultado.",
     f"{OCU}, 5.2.1. Evaluación a través del dominio de principios y prácticas", "Saber procedimental: se evalúa observando la secuencia de acciones, no describiéndola por escrito.",
     [(OC, T_EV0, f"{OCU}, 5.2.1"), (OC, T_EV1, f"{OCU}, 5.2.1"), (OC, T_EV2, f"{OCU}, 5.2.1")])

# ======================= NOR-SIST · Decreto 1965 =======================
caso("C820", "Lo que apareció en el comité",
     "El Comité Escolar de Convivencia atiende una situación tipo II: Kevin, de séptimo, agredió varias veces a un compañero en el descanso. En la reunión con las familias se conoce que Kevin pasa días solo en su casa sin alimentación, porque su acudiente trabaja fuera de Yopal. La docente de Tecnología, directora de grupo, asiste a la sesión.")
item("caso", "Q949", "C820", "NOR-SIST", 3, "Vulneración de derechos detectada en una situación de convivencia",
     "Según el parágrafo 1 del artículo 44 del Decreto 1965 de 2013, frente a lo que se conoció sobre Kevin lo que corresponde es que",
     [("el colegio suspenda su procedimiento y entregue todo el caso a la autoridad administrativa competente.",
       "Es incorrecta. Acierta en acudir a la autoridad, pero suspende el procedimiento escolar. El parágrafo 1 del artículo 44 dice que el reporte se hace sin perjuicio de que el establecimiento continúe con el procedimiento necesario para restablecer el clima escolar."),
      ("el presidente del comité informe a la autoridad competente con los soportes y el colegio siga su procedimiento.",
       "Es correcta. El parágrafo 1 del artículo 44 ordena al presidente del Comité Escolar de Convivencia poner la vulneración en conocimiento de la autoridad administrativa competente con los soportes de las acciones previas, sin perjuicio de que el colegio continúe su procedimiento."),
      ("la directora de grupo informe a la autoridad competente sin soportes, para no demorar el reporte del caso.",
       "Es incorrecta. Cambia el responsable y omite los soportes. El parágrafo 1 del artículo 44 asigna el reporte al presidente del Comité Escolar de Convivencia y exige acompañarlo de los soportes de las acciones previas adelantadas, para que la autoridad verifique y actúe.")],
     "B",
     "El parágrafo 1 del artículo 44 del Decreto 1965 de 2013 regula qué pasa cuando, en cualquier situación de convivencia (tipo I, II o III), se evidencia una vulneración de los derechos de los niños involucrados. El presidente del Comité Escolar de Convivencia debe poner la situación en conocimiento de la autoridad administrativa competente, con los soportes de las acciones previas, para que esta verifique y adopte las medidas. Y eso ocurre sin perjuicio de que el colegio continúe su procedimiento para restablecer el clima escolar. Es nivel 3 porque cada distractor acierta en una parte. En la CNSC, el reporte a la autoridad no reemplaza la gestión pedagógica del colegio: las dos van juntas.",
     "Decreto 1965 de 2013, art. 44, parágrafo 1", "Vulneración detectada: el presidente del comité reporta con soportes y el colegio sigue su procedimiento.",
     [(D1965, T45a, "Decreto 1965 de 2013, art. 44, parágrafo 1"), (D1965, T45b, "Decreto 1965 de 2013, art. 44, parágrafo 1")])

caso("C821", "Después de la Policía de Infancia",
     "En un colegio de Yopal, un estudiante de noveno lesionó con un arma blanca a un compañero. El presidente del Comité Escolar de Convivencia informó de inmediato a la Policía de Infancia y Adolescencia, que asumió el conocimiento del caso. En la siguiente reunión de profesores, el rector dice que, como la Policía ya tiene el caso, el comité lo da por cerrado.")
item("caso", "Q950", "C821", "NOR-SIST", 3, "Seguimiento de las situaciones tipo III",
     "Según el artículo 44 del Decreto 1965 de 2013, el seguimiento de este caso corresponde",
     [("al Comité Escolar de Convivencia, a la autoridad que asumió el caso y al comité municipal de convivencia.",
       "Es correcta. El artículo 44 dice que los casos sometidos al protocolo tipo III serán objeto de seguimiento por parte del Comité Escolar de Convivencia, de la autoridad que asuma el conocimiento y del comité municipal, distrital o departamental que tenga jurisdicción."),
      ("solo a la Policía de Infancia y Adolescencia, porque es la autoridad que asumió el conocimiento del caso.",
       "Es incorrecta. Es la idea del rector. Que una autoridad asuma el conocimiento no cierra el caso en el colegio: el artículo 44 mantiene el seguimiento del Comité Escolar de Convivencia y suma al comité municipal de convivencia escolar."),
      ("al Comité Escolar de Convivencia y a la Policía de Infancia, que son quienes conocen el caso de cerca.",
       "Es incorrecta. Es el distractor más cercano: acierta con dos de los tres responsables, pero omite al comité municipal, distrital o departamental de convivencia escolar que ejerce jurisdicción sobre el colegio, que el artículo 44 también incluye en el seguimiento.")],
     "C",
     "El artículo 44 del Decreto 1965 de 2013 regula el protocolo para las situaciones tipo III, que incluyen presuntos delitos como una lesión con arma blanca. Al final del protocolo, la norma fija un seguimiento a tres bandas: el Comité Escolar de Convivencia, la autoridad que asuma el conocimiento del caso y el comité municipal, distrital o departamental de convivencia escolar con jurisdicción sobre el establecimiento. El rector se equivoca al cerrar el caso: el colegio sigue siendo responsable. Es nivel 3 porque una opción nombra a dos de los tres actores. En la CNSC, recuerde que un caso tipo III no se «entrega y olvida»: el comité escolar lo sigue y el sistema territorial lo acompaña.",
     "Decreto 1965 de 2013, art. 44", "Tipo III: seguimiento del comité escolar, la autoridad competente y el comité territorial.",
     [(D1965, T44s, "Decreto 1965 de 2013, art. 44, num. 8")])

# ======================= NOR-ESTATUTO · Decreto 1278 =======================
caso("C822", "Volver a concursar",
     "Un docente de Tecnología regido por el Decreto 1278 de 2002, inscrito en el grado 2, fue excluido del Escalafón Docente y retirado del servicio por obtener calificación no satisfactoria en la evaluación de desempeño. En el grupo de estudio para el concurso pregunta si puede presentarse en la siguiente convocatoria y en qué condiciones volvería a la carrera.")
item("caso", "Q951", "C822", "NOR-ESTATUTO", 3, "Reingreso después de la exclusión del escalafón",
     "Según el artículo 25 del Decreto 1278 de 2002, lo que corresponde responderle es que",
     [("puede concursar en la siguiente convocatoria y, si supera el período de prueba, inicia en el Nivel Salarial A.",
       "Es correcta. El decreto dice que el docente excluido por evaluación de desempeño no satisfactoria podrá concursar en la siguiente convocatoria, deberá someterse de nuevo a período de prueba y, si lo supera, será inscrito según su título, iniciando en el Nivel Salarial A."),
      ("puede concursar en la siguiente convocatoria y, si es nombrado, recupera el grado y el nivel que tenía.",
       "Es incorrecta. Acierta en que puede concursar, pero no recupera la situación anterior. El decreto ordena inscribirlo en el grado que corresponda a su título académico y, además, iniciando en el Nivel Salarial A, después de superar un nuevo período de prueba."),
      ("puede volver sin nuevo concurso, porque ya fue de carrera, y solo debe repetir la evaluación del período de prueba.",
       "Es incorrecta. Omite el concurso. El decreto dice que podrá concursar en la siguiente convocatoria; haber pertenecido a la carrera no lo exime del concurso de méritos, y el período de prueba se cumple después de ser nombrado por concurso.")],
     "A",
     "El Decreto 1278 de 2002 regula qué pasa con el docente excluido del Escalafón y retirado del servicio por calificación no satisfactoria en la evaluación de desempeño. Tiene tres condiciones para volver: concursar en la siguiente convocatoria, someterse de nuevo a período de prueba y, si lo supera, ser inscrito en el grado que corresponda a su título académico, iniciando en el Nivel Salarial A. Los distractores fallan en un solo detalle: uno le devuelve el nivel anterior y el otro le ahorra el concurso. Es nivel 3 porque exige recordar la secuencia completa. En la CNSC, el mérito se acredita de nuevo: concurso, período de prueba y nivel salarial inicial.",
     "Decreto 1278 de 2002, art. 25 (reingreso al servicio y al Escalafón Docente)", "Excluido por desempeño: nuevo concurso, nuevo período de prueba y Nivel Salarial A.",
     [(D1278, T_RET, "Decreto 1278 de 2002, art. 25")])

# ======================= LC-LIT · Decreto 1965 =======================
caso("C823", "Una discusión en la sala de profesores",
     "Dos docentes discuten a gritos en la sala de profesores por el uso del aula de informática, y uno insulta al otro. Una colega propone llevar el caso al Comité Escolar de Convivencia para aplicar el protocolo de situaciones tipo II. La docente de Tecnología lee el parágrafo del artículo 41 del Decreto 1965 de 2013: «La aplicación de los protocolos tendrá lugar frente a las situaciones que se presenten de estudiantes hacia otros miembros de la comunidad educativa, o de otros miembros de la comunidad educativa hacia estudiantes».")
item("caso", "Q952", "C823", "LC-LIT", 2, "Identificar el alcance de una disposición",
     "Según el texto citado, los protocolos se aplican a las situaciones",
     [("entre cualquier miembro de la comunidad educativa, incluidos los docentes entre sí.",
       "Es incorrecta. Generaliza más allá del texto. La frase delimita las situaciones por la presencia de estudiantes: de estudiantes hacia otros, o de otros hacia estudiantes. Una discusión entre dos docentes no está descrita en ninguna de las dos posibilidades."),
      ("en las que un estudiante aparece como quien la causa o como quien la recibe.",
       "Es correcta. El texto nombra dos posibilidades: situaciones de estudiantes hacia otros miembros de la comunidad educativa, o de otros miembros hacia estudiantes. En ambas un estudiante está involucrado, como quien actúa o como quien recibe la acción."),
      ("que se presentan solo de estudiantes hacia otros estudiantes del mismo colegio.",
       "Es incorrecta. Restringe el texto. La frase incluye situaciones de estudiantes hacia cualquier miembro de la comunidad educativa, por ejemplo hacia un docente, y también las de otros miembros hacia estudiantes, no solo las que ocurren entre estudiantes.")],
     "B",
     "En lectura literal se pide identificar exactamente lo que dice el texto, sin ampliarlo ni recortarlo. La frase del Decreto 1965 de 2013 describe dos direcciones: situaciones de estudiantes hacia otros miembros de la comunidad educativa, y de otros miembros de la comunidad educativa hacia estudiantes. El elemento común es que siempre hay un estudiante involucrado. Por eso la discusión entre dos docentes queda por fuera de los protocolos de la ruta, aunque deba atenderse por otra vía. Un distractor amplía el texto a todos los miembros; el otro lo recorta a estudiantes entre sí. En la CNSC, las opciones de lectura literal suelen fallar por generalizar o por restringir.",
     "Decreto 1965 de 2013, art. 41, parágrafo", "Lectura literal: ni ampliar ni recortar lo que dice el texto.",
     [(D1965, T_APL, "Decreto 1965 de 2013, art. 41, parágrafo")])

# ======================= RC-INT =======================
caso("C824", "Computador sí, internet no",
     "Para planear tareas en casa, la docente de Tecnología encuestó a los 200 estudiantes de la jornada de la tarde. El 60 % respondió que tiene computador en casa. De los estudiantes que tienen computador, el 25 % dijo que no tiene conexión a internet en el hogar.")
item("caso", "Q953", "C824", "RC-INT", 3, "Porcentajes de un subconjunto",
     "Según la encuesta, el número de estudiantes que tienen computador en casa pero no tienen internet es",
     [("50 estudiantes, que equivalen al 25 % del total de encuestados.",
       "Es incorrecta. Aplica el 25 % a los 200 estudiantes. Pero ese porcentaje se refiere solo a quienes tienen computador; sería correcta si la encuesta dijera que el 25 % de todos los estudiantes no tiene internet."),
      ("90 estudiantes, que equivalen al 45 % del total de encuestados.",
       "Es incorrecta. Calcula el grupo contrario: 120 estudiantes con computador menos los 30 que no tienen internet da 90, que son quienes tienen computador y sí tienen conexión. Es un error de lectura de la pregunta."),
      ("30 estudiantes, que equivalen al 15 % del total de encuestados.",
       "Es correcta. Primero se calcula el 60 % de 200, que da 120 estudiantes con computador. Luego, el 25 % de esos 120 da 30 estudiantes sin internet. Y 30 de 200 equivale al 15 % del total encuestado.")],
     "C",
     "El problema exige dos pasos y cuidar a qué total se refiere cada porcentaje. Primero, el 60 % de 200 estudiantes da 120 que tienen computador. Segundo, el 25 % se calcula sobre esos 120, no sobre los 200: 120 × 0,25 = 30 estudiantes con computador y sin internet, que equivalen al 15 % del total. El primer distractor aplica el 25 % al total; el segundo calcula a quienes sí tienen internet. Es nivel 3 porque combina dos operaciones y la interpretación de un subconjunto. En la prueba, pregúntese siempre «¿el porcentaje de quiénes?»: la frase «de los estudiantes que tienen computador» cambia la base del cálculo.",
     "Razonamiento cuantitativo: porcentajes sobre un subconjunto en datos escolares.", "Antes de calcular, identifique sobre qué total se aplica cada porcentaje.",
     [])

# ======================= CB-ETICA =======================
caso("C825", "El kit de regalo",
     "La docente de Tecnología hace parte del comité que recomendará al rector qué kits de robótica comprar con recursos del colegio. Un vendedor le ofrece un kit gratis para su uso personal si recomienda su marca. Los kits de esa marca son conocidos, pero el comité aún no ha comparado precios, garantías ni ajuste a los planes del área.")
item("caso", "Q954", "C825", "CB-ETICA", 2, "Conflicto de intereses en decisiones institucionales",
     "La actuación de la docente más coherente con la ética profesional es",
     [("rechazar el obsequio, informar la oferta al comité y evaluar los kits con criterios técnicos.",
       "Es correcta. Rechazar el regalo evita el conflicto de intereses; informar la oferta al comité hace transparente la situación, y evaluar los kits con criterios técnicos protege los recursos públicos y la calidad de lo que se compre para los estudiantes."),
      ("aceptar el kit para probarlo en casa y así recomendar la marca con más conocimiento técnico.",
       "Es incorrecta. La intención de probar el producto parece razonable, pero aceptar un beneficio personal condicionado a una recomendación compromete la imparcialidad de la docente frente a una compra con recursos del colegio, aunque la marca sea buena."),
      ("rechazar el obsequio en privado y recomendar de todos modos esa marca, porque es conocida.",
       "Es incorrecta. Rechazar el regalo es un buen paso, pero callar la oferta resta transparencia y recomendar la marca por ser conocida, sin comparar precios ni garantías, deja de lado los criterios técnicos que el comité todavía no ha aplicado.")],
     "A",
     "La ética profesional del docente, que el Anexo Técnico 2026 incluye entre las competencias blandas valoradas, se pone a prueba cuando hay intereses personales en una decisión institucional. Un obsequio condicionado a una recomendación crea un conflicto de intereses, aunque el producto sea bueno. La actuación ética tiene tres partes: rechazar el beneficio, informar la situación a quienes deciden y sostener la decisión en criterios técnicos verificables. Los distractores fallan en una parte: uno acepta el beneficio y el otro omite la transparencia y los criterios. En la CNSC, la respuesta ética suele combinar integridad personal, transparencia ante la institución y cuidado de los recursos públicos.",
     "Anexo Técnico 2026 (competencias blandas: ética)", "Ante un beneficio personal: rechazar, informar y decidir con criterios técnicos.",
     [(ANEXO, T_BLAN, "Anexo Técnico 2026, prueba de competencias")])

# ======================= PSI-LOGRO =======================
caso("C826", "La meta de las páginas web",
     "Al inicio del tercer período, la docente de Tecnología fijó con noveno una meta: que todos publiquen una página web funcional sobre un emprendimiento de su barrio. A mitad del período, el seguimiento muestra que el 40 % del grupo no ha empezado, porque la conexión de la sala de informática falló durante tres semanas. Los estudiantes atrasados le preguntan qué va a pasar con la meta.")
item("caso", "Q955", "C826", "PSI-LOGRO", 2, "Orientación al logro ante un obstáculo",
     "La actuación que mejor demuestra la competencia de orientación al logro es",
     [("reducir la meta a la mitad del grupo, porque la falla de conexión no dependía de la docente.",
       "Es incorrecta. Reconoce una causa externa real, pero renuncia al resultado sin buscar alternativas. La orientación al logro implica sostener metas exigentes y ajustar los medios cuando aparecen obstáculos, no rebajar la meta ante la primera dificultad."),
      ("analizar quiénes van atrasados, ajustar la estrategia sin conexión y revisar el avance cada semana.",
       "Es correcta. Mantiene la meta, identifica a quienes necesitan apoyo, cambia la estrategia para sortear el obstáculo, por ejemplo diseñando sin conexión y publicando después, y fija revisiones frecuentes para verificar el avance antes de que termine el período."),
      ("mantener la meta y la estrategia sin cambios, y verificar al final del período quiénes la cumplieron.",
       "Es incorrecta. Mantener la meta es positivo, pero sin ajustar la estrategia ni hacer seguimiento intermedio es muy probable que el 40 % atrasado no la alcance. La orientación al logro combina metas exigentes con seguimiento y ajustes oportunos.")],
     "B",
     "La Resolución 3842 de 2022 incluye la orientación al logro entre las competencias comportamentales del docente. En los casos de la CNSC, esta competencia se reconoce en la opción que mantiene una meta exigente y, al mismo tiempo, cambia los medios cuando aparecen obstáculos y verifica el avance con frecuencia. En el caso, la falla de conexión es real, pero no justifica rebajar la meta ni esperar al final del período. Analizar quiénes van atrasados, trabajar sin conexión y revisar cada semana es la actuación completa. Los distractores representan dos errores típicos: resignarse ante el obstáculo y persistir sin ajustar. En la prueba, desconfíe de las opciones que no hacen seguimiento.",
     "Res. 3842 de 2022 (competencias comportamentales del docente: orientación al logro)", "Orientación al logro: mantener la meta, ajustar la estrategia y hacer seguimiento frecuente.",
     [(R3842, T_COMP, "Resolución 3842 de 2022, competencias comportamentales")])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
MOTIVO = ""
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
usados = {i["caso"] for i in items if i["tipo"] == "caso"}
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c["id"] in usados]
fichas = [ficha] if any(i.get("ficha") == "F73" for i in items) else []
lote = {"id": FECHA, "fecha": FECHA, "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F73" for i in cq) else []
    cuar = {"id": FECHA, "fecha": FECHA, "motivo": MOTIVO, "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", FECHA + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
