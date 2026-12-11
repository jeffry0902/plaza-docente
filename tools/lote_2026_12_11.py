"""Lote 2026-12-11 (lecturas L151, L152, L153, L154; ficha F54 sobre L153; DIS-CTS, DIS-SIST, DIS-COMP; PSI-INIC; CB-ETICA)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"; R3842 = "resolucion_3842_2022_ocr"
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


# ---------------- L151 · Ley 115 de 1994, arts. 32 a 37 ----------------
U32 = "Ley 115 de 1994, art. 32"; U33 = "Ley 115 de 1994, art. 33"; U36 = "Ley 115 de 1994, art. 36"
T32a = "La educación media técnica prepara a los estudiantes para el desempeño laboral en uno de los sectores de la producción y de los servicios, y para la continuación en la educación superior."
T32b = "Las especialidades que ofrezcan los distintos establecimientos educativos, deben corresponder a las necesidades regionales."
T32c = "Para la creación de instituciones de educación media técnica o para la incorporación de otras y para la oferta de programas, se deberá tener una infraestructura adecuada, el personal docente especializado y establecer una coordinación con el Servicio Nacional de Aprendizaje, SENA u otras instituciones de capacitación laboral o del sector productivo."
T33c = "c) La formación adecuada a los objetivos de educación media académica, que permita al educando el ingreso a la educación superior."
T36 = "La educación no formal es la que se ofrece con el objeto de complementar, actualizar, suplir conocimientos y formar en aspectos académicos o laborales sin sujeción al sistema de niveles y grados establecidos en el artículo 11 de esta Ley."

caso("C485", "¿Qué especialidad ofrecer?",
     "Una institución oficial de una zona rural de Yopal va a abrir la media técnica. En el consejo directivo hay dos propuestas: el rector quiere la especialidad de turismo, porque un docente de la institución tiene experiencia en guianza; los representantes de los padres presentan un estudio que muestra que la región demanda técnicos agropecuarios para la ganadería y los cultivos de arroz. El consejo pregunta qué criterio fija la Ley 115 para escoger la especialidad.")
item("caso", "Q611", "C485", "NOR-SERV", 2, "Criterio legal para definir la especialidad de la media técnica",
     "Según el artículo 32 de la Ley 115 de 1994, el criterio para escoger la especialidad es",
     [("A", "el perfil de los docentes de planta, porque la ley exige contar con personal docente especializado en la oferta.",
       "Es incorrecta. Es una verdad a medias: el parágrafo del artículo 32 exige personal docente especializado para crear la media técnica u ofrecer programas, pero eso es una condición para la oferta, no el criterio con el que se escoge la especialidad."),
      ("B", "las necesidades regionales, porque la ley dice que las especialidades ofrecidas deben corresponder a ellas.",
       "Es correcta. El artículo 32 dice que las especialidades que ofrezcan los distintos establecimientos educativos deben corresponder a las necesidades regionales. El estudio de los padres sobre la demanda de técnicos agropecuarios responde a ese criterio."),
      ("C", "la vocación de los estudiantes de 9.°, porque la ley ordena consultarla antes de definir la oferta de media técnica.",
       "Es incorrecta. Consultar a los estudiantes puede ser una buena práctica institucional, pero el artículo 32 no la menciona como criterio. La regla que fija la ley es que las especialidades correspondan a las necesidades regionales.")],
     "B",
     "El artículo 32 de la Ley 115 de 1994 dice que la educación media técnica prepara para el desempeño laboral en uno de los sectores de la producción y de los servicios, y que las especialidades que ofrezcan los establecimientos deben corresponder a las necesidades regionales. En el caso, el estudio de los padres muestra la demanda de técnicos agropecuarios en la región, y eso es lo que la ley toma como criterio. La experiencia de un docente o el gusto del rector no deciden la especialidad. El parágrafo exige además infraestructura, docentes especializados y coordinación con el SENA, pero esas son condiciones para ofrecerla. En la CNSC, distinga el criterio de una decisión de los requisitos para ejecutarla.",
     U32, "Media técnica: la especialidad debe corresponder a las necesidades regionales.",
     [(L115, T32b, U32), (L115, T32a, U32)])

caso("C486", "La media técnica en informática",
     "Una institución oficial de Yopal quiere incorporar la media técnica con especialidad en informática. Ya tiene un estudio que demuestra que la región necesita técnicos en sistemas y cuenta con una ingeniera de sistemas de planta para la especialidad. Sin embargo, la sala tiene cinco computadores con más de diez años y no existe ningún acuerdo con el SENA ni con empresas del sector. La coordinadora afirma: «Con la necesidad regional y la docente especializada ya podemos ofrecer el programa».")
item("caso", "Q612", "C486", "NOR-SERV", 3, "Condiciones legales para ofrecer programas de media técnica",
     "Según el artículo 32 de la Ley 115 de 1994, la afirmación de la coordinadora es",
     [("A", "acertada, porque la especialidad responde a las necesidades regionales y se cuenta con personal docente especializado.",
       "Es incorrecta. Es la posición de la coordinadora. Cumple dos elementos, pero el parágrafo del artículo 32 también exige infraestructura adecuada y coordinación con el SENA u otras instituciones de capacitación laboral o del sector productivo."),
      ("B", "errada, porque además se requiere la autorización previa del Ministerio y un convenio firmado con una universidad.",
       "Es incorrecta. Acierta en que la afirmación es errada, pero inventa los requisitos. El parágrafo del artículo 32 no pide un convenio con una universidad; pide infraestructura adecuada, personal especializado y coordinación con el SENA u otras instituciones."),
      ("C", "errada, porque además se requiere infraestructura adecuada y coordinación con el SENA u otras instituciones.",
       "Es correcta. El parágrafo del artículo 32 dice que para la incorporación de instituciones y la oferta de programas se deberá tener una infraestructura adecuada, el personal docente especializado y establecer una coordinación con el SENA u otras instituciones de capacitación laboral o del sector productivo.")],
     "C",
     "El parágrafo del artículo 32 de la Ley 115 de 1994 dice que para la creación de instituciones de educación media técnica, para la incorporación de otras y para la oferta de programas se deberá tener una infraestructura adecuada, el personal docente especializado y establecer una coordinación con el SENA u otras instituciones de capacitación laboral o del sector productivo. El caso tiene dos condiciones cumplidas, la necesidad regional y la docente especializada, y dos que faltan: la sala con equipos obsoletos no es una infraestructura adecuada y no hay coordinación con el SENA ni con empresas. La opción B también dice que la coordinadora se equivoca, pero con requisitos que la ley no menciona. En la CNSC, revise cada elemento de la lista contra los datos del caso.",
     U32, "Ofrecer media técnica exige infraestructura adecuada, docentes especializados y coordinación con el SENA u otras instituciones.",
     [(L115, T32c, U32)])

caso("C487", "«Eso es solo para trabajar»",
     "En la reunión de padres de 9.° de una institución de Yopal se presenta la media técnica en informática. Un padre de familia se opone a que su hija la curse: «La media técnica es solo para salir a trabajar; si mi hija quiere entrar a la universidad, debe hacer la media académica». La docente de Tecnología debe responderle con base en la Ley 115.")
item("caso", "Q613", "C487", "NOR-SERV", 2, "Objetivos de la educación media técnica",
     "Según los artículos 32 y 33 de la Ley 115 de 1994, la docente debe responder que el padre",
     [("A", "acierta, porque la media técnica tiene como objetivos la capacitación inicial para el trabajo y la vinculación productiva.",
       "Es incorrecta. Menciona dos objetivos reales del artículo 33, pero omite el tercero. El literal c) incluye una formación que permita al educando el ingreso a la educación superior, y el artículo 32 menciona la continuación en la educación superior."),
      ("B", "acierta en parte, porque el ingreso a la educación superior queda abierto solo para quien cursa la media académica.",
       "Es incorrecta. La ley no cierra la educación superior a quienes cursan la media técnica. El artículo 32 dice que esta prepara para el desempeño laboral y para la continuación en la educación superior, y el artículo 33 lo repite en su literal c)."),
      ("C", "se equivoca, porque entre sus objetivos está una formación que permita al educando el ingreso a la educación superior.",
       "Es correcta. El literal c) del artículo 33 incluye entre los objetivos de la media técnica la formación adecuada a los objetivos de la media académica, que permita al educando el ingreso a la educación superior. El artículo 32 también lo dice en su definición.")],
     "C",
     "El artículo 32 de la Ley 115 de 1994 dice que la educación media técnica prepara a los estudiantes para el desempeño laboral en uno de los sectores de la producción y de los servicios, y para la continuación en la educación superior. El artículo 33 enumera sus objetivos específicos: la capacitación básica inicial para el trabajo, la preparación para vincularse al sector productivo y la formación adecuada a los objetivos de la media académica, que permita al educando el ingreso a la educación superior. El padre solo conoce los dos primeros. La opción A es atractiva porque nombra objetivos reales, pero deja por fuera el que decide el caso. En la CNSC, cuando una opción cita una lista incompleta, busque el elemento que falta.",
     U33, "Media técnica: prepara para el trabajo y también para continuar en la educación superior.",
     [(L115, T33c, U33), (L115, T32a, U32)])

caso("C488", "El curso de los sábados",
     "La docente de Tecnología de una institución de Yopal organiza con la junta de acción comunal un curso de hoja de cálculo para padres de familia que trabajan en el comercio. El curso dura ocho sábados, busca actualizar sus conocimientos para el trabajo y no corresponde a ningún grado ni nivel escolar. En la sala de profesores, un colega dice que es educación informal; otro, que hace parte de la media técnica de la institución.")
item("caso", "Q614", "C488", "NOR-SERV", 3, "Distinguir la educación no formal de la informal y de la media técnica",
     "Según la Ley 115 de 1994, el curso de los sábados corresponde a la",
     [("A", "educación informal, porque los padres adquieren conocimientos por fuera de los niveles y grados de la educación formal.",
       "Es incorrecta. Estar por fuera de los niveles y grados no basta para que sea informal. La educación informal es el conocimiento libre y espontáneamente adquirido; el curso, en cambio, se ofrece de manera organizada con el objeto de actualizar conocimientos laborales."),
      ("B", "educación media técnica, porque prepara a los padres para el desempeño laboral en el sector del comercio y los servicios.",
       "Es incorrecta. La media técnica es un nivel de la educación formal que prepara a los estudiantes para el trabajo y la educación superior. El curso no corresponde a ningún grado ni nivel y está dirigido a padres de familia, no a estudiantes de media."),
      ("C", "educación no formal, porque se ofrece para actualizar conocimientos laborales sin sujeción al sistema de niveles y grados.",
       "Es correcta. El artículo 36 define la educación no formal como la que se ofrece con el objeto de complementar, actualizar, suplir conocimientos y formar en aspectos académicos o laborales sin sujeción al sistema de niveles y grados del artículo 11.")],
     "C",
     "El artículo 36 de la Ley 115 de 1994 define la educación no formal como la que se ofrece con el objeto de complementar, actualizar, suplir conocimientos y formar en aspectos académicos o laborales sin sujeción al sistema de niveles y grados. El curso cumple las dos condiciones: se ofrece de manera organizada para actualizar conocimientos laborales y no corresponde a ningún grado ni nivel. No es informal, porque la ley reserva ese nombre al conocimiento libre y espontáneamente adquirido. Tampoco es media técnica, que es un nivel de la educación formal para estudiantes. En la CNSC, distinga los tres tipos así: formal, con niveles y grados; no formal, organizada pero sin grados; informal, espontánea y no estructurada.",
     U36, "No formal: se ofrece para complementar o actualizar conocimientos, sin sujeción a niveles y grados.",
     [(L115, T36, U36), (L115, T32a, U32)])

# ---------------- L152 · Ley 115 de 1994, arts. 38 a 45 ----------------
U38 = "Ley 115 de 1994, art. 38"; U41 = "Ley 115 de 1994, art. 41"; U43 = "Ley 115 de 1994, art. 43"
U44 = "Ley 115 de 1994, art. 44"; U45 = "Ley 115 de 1994, art. 45"
T38 = "En las instituciones de educación no formal se podrán ofrecer programas de formación laboral en artes y oficios, de formación académica y en materias conducentes a la validación de niveles y grados propios de la educación formal, definidos en la presente Ley."
T41 = "El Estado apoyará y fomentará la educación no formal, brindará oportunidades para ingresar a ella y ejercerá un permanente control para que se ofrezcan programas de calidad."
T43 = "Se considera educación informal todo conocimiento libre y espontáneamente adquirido, proveniente de personas, entidades, medios masivos de comunicación, medios impresos, tradiciones, costumbres, comportamientos sociales y otros no estructurados."
T44 = "El Gobierno Nacional fomentará la participación de los medios de comunicación e información en los procesos de educación permanente y de difusión de la cultura, de acuerdo con los principios y fines de la educación definidos en la presente Ley, sin perjuicio de la libertad de prensa y de la libertad de expresión e información."
T45 = "Créase el Sistema Nacional de Educación Masiva con el fin de satisfacer la demanda de educación continuada, de validación para la educación formal y de difusión artística y cultural."

caso("C489", "El técnico de los videos",
     "Un estudiante de 10.° de una institución de Yopal aprendió a reparar celulares viendo videos en internet y observando a su tío, que tiene un local de reparaciones. Nunca ha tomado un curso. En la clase de Tecnología pregunta: «Lo que aprendí así, ¿qué tipo de educación es según la Ley General de Educación?».")
item("caso", "Q615", "C489", "NOR-SERV", 2, "Reconocer la educación informal",
     "Según la Ley 115 de 1994, lo que aprendió el estudiante corresponde a la",
     [("A", "educación no formal, porque complementa sus conocimientos laborales sin sujeción al sistema de niveles y grados.",
       "Es incorrecta. Comparte con la educación no formal el no tener grados, pero la no formal es la que se ofrece con un objeto definido, por ejemplo en un curso o programa. El estudiante aprendió de forma libre, sin que nadie le ofreciera un programa."),
      ("B", "educación informal, porque es conocimiento libre y espontáneamente adquirido de personas y medios no estructurados.",
       "Es correcta. El artículo 43 considera educación informal todo conocimiento libre y espontáneamente adquirido, proveniente de personas, medios masivos de comunicación, tradiciones, comportamientos sociales y otros no estructurados, como los videos y la observación del tío."),
      ("C", "educación formal, porque se relaciona con los contenidos de Tecnología e Informática que el estudiante cursa en 10.°.",
       "Es incorrecta. Que el tema se relacione con un área del plan de estudios no convierte el aprendizaje en educación formal. La educación formal se imparte en establecimientos aprobados, con niveles y grados; el estudiante aprendió por fuera de ella.")],
     "B",
     "El artículo 43 de la Ley 115 de 1994 dice que se considera educación informal todo conocimiento libre y espontáneamente adquirido, proveniente de personas, entidades, medios masivos de comunicación, medios impresos, tradiciones, costumbres, comportamientos sociales y otros no estructurados. El estudiante aprendió de videos y de observar a su tío, sin curso ni programa: es un aprendizaje libre y espontáneo. La educación no formal, en cambio, se ofrece con el objeto de complementar o actualizar conocimientos, aunque no tenga grados. En el aula, la docente puede valorar ese saber previo y conectarlo con el área. En la CNSC, la palabra que decide si es informal es «espontáneamente»: nadie organizó ni ofreció ese aprendizaje.",
     U43, "Informal: conocimiento libre y espontáneamente adquirido de personas, medios y otras fuentes no estructuradas.",
     [(L115, T43, U43), (L115, T36, U36)])

caso("C490", "¿El instituto puede validar?",
     "Una madre de familia de Yopal que no terminó el bachillerato encuentra un instituto de educación no formal que ofrece un programa laboral de mantenimiento de computadores y, además, materias para validar grados de la básica y la media. Antes de matricularse le pregunta a la docente de Tecnología de su hijo si un instituto de ese tipo puede ofrecer materias para validar grados.")
item("caso", "Q616", "C490", "NOR-SERV", 2, "Oferta de las instituciones de educación no formal",
     "Según el artículo 38 de la Ley 115 de 1994, la docente debe responder que el instituto",
     [("A", "sí puede, porque la ley permite a estas instituciones ofrecer materias conducentes a la validación de niveles y grados.",
       "Es correcta. El artículo 38 dice que en las instituciones de educación no formal se podrán ofrecer programas de formación laboral en artes y oficios, de formación académica y en materias conducentes a la validación de niveles y grados propios de la educación formal."),
      ("B", "no puede, porque la validación de niveles y grados solo la ofrecen los establecimientos de la educación formal.",
       "Es incorrecta. Supone que la validación es exclusiva de la educación formal, pero el artículo 38 dice expresamente que las instituciones de educación no formal pueden ofrecer materias conducentes a la validación de niveles y grados de la educación formal."),
      ("C", "no puede, porque las instituciones de educación no formal solo ofrecen programas laborales en artes y oficios.",
       "Es incorrecta. Es una verdad a medias. El artículo 38 sí menciona la formación laboral en artes y oficios, pero también la formación académica y las materias conducentes a la validación de niveles y grados de la educación formal.")],
     "A",
     "El artículo 38 de la Ley 115 de 1994 dice que en las instituciones de educación no formal se podrán ofrecer programas de formación laboral en artes y oficios, de formación académica y en materias conducentes a la validación de niveles y grados propios de la educación formal. Agrega que, para la validación, el Gobierno Nacional expedirá la reglamentación respectiva. Por eso el instituto puede ofrecer tanto el programa de mantenimiento de computadores como las materias de validación. La opción C es atractiva porque menciona un tipo de oferta real, pero deja por fuera los otros dos. En la CNSC, cuando la norma enumera varias posibilidades, desconfíe de las opciones con «solo».",
     U38, "No formal: formación laboral, formación académica y materias para validar niveles y grados de la formal.",
     [(L115, T38, U38)])

caso("C491", "Una línea de tiempo de la radio educativa",
     "Un grupo de 11.° de una institución de Yopal prepara, en la clase de Tecnología, una línea de tiempo sobre la educación por radio y televisión en Colombia. Al llegar a 1994 encuentran que la Ley 115 creó el Sistema Nacional de Educación Masiva y deben escribir en la ficha para qué fue creado.")
item("caso", "Q617", "C491", "NOR-SERV", 1, "Fines del Sistema Nacional de Educación Masiva",
     "Según el artículo 45 de la Ley 115 de 1994, el Sistema Nacional de Educación Masiva se creó para",
     [("A", "reemplazar la educación formal en las zonas rurales por medio de la radiodifusión, la televisión y la telemática.",
       "Es incorrecta. El artículo 45 sí menciona la radiodifusión, la televisión y la telemática como medios, pero no dice que el Sistema reemplace la educación formal; uno de sus fines es atender la validación para la educación formal."),
      ("B", "regular la libertad de prensa de los medios masivos que participan en los procesos de educación permanente.",
       "Es incorrecta. Mezcla el artículo 44, que fomenta la participación de los medios sin perjuicio de la libertad de prensa, con el 45. Ninguno de los dos crea un sistema para regular la libertad de prensa."),
      ("C", "satisfacer la demanda de educación continuada, de validación para la educación formal y de difusión artística y cultural.",
       "Es correcta. El artículo 45 crea el Sistema Nacional de Educación Masiva con el fin de satisfacer la demanda de educación continuada, de validación para la educación formal y de difusión artística y cultural, mediante medios electrónicos de comunicación.")],
     "C",
     "El artículo 45 de la Ley 115 de 1994 crea el Sistema Nacional de Educación Masiva con el fin de satisfacer la demanda de educación continuada, de validación para la educación formal y de difusión artística y cultural. El programa se ejecuta con medios electrónicos de comunicación o transmisión de datos, como la radiodifusión, la televisión y la telemática. Los medios son el instrumento; los fines son los tres que nombra la ley. El Sistema no reemplaza la educación formal ni regula la libertad de prensa. Para el área de Tecnología, este artículo es un buen ejemplo de cómo la ley vincula los medios electrónicos con la educación. En la CNSC, separe los fines de una norma de los medios con que se cumplen.",
     U45, "Educación Masiva: educación continuada, validación para la educación formal y difusión artística y cultural.",
     [(L115, T45, U45)])

caso("C492", "¿Que el Gobierno apruebe los noticieros?",
     "En una clase de Tecnología y sociedad de 11.° en Yopal se discute el papel educativo de los medios de comunicación. Un estudiante lee el artículo 44 de la Ley 115 y propone: «Como la ley dice que los medios deben participar en la educación, el Gobierno debería revisar y aprobar antes los contenidos de los noticieros, para que solo transmitan lo que educa». La docente pide al grupo evaluar la propuesta con base en la ley.")
item("caso", "Q618", "C492", "NOR-SERV", 3, "Alcance del fomento estatal a la participación educativa de los medios",
     "Según el artículo 44 de la Ley 115 de 1994, la propuesta del estudiante es",
     [("A", "acertada, porque la ley ordena al Estado ejercer un permanente control para que se ofrezcan programas de calidad.",
       "Es incorrecta. Traslada al artículo 44 el control del artículo 41, que se refiere a la educación no formal. Para los medios de comunicación, el artículo 44 habla de fomentar su participación, sin perjuicio de la libertad de prensa y de expresión."),
      ("B", "errada, porque la ley ordena fomentar esa participación sin perjuicio de la libertad de prensa y de expresión.",
       "Es correcta. El artículo 44 dice que el Gobierno Nacional fomentará la participación de los medios en los procesos de educación permanente y de difusión de la cultura, sin perjuicio de la libertad de prensa y de la libertad de expresión e información."),
      ("C", "acertada, porque la ley obliga a los medios masivos a transmitir únicamente contenidos con fines educativos.",
       "Es incorrecta. El artículo 44 no impone esa obligación: habla de fomentar la participación de los medios y de adoptar mecanismos y estímulos para su adecuada utilización, siempre sin perjuicio de la libertad de prensa y de expresión.")],
     "B",
     "El artículo 44 de la Ley 115 de 1994 dice que el Gobierno Nacional fomentará la participación de los medios de comunicación e información en los procesos de educación permanente y de difusión de la cultura, sin perjuicio de la libertad de prensa y de la libertad de expresión e información. Fomentar y estimular no es revisar ni aprobar los contenidos antes de su emisión. La opción A es atractiva porque la misma ley sí ordena un permanente control de calidad, pero en el artículo 41 y sobre los programas de educación no formal. En la CNSC, fíjese en el verbo que usa la norma (fomentar, controlar, obligar) y en el sujeto al que se dirige cada artículo.",
     U44, "Medios de comunicación: el Gobierno fomenta su participación educativa sin perjuicio de la libertad de prensa y de expresión.",
     [(L115, T44, U44), (L115, T41, U41)])

# ---------------- Ficha F54 · Decreto 1278, arts. 30 a 32 (L153) ----------------
U30 = "Decreto 1278 de 2002, art. 30"; U31 = "Decreto 1278 de 2002, art. 31"; U32D = "Decreto 1278 de 2002, art. 32"
T30 = "La evaluación de los docentes y directivos docentes comprenderá al menos la preparación profesional, el compromiso y competencias, la aplicación al trabajo, y medirá de manera objetiva la responsabilidad profesional y funcional; la formación o perfeccionamiento alcanzado; la calidad de desempeño; la capacidad para alcanzar los logros, los estándares o los resultados de sus estudiantes, y los méritos excepcionales."
T32a = "Entiéndese por evaluación de desempeño la ponderación del grado de cumplimiento de las funciones y responsabilidades inherentes al cargo que desempeña el docente o directivo y al logro de los resultados."
T32b = "Será realizada al terminar cada año escolar a los docentes o directivos que hayan servido en el establecimiento por un término superior a tres (3) meses durante el respectivo año académico. El responsable es el rector o director de la institución y el superior jerárquico para el caso de los rectores o directores."

ficha = {
    "id": "F54", "familia": "NOR-ESTATUTO",
    "titulo": "Alcance y evaluación de desempeño (Decreto 1278, arts. 30 a 32)",
    "lectura": "El artículo 30 del Decreto 1278 de 2002 fija el alcance de la evaluación: comprenderá al menos la preparación profesional, el compromiso y competencias y la aplicación al trabajo, y medirá de manera objetiva la responsabilidad profesional y funcional, la formación alcanzada, la calidad de desempeño, la capacidad para alcanzar los logros o resultados de los estudiantes y los méritos excepcionales. El artículo 31 regula la evaluación del período de prueba (al menos cuatro meses en el cargo durante el año; 60 % o más es satisfactorio). El artículo 32 define la evaluación de desempeño como la ponderación del grado de cumplimiento de las funciones y responsabilidades del cargo y del logro de los resultados. Se realiza al terminar cada año escolar a quienes hayan servido en el establecimiento por un término superior a tres meses durante el año. El responsable es el rector o director, y el superior jerárquico en el caso de los rectores o directores.",
    "puntos": [
        "Alcance: preparación profesional, compromiso y competencias, aplicación al trabajo, resultados de los estudiantes y méritos excepcionales.",
        "Período de prueba: mínimo cuatro meses en el cargo durante el año; 60 % o más es satisfactorio.",
        "Desempeño: al terminar cada año escolar, a quien haya servido más de tres meses en el establecimiento.",
        "Responsable: el rector o director; para los rectores o directores, su superior jerárquico.",
    ],
    "citas": [
        {"doc": D1278, "texto": T32a, "ubicacion": U32D},
        {"doc": D1278, "texto": T32b, "ubicacion": U32D},
    ],
}

item("conocimiento", "K107", "F54", "NOR-ESTATUTO", 1, "Responsable de la evaluación de desempeño",
     "Según el artículo 32 del Decreto 1278 de 2002, el responsable de la evaluación anual de desempeño de un docente de aula es",
     [("A", "el rector o director de la institución en la que el docente ha prestado sus servicios durante el año.",
       "Es correcta. El artículo 32 dice que el responsable de la evaluación de desempeño es el rector o director de la institución, y el superior jerárquico para el caso de los rectores o directores. Para un docente de aula, evalúa su rector."),
      ("B", "el consejo directivo de la institución, con la participación de los padres de familia y los estudiantes.",
       "Es incorrecta. Confunde la responsabilidad con la participación. El artículo 29 dice que en la evaluación participan distintos actores, pero el artículo 32 asigna la responsabilidad al rector o director, no al consejo directivo."),
      ("C", "el superior jerárquico del rector en la secretaría de educación de la entidad territorial certificada.",
       "Es incorrecta. El artículo 32 menciona al superior jerárquico, pero como responsable de evaluar a los rectores o directores. Para los docentes de aula, el responsable es el rector o director de la institución.")],
     "A",
     "El artículo 32 del Decreto 1278 de 2002 define la evaluación de desempeño como la ponderación del grado de cumplimiento de las funciones y responsabilidades del cargo y del logro de los resultados. Dice que se realiza al terminar cada año escolar y que el responsable es el rector o director de la institución, y el superior jerárquico para el caso de los rectores o directores. Por eso a un docente de aula lo evalúa su rector. La opción B confunde quién es responsable con quiénes participan, porque el principio de participación del artículo 29 suma otros actores. En la CNSC, identifique primero a quién se evalúa (docente o directivo) para saber quién es el responsable.",
     U32D, "Evaluación de desempeño: responsable el rector o director; para los rectores, el superior jerárquico.",
     [(D1278, T32b, U32D)])

item("conocimiento", "K108", "F54", "NOR-ESTATUTO", 2, "Término mínimo de servicio para la evaluación de desempeño",
     "Una docente en propiedad llegó trasladada a una institución de Yopal y, al terminar el año escolar, lleva dos meses y medio sirviendo allí. Según el artículo 32 del Decreto 1278 de 2002, en ese establecimiento ella",
     [("A", "sí es evaluada, porque el término mínimo de servicio solo se exige a los docentes que están en período de prueba.",
       "Es incorrecta. Confunde la evaluación de desempeño con la de período de prueba. Es cierto que el artículo 31 fija un término para el período de prueba, pero el artículo 32 también fija uno para la evaluación de desempeño: más de tres meses."),
      ("B", "no es evaluada, porque no ha servido en el establecimiento por un término superior a tres meses durante el año.",
       "Es correcta. El artículo 32 dice que la evaluación de desempeño se realiza al terminar cada año escolar a los docentes o directivos que hayan servido en el establecimiento por un término superior a tres meses durante el respectivo año académico."),
      ("C", "sí es evaluada, porque el término de tres meses de servicio solo se exige a los directivos docentes del establecimiento.",
       "Es incorrecta. El artículo 32 no distingue entre docentes y directivos para el término de servicio: la evaluación se aplica a los docentes o directivos que hayan servido en el establecimiento por un término superior a tres meses.")],
     "B",
     "El artículo 32 del Decreto 1278 de 2002 dice que la evaluación de desempeño será realizada al terminar cada año escolar a los docentes o directivos que hayan servido en el establecimiento por un término superior a tres meses durante el respectivo año académico. La docente lleva dos meses y medio en la institución, así que no cumple ese término en ese establecimiento. No hay que confundir este término con el del período de prueba del artículo 31, que exige al menos cuatro meses en el cargo durante el año. En la CNSC, asocie cada evaluación con su término: período de prueba, no menos de cuatro meses; desempeño, más de tres meses en el establecimiento.",
     U32D, "Evaluación de desempeño: se aplica a quien haya servido más de tres meses en el establecimiento durante el año.",
     [(D1278, T32b, U32D), (D1278, "siempre y cuando hayan estado sirviendo el cargo por un período no menor a los cuatro (4) meses durante el respectivo año", U31)])

# ---------------- L154 · Resolución 3842 de 2022, títulos de otras áreas ----------------
U17 = "Resolución 3842 de 2022, num. 2.1.4.17"; U18 = "Resolución 3842 de 2022, num. 2.1.4.18"
U19 = "Resolución 3842 de 2022, num. 2.1.4.19"; U15 = "Resolución 3842 de 2022, num. 2.1.4.15"
U16 = "Resolución 3842 de 2022, num. 2.1.4.16"

caso("C493", "El teólogo y la convocatoria",
     "Un profesional en Teología que vive en Yopal revisa la Resolución 3842 de 2022 para decidir a qué cargo docente inscribirse. Un amigo le dice: «Con teología solo puedes ir a filosofía; en ética y valores la teología aparece únicamente como licenciatura, y tú no eres licenciado». Él quiere comprobarlo leyendo las listas de títulos profesionales de los numerales 2.1.4.17 y 2.1.4.19.")
item("caso", "Q619", "C493", "NOR-ESTATUTO", 3, "Verificar un título profesional en las listas de requisitos de varios cargos",
     "Según las listas de títulos profesionales de la Resolución 3842 de 2022, el profesional en Teología",
     [("A", "cumple solo para filosofía, porque en ética y valores la teología figura únicamente como licenciatura.",
       "Es incorrecta. Es la afirmación del amigo. En ética y valores la teología figura como licenciatura, pero también aparece en la lista de títulos profesionales del cargo, junto a Filosofía, Ciencias religiosas y Estudios religiosos."),
      ("B", "cumple para ética y valores y para filosofía, porque la teología figura entre los títulos profesionales de ambos.",
       "Es correcta. La lista de títulos profesionales del cargo de ética y valores humanos incluye Filosofía, Teología, Ciencias religiosas y Estudios religiosos, y la del cargo de filosofía incluye Filosofía, Teología y Estudios en Filosofía."),
      ("C", "cumple solo para ética y valores, porque en filosofía la teología figura únicamente como licenciatura.",
       "Es incorrecta. Invierte el error del amigo. En el cargo de filosofía la teología aparece como licenciatura, pero también en la lista de títulos profesionales, en el segundo lugar, después de Filosofía.")],
     "B",
     "La Resolución 3842 de 2022 fija para cada cargo docente una lista de licenciaturas y otra de títulos profesionales. En el cargo de educación ética y valores humanos, la lista de títulos profesionales es Filosofía, Teología, Ciencias religiosas y Estudios religiosos. En el cargo de filosofía, la lista es Filosofía, Teología y Estudios en Filosofía. En los dos cargos la teología aparece además como licenciatura, y eso es lo que confunde al amigo. Por eso el profesional en Teología cumple el requisito de título para ambos cargos. En la CNSC, cuando una opción dice que algo figura «únicamente» en una lista, revise la otra lista del mismo cargo antes de aceptarlo.",
     "Resolución 3842 de 2022, nums. 2.1.4.17 y 2.1.4.19", "Teología: figura como título profesional en ética y valores humanos y en filosofía.",
     [(R3842, "Filosofía. Teología. Ciencias religiosas. Estudios religiosos.", U17),
      (R3842, "1. Filosofía (solo, con otra opción o con énfasis). 2. Teología. 3. Estudios en Filosofía.", U19)])

caso("C494", "Medios audiovisuales y música",
     "Una profesional en Medios audiovisuales de Yopal, que produce los programas de la emisora comunitaria, quiere inscribirse al cargo de docente de educación artística – música. Una compañera le advierte: «Para ese cargo solo sirven los títulos en música; el tuyo es de comunicación». Ella decide revisar la lista de títulos profesionales del numeral 2.1.4.15 de la Resolución 3842 de 2022.")
item("caso", "Q620", "C494", "NOR-ESTATUTO", 2, "Requisito de título profesional para el cargo de educación artística – música",
     "Según la lista de títulos profesionales del cargo de educación artística – música de la Resolución 3842 de 2022, ella",
     [("A", "no cumple, porque la lista del cargo solo admite programas profesionales cuyo nombre incluye la música.",
       "Es incorrecta. Es la advertencia de la compañera. La lista de títulos profesionales del numeral 2.1.4.15 incluye programas como Bellas artes y Medios audiovisuales, cuyos nombres no incluyen la palabra música."),
      ("B", "cumple solo si también acredita una licenciatura en educación musical, porque su título es de comunicación.",
       "Es incorrecta. Inventa un requisito adicional. La resolución presenta las licenciaturas y los títulos profesionales como listas distintas; Medios audiovisuales figura en la de títulos profesionales, sin exigir además una licenciatura."),
      ("C", "cumple, porque Medios audiovisuales figura en la lista de títulos profesionales del cargo de artística – música.",
       "Es correcta. La lista de títulos profesionales del cargo de docente en educación artística – música incluye, entre otros, Interpretación musical, Dirección de banda, Música instrumental y Medios audiovisuales.")],
     "C",
     "El numeral 2.1.4.15 de la Resolución 3842 de 2022 fija los títulos para el cargo de docente en educación artística – música. Además de las licenciaturas, incluye una lista de títulos profesionales: Música, Bellas artes, Artes musicales, Estudios musicales, Formación musical, Interpretación musical, Dirección de banda, Música instrumental, Medios audiovisuales y Maestro de música. Por eso la profesional en Medios audiovisuales cumple el requisito de título, aunque su programa no lleve la palabra música. La compañera razona por el nombre del área, no por la lista. En la CNSC, los requisitos de título se verifican contra la lista literal del manual de funciones, no contra lo que parece lógico por el nombre del cargo.",
     U15, "Educación artística – música: Medios audiovisuales figura entre los títulos profesionales admitidos.",
     [(R3842, "Interpretación musical. Dirección de banda. Música instrumental. . Medios audiovisuales.", U15)])

caso("C495", "La lista de educación física",
     "En un taller de preparación para el concurso en Yopal, el tutor entrega a los aspirantes la lista de títulos profesionales del cargo de docente en educación física, recreación y deporte (numeral 2.1.4.16 de la Resolución 3842 de 2022). Luego les presenta tres títulos y les pide identificar cuál aparece literalmente en esa lista.")
item("caso", "Q621", "C495", "LC-LIT", 1, "Localizar un dato literal en una lista de requisitos",
     "De los tres títulos que presenta el tutor, el que aparece en la lista de títulos profesionales del cargo es",
     [("A", "Nutrición y dietética, que la resolución enumera entre los títulos profesionales del cargo de educación física.",
       "Es incorrecta. Aunque la nutrición se relaciona con la actividad física, el programa de Nutrición y dietética no aparece en la lista del numeral 2.1.4.16. Elegirlo es razonar por afinidad con el tema y no por lo que dice el texto."),
      ("B", "Fisioterapia, que la resolución enumera entre los títulos profesionales del cargo de educación física y deporte.",
       "Es incorrecta. La fisioterapia trabaja con el movimiento del cuerpo y por eso parece relacionada, pero no figura en la lista del numeral 2.1.4.16. Se trata de localizar un dato literal, no de deducirlo por cercanía con el área."),
      ("C", "Entrenamiento deportivo o administración deportiva, que la resolución enumera entre los títulos del cargo.",
       "Es correcta. La lista de títulos profesionales del cargo de educación física, recreación y deporte termina con «Entrenamiento deportivo o administración deportiva», después de Deportología y Educación Física.")],
     "C",
     "La pregunta evalúa la lectura literal: localizar un dato explícito en el texto. La lista de títulos profesionales del numeral 2.1.4.16 de la Resolución 3842 de 2022 incluye Actividad física y deporte, Ciencias del deporte, Cultura física y deporte, Deporte, Deportología, Educación Física y Entrenamiento deportivo o administración deportiva. Ni Nutrición y dietética ni Fisioterapia aparecen en ella, aunque ambas se relacionen con la salud y el movimiento. Los distractores apelan a la afinidad con el tema, que es un error típico de lectura. En la CNSC, cuando la pregunta pide lo que «aparece» en un texto, responda solo con lo que está escrito, no con lo que parece razonable.",
     U16, "Lectura literal: responder con lo que el texto dice, no con lo que parece afín al tema.",
     [(R3842, "6. Educación Física. 7. Entrenamiento deportivo o administración deportiva.", U16)])

caso("C496", "El paréntesis de la administración",
     "Un administrador público de Yopal quiere concursar al cargo de docente de ciencias económicas y políticas. En la lista de títulos profesionales del numeral 2.1.4.18 de la Resolución 3842 de 2022 encuentra la línea «Administración (de negocios, pública o financiera) (solo, con otra opción o con énfasis)». Un conocido le dice: «Esa línea se refiere a administración de negocios; lo demás son ejemplos de énfasis que tendrías que acreditar».")
item("caso", "Q622", "C496", "LC-LIT", 2, "Interpretar el sentido de un paréntesis en un texto normativo",
     "De acuerdo con el sentido del primer paréntesis de esa línea, el administrador público",
     [("A", "cumple, porque el paréntesis enumera tres variantes del programa y una de ellas es la administración pública.",
       "Es correcta. El primer paréntesis especifica las variantes del programa de Administración que se admiten: de negocios, pública o financiera. La conjunción «o» indica que cualquiera de las tres sirve, así que la administración pública está incluida."),
      ("B", "no cumple, porque el paréntesis solo admite la administración de negocios y las otras son énfasis adicionales.",
       "Es incorrecta. Es la lectura del conocido. El paréntesis pone las tres variantes en el mismo nivel, unidas por «o»; no dice que la pública o la financiera sean énfasis que se deban sumar a la administración de negocios."),
      ("C", "cumple solo si acredita un énfasis en economía, porque el segundo paréntesis exige que el título tenga un énfasis.",
       "Es incorrecta. Lee mal el segundo paréntesis. «Solo, con otra opción o con énfasis» indica que el título sirve solo o combinado; no exige un énfasis, y menos uno en economía, que el texto no menciona.")],
     "A",
     "La pregunta evalúa la comprensión literal de la estructura de un texto. En la línea «Administración (de negocios, pública o financiera) (solo, con otra opción o con énfasis)», el primer paréntesis enumera las variantes admitidas del programa, unidas por la conjunción «o»: de negocios, pública o financiera. El segundo paréntesis indica que el título sirve solo, con otra opción o con énfasis; no exige un énfasis. Por eso el administrador público cumple el requisito de título. El conocido lee las variantes como requisitos adicionales. En la CNSC, en las preguntas de lectura de listas normativas, fíjese en los conectores («o», «y», «y/o») y en qué palabra modifica cada paréntesis.",
     U18, "Lectura literal: «Administración (de negocios, pública o financiera)» admite cualquiera de las tres variantes.",
     [(R3842, "Administración (de negocios, pública o financiera) (solo, con otra opción o con énfasis).", U18)])

# ---------------- Casos DIS · Guía 30 ----------------
U_TS89 = "Guía 30 MEN (2008), Octavo a Noveno, Tecnología y sociedad, p. 23"
U_AU89 = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología, p. 22"
U_NE89 = "Guía 30 MEN (2008), Octavo a Noveno, Naturaleza y evolución de la tecnología, p. 22"
U_TS1011 = "Guía 30 MEN (2008), Décimo a Undécimo, Tecnología y sociedad, p. 25"
U_NE1011 = "Guía 30 MEN (2008), Décimo a Undécimo, Naturaleza y evolución de la tecnología, p. 24"
U_SP1011 = "Guía 30 MEN (2008), Décimo a Undécimo, Solución de problemas con tecnología, p. 25"
U_NE67 = "Guía 30 MEN (2008), Sexto a Séptimo, Naturaleza y evolución de la tecnología, p. 20"

caso("C497", "La planta diésel de la sede",
     "Una sede rural de Yopal se abastece de electricidad con una planta diésel. La docente de Tecnología de 9.° pide a los estudiantes investigar qué efectos tiene en el ambiente esa fuente de energía (ruido, humo, derrames de combustible) y compararla con ejemplos de otras fuentes que conocen en la región, como los paneles solares o la red eléctrica. Al final, cada grupo debe proponer una alternativa para la sede y sustentarla con los ejemplos.")
item("caso", "Q623", "C497", "DIS-CTS", 3, "Explicar el impacto ambiental de fuentes de energía y proponer alternativas",
     "De los siguientes desempeños de la Guía 30 para 8.° y 9.°, el que corresponde mejor a la actividad es",
     [("A", "«Utilizo responsable y eficientemente fuentes de energía y recursos naturales».",
       "Es incorrecta. Es un desempeño real de 8.° y 9.°, del componente de Apropiación y uso, y se relaciona con la energía. Pero describe el uso que el estudiante hace de la energía, no explicar con ejemplos el impacto ambiental de varias fuentes y proponer una alternativa."),
      ("B", "«Explico con ejemplos, el impacto que producen en el medio ambiente algunos tipos y fuentes de energía y propongo alternativas».",
       "Es correcta. La actividad tiene dos partes: explicar con ejemplos los efectos ambientales de la planta diésel y de otras fuentes, y proponer una alternativa para la sede. El desempeño de Tecnología y sociedad para 8.° y 9.° contiene exactamente esas dos acciones."),
      ("C", "«Analizo el costo ambiental de la sobreexplotación de los recursos naturales (agotamiento de las fuentes de agua potable y problema de las basuras)».",
       "Es incorrecta. Es un desempeño real del mismo componente y grupo de grados, y también trata de impactos ambientales. Pero se refiere a la sobreexplotación de recursos como el agua potable y a las basuras, no a los tipos y fuentes de energía.")],
     "B",
     "La Guía 30 incluye, para 8.° y 9.° en Tecnología y sociedad, el desempeño «Explico con ejemplos, el impacto que producen en el medio ambiente algunos tipos y fuentes de energía y propongo alternativas». La actividad cumple las dos condiciones: los estudiantes explican con ejemplos los efectos de la planta diésel y de otras fuentes, y proponen una alternativa para la sede. El desempeño sobre la sobreexplotación de los recursos naturales es del mismo componente, pero trata del agua y las basuras. El de usar responsablemente la energía pertenece a Apropiación y uso y describe una conducta, no un análisis. En la CNSC, identifique primero el objeto de la actividad (aquí, las fuentes de energía) y luego la acción que piden (explicar y proponer).",
     U_TS89, "Tecnología y sociedad (8.°-9.°): explicar con ejemplos el impacto ambiental de las fuentes de energía y proponer alternativas.",
     [(G30, "Explico con ejemplos, el impacto que producen en el medio ambiente algunos tipos y fuentes de energía y propongo alternativas.", U_TS89),
      (G30, "Analizo el costo ambiental de la sobreexplotación de los recursos naturales (agotamiento de las fuentes de agua potable y problema de las basuras).", U_TS89),
      (G30, "Utilizo responsable y eficientemente fuentes de energía y recursos naturales.", U_AU89)])

caso("C498", "El debate de las semillas",
     "En Casanare se cultiva mucho arroz. El docente de Tecnología de 11.° de una institución de Yopal organiza un debate sobre el uso de semillas obtenidas con biotecnología en los cultivos de la región: los estudiantes investigan argumentos a favor y en contra, entrevistan a un agrónomo y a un pequeño productor, y discuten los efectos que estos desarrollos tienen en la agricultura local.")
item("caso", "Q624", "C498", "DIS-CTS", 2, "Discutir el impacto de los desarrollos tecnológicos, incluida la biotecnología",
     "De los siguientes desempeños de la Guía 30 para 10.° y 11.° en Tecnología y sociedad, el que corresponde al debate es",
     [("A", "«Participo en discusiones relacionadas con las aplicaciones e innovaciones tecnológicas sobre la salud; tomo postura y argumento mis intervenciones».",
       "Es incorrecta. Es un desempeño real del mismo componente y grupo de grados, y también se desarrolla mediante discusiones. Pero su objeto son las aplicaciones tecnológicas sobre la salud, y el debate del caso trata de la biotecnología en la agricultura."),
      ("B", "«Evalúo los procesos productivos de diversos artefactos y sistemas tecnológicos, teniendo en cuenta sus efectos sobre el medio ambiente y las comunidades implicadas».",
       "Es incorrecta. Es un desempeño real del mismo componente y se acerca al caso por los efectos en las comunidades. Pero pide evaluar procesos productivos de artefactos y sistemas, mientras que el caso es un debate sobre el impacto de un desarrollo biotecnológico."),
      ("C", "«Discuto sobre el impacto de los desarrollos tecnológicos, incluida la biotecnología en la medicina, la agricultura y la industria».",
       "Es correcta. El caso es una discusión sobre el impacto de un desarrollo tecnológico, las semillas obtenidas con biotecnología, en la agricultura de la región. El desempeño nombra de manera expresa la biotecnología y la agricultura.")],
     "C",
     "La Guía 30 incluye, para 10.° y 11.° en Tecnología y sociedad, el desempeño «Discuto sobre el impacto de los desarrollos tecnológicos, incluida la biotecnología en la medicina, la agricultura y la industria». El debate sobre semillas obtenidas con biotecnología en los cultivos de arroz de Casanare es exactamente eso: una discusión sobre el impacto de un desarrollo biotecnológico en la agricultura. El desempeño de participar en discusiones sobre la salud usa la misma forma de trabajo, pero con otro objeto. El de evaluar procesos productivos es cercano, pero no es un debate sobre el impacto de un desarrollo. En la CNSC, cuando dos desempeños comparten el verbo, decida por el objeto que nombra cada uno.",
     U_TS1011, "Tecnología y sociedad (10.°-11.°): discutir el impacto de los desarrollos tecnológicos, incluida la biotecnología en la agricultura.",
     [(G30, "Discuto sobre el impacto de los desarrollos tecnológicos, incluida la biotecnología en la medicina, la agricultura y la industria.", U_TS1011),
      (G30, "Participo en discusiones relacionadas con las aplicaciones e innovaciones tecnológicas sobre la salud; tomo postura y argumento mis intervenciones.", U_TS1011)])

caso("C499", "El flotador del tanque",
     "En una institución de Yopal, la docente de Tecnología de 11.° lleva a clase el flotador de un tanque elevado. Pide a los estudiantes analizar cómo, al subir el nivel del agua, el flotador cierra la válvula de entrada y, al bajar, la abre; luego deben explicar por escrito el funcionamiento de ese control y su efecto sobre el llenado del tanque. En su planeación, la docente debe registrar el desempeño de la Guía 30 que corresponde a ese grado.")
item("caso", "Q625", "C499", "DIS-SIST", 3, "Ubicar el desempeño sobre la realimentación según el grupo de grados",
     "De los siguientes desempeños de la Guía 30, el que debe registrar la docente para 11.° es",
     [("A", "el que pide describir el rol de la realimentación en el funcionamiento automático de algunos sistemas tecnológicos.",
       "Es incorrecta. Es un desempeño real sobre la realimentación, pero corresponde al grupo de 6.° y 7.°. Para 11.°, la Guía 30 plantea un nivel mayor: analizar los sistemas de control basados en la realimentación y explicar su funcionamiento y efecto."),
      ("B", "el que pide identificar, entre los artefactos del entorno, aquellos que contienen sistemas de control con realimentación.",
       "Es incorrecta. Es un desempeño real, pero corresponde al grupo de 8.° y 9.° y se limita a identificar artefactos que tienen control con realimentación. La actividad va más allá: analiza el control del flotador y explica su funcionamiento y su efecto."),
      ("C", "el que pide analizar los sistemas de control basados en la realimentación y explicar su funcionamiento y efecto.",
       "Es correcta. Es el desempeño de 10.° y 11.° en Naturaleza y evolución de la tecnología. La actividad pide analizar el control del flotador y explicar su funcionamiento y su efecto sobre el llenado, que son las acciones exactas del desempeño.")],
     "C",
     "La Guía 30 trabaja la realimentación en tres grupos de grados, con complejidad creciente. En 6.° y 7.°, el estudiante describe el rol de la realimentación en el funcionamiento automático de algunos sistemas; en 8.° y 9.°, identifica artefactos que contienen sistemas de control con realimentación; en 10.° y 11.°, analiza los sistemas de control basados en la realimentación de artefactos y procesos, y explica su funcionamiento y efecto. El caso tiene dos condiciones: es un grupo de 11.° y la actividad pide analizar y explicar el funcionamiento y el efecto del flotador. Las tres opciones tratan el mismo concepto, así que decide el grado y el verbo. En la CNSC, ubique siempre el grupo de grados antes de elegir el desempeño.",
     U_NE1011, "Realimentación: describir (6.°-7.°), identificar artefactos (8.°-9.°), analizar y explicar funcionamiento y efecto (10.°-11.°).",
     [(G30, "Analizo los sistemas de control basados en la realimentación de artefactos y procesos, y explico su funcionamiento y efecto.", U_NE1011),
      (G30, "Identifico artefactos que contienen sistemas de control con realimentación.", U_NE89),
      (G30, "Describo el rol de la realimentación en el funcionamiento automático de algunos sistemas.", U_NE67)])

caso("C500", "Los biodigestores abandonados",
     "Hace unos años, un programa instaló biodigestores diseñados en otra región en varias fincas de Casanare. En algunas veredas siguen funcionando y producen gas para cocinar; en otras se abandonaron porque nadie supo mantenerlos o porque no había suficiente estiércol. El docente de Tecnología de 10.° pide a los estudiantes visitar ambos tipos de fincas y analizar por qué la misma tecnología funcionó en unas comunidades y en otras no.")
item("caso", "Q626", "C500", "DIS-COMP", 3, "Ubicar en el componente y el desempeño el análisis de la transferencia tecnológica",
     "De los siguientes desempeños de la Guía 30 para 10.° y 11.°, el que corresponde mejor a la actividad es",
     [("A", "«Identifico cuál es el problema o necesidad que originó el desarrollo de una tecnología, artefacto o sistema tecnológico».",
       "Es incorrecta. Es un desempeño real de 10.° y 11.°, en Solución de problemas con tecnología. Se refiere al origen de una tecnología, la necesidad que la hizo surgir; la actividad, en cambio, analiza por qué una tecnología traída de otra región funcionó en unas comunidades y en otras no."),
      ("B", "«Identifico y analizo ejemplos exitosos y no exitosos de la transferencia tecnológica en la solución de problemas y necesidades».",
       "Es correcta. Es el desempeño de 10.° y 11.° en Naturaleza y evolución de la tecnología. Los biodigestores diseñados en otra región y llevados a Casanare son un caso de transferencia tecnológica, y la actividad compara los ejemplos exitosos con los no exitosos."),
      ("C", "«Evalúo los procesos productivos de diversos artefactos y sistemas tecnológicos, teniendo en cuenta sus efectos sobre el medio ambiente y las comunidades implicadas».",
       "Es incorrecta. Es un desempeño real de 10.° y 11.°, en Tecnología y sociedad, y menciona a las comunidades. Pero pide evaluar procesos productivos y sus efectos; la actividad no evalúa cómo se producen los biodigestores, sino por qué su adopción tuvo éxito o fracasó.")],
     "B",
     "La Guía 30 incluye, para 10.° y 11.° en Naturaleza y evolución de la tecnología, el desempeño «Identifico y analizo ejemplos exitosos y no exitosos de la transferencia tecnológica en la solución de problemas y necesidades». El caso tiene dos rasgos que lo activan: los biodigestores se diseñaron en otra región y se llevaron a Casanare, es decir, hubo transferencia tecnológica, y los estudiantes comparan las fincas donde funcionaron con aquellas donde fracasaron. Los otros desempeños existen en el mismo grupo de grados, pero tratan del origen de una tecnología o de la evaluación de procesos productivos. En la CNSC, cuando un caso compara éxitos y fracasos de una misma tecnología en distintos contextos, piense en la transferencia tecnológica.",
     U_NE1011, "Naturaleza y evolución (10.°-11.°): analizar ejemplos exitosos y no exitosos de la transferencia tecnológica.",
     [(G30, "Identifico y analizo ejemplos exitosos y no exitosos de la transferencia tecnológica en la solución de problemas y necesidades.", U_NE1011),
      (G30, "Identifico cuál es el problema o necesidad que originó el desarrollo de una tecnología, artefacto o sistema tecnológico.", U_SP1011)])

# ---------------- PSI y CB ----------------
T_PSI = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."

caso("C501", "La sala vacía en las tardes",
     "La docente de Tecnología de una institución oficial de Yopal nota dos cosas: la sala de informática queda sin uso todas las tardes, y en las reuniones muchos padres de familia dicen que no saben usar el correo ni hacer trámites en línea. Nadie le ha asignado esa tarea y la secretaría de educación no ha anunciado ningún programa de alfabetización digital para adultos.")
item("caso", "Q627", "C501", "PSI-INIC", 3, "Iniciativa: anticiparse con propuestas dentro de los canales institucionales",
     "La actuación de la docente que mejor demuestra la competencia de iniciativa es",
     [("A", "esperar a que la secretaría de educación anuncie un programa de alfabetización digital y ofrecerse para apoyarlo en la sala.",
       "Es incorrecta. Mostrar disposición para apoyar es positivo, pero esperar a que otro anuncie el programa es lo contrario de la iniciativa. Sería adecuada si el programa ya existiera; en el caso nadie lo ha propuesto y la necesidad ya está identificada."),
      ("B", "presentar al rector una propuesta para abrir la sala en las tardes a los padres, con horario, responsables y monitores de 10.°.",
       "Es correcta. La docente se anticipa a una necesidad que identificó, sin que se lo pidan, y la convierte en una propuesta concreta y organizada que presenta por el canal institucional. Además involucra a los estudiantes como monitores, lo que le da sentido pedagógico."),
      ("C", "abrir la sala la semana siguiente para los padres, invitándolos por el grupo de mensajería, sin consultar a las directivas.",
       "Es incorrecta. Tiene la parte proactiva de la iniciativa, pero la ejecuta por fuera de los procesos institucionales: usar la sala en otro horario y recibir a personas externas requiere la autorización del rector. La iniciativa no reemplaza el debido proceso.")],
     "B",
     "La Resolución 3842 de 2022 incluye la iniciativa entre las competencias comportamentales del docente, junto al liderazgo, la comunicación, el trabajo en equipo, la negociación, el compromiso social e institucional y la orientación al logro. Demostrar iniciativa es anticiparse: identificar una necesidad y proponer una acción sin esperar a que la asignen. En el caso, la necesidad existe (padres sin habilidades digitales) y el recurso también (la sala libre en las tardes). La opción A espera que otro actúe. La opción C es proactiva, pero se salta la autorización de las directivas. En la CNSC, la respuesta correcta en competencias comportamentales suele combinar la acción propia con el respeto por los canales institucionales.",
     "Res. 3842 de 2022 (competencia comportamental: iniciativa).", "Iniciativa: anticiparse con una propuesta concreta y presentarla por el canal institucional.",
     [(R3842, T_PSI, "Resolución 3842 de 2022, competencias comportamentales")])

caso("C502", "La tableta de agradecimiento",
     "Un estudiante de 10.° de una institución oficial de Yopal tiene pendiente la actividad de recuperación de Tecnología, que la docente evaluará la próxima semana. El padre del estudiante, que tiene un almacén de tecnología, llega a la institución con una tableta nueva y le dice a la docente: «Es un regalo para usted, por toda la ayuda que le ha dado a mi hijo».")
item("caso", "Q628", "C502", "CB-ETICA", 2, "Ética profesional: imparcialidad en la evaluación",
     "La actuación de la docente más coherente con la ética profesional es",
     [("A", "aceptar la tableta y aclarar al padre que el regalo no influirá en la nota de la recuperación de su hijo.",
       "Es incorrecta. La aclaración no elimina el problema: aceptar un regalo de quien tiene una evaluación pendiente con ella compromete la imparcialidad, o al menos su apariencia, frente al estudiante, a sus compañeros y a la institución."),
      ("B", "aceptar la tableta para la sala de informática, de modo que el regalo beneficie a todos los estudiantes del grado.",
       "Es incorrecta. Destinarla a la sala parece un uso desinteresado, pero el regalo sigue llegando de un padre con una evaluación pendiente y dirigido a ella. Una donación a la institución tendría que hacerse por los canales formales y sin relación con una nota."),
      ("C", "agradecer y no recibir la tableta, explicando que la recuperación se evaluará con los mismos criterios para todos.",
       "Es correcta. La docente reconoce el gesto sin aceptar el regalo y protege la imparcialidad de la evaluación pendiente. Explicar que la recuperación se valorará con los mismos criterios para todos deja claro que la nota depende solo de los desempeños del estudiante.")],
     "C",
     "La ética profesional del docente exige que la evaluación dependa solo de los desempeños de los estudiantes, con los mismos criterios para todos. Un regalo de un padre cuyo hijo tiene una evaluación pendiente crea un conflicto de interés, aunque la intención sea de agradecimiento y aunque la docente esté segura de que no cambiará la nota. Por eso lo correcto es agradecer el gesto, no recibir el regalo y explicar con respeto cómo se evaluará la recuperación. La opción B es atractiva porque parece desinteresada, pero el regalo sigue ligado a una nota pendiente. En la CNSC, las opciones éticas correctas protegen la transparencia del proceso y tratan con respeto a la familia.",
     "Anexo Técnico 2026, numeral 2.1 (competencias blandas: ética).", "Ética: no aceptar regalos ligados a una evaluación pendiente; los criterios son iguales para todos.",
     [])

lote = {"id": "2026-12-11", "fecha": "2026-12-11", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-11.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
