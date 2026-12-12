"""Lote 2026-12-12 (lecturas L155, L156, L157, L158; ficha F55 sobre L157; DIS-FALLAS, DIS-SIST, DIS-INNOV; PSI-COMP)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"; R3842 = "resolucion_3842_2022_ocr"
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


# ---------------- L155 · Ley 1098 de 2006, arts. 33 a 36 ----------------
U33 = "Ley 1098 de 2006, art. 33"; U34 = "Ley 1098 de 2006, art. 34"; U35 = "Ley 1098 de 2006, art. 35"; U36 = "Ley 1098 de 2006, art. 36"
T33a = "Los niños, las niñas y los adolescentes tienen derecho a la intimidad personal, mediante la protección contra toda injerencia arbitraria o ilegal en su vida privada, la de su familia, domicilio y correspondencia."
T33b = "Así mismo, serán protegidos contra toda conducta, acción o circunstancia que afecte su dignidad."
T34 = "Sujeto a las restricciones necesarias para asegurar el respeto de sus derechos y el de los demás y para proteger la seguridad, la salud y la moral, los niños, las niñas y los adolescentes tienen derecho a buscar, recibir y difundir información e ideas a través de los distintos medios de comunicación de que dispongan."
T35 = "La edad mínima de admisión al trabajo es los quince (15) años. Para trabajar, los adolescentes entre los 15 y 17 años requieren de la respectiva autorización expedida por el Inspector de Trabajo o, en su defecto, por el Ente Territorial Local"
T36 = "Para los efectos de esta ley, la discapacidad se entiende como una limitación física, cognitiva, mental, sensorial o"
T36b = "cualquier otra, temporal o permanente de la persona para ejercer una o más actividades esenciales de la vida cotidiana."

caso("C503", "El chat en el video beam",
     "En la clase de Tecnología de 8.° de una institución de Yopal, el docente retiene el celular de un estudiante que chateaba durante la explicación. Para «dar ejemplo», propone proyectar en el video beam la conversación que el estudiante estaba escribiendo, de modo que todo el grupo vea con quién hablaba y qué decía. El manual de convivencia de la institución sí prohíbe usar el celular en clase sin autorización.")
item("caso", "Q629", "C503", "NOR-DERECHOS", 2, "Derecho a la intimidad: protección de la correspondencia del estudiante",
     "Según el artículo 33 de la Ley 1098 de 2006, la propuesta del docente",
     [("A", "es válida, porque el estudiante incumplió el manual de convivencia y la proyección se usa como medida pedagógica.",
       "Es incorrecta. La falta al manual puede tener consecuencias, pero siguiendo el procedimiento que el propio manual prevé. Incumplir una norma no autoriza a exponer la correspondencia del estudiante, que el artículo 33 protege contra toda injerencia arbitraria."),
      ("B", "vulnera su intimidad, porque expone ante el grupo la correspondencia privada del estudiante sin justificación legal.",
       "Es correcta. El artículo 33 protege a los adolescentes contra toda injerencia arbitraria o ilegal en su vida privada y su correspondencia, y contra toda conducta que afecte su dignidad. Proyectar su chat ante el grupo hace ambas cosas."),
      ("C", "es válida, siempre que el docente informe antes a los padres y oculte el nombre de la otra persona del chat.",
       "Es incorrecta. Informar a los padres y ocultar un nombre no cambia lo esencial: la conversación del estudiante sigue expuesta ante sus compañeros. Avisar a la familia sí es adecuado para tratar la falta, pero no para justificar la exposición.")],
     "B",
     "El artículo 33 de la Ley 1098 de 2006 reconoce a los niños, las niñas y los adolescentes el derecho a la intimidad personal, mediante la protección contra toda injerencia arbitraria o ilegal en su vida privada, la de su familia, domicilio y correspondencia, y los protege contra toda conducta que afecte su dignidad. Un chat es correspondencia privada, y proyectarlo para «dar ejemplo» lo expone y lo humilla ante el grupo. El uso del celular en clase sí es una falta, pero se trata con el procedimiento del manual de convivencia, no exponiendo al estudiante. En la CNSC recuerde que una falta del estudiante no suspende sus derechos: la corrección debe respetar su intimidad y su dignidad.",
     U33, "Intimidad: la falta del estudiante no autoriza a exponer su correspondencia ni a afectar su dignidad.",
     [(L1098, T33a, U33), (L1098, T33b, U33)])

caso("C504", "El blog de once",
     "La docente de Tecnología de 11.° de una institución oficial de Yopal creó con sus estudiantes un blog institucional en el que publican noticias y opiniones sobre la vida escolar y el municipio. Después de que un estudiante publicó una crítica respetuosa al servicio de transporte escolar, el coordinador propone cerrar el blog y prohibir que los estudiantes publiquen cualquier contenido, «porque los menores de edad no tienen por qué opinar en público».")
item("caso", "Q630", "C504", "NOR-DERECHOS", 3, "Derecho a la información: buscar, recibir y difundir ideas con restricciones necesarias",
     "Con base en el artículo 34 de la Ley 1098 de 2006, la respuesta más ajustada a la norma es que",
     [("A", "el coordinador acierta, porque el derecho de los adolescentes se limita a buscar y recibir información de los adultos.",
       "Es incorrecta. Omite una parte del derecho. El artículo 34 dice que los niños, las niñas y los adolescentes tienen derecho a buscar, recibir y difundir información e ideas, de modo que opinar en un medio escolar también está protegido."),
      ("B", "los estudiantes pueden publicar cualquier contenido, porque el derecho a difundir ideas no admite ninguna restricción.",
       "Es incorrecta. Acierta en que los estudiantes pueden difundir ideas, pero el artículo 34 sujeta ese derecho a las restricciones necesarias para asegurar el respeto de los derechos de los demás y proteger la seguridad, la salud y la moral."),
      ("C", "los estudiantes pueden difundir ideas por ese medio, sujetos a restricciones necesarias para respetar derechos ajenos.",
       "Es correcta. El artículo 34 reconoce el derecho a buscar, recibir y difundir información e ideas por los medios de que dispongan, sujeto a las restricciones necesarias. Por eso lo adecuado son reglas de publicación, no una prohibición total.")],
     "C",
     "El artículo 34 de la Ley 1098 de 2006 dice que, sujeto a las restricciones necesarias para asegurar el respeto de sus derechos y el de los demás y para proteger la seguridad, la salud y la moral, los niños, las niñas y los adolescentes tienen derecho a buscar, recibir y difundir información e ideas a través de los medios de comunicación de que dispongan. La norma tiene dos partes y las dos deciden el caso: el derecho incluye difundir ideas, por lo que no cabe prohibirlo todo, y admite restricciones, por lo que caben reglas como el respeto a las personas. La opción B toma solo la primera parte. En la CNSC, desconfíe de las opciones que vuelven absoluto un derecho que la norma condiciona.",
     U34, "Información: buscar, recibir y difundir ideas, con las restricciones necesarias para respetar los derechos de los demás.",
     [(L1098, T34, U34)])

caso("C505", "El taller de las tardes",
     "Samuel, estudiante de 10.° de una institución de Yopal, tiene 16 años y trabaja todas las tardes en un taller de reparación de computadores. Sus padres firmaron una carta en la que lo autorizan, y el dueño del taller asegura que con eso basta. La docente de Tecnología nota que Samuel llega cansado a clase y él le pregunta qué dice la ley sobre su caso.")
item("caso", "Q631", "C505", "NOR-DERECHOS", 3, "Edad mínima y autorización para el trabajo de adolescentes",
     "Según el artículo 35 de la Ley 1098 de 2006, para que Samuel pueda trabajar",
     [("A", "se requiere la autorización del Inspector de Trabajo o, en su defecto, del Ente Territorial Local, por tener 16 años.",
       "Es correcta. El artículo 35 dice que los adolescentes entre los 15 y 17 años requieren de la respectiva autorización expedida por el Inspector de Trabajo o, en su defecto, por el Ente Territorial Local. La carta de los padres no la sustituye."),
      ("B", "basta la autorización escrita de los padres, porque ya cumplió la edad mínima de admisión al trabajo de quince años.",
       "Es incorrecta. Es una verdad a medias: Samuel sí supera la edad mínima de admisión al trabajo, que es de quince años, pero el artículo 35 exige además la autorización del Inspector de Trabajo o del Ente Territorial Local."),
      ("C", "no existe ninguna vía legal, porque la ley prohíbe todo trabajo de los adolescentes hasta que cumplan dieciocho años.",
       "Es incorrecta. El artículo 35 fija la edad mínima de admisión al trabajo en quince años y permite que los adolescentes de 15 a 17 años trabajen con autorización y con las protecciones laborales; no prohíbe todo trabajo hasta los dieciocho.")],
     "A",
     "El artículo 35 de la Ley 1098 de 2006 fija la edad mínima de admisión al trabajo en los quince años y dice que, para trabajar, los adolescentes entre los 15 y 17 años requieren de la respectiva autorización expedida por el Inspector de Trabajo o, en su defecto, por el Ente Territorial Local. El caso exige revisar dos condiciones: la edad, que Samuel cumple, y la autorización de la autoridad, que no tiene, porque la carta de los padres no es la que pide la ley. La opción B es atractiva porque usa un dato cierto, pero se queda en la primera condición. En la CNSC, cuando una norma pone varias condiciones, verifique cada una contra los hechos del caso.",
     U35, "Trabajo adolescente: desde los 15 años y, entre 15 y 17, con autorización del Inspector de Trabajo o del Ente Territorial Local.",
     [(L1098, T35, U35)])

caso("C506", "La pierna enyesada",
     "Mariana, estudiante de 7.° de una institución de Yopal, se fracturó una pierna y durante dos meses no podrá subir escaleras; la sala de informática queda en el segundo piso. La docente de Tecnología propone hacer ajustes para que siga participando en las clases, pero un compañero opina: «La Ley 1098 solo considera discapacidad la limitación permanente; lo de Mariana es pasajero».")
item("caso", "Q632", "C506", "NOR-DERECHOS", 2, "Definición de discapacidad en el Código de la Infancia y la Adolescencia",
     "Frente a la definición del artículo 36 de la Ley 1098 de 2006, la opinión del compañero es",
     [("A", "acertada, porque la ley entiende la discapacidad como una limitación permanente para las actividades cotidianas.",
       "Es incorrecta. Es la posición del compañero, pero la definición del artículo 36 dice expresamente que la limitación puede ser temporal o permanente. Que la situación de Mariana sea pasajera no la deja por fuera de la definición."),
      ("B", "acertada, porque la ley solo incluye las limitaciones cognitivas, mentales y sensoriales, y no las físicas.",
       "Es incorrecta. El artículo 36 nombra en primer lugar la limitación física y agrega la cognitiva, la mental, la sensorial o cualquier otra. Excluir las limitaciones físicas contradice el texto de la definición."),
      ("C", "errada, porque la ley entiende la discapacidad como una limitación temporal o permanente para actividades esenciales.",
       "Es correcta. El artículo 36 entiende la discapacidad como una limitación física, cognitiva, mental, sensorial o cualquier otra, temporal o permanente, para ejercer una o más actividades esenciales de la vida cotidiana, como desplazarse.")],
     "C",
     "El artículo 36 de la Ley 1098 de 2006 dice que, para los efectos de esa ley, la discapacidad se entiende como una limitación física, cognitiva, mental, sensorial o cualquier otra, temporal o permanente de la persona para ejercer una o más actividades esenciales de la vida cotidiana. El compañero comete dos errores frecuentes que la definición descarta: pensar que solo cuenta lo permanente y olvidar que la definición incluye lo físico. La limitación de Mariana es física y temporal y afecta una actividad esencial, desplazarse, por lo que la propuesta de ajustes de la docente es coherente. En la CNSC, lea con cuidado las palabras de una definición legal: «temporal o permanente» cambia la respuesta.",
     U36, "Discapacidad (Ley 1098): limitación física, cognitiva, mental, sensorial u otra, temporal o permanente.",
     [(L1098, T36, U36), (L1098, T36b, U36)])

# ---------------- L156 · Ley 115 de 1994, arts. 46 a 49 ----------------
U46 = "Ley 115 de 1994, art. 46"; U47 = "Ley 115 de 1994, art. 47"; U48 = "Ley 115 de 1994, art. 48"; U49 = "Ley 115 de 1994, art. 49"
T46a = "La educación para personas con limitaciones físicas, sensoriales, psíquicas, cognoscitivas, emocionales o con capacidades intelectuales excepcionales, es parte integrante del servicio público educativo."
T46b = "Los establecimientos educativos organizarán directamente o mediante convenio, acciones pedagógicas y terapéuticas que permitan el proceso de integración académica y social de dichos educandos."
T47 = "el Estado apoyará a las instituciones y fomentará programas y experiencias orientadas a la adecuada atención educativa de aquellas personas a que se refiere el artículo 46 de esta Ley. Igualmente fomentará programas y experiencias para la formación de docentes idóneos con este mismo fin."
T48 = "El Gobierno Nacional dará ayuda especial a las entidades territoriales para establecer aulas de apoyo especializadas en los establecimientos educativos estatales de su jurisdicción que sean necesarios para el adecuado cubrimiento, con el fin de atender, en forma integral, a las personas con limitaciones."
T49 = "El Gobierno Nacional facilitará en los establecimientos educativos la organización de programas para la detección temprana de los alumnos con capacidades o talentos excepcionales y los ajustes curriculares necesarios que permitan su formación integral."

caso("C507", "«Eso le corresponde a otra institución»",
     "En el consejo académico de una institución oficial de Yopal se analiza la matrícula de un estudiante de 6.° con discapacidad cognitiva. Un docente afirma: «Atenderlo no hace parte de nuestro servicio; lo correcto es remitirlo a una institución especial para que allá lo eduquen». La docente de Tecnología pide revisar lo que dice el artículo 46 de la Ley 115.")
item("caso", "Q633", "C507", "PED-INCL", 2, "La educación de personas con discapacidad como parte del servicio público educativo",
     "Según el artículo 46 de la Ley 115 de 1994, la afirmación del docente es",
     [("A", "correcta, porque la ley ordena atender a estos estudiantes en instituciones especiales contratadas por el Estado.",
       "Es incorrecta. Confunde el parágrafo primero, que permite contratar con entidades privadas apoyos pedagógicos, terapéuticos y tecnológicos, con una orden de remitir al estudiante. El artículo 46 dice que su educación es parte integrante del servicio público."),
      ("B", "incorrecta, porque esta educación hace parte del servicio público y el colegio organiza acciones para su integración.",
       "Es correcta. El artículo 46 dice que la educación para personas con limitaciones es parte integrante del servicio público educativo y que los establecimientos organizarán, directamente o mediante convenio, acciones pedagógicas y terapéuticas para su integración académica y social."),
      ("C", "incorrecta, porque la ley obliga a matricularlo, pero deja su atención pedagógica a cargo exclusivo de la familia.",
       "Es incorrecta. Acierta en que el docente se equivoca, pero da una razón falsa. El artículo 46 no deja la atención pedagógica a la familia: son los establecimientos los que organizan acciones pedagógicas y terapéuticas para la integración del estudiante.")],
     "B",
     "El artículo 46 de la Ley 115 de 1994 dice que la educación para personas con limitaciones físicas, sensoriales, psíquicas, cognoscitivas, emocionales o con capacidades intelectuales excepcionales es parte integrante del servicio público educativo. Agrega que los establecimientos educativos organizarán, directamente o mediante convenio, acciones pedagógicas y terapéuticas que permitan el proceso de integración académica y social de dichos educandos. Por eso no cabe decir que atender al estudiante no es parte del servicio. La opción C también contradice al docente, pero traslada la atención pedagógica a la familia. En la CNSC, ante un estudiante con discapacidad, la respuesta correcta mantiene al estudiante en la institución y pone en marcha los apoyos.",
     U46, "Ley 115, art. 46: la educación de personas con limitaciones es parte del servicio público; el colegio organiza acciones de integración.",
     [(L115, T46a, U46), (L115, T46b, U46)])

caso("C508", "La docente que no sabe lengua de señas",
     "La docente de Tecnología de una institución oficial de Yopal recibe en 9.° a un estudiante sordo. Siente que no está preparada para enseñarle y pregunta en la secretaría de educación si existe algún apoyo para formarse. Un funcionario le responde: «La Ley 115 solo habla de apoyos para los estudiantes; la formación del docente es asunto de cada uno».")
item("caso", "Q634", "C508", "PED-INCL", 3, "Apoyo y fomento del Estado a la atención educativa y a la formación de docentes",
     "Según el artículo 47 de la Ley 115 de 1994, la respuesta del funcionario",
     [("A", "es acertada, porque la ley solo prevé subsidios para estudiantes con limitaciones de familias de escasos recursos.",
       "Es incorrecta. Es una verdad a medias: el artículo 47 dice que el reglamento podrá definir subsidios para personas con limitaciones de familias de escasos recursos, pero también dice que el Estado fomentará la formación de docentes idóneos."),
      ("B", "es acertada, porque la ley asigna la formación a cada docente, que debe costearla como requisito para ascender.",
       "Es incorrecta. El artículo 47 no deja la formación como un asunto individual ni la liga al ascenso. Dice lo contrario: el Estado fomentará programas y experiencias para la formación de docentes idóneos para esta atención educativa."),
      ("C", "es errada, porque el Estado también fomentará programas para formar docentes idóneos para esa atención.",
       "Es correcta. El artículo 47 dice que el Estado apoyará a las instituciones, fomentará programas para la adecuada atención educativa de las personas del artículo 46 e igualmente fomentará programas y experiencias para la formación de docentes idóneos con ese fin.")],
     "C",
     "El artículo 47 de la Ley 115 de 1994 dice que el Estado apoyará a las instituciones y fomentará programas y experiencias orientadas a la adecuada atención educativa de las personas a que se refiere el artículo 46, e igualmente fomentará programas y experiencias para la formación de docentes idóneos con este mismo fin. El artículo también menciona subsidios para personas con limitaciones de familias de escasos recursos, y por eso la opción A resulta atractiva: usa un dato real, pero lo presenta como si fuera lo único que prevé la ley. La palabra clave es «igualmente»: la formación docente está al mismo nivel que el apoyo a las instituciones. En la CNSC, la inclusión es responsabilidad compartida del Estado, la institución y los docentes.",
     U47, "Ley 115, art. 47: el Estado apoya a las instituciones y fomenta la formación de docentes idóneos para la atención educativa.",
     [(L115, T47, U47)])

caso("C509", "El aula de apoyo",
     "Varias instituciones oficiales de Yopal tienen estudiantes con discapacidad y quieren contar con un aula de apoyo especializada. En una reunión de la asociación de padres, el representante pregunta qué dice la Ley 115 sobre quién da ayuda para establecer esas aulas en los establecimientos estatales. La docente de Tecnología busca la respuesta en el artículo 48.")
item("caso", "Q635", "C509", "PED-INCL", 1, "Aulas de apoyo especializadas en los establecimientos estatales",
     "Según el artículo 48 de la Ley 115 de 1994, la respuesta correcta es que",
     [("A", "el Gobierno Nacional dará ayuda especial a las entidades territoriales para establecerlas en sus colegios estatales.",
       "Es correcta. El artículo 48 dice que el Gobierno Nacional dará ayuda especial a las entidades territoriales para establecer aulas de apoyo especializadas en los establecimientos educativos estatales de su jurisdicción, para atender en forma integral a las personas con limitaciones."),
      ("B", "cada establecimiento estatal debe financiarlas con sus recursos propios, sin ayuda de la Nación ni del municipio.",
       "Es incorrecta. El artículo 48 dice lo contrario: el Gobierno Nacional da ayuda especial a las entidades territoriales para establecer estas aulas, y los gobiernos incorporan en sus planes de desarrollo programas de apoyo pedagógico."),
      ("C", "las asociaciones de padres deben gestionarlas ante empresas privadas, porque el Estado solo financia la planta docente.",
       "Es incorrecta. El artículo 48 no asigna esta tarea a las asociaciones de padres ni a empresas privadas. La gestión de las aulas de apoyo corresponde al Gobierno Nacional y a las entidades territoriales, según el texto de la norma.")],
     "A",
     "El artículo 48 de la Ley 115 de 1994 tiene dos mandatos. Primero, los Gobiernos Nacional y de las entidades territoriales incorporarán en sus planes de desarrollo programas de apoyo pedagógico que permitan cubrir la atención educativa a las personas con limitaciones. Segundo, el Gobierno Nacional dará ayuda especial a las entidades territoriales para establecer aulas de apoyo especializadas en los establecimientos educativos estatales de su jurisdicción, con el fin de atender en forma integral a las personas con limitaciones. Las opciones B y C trasladan la responsabilidad a la institución o a los padres. En la CNSC, identifique qué actor nombra la norma para cada responsabilidad: aquí son el Gobierno Nacional y las entidades territoriales.",
     U48, "Aulas de apoyo: el Gobierno Nacional da ayuda especial a las entidades territoriales para establecerlas en los colegios estatales.",
     [(L115, T48, U48)])

caso("C510", "La estudiante que ya programa en Python",
     "En una institución oficial de Yopal, la docente de Tecnología nota que una estudiante de 7.° resuelve en minutos los retos de programación que al resto del grupo le toman semanas, y que aprendió por su cuenta Python básico. Antes de proponer algo al consejo académico, la docente quiere saber qué prevé la Ley 115 para los estudiantes con capacidades o talentos excepcionales.")
item("caso", "Q636", "C510", "PED-INCL", 3, "Detección temprana y ajustes curriculares para talentos excepcionales",
     "Según el artículo 49 de la Ley 115 de 1994, para estos estudiantes se prevén",
     [("A", "programas de detección temprana y los ajustes curriculares necesarios que permitan su formación integral.",
       "Es correcta. El artículo 49 dice que el Gobierno Nacional facilitará en los establecimientos la organización de programas para la detección temprana de los alumnos con capacidades o talentos excepcionales y los ajustes curriculares necesarios que permitan su formación integral."),
      ("B", "la promoción anticipada al grado siguiente y su vinculación a un programa universitario acorde con su talento.",
       "Es incorrecta. La promoción anticipada es una figura que existe en otras normas del sistema de evaluación, pero el artículo 49 no la menciona. Lo que este artículo prevé son la detección temprana y los ajustes curriculares."),
      ("C", "un aula de apoyo especializada, financiada por el Gobierno Nacional, para atenderlos fuera de su grupo.",
       "Es incorrecta. Confunde el artículo 48, que trata de las aulas de apoyo especializadas para las personas con limitaciones, con el artículo 49. Para los talentos excepcionales la ley prevé detección temprana y ajustes curriculares.")],
     "A",
     "El artículo 49 de la Ley 115 de 1994 dice que el Gobierno Nacional facilitará en los establecimientos educativos la organización de programas para la detección temprana de los alumnos con capacidades o talentos excepcionales y los ajustes curriculares necesarios que permitan su formación integral. Las otras dos opciones son errores atractivos porque traen figuras reales: la promoción anticipada existe en las normas de evaluación, pero no es lo que dice este artículo, y las aulas de apoyo pertenecen al artículo 48, dirigido a las personas con limitaciones. El enunciado pide lo que prevé el artículo 49. En la CNSC, cuando el enunciado nombra un artículo, responda con lo que dice ese artículo y no con otra norma.",
     U49, "Talentos excepcionales (Ley 115, art. 49): detección temprana y ajustes curriculares para su formación integral.",
     [(L115, T49, U49)])

# ---------------- L157 · Decreto 1278 de 2002, arts. 33 a 35 (ficha F55) ----------------
U33d = "Decreto 1278 de 2002, art. 33"; U34d = "Decreto 1278 de 2002, art. 34"; U35d = "Decreto 1278 de 2002, art. 35"
T33d = "Para evaluar el desempeño de los docentes y directivos docentes se podrán emplear entre otros, los siguientes instrumentos de evaluación: pautas para observación de clases y de prácticas escolares; instrumentos para evaluaciones de superiores y colegas; encuestas para evaluación de los padres y estudiantes; criterios para el análisis de información sobre logros de los estudiantes; evaluación del consejo directivo; autoevaluación del docente y del directivo docente; evaluación de los directivos por parte de los docentes."
T34d = "Los instrumentos de evaluación de desempeño estarán diseñados de forma tal que permitan una valoración de los siguientes aspectos de los docentes evaluados: dominio de estrategias y habilidades pedagógicas y de evaluación; manejo de la didáctica propia del área o nivel educativo de desempeño; habilidades en resolución de problemas; nivel de conocimiento y habilidades relacionadas con el plan de estudios de la institución; actitudes generales hacia los alumnos; manejo de las relaciones del grupo; trato y manejo de la disciplina de los alumnos; sentido de compromiso institucional; preocupación permanente por el mejoramiento de la calidad de la educación; logro de resultados."
T35d = "La evaluación de competencias será realizada cada vez que la correspondiente entidad territorial lo considere conveniente, pero sin que en ningún caso transcurra un término superior a seis (6) años entre una y otra. Se hará con carácter voluntario para los docentes y directivos docentes inscritos en el Escalafón Docente que pretendan ascender de grado en el Escalafón o cambiar de nivel en un mismo grado."
T35c = "La competencia es una característica subyacente en una persona causalmente relacionada con su desempeño y actuación exitosa en un puesto de trabajo."

ficha = {
    "id": "F55",
    "familia": "NOR-ESTATUTO",
    "titulo": "Instrumentos, aspectos y evaluación de competencias (Decreto 1278, arts. 33 a 35)",
    "lectura": "El artículo 33 del Decreto 1278 de 2002 enumera, entre otros, los instrumentos que se pueden usar para evaluar el desempeño: pautas para observar clases y prácticas escolares, evaluaciones de superiores y colegas, encuestas a padres y estudiantes, criterios para analizar los logros de los estudiantes, evaluación del consejo directivo, autoevaluación y evaluación de los directivos por parte de los docentes. El artículo 34 dice qué aspectos deben valorar esos instrumentos, desde el dominio de estrategias pedagógicas y de la didáctica del área hasta el sentido de compromiso institucional y el logro de resultados. El artículo 35 define la competencia como una característica subyacente relacionada causalmente con el desempeño exitoso en un puesto de trabajo y regula la evaluación de competencias: la realiza la entidad territorial cuando lo considere conveniente, sin que pasen más de seis años entre una y otra, y es voluntaria para los inscritos en el escalafón que quieren ascender de grado o cambiar de nivel.",
    "puntos": [
        "Instrumentos (art. 33): observación de clases, superiores y colegas, encuestas a padres y estudiantes, logros de los estudiantes, consejo directivo, autoevaluación.",
        "Aspectos (art. 34): estrategias pedagógicas y de evaluación, didáctica del área, plan de estudios, relaciones con el grupo, compromiso institucional, logro de resultados.",
        "Evaluación de competencias (art. 35): cuando la entidad territorial lo considere conveniente, sin pasar de seis años entre una y otra.",
        "Es voluntaria para los inscritos en el escalafón que pretendan ascender de grado o cambiar de nivel.",
    ],
    "citas": [
        {"doc": D1278, "texto": T33d, "ubicacion": U33d},
        {"doc": D1278, "texto": T35d, "ubicacion": U35d},
    ],
}

item("conocimiento", "K109", "F55", "NOR-ESTATUTO", 1, "Carácter de la evaluación de competencias",
     "Según el artículo 35 del Decreto 1278 de 2002, la evaluación de competencias se hace con carácter",
     [("A", "voluntario, para los docentes inscritos en el escalafón que pretendan ascender de grado o cambiar de nivel.",
       "Es correcta. El artículo 35 dice que la evaluación de competencias se hará con carácter voluntario para los docentes y directivos docentes inscritos en el Escalafón Docente que pretendan ascender de grado o cambiar de nivel en un mismo grado."),
      ("B", "obligatorio, para todos los docentes nombrados en propiedad, al terminar cada año escolar en la institución.",
       "Es incorrecta. Confunde la evaluación de competencias con la evaluación de desempeño, que sí se realiza al terminar cada año escolar según el artículo 32. La evaluación de competencias es voluntaria y está ligada al ascenso o al cambio de nivel."),
      ("C", "obligatorio, para los docentes en período de prueba, antes de su primera inscripción en el escalafón.",
       "Es incorrecta. Confunde la evaluación de competencias con la evaluación del período de prueba, que es la que precede a la inscripción. El artículo 35 se refiere a docentes ya inscritos que quieren ascender o cambiar de nivel.")],
     "A",
     "El Decreto 1278 de 2002 regula varias evaluaciones que se confunden con facilidad. La del período de prueba se hace antes de la inscripción en el escalafón; la de desempeño, al terminar cada año escolar; y la de competencias, regulada en el artículo 35, se hace con carácter voluntario para los docentes y directivos docentes inscritos en el Escalafón Docente que pretendan ascender de grado o cambiar de nivel en un mismo grado. Las opciones B y C describen rasgos reales de las otras dos evaluaciones. En la CNSC, asocie cada evaluación con su propósito: la de competencias sirve para ascender o reubicarse en el escalafón y por eso depende de que el docente quiera hacerlo.",
     U35d, "Evaluación de competencias: voluntaria, para los inscritos en el escalafón que quieran ascender de grado o cambiar de nivel.",
     [(D1278, T35d, U35d)])

item("conocimiento", "K110", "F55", "NOR-ESTATUTO", 2, "Periodicidad de la evaluación de competencias",
     "Según el artículo 35 del Decreto 1278 de 2002, entre una evaluación de competencias y la siguiente",
     [("A", "deben pasar exactamente tres años, porque ese es el plazo que el decreto fija para la evaluación externa.",
       "Es incorrecta. Toma un plazo de otra parte del decreto: el parágrafo del artículo 34 menciona una evaluación externa de competencias básicas de los estudiantes cada tres años. Para la evaluación de competencias de los docentes el límite es otro."),
      ("B", "la entidad territorial decide cuándo hacerla, sin que pase en ningún caso un término superior a seis años.",
       "Es correcta. El artículo 35 dice que la evaluación de competencias será realizada cada vez que la entidad territorial lo considere conveniente, pero sin que en ningún caso transcurra un término superior a seis años entre una y otra."),
      ("C", "el rector fija la fecha cada año, según los resultados que haya obtenido el docente en su evaluación anual.",
       "Es incorrecta. El artículo 35 no asigna la decisión al rector ni la amarra a la evaluación anual de desempeño. La decide la entidad territorial cuando lo considere conveniente, con un límite máximo de seis años.")],
     "B",
     "El artículo 35 del Decreto 1278 de 2002 dice que la evaluación de competencias será realizada cada vez que la correspondiente entidad territorial lo considere conveniente, pero sin que en ningún caso transcurra un término superior a seis años entre una y otra. Hay dos datos que recordar: quién decide, que es la entidad territorial y no el rector, y cuál es el límite, que es un máximo de seis años y no un plazo fijo. La opción A es una trampa típica: toma el número tres del parágrafo del artículo 34, que se refiere a la evaluación externa de los estudiantes. En la CNSC, no traslade un plazo de un artículo a otro aunque ambos hablen de evaluación.",
     U35d, "Evaluación de competencias: cuando la entidad territorial lo considere conveniente, máximo seis años entre una y otra.",
     [(D1278, T35d, U35d)])

caso("C511", "La evaluación que solo mira resultados",
     "El rector de una institución oficial de Yopal anuncia que este año la evaluación de desempeño de los docentes se basará únicamente en los resultados de sus estudiantes en las pruebas Saber. La docente de Tecnología, cuyos grupos han mejorado mucho en sus proyectos tecnológicos pero no presentan prueba Saber del área, revisa el artículo 34 del Decreto 1278.")
item("caso", "Q637", "C511", "NOR-ESTATUTO", 3, "Aspectos que deben valorar los instrumentos de evaluación de desempeño",
     "Según el artículo 34 del Decreto 1278 de 2002, el planteamiento del rector",
     [("A", "se ajusta a la norma, porque el logro de resultados es uno de los aspectos que deben valorar los instrumentos.",
       "Es incorrecta. Es una verdad a medias: el logro de resultados sí aparece en el artículo 34, pero como el último de una lista. Usarlo como único criterio deja por fuera los demás aspectos que los instrumentos deben permitir valorar."),
      ("B", "no se ajusta, porque los instrumentos también deben valorar aspectos como la didáctica propia del área.",
       "Es correcta. El artículo 34 dice que los instrumentos permitirán valorar, entre otros, el dominio de estrategias pedagógicas y de evaluación, el manejo de la didáctica propia del área y el compromiso institucional, además del logro de resultados."),
      ("C", "no se ajusta, porque la norma prohíbe usar los resultados de los estudiantes para evaluar a los docentes.",
       "Es incorrecta. Acierta en que el planteamiento no se ajusta, pero por una razón falsa. El artículo 34 incluye el logro de resultados entre los aspectos a valorar, y el artículo 33 menciona criterios para analizar la información sobre logros de los estudiantes.")],
     "B",
     "El artículo 34 del Decreto 1278 de 2002 dice que los instrumentos de evaluación de desempeño estarán diseñados de forma que permitan valorar varios aspectos: dominio de estrategias y habilidades pedagógicas y de evaluación, manejo de la didáctica propia del área, habilidades en resolución de problemas, conocimiento del plan de estudios, actitudes hacia los alumnos, manejo de las relaciones del grupo y de la disciplina, compromiso institucional, preocupación por la calidad y logro de resultados. El caso tiene dos opciones que rechazan al rector; la C lo hace con un argumento falso, porque los resultados sí cuentan. El error del rector es reducir la lista a un solo aspecto. En la CNSC, desconfíe de cualquier evaluación docente basada en un único criterio.",
     U34d, "Evaluación de desempeño: los instrumentos valoran varios aspectos, no solo el logro de resultados.",
     [(D1278, T34d, U34d)])

caso("C512", "Las encuestas a los padres",
     "El rector de una institución oficial de Yopal anuncia que, como parte de la evaluación de desempeño, aplicará encuestas a padres de familia y estudiantes y pedirá a cada docente una autoevaluación. Un docente protesta en la reunión: «Eso es ilegal. El Decreto 1278 dice que el responsable de evaluarnos es el rector, así que solo puede contar su propia observación de clases».")
item("caso", "Q638", "C512", "NOR-ESTATUTO", 3, "Instrumentos de evaluación de desempeño",
     "Con base en el artículo 33 del Decreto 1278 de 2002, la protesta del docente",
     [("A", "es válida, porque al ser el rector el responsable, los instrumentos se limitan a su propia observación de clases.",
       "Es incorrecta. Confunde al responsable de la evaluación con los instrumentos que puede usar. El rector sigue siendo el responsable, pero el artículo 33 le permite emplear, entre otros, encuestas a padres y estudiantes y la autoevaluación."),
      ("B", "es válida en parte, porque la norma admite la autoevaluación, pero excluye las encuestas a padres y estudiantes.",
       "Es incorrecta. Reconoce un instrumento real, la autoevaluación del docente, pero se equivoca con el otro. El artículo 33 nombra expresamente las encuestas para evaluación de los padres y estudiantes entre los instrumentos que se pueden emplear."),
      ("C", "no es válida, porque la norma permite emplear encuestas a padres y estudiantes y la autoevaluación del docente.",
       "Es correcta. El artículo 33 dice que para evaluar el desempeño se podrán emplear, entre otros, pautas para observación de clases, encuestas para evaluación de los padres y estudiantes y autoevaluación del docente. Ambos instrumentos del rector están en la lista.")],
     "C",
     "El artículo 33 del Decreto 1278 de 2002 dice que para evaluar el desempeño de los docentes se podrán emplear, entre otros, pautas para observación de clases y de prácticas escolares, instrumentos para evaluaciones de superiores y colegas, encuestas para evaluación de los padres y estudiantes, criterios para analizar los logros de los estudiantes, evaluación del consejo directivo y autoevaluación. El docente mezcla dos ideas: que el rector sea el responsable de la evaluación, como dice el artículo 32, no significa que solo cuente su observación. La opción B es atractiva porque acepta un instrumento y rechaza el otro. En la CNSC, distinga quién responde por un proceso de qué fuentes de información puede usar.",
     U33d, "Evaluación de desempeño: el rector es el responsable, pero puede usar encuestas a padres y estudiantes y la autoevaluación.",
     [(D1278, T33d, U33d)])

# ---------------- L158 · Ley 1098 de 2006, arts. 37 a 39 ----------------
U37 = "Ley 1098 de 2006, art. 37"; U39 = "Ley 1098 de 2006, art. 39"
T37 = "Forman parte de estas libertades: el libre desarrollo de la personalidad y la autonomía personal, la libertad de conciencia y de creencias, la libertad de cultos, la libertad de pensamiento, la libertad de locomoción; y la libertad para escoger profesión u oficio."
T39_6 = "6. Promover el ejercicio responsable de los derechos sexuales y reproductivos y colaborar con la escuela en la educación sobre este tema."
T39_8 = "8. Asegurarles desde su nacimiento el acceso a la educación y proveer las condiciones y medios para su adecuado desarrollo, garantizando su continuidad y permanencia en el ciclo educativo."
T39_12 = "12. Respetar las manifestaciones e inclinaciones culturales de los niños, niñas y adolescentes y estimular sus expresiones artísticas y sus habilidades científicas y tecnológicas."

caso("C513", "¿Ingeniero o músico?",
     "Andrés, estudiante de 11.° de una institución de Yopal, quiere estudiar música al graduarse. Su padre le exige estudiar ingeniería de sistemas «porque eso sí da para vivir» y le dice que no le apoyará otra carrera. Andrés se lo cuenta a la docente de Tecnología, que es su directora de grupo, y le pregunta cuál de sus libertades está en juego según el Código de la Infancia y la Adolescencia.")
item("caso", "Q639", "C513", "NOR-DERECHOS", 1, "Libertades fundamentales de los adolescentes",
     "Según el artículo 37 de la Ley 1098 de 2006, la libertad directamente relacionada con la situación de Andrés es la libertad",
     [("A", "para escoger profesión u oficio, que el artículo incluye entre las libertades de los adolescentes.",
       "Es correcta. El artículo 37 enumera entre las libertades fundamentales de los niños, las niñas y los adolescentes la libertad para escoger profesión u oficio. Es la que está en juego cuando el padre le impone a Andrés la carrera que debe estudiar."),
      ("B", "de locomoción, que el artículo incluye entre las libertades fundamentales de los adolescentes.",
       "Es incorrecta. La libertad de locomoción sí aparece en el artículo 37, pero se refiere a la posibilidad de desplazarse. En el caso nadie le impide moverse a Andrés; lo que se le impone es la elección de su carrera."),
      ("C", "de conciencia y de creencias, que el artículo incluye entre las libertades de los adolescentes.",
       "Es incorrecta. La libertad de conciencia y de creencias está en el artículo 37, pero protege las convicciones y creencias de la persona. La decisión sobre qué estudiar corresponde a otra libertad de la misma lista: escoger profesión u oficio.")],
     "A",
     "El artículo 37 de la Ley 1098 de 2006 dice que los niños, las niñas y los adolescentes gozan de las libertades consagradas en la Constitución Política y en los tratados internacionales de derechos humanos, y enumera entre ellas el libre desarrollo de la personalidad y la autonomía personal, la libertad de conciencia y de creencias, la libertad de cultos, la libertad de pensamiento, la libertad de locomoción y la libertad para escoger profesión u oficio. Todas las opciones son libertades reales de la lista; el caso pide la que corresponde a la situación concreta, la elección de una carrera. En la CNSC, cuando todas las opciones vienen del mismo artículo, decide la coincidencia exacta con los hechos.",
     U37, "Ley 1098, art. 37: entre las libertades está la de escoger profesión u oficio.",
     [(L1098, T37, U37)])

caso("C514", "La guía sobre redes y sexualidad",
     "En una institución de Yopal, la docente de Tecnología de 9.° participa en el proyecto de educación para la sexualidad: su aporte es una guía sobre el uso seguro de las redes sociales y la protección de la intimidad. Un padre envía una carta: «La educación sexual es asunto exclusivo de la familia; la escuela no debe intervenir y yo no voy a colaborar con ese proyecto».")
item("caso", "Q640", "C514", "NOR-DERECHOS", 2, "Obligación de la familia de colaborar con la escuela en la educación sexual",
     "Según el artículo 39 de la Ley 1098 de 2006, frente a la posición del padre se puede afirmar que",
     [("A", "la ley le da la razón, porque promover los derechos sexuales y reproductivos es obligación exclusiva de la familia.",
       "Es incorrecta. Es una verdad a medias: el numeral 6 sí le asigna a la familia promover el ejercicio responsable de los derechos sexuales y reproductivos, pero en la misma frase le exige colaborar con la escuela en la educación sobre ese tema."),
      ("B", "la ley le asigna a la familia la obligación de colaborar con la escuela en la educación sobre ese tema.",
       "Es correcta. El numeral 6 del artículo 39 establece como obligación de la familia promover el ejercicio responsable de los derechos sexuales y reproductivos y colaborar con la escuela en la educación sobre este tema. La negativa del padre va en contra de esa obligación."),
      ("C", "la ley deja la decisión al padre, porque su colaboración con la escuela depende de sus creencias personales.",
       "Es incorrecta. El artículo 39 presenta la colaboración con la escuela en la educación sexual como una obligación de la familia, no como algo que dependa de las creencias de cada padre. La familia puede dialogar con la escuela sobre el proyecto, pero no desentenderse.")],
     "B",
     "El artículo 39 de la Ley 1098 de 2006 enumera las obligaciones de la familia para garantizar los derechos de los niños, las niñas y los adolescentes. Su numeral 6 dice: promover el ejercicio responsable de los derechos sexuales y reproductivos y colaborar con la escuela en la educación sobre este tema. El padre tiene razón en que la familia tiene un papel en esta formación, pero se equivoca al pensar que excluye a la escuela: la ley las pone a trabajar juntas. Lo adecuado para la docente es explicar el proyecto e invitar al padre a participar. En la CNSC, la respuesta correcta suele articular a la familia y a la escuela, no oponerlas.",
     U39, "Ley 1098, art. 39, num. 6: la familia colabora con la escuela en la educación sexual.",
     [(L1098, T39_6, U39)])

caso("C515", "Tres semanas en la finca",
     "Durante la cosecha, la familia de Brayan, estudiante de 8.° de una institución de Yopal, se traslada tres semanas a una finca lejana para acompañar a unos parientes y lo lleva con ella. Brayan no trabaja en la finca, pero durante ese tiempo no asiste a clases ni realiza ninguna actividad escolar. Al regresar, la docente de Tecnología, que es su directora de grupo, analiza la situación con el Código de la Infancia y la Adolescencia.")
item("caso", "Q641", "C515", "NOR-DERECHOS", 2, "Obligación de la familia de garantizar la permanencia en el ciclo educativo",
     "La obligación de la familia del artículo 39 de la Ley 1098 de 2006 que se incumple directamente en el caso es",
     [("A", "abstenerse de exponerlo a situaciones de explotación económica, según el numeral 10 del artículo.",
       "Es incorrecta. El numeral 10 sí es una obligación de la familia, pero el caso dice expresamente que Brayan no trabaja en la finca. Esta opción sería la correcta si lo hubieran llevado a trabajar en la cosecha."),
      ("B", "brindarle condiciones para la recreación y las actividades culturales, según el numeral 13 del artículo.",
       "Es incorrecta. El numeral 13 se refiere a la recreación y a la participación en actividades deportivas y culturales de su interés. El problema del caso no es la recreación de Brayan, sino que dejó de asistir a la institución durante tres semanas."),
      ("C", "garantizar su continuidad y permanencia en el ciclo educativo, según el numeral 8 del artículo.",
       "Es correcta. El numeral 8 obliga a la familia a asegurar el acceso a la educación y a proveer las condiciones y medios para su adecuado desarrollo, garantizando su continuidad y permanencia en el ciclo educativo. Tres semanas sin clases afectan esa continuidad.")],
     "C",
     "El numeral 8 del artículo 39 de la Ley 1098 de 2006 establece como obligación de la familia asegurar desde el nacimiento el acceso a la educación y proveer las condiciones y medios para el adecuado desarrollo de los hijos, garantizando su continuidad y permanencia en el ciclo educativo. En el caso, la familia retira a Brayan tres semanas de la institución sin que siga ninguna actividad escolar, y eso afecta directamente su permanencia. La opción A es una trampa: la palabra «cosecha» hace pensar en trabajo, pero el caso aclara que Brayan no trabaja. En la CNSC, lea los datos que descartan una hipótesis antes de elegir la opción que parece obvia.",
     U39, "Ley 1098, art. 39, num. 8: la familia garantiza la continuidad y permanencia en el ciclo educativo.",
     [(L1098, T39_8, U39)])

caso("C516", "El club de robótica",
     "Valentina, estudiante de 8.° de una institución de Yopal, ha mostrado gran habilidad para programar y armar circuitos, y la docente de Tecnología la invita al club de robótica que funciona dos tardes por semana en la institución. El padre no le da permiso: «La robótica es cosa de muchachos; ella tiene que ayudar en la casa». La docente decide conversar con él a partir del artículo 39 de la Ley 1098.")
item("caso", "Q642", "C516", "NOR-DERECHOS", 2, "Obligación de la familia de estimular las habilidades científicas y tecnológicas",
     "La obligación de la familia del artículo 39 de la Ley 1098 de 2006 que mejor sustenta la conversación de la docente es la de",
     [("A", "participar en espacios democráticos de discusión de programas de interés para la infancia y la adolescencia.",
       "Es incorrecta. El numeral 2 sí es una obligación de la familia, pero se refiere a participar en la discusión y formulación de políticas y programas para la infancia. No responde a la decisión del padre sobre el club de su hija."),
      ("B", "estimular sus expresiones artísticas y sus habilidades científicas y tecnológicas, respetando sus inclinaciones.",
       "Es correcta. El numeral 12 obliga a la familia a respetar las manifestaciones e inclinaciones culturales de los hijos y a estimular sus expresiones artísticas y sus habilidades científicas y tecnológicas, como las que Valentina ha mostrado en programación."),
      ("C", "brindarle las condiciones necesarias para la recreación y la participación en actividades deportivas.",
       "Es incorrecta. El numeral 13 trata de la recreación y de las actividades deportivas y culturales de su interés. El club de robótica no es una actividad deportiva; lo que está en juego son las habilidades científicas y tecnológicas de la estudiante.")],
     "B",
     "El numeral 12 del artículo 39 de la Ley 1098 de 2006 establece como obligación de la familia respetar las manifestaciones e inclinaciones culturales de los niños, niñas y adolescentes y estimular sus expresiones artísticas y sus habilidades científicas y tecnológicas. Valentina tiene habilidades en programación y circuitos, y el padre le niega la oportunidad de desarrollarlas con un argumento basado en un estereotipo de género. La docente puede apoyarse en esta obligación para dialogar con él con respeto, mostrándole el talento de su hija. En la CNSC, la docente de Tecnología orienta a las familias con la norma y con argumentos pedagógicos, sin imponerse ni desentenderse de la situación.",
     U39, "Ley 1098, art. 39, num. 12: la familia estimula las habilidades científicas y tecnológicas de sus hijos.",
     [(L1098, T39_12, U39)])

# ---------------- DIS (Guía 30) ----------------
U_SP89 = "Guía 30 MEN (2008), Octavo a Noveno, Solución de problemas con tecnología"
U_NE67 = "Guía 30 MEN (2008), Sexto a Séptimo, Naturaleza y evolución de la tecnología"
U_G30C = "Guía 30 MEN (2008), Conceptos básicos: tecnología, innovación, invención y descubrimiento"
T_FALLAS89 = "Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones."
T_SIST67 = "Explico con ejemplos el concepto de sistema e indico sus componentes y relaciones de causa efecto."
T_INNOV67 = "Identifico innovaciones e inventos trascendentales para la sociedad; los ubico y explico en su contexto histórico."
T_INV = "La invención corresponde a un nuevo producto, sistema o proceso inexistente hasta el momento."
T_INN = "La innovación implica introducir cambios para mejorar artefactos, procesos y sistemas existentes e incide de manera significativa en el desarrollo de productos y servicios."
T_DESC = "El descubrimiento es un hallazgo de un fenómeno que estaba oculto o era desconocido, como la gravedad, la penicilina, el carbono catorce o un nuevo planeta."

caso("C517", "La alarma que no suena",
     "En 9.° de una institución de Yopal, cada grupo armó una alarma sencilla para la puerta de la sala de informática con una pila, un interruptor magnético, cables y un zumbador. En uno de los grupos la alarma no suena. La docente quiere aprovechar la situación para que el grupo desarrolle el desempeño de la Guía 30 para 8.° y 9.° relacionado con la detección de fallas.")
item("caso", "Q643", "C517", "DIS-FALLAS", 2, "Detección de fallas por prueba y descarte (8.° y 9.°)",
     "La actividad más coherente con ese desempeño es pedir al grupo que",
     [("A", "pruebe uno a uno la pila, el interruptor, los cables y el zumbador, descarte lo que funciona y proponga una solución.",
       "Es correcta. Corresponde al desempeño de la Guía 30 para 8.° y 9.°: detectar fallas en sistemas tecnológicos sencillos mediante un proceso de prueba y descarte y proponer soluciones. El grupo revisa cada componente y elimina posibilidades hasta encontrar la falla."),
      ("B", "observe cómo la docente encuentra la falla en la alarma y luego copie en el cuaderno el procedimiento que ella siguió.",
       "Es incorrecta. La demostración de la docente puede servir como modelo en un primer momento, pero en esta actividad los estudiantes no detectan la falla por sí mismos. El desempeño pide que ellos hagan la prueba y el descarte y propongan la solución."),
      ("C", "reemplace al tiempo la pila, el interruptor, los cables y el zumbador por piezas nuevas y verifique si la alarma suena.",
       "Es incorrecta. Cambiar todas las piezas al mismo tiempo puede hacer que la alarma funcione, pero el grupo nunca sabrá cuál era la falla. Es lo contrario de un proceso de prueba y descarte, que revisa un componente a la vez.")],
     "A",
     "La Guía 30 incluye para 8.° y 9.°, en el componente de solución de problemas con tecnología, el desempeño «Detecto fallas en sistemas tecnológicos sencillos (mediante un proceso de prueba y descarte) y propongo soluciones». La alarma es un sistema sencillo con pocos componentes, ideal para probar uno a uno, descartar los que funcionan y llegar a la causa de la falla. La opción C es una respuesta práctica frecuente fuera del aula, pero no enseña a diagnosticar. La opción B deja a los estudiantes como observadores. En la CNSC, en las preguntas de didáctica del área, la respuesta correcta pone al estudiante a realizar el proceso que describe el desempeño.",
     U_SP89, "Fallas (8.° y 9.°): prueba y descarte, un componente a la vez, y propuesta de solución.",
     [(G30, T_FALLAS89, U_SP89)])

caso("C518", "La bicicleta de la vereda",
     "Muchos estudiantes de una sede rural de Yopal llegan a clase en bicicleta. La docente de Tecnología de 7.° aprovecha esa realidad para trabajar el desempeño de la Guía 30 «Explico con ejemplos el concepto de sistema e indico sus componentes y relaciones de causa efecto». Al final de la unidad, cada grupo entrega un producto sobre la bicicleta, y la docente debe decidir cuál evidencia mejor ese desempeño.")
item("caso", "Q644", "C518", "DIS-SIST", 3, "Concepto de sistema: componentes y relaciones de causa efecto",
     "El producto que mejor evidencia el desempeño es",
     [("A", "un listado de las partes de la bicicleta (pedales, cadena, piñones, frenos), con el nombre y el material de cada una.",
       "Es incorrecta. Es un producto atractivo porque indica los componentes, que es una parte del desempeño, pero no explica cómo se relacionan entre sí. Sin las relaciones de causa efecto no se evidencia la comprensión de la bicicleta como sistema."),
      ("B", "un esquema de la transmisión que señala pedales, cadena y piñones, y explica cómo al pedalear gira la rueda trasera.",
       "Es correcta. El esquema indica los componentes de la transmisión y explica la relación de causa efecto entre ellos: el pedaleo mueve el piñón, la cadena transmite el movimiento y gira la rueda. Cumple las dos partes del desempeño."),
      ("C", "un cartel con la historia de la bicicleta, desde los primeros modelos de madera hasta las bicicletas eléctricas.",
       "Es incorrecta. Un recorrido histórico es valioso en el componente de naturaleza y evolución de la tecnología, pero corresponde a otro desempeño. No explica el concepto de sistema ni las relaciones de causa efecto entre los componentes.")],
     "B",
     "La Guía 30 incluye para 6.° y 7.° el desempeño «Explico con ejemplos el concepto de sistema e indico sus componentes y relaciones de causa efecto». Tiene dos partes: nombrar los componentes y explicar cómo uno produce un efecto en otro. El listado de la opción A cumple solo la primera parte y por eso es el distractor más cercano; un sistema no es una suma de piezas, sino un conjunto de elementos relacionados. El cartel histórico trabaja otro desempeño del mismo componente. El esquema de la transmisión muestra que el pedaleo hace girar el piñón, la cadena transmite el movimiento y la rueda avanza. En la CNSC, revise si la evidencia cubre todas las partes del desempeño.",
     U_NE67, "Sistema: componentes más relaciones de causa efecto; una lista de partes no basta.",
     [(G30, T_SIST67, U_NE67)])

caso("C519", "Del primer teléfono al celular",
     "En 7.° de una institución de Yopal, la docente de Tecnología pide construir una línea de tiempo del teléfono y clasificar cada avance según los conceptos de la Guía 30. Un estudiante presenta tres tarjetas: «el primer teléfono: invención», «los teléfonos celulares con pantalla táctil: innovación» y «las aplicaciones de mensajería para celular: descubrimiento».")
item("caso", "Q645", "C519", "DIS-INNOV", 3, "Diferenciar invención, innovación y descubrimiento en el contexto histórico",
     "Según los conceptos de la Guía 30, la clasificación del estudiante",
     [("A", "es correcta, porque cada tarjeta muestra un tipo distinto de avance tecnológico en la historia del teléfono.",
       "Es incorrecta. Las dos primeras tarjetas están bien clasificadas, pero la tercera no. Que las tarjetas muestren tipos distintos no garantiza que cada uno esté bien asignado: una aplicación no es el hallazgo de un fenómeno oculto o desconocido."),
      ("B", "falla en la tercera tarjeta, porque una aplicación no es el hallazgo de un fenómeno oculto, como el descubrimiento.",
       "Es correcta. Para la Guía 30, el descubrimiento es el hallazgo de un fenómeno que estaba oculto o era desconocido, como la gravedad o la penicilina. Una aplicación de mensajería es un producto creado por personas que mejora la comunicación, no un fenómeno hallado."),
      ("C", "falla en la segunda tarjeta, porque el celular con pantalla táctil es un producto nuevo y por eso es una invención.",
       "Es incorrecta. La Guía 30 pone los nuevos teléfonos como ejemplo de innovación: introducen cambios para mejorar artefactos y sistemas existentes. La invención es un producto inexistente hasta el momento, como el primer teléfono.")],
     "B",
     "La Guía 30 diferencia tres conceptos. La invención corresponde a un nuevo producto, sistema o proceso inexistente hasta el momento, como el primer teléfono. La innovación implica introducir cambios para mejorar artefactos, procesos y sistemas existentes, y la guía pone como ejemplo los nuevos teléfonos. El descubrimiento es el hallazgo de un fenómeno que estaba oculto o era desconocido, como la gravedad o la penicilina. Por eso las dos primeras tarjetas son correctas y la tercera falla: una aplicación es un producto tecnológico, no un fenómeno de la naturaleza. La opción C es atractiva porque un celular moderno parece algo nuevo. En la CNSC, aplique las definiciones de la Guía 30 tal como están escritas.",
     U_G30C, "Invención = producto inexistente; innovación = mejora de lo existente; descubrimiento = hallazgo de un fenómeno oculto.",
     [(G30, T_DESC, U_G30C), (G30, T_INV, U_G30C), (G30, T_INN, U_G30C), (G30, "El mejoramiento de la bombilla, los nuevos teléfonos o las aplicaciones diversas del láser son ejemplos de innovaciones.", U_G30C), (G30, T_INNOV67, U_NE67)])

# ---------------- PSI ----------------
T_PSI = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."

caso("C520", "El énfasis ambiental",
     "El PEI de una institución oficial de Yopal tiene un énfasis ambiental, construido con la comunidad por el deterioro de los humedales del municipio. Este año, el consejo académico pide a cada área vincular uno de sus proyectos a ese énfasis. La docente de Tecnología ya tenía planeado con 10.° un proyecto de creación de videojuegos sencillos.")
item("caso", "Q646", "C520", "PSI-COMP", 2, "Compromiso social e institucional: articular el área con el PEI",
     "La actuación de la docente que mejor demuestra compromiso social e institucional es",
     [("A", "mantener el proyecto de videojuegos tal como lo planeó, porque la autonomía del docente le permite definir sus temas.",
       "Es incorrecta. La autonomía para escoger estrategias es real, pero se ejerce dentro del PEI y de las decisiones del consejo académico. Ignorar el énfasis institucional muestra poca identificación con la misión de la institución y con su comunidad."),
      ("B", "aceptar el énfasis ambiental solo si el consejo académico le asigna horas adicionales para trabajar el proyecto.",
       "Es incorrecta. Pedir condiciones de trabajo es legítimo en otros contextos, pero condicionar la articulación con el PEI a recibir más horas muestra un compromiso limitado. El ajuste que se pide puede hacerse dentro del proyecto ya planeado."),
      ("C", "ajustar el proyecto para que los estudiantes creen videojuegos sobre el cuidado de los humedales del municipio.",
       "Es correcta. La docente conserva el propósito de su área, la creación de videojuegos, y lo pone al servicio del énfasis ambiental del PEI y de un problema real de la comunidad. Así demuestra compromiso con la institución y con su entorno social.")],
     "C",
     "La Resolución 3842 de 2022 incluye el compromiso social e institucional entre las competencias comportamentales del docente, junto con el liderazgo, la comunicación, el trabajo en equipo, la negociación, la iniciativa y la orientación al logro. Esta competencia se demuestra cuando el docente se identifica con la misión de la institución, expresada en su PEI, y orienta su trabajo hacia las necesidades de la comunidad. En el caso, la docente no tiene que renunciar a su proyecto: lo articula con el énfasis ambiental y con el problema de los humedales. La opción A invoca la autonomía y la B pone condiciones. En la CNSC, la respuesta correcta suele integrar el área con el PEI sin perder su propósito.",
     "Res. 3842 de 2022 (competencia comportamental: compromiso social e institucional).", "Compromiso institucional: articular el proyecto del área con el PEI y las necesidades de la comunidad.",
     [(R3842, T_PSI, "Resolución 3842 de 2022, competencias comportamentales"),
      (R3842, "Vincular en el proceso de enseñanza las dinámicas propias del contexto y territorio del establecimiento educativo.", "Resolución 3842 de 2022, 2.1.3 Funciones del docente de aula, num. 20")])

lote = {"id": "2026-12-12", "fecha": "2026-12-12", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-12.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
