"""Lote 2026-12-09 (lecturas L143, L144, L145, L146; ficha F52 sobre L143; DIS-CTS, DIS-COMP)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L115 = "ley_115_1994"; L1620 = "ley_1620_2013"; D1965 = "decreto_1965_2013"
R3842 = "resolucion_3842_2022_ocr"; G30 = "guia30_mineducacion_2008"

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


# ---------------- L143 · Ley 115 de 1994, arts. 27 a 31 ----------------
U27 = "Ley 115 de 1994, art. 27"; U28 = "Ley 115 de 1994, art. 28"; U30 = "Ley 115 de 1994, art. 30"; U31 = "Ley 115 de 1994, art. 31, par."

caso("C449", "Bachiller técnico y medicina",
     "Una estudiante de 11.° de una institución de Yopal con media técnica en sistemas le cuenta a la docente de Tecnología e Informática que quiere estudiar medicina. Un compañero docente le dice a la joven: «Con el título de la media técnica solo puedes entrar a carreras técnicas o tecnológicas; para medicina tendrías que haber cursado la media académica».")
item("caso", "Q575", "C449", "NOR-SERV", 2, "Carácter de la educación media y alcance del título de bachiller",
     "Según el artículo 28 de la Ley 115 de 1994, lo que debe aclararle la docente a la estudiante es que",
     [("A", "el título de bachiller la habilita para ingresar a la educación superior en cualquiera de sus niveles y carreras.",
       "Es correcta. El artículo 28 dice que la educación media tendrá el carácter de académica o técnica y que a su término se obtiene el título de bachiller que habilita al educando para ingresar a la educación superior en cualquiera de sus niveles y carreras."),
      ("B", "el título de la media técnica la habilita solo para los programas técnicos y tecnológicos de la educación superior.",
       "Es incorrecta. Es justamente el error del compañero. El artículo 28 no distingue según el carácter de la media: tanto la académica como la técnica terminan con el título de bachiller, que habilita para cualquier nivel y carrera."),
      ("C", "el título de la media técnica la habilita para medicina solo si antes valida los grados de la media académica.",
       "Es incorrecta. Inventa un requisito que la norma no trae. El artículo 28 no exige validar la media académica: el título de bachiller que se obtiene al terminar la media, sea académica o técnica, ya habilita para ingresar a cualquier carrera.")],
     "A",
     "El artículo 28 de la Ley 115 de 1994 dice que la educación media tendrá el carácter de académica o técnica y que a su término se obtiene el título de bachiller que habilita al educando para ingresar a la educación superior en cualquiera de sus niveles y carreras. La palabra clave es «cualquiera»: la ley no limita a la bachiller técnica a los programas técnicos o tecnológicos. Por eso la estudiante de la media técnica en sistemas puede aspirar a medicina, sin perjuicio de los requisitos propios de admisión de cada universidad. En la CNSC, cuando una opción restringe un derecho que la ley formula de manera amplia, verifique si la norma trae esa restricción.",
     U28, "Media académica o técnica: ambas terminan con el título de bachiller, que habilita para cualquier nivel y carrera de la educación superior.",
     [(L115, "A su término se obtiene el título de bachiller que habilita al educando para ingresar a la educación superior en cualquiera de sus niveles y carreras.", U28)])

caso("C450", "Más horas de informática, sin filosofía",
     "En una institución de Yopal con media académica, el consejo académico revisa el plan de estudios de 10.° y 11.°. Como muchos estudiantes quieren estudiar ingeniería de sistemas, la docente de Tecnología propone que puedan intensificar en informática. Un integrante del consejo va más allá: «Para darles esas horas, quitemos filosofía en 11.°; la ley dice que se puede intensificar según la vocación de los estudiantes».")
item("caso", "Q576", "C450", "NOR-SERV", 3, "Áreas obligatorias y fundamentales de la media académica e intensificación",
     "Según el artículo 31 de la Ley 115 de 1994 y su parágrafo, frente a las dos propuestas el consejo académico",
     [("A", "puede quitar filosofía en 11.°, porque el parágrafo permite organizar la programación según la vocación de los estudiantes.",
       "Es incorrecta. Es una verdad a medias. El parágrafo sí permite organizar la programación para que los estudiantes intensifiquen según su vocación, pero empieza recordando que todas las áreas de la media académica son obligatorias y fundamentales, entre ellas la filosofía."),
      ("B", "no puede quitar filosofía, pero sí organizar la programación para que los estudiantes intensifiquen según su vocación.",
       "Es correcta. El artículo 31 dice que en la media académica son obligatorias y fundamentales las áreas de la básica, además de las ciencias económicas, políticas y la filosofía. Su parágrafo permite organizar la programación para que los estudiantes intensifiquen según su vocación e intereses."),
      ("C", "no puede quitar filosofía ni organizar la intensificación, porque todas las áreas deben tener la misma intensidad horaria.",
       "Es incorrecta. Acierta en que no se puede eliminar la filosofía, pero niega lo que el parágrafo permite. La ley no exige igual intensidad para todas las áreas: ordena organizar la programación para que los estudiantes puedan intensificar según su vocación.")],
     "B",
     "El caso combina las dos partes del artículo 31 de la Ley 115 de 1994. La primera fija las áreas obligatorias y fundamentales de la media académica: las mismas de la básica en un nivel más avanzado, además de las ciencias económicas, políticas y la filosofía. La segunda, el parágrafo, dice que aunque todas son obligatorias y fundamentales, las instituciones organizarán la programación de tal manera que los estudiantes puedan intensificar según su vocación e intereses. Intensificar no es eliminar. Por eso la propuesta de la docente cabe, y la de quitar filosofía no. En la CNSC, cuando un parágrafo empieza con «aunque», la regla general sigue vigente.",
     U31, "Media académica: todas las áreas son obligatorias (incluida filosofía); se puede intensificar según la vocación, no eliminar áreas.",
     [(L115, "serán obligatorias y fundamentales las mismas áreas de la educación básica en un nivel más avanzado, además de las ciencias económicas, políticas y la filosofía.", "Ley 115 de 1994, art. 31"),
      (L115, "Aunque todas las áreas de la educación media académica son obligatorias y fundamentales, las instituciones educativas organizarán la programación de tal manera que los estudiantes puedan intensificar", U31)])

# ---------------- Ficha F52 · Ley 115, arts. 27 a 31 (L143) ----------------
ficha = {
    "id": "F52", "familia": "NOR-SERV",
    "titulo": "La educación media (Ley 115, arts. 27 a 31)",
    "lectura": "Los artículos 27 a 31 de la Ley 115 de 1994 regulan la educación media. El artículo 27 dice que la media constituye la culminación, consolidación y avance en el logro de los niveles anteriores, que comprende dos grados, el décimo y el undécimo, y que tiene como fin la comprensión de las ideas y los valores universales y la preparación para el ingreso del educando a la educación superior y al trabajo. El artículo 28 le da el carácter de académica o técnica; a su término se obtiene el título de bachiller, que habilita para ingresar a la educación superior en cualquiera de sus niveles y carreras. Los artículos 29 y 30 describen la media académica: permite profundizar en un campo de las ciencias, las artes o las humanidades, y entre sus objetivos están la profundización en un campo del conocimiento, la incorporación de la investigación al proceso cognoscitivo y la vinculación a programas de desarrollo social y comunitario. El artículo 31 fija sus áreas obligatorias y permite intensificar según la vocación.",
    "puntos": [
        "La media comprende dos grados: décimo y undécimo.",
        "Su fin: comprender ideas y valores universales y preparar para la educación superior y el trabajo.",
        "Es académica o técnica; ambas terminan con el título de bachiller.",
        "Objetivo de la media académica: incorporar la investigación al proceso cognoscitivo, de laboratorio y de la realidad nacional.",
        "Áreas de la media académica: las de la básica, más ciencias económicas, políticas y filosofía.",
    ],
    "citas": [
        {"doc": L115, "texto": "La educación media constituye la culminación, consolidación y avance en el logro de los niveles anteriores y comprende dos grados, el décimo (10°) y el undécimo (11°).", "ubicacion": U27},
        {"doc": L115, "texto": "La incorporación de la investigación al proceso cognoscitivo, tanto de laboratorio como de la realidad nacional, en sus aspectos natural, económico, político y social;", "ubicacion": U30},
    ],
}

item("conocimiento", "K103", "F52", "NOR-SERV", 1, "Duración y finalidad de la educación media",
     "Según el artículo 27 de la Ley 115 de 1994, la educación media",
     [("A", "comprende tres grados, del noveno al undécimo, y prepara para la educación superior y el trabajo.",
       "Es incorrecta. Cambia la duración que fija la norma. El artículo 27 dice que la media comprende dos grados, el décimo y el undécimo; el noveno hace parte de la educación básica secundaria, no de la media."),
      ("B", "comprende dos grados, el décimo y el undécimo, y prepara solo para el ingreso a la educación superior.",
       "Es incorrecta. Acierta en los grados, pero recorta la finalidad. El artículo 27 dice que la media prepara para el ingreso del educando a la educación superior y al trabajo, no solo para la educación superior."),
      ("C", "comprende dos grados, el décimo y el undécimo, y prepara para la educación superior y el trabajo.",
       "Es correcta. El artículo 27 dice que la media comprende dos grados, el décimo y el undécimo, y que tiene como fin la comprensión de las ideas y los valores universales y la preparación para el ingreso a la educación superior y al trabajo.")],
     "C",
     "El artículo 27 de la Ley 115 de 1994 dice que la educación media constituye la culminación, consolidación y avance en el logro de los niveles anteriores y comprende dos grados, el décimo y el undécimo. Su fin es la comprensión de las ideas y los valores universales y la preparación para el ingreso del educando a la educación superior y al trabajo. Las opciones B y C coinciden en los grados; la diferencia está en la finalidad, que la ley formula con dos destinos: la educación superior y el trabajo. En la CNSC, las preguntas de dato suelen conservar casi toda la frase de la norma y cambiar o quitar un solo elemento.",
     U27, "Media: dos grados (10.° y 11.°); fin: ideas y valores universales y preparación para la educación superior y el trabajo.",
     [(L115, "La educación media constituye la culminación, consolidación y avance en el logro de los niveles anteriores y comprende dos grados, el décimo (10°) y el undécimo (11°).", U27),
      (L115, "Tiene como fin la comprensión de las ideas y los valores universales y la preparación para el ingreso del educando a la educación superior y al trabajo.", U27)])

item("conocimiento", "K104", "F52", "NOR-SERV", 2, "Objetivos específicos de la educación media académica",
     "De los siguientes, el que el artículo 30 de la Ley 115 de 1994 enuncia como objetivo específico de la educación media académica es",
     [("A", "la incorporación de la investigación al proceso cognoscitivo, tanto de laboratorio como de la realidad nacional.",
       "Es correcta. El literal c) del artículo 30 enuncia como objetivo específico de la media académica la incorporación de la investigación al proceso cognoscitivo, tanto de laboratorio como de la realidad nacional, en sus aspectos natural, económico, político y social."),
      ("B", "la obtención de un título técnico que permita al educando vincularse de inmediato al sector productivo.",
       "Es incorrecta. No figura entre los objetivos del artículo 30. Además, según el artículo 28, al terminar la media, académica o técnica, se obtiene el título de bachiller, no un título técnico; la vinculación al trabajo se relaciona con la media técnica."),
      ("C", "la enseñanza de la lectura, la escritura y las operaciones básicas que no se alcanzaron en la básica.",
       "Es incorrecta. Describe aprendizajes propios de los primeros grados de la básica, no de la media. El artículo 30 apunta a la profundización y a la investigación, y el artículo 27 presenta la media como culminación y avance de los niveles anteriores.")],
     "A",
     "El artículo 30 de la Ley 115 de 1994 enumera los objetivos específicos de la educación media académica. Entre ellos están la profundización en un campo del conocimiento o en una actividad específica según los intereses y capacidades del educando, la profundización en conocimientos avanzados de las ciencias naturales y, en el literal c), la incorporación de la investigación al proceso cognoscitivo, tanto de laboratorio como de la realidad nacional, en sus aspectos natural, económico, político y social. Ese objetivo encaja con proyectos de Tecnología en 10.° y 11.° que investigan problemas reales del entorno. En la CNSC, asocie la media académica con profundizar e investigar, no con nivelar ni con titular en un oficio.",
     U30, "Media académica: profundizar en un campo del conocimiento e incorporar la investigación al proceso cognoscitivo.",
     [(L115, "La incorporación de la investigación al proceso cognoscitivo, tanto de laboratorio como de la realidad nacional, en sus aspectos natural, económico, político y social;", U30)])

# ---------------- L144 · Ley 1620 de 2013, arts. 33 a 36 ----------------
U33 = "Ley 1620 de 2013, art. 33"; U34 = "Ley 1620 de 2013, art. 34"; U35 = "Ley 1620 de 2013, art. 35"; U36 = "Ley 1620 de 2013, art. 36"

caso("C451", "La ruta en el Facebook del colegio",
     "Durante la matrícula de enero, una institución oficial de Yopal entrega a las familias el formulario, la lista de útiles y el horario, pero ningún documento sobre la Ruta de Atención Integral para la Convivencia Escolar. En marzo, el colegio publica la ruta en su página de Facebook. Una madre reclama que debió recibirla al matricular a su hijo. El secretario responde: «La ley dice que la ruta se divulga por páginas web, y eso ya lo hicimos».")
item("caso", "Q577", "C451", "NOR-SIST", 3, "Divulgación de la Ruta de Atención Integral a las familias",
     "Según el artículo 34 de la Ley 1620 de 2013, el reclamo de la madre",
     [("A", "no tiene fundamento, porque la publicación de la ruta en la página del colegio cumple el deber de divulgación de la ley.",
       "Es incorrecta. Es el argumento del secretario y confunde dos deberes del artículo 34. La divulgación por páginas web oficiales corresponde al Gobierno Nacional; al establecimiento le corresponde entregar el contenido de la ruta a los padres al momento de matricular."),
      ("B", "tiene fundamento, pero la ruta solo cumple la ley si se entrega en medio impreso y con la firma de recibido de la familia.",
       "Es incorrecta. Acierta en que la madre tiene razón, pero agrega condiciones que la norma no trae. El artículo 34 admite la entrega en medio impreso o por vía electrónica y no exige una firma de recibido."),
      ("C", "tiene fundamento, porque la ruta debía entregarse a los padres al momento de la matrícula, en medio impreso o electrónico.",
       "Es correcta. El artículo 34 dice que el contenido de la Ruta de Atención Integral deberá ser entregado en medio impreso o por vía electrónica a los padres de familia al momento de matricular a sus hijos en cualquier establecimiento educativo del país.")],
     "C",
     "El artículo 34 de la Ley 1620 de 2013 trae dos deberes distintos. El primero es del Gobierno Nacional: divulgar permanentemente el contenido de la ley por programas institucionales de televisión y páginas web oficiales de las entidades públicas. El segundo es del momento de la matrícula: el contenido de la Ruta de Atención Integral deberá ser entregado en medio impreso o por vía electrónica a los padres de familia al matricular a sus hijos. La publicación en Facebook dos meses después no reemplaza esa entrega. La opción B acierta en el fondo, pero exige un medio y una firma que la ley no pide. En la CNSC, revise quién es el sujeto de cada deber y cuándo debe cumplirse.",
     U34, "Ruta de Atención Integral: se entrega a los padres al matricular, en medio impreso o por vía electrónica.",
     [(L1620, "el contenido a que hace referencia la Ruta de Atención Integral, deberá ser entregado en medio impreso o por vía electrónica a los padres de familia al momento de matricular a sus hijos en cualquier establecimiento educativo del país.", U34)])

caso("C452", "La cita para dentro de tres meses",
     "Un estudiante de 8.° fue víctima de violencia escolar reiterada, y el comité escolar de convivencia activó la ruta. La madre también está muy afectada. Cuando solicita atención en salud mental para ella y para su hijo, la EPS les asigna una cita para dentro de tres meses. La docente de Tecnología, que hace parte del comité, debe orientar a la madre sobre lo que dice la Ley 1620.")
item("caso", "Q578", "C452", "NOR-SIST", 2, "Atención en salud mental para afectados por violencia escolar",
     "Según el artículo 33 de la Ley 1620 de 2013, la atención en salud mental que solicitan la madre y su hijo",
     [("A", "es prioritaria para el niño, pero la madre debe tramitarla como cualquier otro usuario del sistema de salud.",
       "Es incorrecta. Restringe a quién cubre la prioridad. El artículo 33 dice que la atención en salud mental será prioritaria para los niños, niñas y adolescentes y también para las familias afectadas por la violencia escolar."),
      ("B", "es prioritaria para el niño y para su familia, con base en el Plan Obligatorio de Salud del sistema de salud.",
       "Es correcta. El artículo 33 dice que la atención en salud mental a los niños, niñas, adolescentes y las familias afectadas por la violencia escolar será prioritaria con base en el Plan Obligatorio de Salud, en el marco del Sistema General de Seguridad Social en Salud."),
      ("C", "le corresponde al orientador escolar del colegio, por lo que no debe solicitarse a la EPS del estudiante ni de la madre.",
       "Es incorrecta. Confunde la orientación escolar con la atención en salud. El orientador apoya la convivencia en el colegio, pero el artículo 33 ubica la atención en salud mental en el Sistema General de Seguridad Social en Salud, con carácter prioritario.")],
     "B",
     "El artículo 33 de la Ley 1620 de 2013 dice que la atención en salud mental a los niños, niñas, adolescentes y las familias afectadas por la violencia escolar o vulneración de derechos sexuales y reproductivos será prioritaria con base en el Plan Obligatorio de Salud, en el marco del Sistema General de Seguridad Social en Salud. La palabra clave es «prioritaria», y el alcance incluye a la familia, no solo al estudiante. Por eso la docente debe orientar a la madre para que pida a la EPS que la atención de ambos se dé con esa prioridad. La orientación escolar no reemplaza la atención en salud. En la CNSC, cada actor del sistema tiene su responsabilidad: el colegio activa la ruta y el sector salud atiende.",
     U33, "Salud mental: atención prioritaria para niños, niñas, adolescentes y sus familias afectadas por violencia escolar, en el sistema de salud.",
     [(L1620, "La atención en Salud Mental a los niños, niñas, adolescentes y las familias afectadas por la violencia escolar o vulneración de derechos sexuales y reproductivos será prioritaria con base en el Plan Obligatorio de Salud", U33)])

caso("C453", "Un año sin comité",
     "En una institución oficial de Yopal, el comité escolar de convivencia no se ha reunido en todo el año y la ruta de atención nunca se ha implementado, pese a que se han presentado varias situaciones de acoso. En la sala de profesores, un docente comenta: «Tranquilos, la Ley 1620 es solo orientadora; si no se cumple, lo peor que puede pasar es una amonestación pública en la cartelera de la Secretaría».")
item("caso", "Q579", "C453", "NOR-SIST", 3, "Consecuencias de omitir la implementación de la ruta",
     "Según los artículos 35 y 36 de la Ley 1620 de 2013, el comentario del docente es",
     [("A", "acertado, porque la amonestación pública es la sanción que la ley prevé para cualquier establecimiento que omita la ruta.",
       "Es incorrecta. La amonestación pública es una de las sanciones del artículo 36, que se dirige a las instituciones educativas de carácter privado. Para la conducta de los actores del sistema, el artículo 35 remite a los códigos penal, disciplinario y de infancia."),
      ("B", "errado, porque la omisión de los actores del sistema se sanciona según los códigos penal, disciplinario y de infancia.",
       "Es correcta. El artículo 35 dice que la omisión, incumplimiento o retraso en la implementación de la Ruta o en el funcionamiento de los niveles del Sistema se sancionan según el Código General y de Procedimiento Penal, el Código Único Disciplinario y el Código de la Infancia y la Adolescencia."),
      ("C", "errado, porque en ese caso la secretaría de educación debe cancelar la licencia de funcionamiento de la institución.",
       "Es incorrecta. La cancelación de la licencia de funcionamiento existe en el numeral 4 del artículo 36, pero es una de las sanciones a instituciones privadas, que se gradúan según los criterios del parágrafo 1. No es la consecuencia que la ley fija para los actores de una institución oficial.")],
     "B",
     "Las opciones B y C dicen que el docente se equivoca; la diferencia está en la razón. El artículo 35 de la Ley 1620 de 2013 dice que las conductas de los actores del sistema en relación con la omisión, incumplimiento o retraso en la implementación de la Ruta o en el funcionamiento de los niveles de la estructura del Sistema se sancionarán de acuerdo con el Código General y de Procedimiento Penal, el Código Único Disciplinario y el Código de la Infancia y la Adolescencia. El artículo 36 agrega sanciones administrativas para las instituciones privadas, como la amonestación pública o la cancelación de la licencia. En la CNSC, la Ley 1620 no es solo orientadora: su omisión tiene consecuencias disciplinarias.",
     U35, "Omitir o retrasar la ruta: se sanciona según el Código Penal, el Código Único Disciplinario y el Código de Infancia y Adolescencia.",
     [(L1620, "Las conductas de los actores del sistema en relación con la omisión, incumplimiento o retraso en la implementación de la Ruta o en el funcionamiento de los niveles de la estructura del Sistema se sancionarán de acuerdo con lo establecido en el Código General y de Procedimiento Penal, el Código Único Disciplinario y el Código de la Infancia y la Adolescencia.", U35),
      (L1620, "Las entidades territoriales certificadas podrán imponer, a las instituciones educativas de carácter privado que incurran en cualquiera de las conductas de que trata el artículo anterior, alguna de las siguientes sanciones:", U36)])

caso("C454", "¿Quién paga el aviso?",
     "La Secretaría de Educación de Yopal comprueba que un colegio privado no ha puesto en funcionamiento su comité escolar de convivencia ni ha implementado la ruta. Después del procedimiento, le impone una amonestación pública con indicación de los motivos, mediante un anuncio en un periódico de alta circulación en la localidad. El representante legal del colegio afirma que el costo del anuncio debe pagarlo la Secretaría, porque fue ella quien impuso la sanción.")
item("caso", "Q580", "C454", "NOR-SIST", 2, "Sanciones a instituciones educativas privadas y sus costos",
     "Según el artículo 36 de la Ley 1620 de 2013, el costo del anuncio en el periódico debe asumirlo",
     [("A", "el establecimiento educativo sancionado, porque así lo dispone la ley para las amonestaciones públicas.",
       "Es correcta. El parágrafo 2 del artículo 36 dice que los costos en que incurran las entidades territoriales certificadas por la aplicación de las sanciones de los numerales 1 y 2, que son las amonestaciones públicas, deberán ser asumidos por los respectivos establecimientos."),
      ("B", "la secretaría de educación, porque los costos de una sanción corren por cuenta de la entidad que la impone.",
       "Es incorrecta. Es el argumento del representante legal, y la ley dice lo contrario. Según el parágrafo 2 del artículo 36, los costos de las amonestaciones públicas de los numerales 1 y 2 los asumen los establecimientos educativos sancionados."),
      ("C", "la asociación de padres de familia, porque el anuncio informa a la comunidad educativa sobre la sanción.",
       "Es incorrecta. La norma no traslada los costos a las familias ni a sus asociaciones. El parágrafo 2 del artículo 36 se los asigna al establecimiento educativo que recibió la sanción de amonestación pública.")],
     "A",
     "El artículo 36 de la Ley 1620 de 2013 permite a las entidades territoriales certificadas imponer a las instituciones privadas que omitan la ruta alguna de estas sanciones: amonestación pública en lugar visible, amonestación pública con indicación de los motivos en un periódico de alta circulación, clasificación en el régimen controlado para efectos de la matrícula y cancelación de la licencia de funcionamiento. El parágrafo 2 resuelve el caso: los costos en que incurran las entidades territoriales por aplicar las sanciones de los numerales 1 y 2 deberán ser asumidos por los respectivos establecimientos educativos. En la CNSC, lea los parágrafos: suelen contener la regla que decide el caso.",
     "Ley 1620 de 2013, art. 36, par. 2", "Amonestaciones públicas a colegios privados (num. 1 y 2): los costos los asume el establecimiento sancionado.",
     [(L1620, "Los costos en los que incurran las entidades territoriales certificadas en educación por la aplicación de las sanciones contenidos en los numerales 1 y 2 deberán ser asumidos por los respectivos establecimientos educativos.", "Ley 1620 de 2013, art. 36, par. 2"),
      (L1620, "Amonestación pública con indicación de los motivos que dieron origen a la sanción, a través de anuncio en periódico de alta circulación en la localidad", U36)])

# ---------------- L145 · Decreto 1965 de 2013, arts. 50 a 52 ----------------
U50 = "Decreto 1965 de 2013, art. 50"; U51 = "Decreto 1965 de 2013, art. 51"; U52 = "Decreto 1965 de 2013, art. 52"

caso("C455", "La aplicación que nadie conoció",
     "La docente de Tecnología de una institución de Yopal diseñó con sus estudiantes de 10.° una aplicación móvil para reportar de forma anónima situaciones de acoso y para difundir mensajes sobre derechos humanos, sexuales y reproductivos. La estrategia lleva dos años, tiene registros de uso y de resultados, y desarrolla competencias ciudadanas. Ella misma la envía a la Secretaría de Educación para el foro territorial, sin haberla presentado nunca al comité escolar de convivencia.")
item("caso", "Q581", "C455", "NOR-SIST", 2, "Criterios de selección de estrategias de convivencia para los foros",
     "Según el artículo 50 del Decreto 1965 de 2013, el criterio de selección que la estrategia NO cumple es",
     [("A", "involucrar acciones de promoción de la convivencia escolar y de prevención de las situaciones que la afectan.",
       "Es incorrecta. La estrategia sí cumple este criterio: el reporte anónimo de acoso y la difusión de mensajes sobre derechos son acciones de promoción y prevención. Es el numeral 2 del artículo 50, pero no es el que falta en el caso."),
      ("B", "contar con un proceso de sistematización que permita verificar su incidencia en el establecimiento.",
       "Es incorrecta. El caso dice que la estrategia tiene registros de uso y de resultados durante dos años, que es lo que pide el numeral 4 del artículo 50. Este criterio se cumple; el que falta tiene que ver con quién respalda la estrategia."),
      ("C", "contar con el apoyo y el reconocimiento del comité escolar de convivencia de la institución educativa.",
       "Es correcta. El numeral 1 del artículo 50 exige que la estrategia presentada cuente con el apoyo y reconocimiento del Comité de Convivencia Escolar. La docente nunca la presentó al comité, así que la estrategia no tiene ese respaldo institucional.")],
     "C",
     "El artículo 50 del Decreto 1965 de 2013 fija cuatro criterios para seleccionar las estrategias que participan en los foros educativos y que son reconocidas en el Foro Educativo Nacional: contar con el apoyo y reconocimiento del comité de convivencia escolar; involucrar acciones de promoción y prevención; evidenciar cómo desarrolla las competencias ciudadanas y el ejercicio de los derechos humanos, sexuales y reproductivos; y contar con un proceso de sistematización que permita verificar su incidencia positiva. La estrategia del caso cumple los tres últimos, pero la docente la envió sin pasar por el comité. En la CNSC, una buena iniciativa individual también debe seguir el cauce institucional: el comité es la instancia que la respalda.",
     U50, "Estrategias para los foros: apoyo del comité, promoción y prevención, competencias ciudadanas y sistematización.",
     [(D1965, "Que la estrategia presentada cuente con el apoyo y reconocimiento del Comité de Convivencia Escolar.", U50)])

caso("C456", "Muchas fotos, ningún dato",
     "El comité escolar de convivencia de una institución de Yopal apoya y reconoce la estrategia «Recreos en paz», que organiza juegos cooperativos, talleres sobre derechos humanos, sexuales y reproductivos, y asambleas en las que los estudiantes ejercen competencias ciudadanas. Para postularla al foro territorial, el equipo reúne un álbum con más de doscientas fotos de las actividades. La Secretaría le advierte que, tal como está, la estrategia no cumple uno de los criterios del Decreto 1965.")
item("caso", "Q582", "C456", "NOR-SIST", 3, "Sistematización de las estrategias de convivencia escolar",
     "Según el artículo 50 del Decreto 1965 de 2013, para cumplir el criterio que le falta, el equipo debe",
     [("A", "organizar un proceso de sistematización que permita verificar la incidencia positiva de la estrategia en el colegio.",
       "Es correcta. El numeral 4 del artículo 50 exige que la estrategia cuente con un proceso de sistematización que permita verificar su incidencia positiva en el establecimiento educativo. Un álbum de fotos muestra que hubo actividades, pero no permite verificar qué cambió en la convivencia."),
      ("B", "incluir más actividades de promoción de la convivencia escolar y de prevención de las situaciones que la afectan.",
       "Es incorrecta. La estrategia ya tiene juegos cooperativos, talleres y asambleas, de modo que cumple el numeral 2 del artículo 50. Agregar actividades no resuelve el criterio que falta, que no trata de cuántas acciones hay sino de cómo se verifican sus efectos."),
      ("C", "mostrar cómo la estrategia desarrolla las competencias ciudadanas y el ejercicio de los derechos humanos.",
       "Es incorrecta. Es un criterio real, el del numeral 3, pero el caso dice que las asambleas permiten a los estudiantes ejercer competencias ciudadanas y que hay talleres sobre derechos. Ese criterio ya se evidencia; lo que no existe es un registro que muestre la incidencia.")],
     "A",
     "El caso descarta tres criterios del artículo 50 del Decreto 1965 de 2013: la estrategia tiene el apoyo del comité (numeral 1), incluye acciones de promoción y prevención (numeral 2) y muestra el desarrollo de competencias ciudadanas y de derechos (numeral 3). Falta el numeral 4: que la estrategia presentada cuente con un proceso de sistematización que permita verificar su incidencia positiva en el establecimiento educativo. Doscientas fotos prueban que las actividades se hicieron, pero no que mejoraron la convivencia; para eso se necesitan registros, indicadores o análisis antes y después. En la CNSC, cuando un caso enumera lo que sí tiene la estrategia, la respuesta es el criterio que no menciona.",
     U50, "Sistematización: la estrategia debe permitir verificar su incidencia positiva; las evidencias de actividades no bastan.",
     [(D1965, "Que la estrategia presentada cuente con un proceso de sistematización que permita verificar su incidencia positiva en el establecimiento educativo.", U50)])

caso("C457", "Practicantes en lugar de orientadores",
     "En una reunión de rectores, un funcionario de la Secretaría de Educación de un municipio certificado propone que, para ahorrar recursos, las instituciones que se queden sin docente orientador no soliciten uno nuevo y, en su lugar, reciban estudiantes de último semestre de psicología mediante un convenio con una universidad. Argumenta: «El Decreto 1965 ya autoriza a los practicantes para hacer la orientación escolar».")
item("caso", "Q583", "C457", "NOR-SIST", 3, "Garantía de la orientación escolar y papel de los practicantes",
     "Según el artículo 51 del Decreto 1965 de 2013, la propuesta del funcionario",
     [("A", "es adecuada, porque el decreto autoriza a las entidades territoriales a sustituir a los orientadores por practicantes de psicología.",
       "Es incorrecta. El artículo 51 permite convenios para que estudiantes de último semestre hagan sus prácticas de orientación escolar, pero no dice que reemplacen a los orientadores. La orientación escolar está garantizada a través de los docentes orientadores de las plantas globales."),
      ("B", "no es adecuada, porque la orientación escolar se garantiza con orientadores de planta y los practicantes contribuyen.",
       "Es correcta. El artículo 51 dice que la orientación escolar estará garantizada a través de los docentes orientadores de las plantas globales de las entidades territoriales certificadas, y que los practicantes de psicología, mediante convenios, contribuyen a fortalecer la convivencia escolar."),
      ("C", "no es adecuada, porque el decreto prohíbe que los estudiantes de psicología hagan prácticas en los establecimientos educativos.",
       "Es incorrecta. Acierta en que la propuesta no es adecuada, pero da una razón falsa. El artículo 51 permite, mediante convenios interadministrativos con instituciones de educación superior, que estudiantes de último semestre realicen sus prácticas de orientación escolar en los colegios.")],
     "B",
     "Las opciones B y C rechazan la propuesta; la diferencia está en la razón. El artículo 51 del Decreto 1965 de 2013 dice que la orientación escolar de que trata el artículo 32 de la Ley 1620 estará garantizada a través de los docentes orientadores pertenecientes a las plantas globales de las entidades territoriales certificadas. Además, permite convenios interadministrativos con instituciones de educación superior para que estudiantes de último semestre de psicología y programas afines hagan allí sus prácticas, de manera que contribuyan a fortalecer la convivencia. Contribuir no es reemplazar. En la CNSC, distinga la figura que garantiza un servicio de la figura que lo apoya.",
     U51, "Orientación escolar: la garantizan los docentes orientadores de planta; los practicantes de psicología, por convenio, contribuyen.",
     [(D1965, "estará garantizada a través de los docentes orientadores pertenecientes a las plantas globales de las entidades territoriales certificadas", U51),
      (D1965, "realicen sus prácticas de orientación escolar en los establecimientos educativos, de manera que contribuyan a fortalecer la convivencia escolar", U51)])

caso("C458", "«A mí no me toca»",
     "En la escuela de padres de una institución de Yopal, la docente de Tecnología presenta una campaña de prevención de la violencia escolar y del embarazo en la adolescencia. Un padre de familia interviene: «Con todo respeto, eso es tarea del colegio y del comité de convivencia. Las familias ya cumplimos con matricular a los hijos y con firmar el manual».")
item("caso", "Q584", "C458", "NOR-SIST", 2, "Participación de la familia en la convivencia escolar",
     "Según el artículo 52 del Decreto 1965 de 2013, la docente puede responderle al padre que la familia",
     [("A", "participa en la convivencia escolar cuando su propio hijo está involucrado en una situación tipo II o tipo III.",
       "Es incorrecta. Restringe la participación de la familia a la atención de casos. El artículo 52 le reconoce un papel central en la prevención y mitigación de la violencia escolar, que es una tarea permanente y no solo de los casos en los que está involucrado su hijo."),
      ("B", "cumple su papel en la convivencia escolar con la matrícula del estudiante y con la firma del manual de convivencia.",
       "Es incorrecta. Es la postura del padre. El artículo 52 dice que a la familia le asisten todos los deberes, obligaciones y funciones de normas como el artículo 7 de la Ley 115 y el artículo 39 de la Ley 1098, que van mucho más allá de matricular y firmar."),
      ("C", "tiene un papel central en la prevención y mitigación de la violencia escolar y del embarazo en la adolescencia.",
       "Es correcta. El artículo 52 dice que la familia, como núcleo fundamental de la sociedad, tiene un papel central en la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia, y le asisten los deberes de normas como el artículo 7 de la Ley 115.")],
     "C",
     "El artículo 52 del Decreto 1965 de 2013 dice que la familia, como núcleo fundamental de la sociedad, es parte esencial del fortalecimiento de la formación para la ciudadanía y el ejercicio de los derechos humanos, sexuales y reproductivos, y tiene un papel central en la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia. Además, le asisten los deberes y funciones del artículo 7 de la Ley 115, del artículo 39 de la Ley 1098 y de otras normas. Por eso la campaña de la docente también convoca a las familias. En la CNSC, la convivencia escolar es corresponsabilidad: colegio, familia y sociedad actúan juntos, y la familia no participa solo cuando hay un caso.",
     U52, "La familia tiene un papel central en la prevención y mitigación de la violencia escolar y el embarazo adolescente.",
     [(D1965, "tiene un papel central en la prevención y mitigación de la violencia escolar y el embarazo en la adolescencia", U52)])

# ---------------- L146 · Resolución 3842 de 2022: títulos (idiomas, religiosa, artística) ----------------
R_ING = "Resolución 3842 de 2022, num. 2.1.4.10"; R_REL = "Resolución 3842 de 2022, num. 2.1.4.11"
R_DAN = "Resolución 3842 de 2022, num. 2.1.4.12"; R_PLA = "Resolución 3842 de 2022, num. 2.1.4.13"

caso("C459", "Negocios internacionales",
     "Dos profesionales de Yopal quieren concursar para docente de idioma extranjero – inglés. Ambos hablan inglés con fluidez. Uno es profesional en Negocios Internacionales; la otra es profesional en Negocios Internacionales y Lenguas Extranjeras. Revisan la lista de títulos profesionales del cargo en la Resolución 3842 de 2022, que incluye, entre otros: «Filología e idiomas», «Lenguas modernas», «Profesional en lenguas extranjeras» y «Negocios Internacionales y Lenguas Extranjeras».")
item("caso", "Q585", "C459", "LC-LIT", 2, "Leer con precisión una lista normativa de títulos",
     "De acuerdo con una lectura literal de la lista de títulos profesionales del cargo, cumple el requisito de título",
     [("A", "solo la profesional en Negocios Internacionales y Lenguas Extranjeras, porque ese programa figura completo en la lista.",
       "Es correcta. La lista de títulos profesionales del numeral 2.1.4.10 incluye «Negocios Internacionales y Lenguas Extranjeras» como un programa propio. El título de Negocios Internacionales, sin lenguas, no aparece; la fluidez en inglés no reemplaza el requisito de título."),
      ("B", "los dos profesionales, porque la expresión «Negocios Internacionales» aparece de forma expresa dentro de la lista.",
       "Es incorrecta. Es la trampa de la lectura por coincidencia de palabras. «Negocios Internacionales» aparece, pero como parte del nombre «Negocios Internacionales y Lenguas Extranjeras». Una lista de títulos se lee programa por programa, con el nombre completo."),
      ("C", "ninguno de los dos, porque para enseñar inglés la lista solo admite licenciaturas y el título de filología.",
       "Es incorrecta. El numeral 2.1.4.10 tiene dos listas: una de licenciaturas y otra de títulos profesionales universitarios. En la segunda figuran, entre otros, «Lenguas modernas», «Profesional en lenguas extranjeras» y «Negocios Internacionales y Lenguas Extranjeras».")],
     "A",
     "La pregunta pide una lectura literal. El numeral 2.1.4.10 de la Resolución 3842 de 2022, para el docente de idioma extranjero – inglés, trae una lista de licenciaturas y otra de títulos profesionales universitarios. En la segunda aparecen, entre otros, «Filología e idiomas», «Lenguas modernas», «Profesional en lenguas extranjeras» y «Negocios Internacionales y Lenguas Extranjeras». El programa de la profesional coincide con el último nombre; el de su compañero solo coincide con una parte. Por eso cumple ella y no él, aunque ambos dominen el idioma. En la CNSC, compare el nombre completo del título con el de la lista y no acepte coincidencias parciales.",
     R_ING, "Títulos de inglés: «Negocios Internacionales y Lenguas Extranjeras» sí está; «Negocios Internacionales» solo, no.",
     [(R3842, "Profesional en lenguas extranjeras (solo, con otra opción o con énfasis). Negocios Internacionales y Lenguas Extranjeras.", R_ING)])

caso("C460", "Filosofía con énfasis en lógica",
     "Un profesional en Filosofía con énfasis en lógica, egresado de una universidad de Bogotá, vive ahora en Yopal y quiere concursar para docente de educación religiosa. Una compañera de estudio le advierte: «Para ese cargo la filosofía solo sirve si eres licenciado; y aunque fueras profesional, tu énfasis tendría que ser en religión».")
item("caso", "Q586", "C460", "NOR-ESTATUTO", 3, "Requisitos de título para el cargo de docente de educación religiosa",
     "Según la lista de títulos del cargo de docente en educación religiosa en la Resolución 3842 de 2022, el profesional",
     [("A", "no cumple, porque en ese cargo la filosofía solo aparece en la lista de licenciaturas y no en la de profesionales.",
       "Es incorrecta. Es una verdad a medias: la «Licenciatura en filosofía» sí está en la lista de licenciaturas del cargo, pero la filosofía también aparece en la lista de títulos profesionales universitarios, como «Filosofía (solo, con otra opción o con énfasis)»."),
      ("B", "cumple solo si demuestra que su énfasis es en religión, porque el cargo exige formación en educación religiosa.",
       "Es incorrecta. Agrega una condición que la norma no trae. La expresión «(solo, con otra opción o con énfasis)» indica que el título de Filosofía sirve por sí solo o con cualquier énfasis; la resolución no exige que el énfasis sea en religión."),
      ("C", "cumple, porque la filosofía figura entre los títulos profesionales del cargo, sola, con otra opción o con énfasis.",
       "Es correcta. La lista de títulos profesionales universitarios del numeral 2.1.4.11 incluye «Filosofía (solo, con otra opción o con énfasis)». El profesional en Filosofía con énfasis en lógica cumple el requisito de título, aunque no sea licenciado ni tenga énfasis en religión.")],
     "C",
     "El numeral 2.1.4.11 de la Resolución 3842 de 2022 fija los títulos del docente en educación religiosa en dos listas. La de licenciaturas incluye, entre otras, la «Licenciatura en filosofía». La de títulos profesionales universitarios incluye Teología, Ciencias bíblicas, Ciencias religiosas, Estudios Religiosos y «Filosofía (solo, con otra opción o con énfasis)». La compañera se equivoca dos veces: la filosofía no está solo entre las licenciaturas, y el paréntesis admite cualquier énfasis. Por eso el profesional cumple el requisito de título. En la CNSC, lea los paréntesis de las listas de títulos: suelen decidir si un énfasis o una doble titulación cuentan.",
     R_REL, "Educación religiosa: «Filosofía (solo, con otra opción o con énfasis)» está entre los títulos profesionales del cargo.",
     [(R3842, "Filosofía (solo, con otra opción o con énfasis). Estudios Religiosos.", R_REL),
      (R3842, "Licenciatura en filosofía (solo o con otra opción o con algún énfasis).", R_REL)])

caso("C461", "El arquitecto y las artes",
     "Un arquitecto de Yopal que dirige desde hace años un taller de maquetas y dibujo para jóvenes quiere presentarse al concurso docente en el área de educación artística. Duda entre dos cargos: docente de educación artística – danzas y docente de educación artística – artes plásticas. Un amigo le dice: «Los dos cargos son de educación artística, así que con tu título puedes escoger cualquiera».")
item("caso", "Q587", "C461", "LC-LIT", 2, "Ubicar un título en la lista del cargo que corresponde",
     "De acuerdo con las listas de títulos profesionales de la Resolución 3842 de 2022 para esos dos cargos, el arquitecto",
     [("A", "puede aspirar a los dos cargos, porque ambos pertenecen al área de educación artística y comparten requisitos.",
       "Es incorrecta. Es el error del amigo. Aunque los dos cargos son de educación artística, la resolución fija una lista distinta para cada uno. La de danzas incluye, entre otros, Artes escénicas, Arte danzario o danzas y Arte Dramático, pero no Arquitectura."),
      ("B", "puede aspirar solo a artes plásticas, porque la arquitectura figura en la lista de ese cargo y no en la de danzas.",
       "Es correcta. La lista de títulos profesionales del numeral 2.1.4.13, docente de educación artística – artes plásticas, incluye «Arquitectura». La del numeral 2.1.4.12, danzas, no la incluye. Por eso el arquitecto solo cumple el requisito de título para artes plásticas."),
      ("C", "no puede aspirar a ninguno, porque los dos cargos de educación artística exigen el título de licenciado en artes.",
       "Es incorrecta. Los dos cargos tienen, además de la lista de licenciaturas, una lista de títulos profesionales universitarios. En la de artes plásticas aparecen, entre otros, Artes visuales, Maestro en artes, Arquitectura y Diseño gráfico.")],
     "B",
     "La Resolución 3842 de 2022 fija una lista de títulos para cada cargo, aunque los cargos pertenezcan a la misma área. Para el docente de educación artística – danzas (numeral 2.1.4.12), los títulos profesionales son, entre otros, Artes escénicas, Bellas artes, Arte danzario o danzas, Maestro de danza y Arte Dramático. Para el docente de educación artística – artes plásticas (numeral 2.1.4.13), aparecen, entre otros, Artes plásticas, Artes visuales, Maestro en artes, Arquitectura y Diseño gráfico. El arquitecto solo cumple el requisito de título del segundo cargo. En la CNSC, el requisito se verifica en la lista exacta del cargo, no por la afinidad del área.",
     R_PLA, "Educación artística: cada cargo tiene su lista; Arquitectura está en artes plásticas y no en danzas.",
     [(R3842, "Maestro en artes (solo, con otra opción o con énfasis). Arquitectura.", R_PLA),
      (R3842, "Arte danzario o danzas. Maestro de danza (solo, con otra opción o con énfasis). Arte Dramático.", R_DAN)])

caso("C462", "Música y/o danza",
     "Una licenciada en música de Yopal, que también dirige el grupo de danzas folclóricas de su barrio, revisa la lista de licenciaturas del cargo de docente de educación artística – danzas en la Resolución 3842 de 2022 y encuentra la «Licenciatura en música y/o danza». Una compañera le dice: «Esa línea es para quien tiene la licenciatura doble, en música y en danza; con solo música no cumples».")
item("caso", "Q588", "C462", "LC-LIT", 2, "Interpretar conectores en una lista normativa",
     "De acuerdo con el sentido de la expresión «y/o» en esa línea de la lista, la licenciada en música",
     [("A", "no cumple, porque la expresión exige que la licenciatura sea a la vez en música y en danza para el cargo.",
       "Es incorrecta. Es la lectura de la compañera, que toma «y/o» como si fuera solo «y». La expresión «y/o» admite tres posibilidades: música, danza, o ambas; por eso no exige una licenciatura doble para cumplir el requisito."),
      ("B", "cumple, porque la expresión admite una licenciatura en música, en danza o en las dos a la vez para el cargo.",
       "Es correcta. El conector «y/o» significa que cualquiera de los dos elementos basta, y también ambos. Por eso la «Licenciatura en música y/o danza» incluye a quien es licenciada solo en música, que es el caso de la aspirante."),
      ("C", "cumple solo si prueba experiencia en danza, porque su licenciatura en música no basta por sí sola para el cargo.",
       "Es incorrecta. Agrega una condición que la lista no trae. La línea habla de títulos, no de experiencia; la expresión «y/o» ya incluye la licenciatura en música sola, sin necesidad de probar trabajo con grupos de danza.")],
     "B",
     "La pregunta evalúa la comprensión de un conector. En la lista de licenciaturas del numeral 2.1.4.12 de la Resolución 3842 de 2022, para el docente de educación artística – danzas, aparece la «Licenciatura en música y/o danza». El conector «y/o» reúne dos posibilidades: la conjunción «y» (las dos cosas) y la disyunción «o» (una de ellas). Por eso la línea incluye una licenciatura en música, una en danza o una que combine ambas. La licenciada en música cumple el requisito de título sin necesidad de probar experiencia en danza. En las preguntas de lectura de la CNSC, preste atención a los conectores: cambian por completo el alcance de una regla.",
     R_DAN, "«Licenciatura en música y/o danza»: sirve la de música, la de danza o la que combina ambas.",
     [(R3842, "Licenciatura en música y/o danza.", R_DAN)])

# ---------------- DIS · Guía 30 (Tecnología y sociedad; componentes) ----------------
U_TS45 = "Guía 30 MEN (2008), 4.° y 5.°, Tecnología y sociedad, p. 19"
U_TS1011 = "Guía 30 MEN (2008), 10.° y 11.°, Tecnología y sociedad, p. 25"
U_AU89 = "Guía 30 MEN (2008), Octavo a Noveno, Apropiación y uso de la tecnología, p. 22"
U_TS89 = "Guía 30 MEN (2008), Octavo a Noveno, Tecnología y sociedad, p. 23"

caso("C463", "La bomba del acueducto veredal",
     "En una vereda de Yopal, la bomba del acueducto comunitario se daña con frecuencia porque algunas personas la manipulan sin autorización, y la escuela se queda sin agua varios días. Los niños de 5.° ya hicieron una campaña sobre el cuidado del agua. Ahora la docente quiere dar un paso distinto: que los estudiantes sepan ante quién pueden pedir que se proteja ese servicio de su comunidad.")
item("caso", "Q589", "C463", "DIS-CTS", 2, "Identificar instituciones y autoridades para proteger bienes y servicios de la comunidad",
     "De los siguientes desempeños de la Guía 30 para 4.° y 5.°, el que corresponde al nuevo propósito de la docente es",
     [("A", "«Identifico algunos bienes y servicios que ofrece mi comunidad y velo por su cuidado y buen uso valorando sus beneficios sociales».",
       "Es incorrecta. Es un desempeño real del mismo componente, y corresponde a la campaña que los niños ya hicieron sobre el cuidado del agua. El nuevo propósito no es cuidar el servicio, sino saber ante quién pedir su protección."),
      ("B", "«Indico la importancia de acatar las normas para la prevención de enfermedades y accidentes y promuevo su cumplimiento».",
       "Es incorrecta. También es un desempeño de 4.° y 5.° en Tecnología y sociedad, pero trata de las normas de prevención de enfermedades y accidentes. No se relaciona con identificar a quién acudir para proteger un servicio de la comunidad."),
      ("C", "«Identifico instituciones y autoridades a las que puedo acudir para solicitar la protección de los bienes y servicios de mi comunidad».",
       "Es correcta. El propósito de la docente es que los estudiantes sepan ante quién pedir que se proteja el acueducto, y la Guía 30 incluye para 4.° y 5.° exactamente ese desempeño: identificar instituciones y autoridades a las que se puede acudir para solicitar esa protección.")],
     "C",
     "La Guía 30 incluye, para 4.° y 5.° en Tecnología y sociedad, varios desempeños sobre los bienes y servicios de la comunidad. Uno es identificarlos y velar por su cuidado y buen uso, que corresponde a la campaña que ya hicieron los niños. Otro es «Identifico instituciones y autoridades a las que puedo acudir para solicitar la protección de los bienes y servicios de mi comunidad», que responde al nuevo propósito de la docente: saber ante quién pedir que se proteja el acueducto, por ejemplo la junta que lo administra o la autoridad local. La clave del enunciado es «ante quién». En la CNSC, cuando dos desempeños comparten tema, decide el verbo y el propósito que plantea el caso.",
     U_TS45, "Tecnología y sociedad (4.°-5.°): identificar instituciones y autoridades a las que se puede acudir para proteger bienes y servicios de la comunidad.",
     [(G30, "Identifico instituciones y autoridades a las que puedo acudir para solicitar la protección de los bienes y servicios de mi comunidad.", U_TS45),
      (G30, "Identifico algunos bienes y servicios que ofrece mi comunidad y velo por su cuidado y buen uso valorando sus beneficios sociales.", U_TS45)])

caso("C464", "El dron sobre el arrozal",
     "Junto a una sede rural de Yopal hay un cultivo de arroz. El dueño anunció que dejará de fumigar con avioneta y que usará un dron, y en la vereda hay opiniones divididas. La docente de 5.° quiere que sus estudiantes anticipen qué podría pasar en la vereda si se usa el dron y qué pasaría si no se usa, y que defiendan su postura con argumentos frente a sus compañeros.")
item("caso", "Q590", "C464", "DIS-CTS", 3, "Participar en discusiones con predicciones sobre los efectos de la tecnología y argumentar",
     "Según los desempeños de la Guía 30 para 4.° y 5.° en Tecnología y sociedad, la actividad más pertinente para ese propósito es",
     [("A", "una campaña en la que los niños promuevan el cumplimiento de las normas de seguridad durante la fumigación del cultivo.",
       "Es incorrecta. Es atractiva porque se relaciona con otro desempeño real del grupo de grados: promover el cumplimiento de normas de prevención. Pero no lleva a anticipar los efectos de usar o no usar el dron ni a defender una postura con argumentos."),
      ("B", "una discusión en la que los niños predigan los efectos de usar o no usar el dron en la vereda y argumenten su postura.",
       "Es correcta. La Guía 30 incluye para 4.° y 5.° el desempeño de participar en discusiones que involucran predicciones sobre los posibles efectos del uso o no de artefactos, procesos y productos tecnológicos del entorno, argumentando los planteamientos. La discusión cumple las dos partes."),
      ("C", "una línea de tiempo en la que los niños comparen cómo se fumigaban los cultivos antes y cómo se fumigan en la actualidad.",
       "Es incorrecta. Comparar técnicas del pasado y del presente se relaciona con la naturaleza y evolución de la tecnología. La actividad no pide predecir qué efectos tendría en la vereda usar o no usar el dron, ni argumentar una postura ante los compañeros.")],
     "B",
     "La Guía 30 incluye, para 4.° y 5.° en Tecnología y sociedad, el desempeño «Participo en discusiones que involucran predicciones sobre los posibles efectos relacionados con el uso o no de artefactos, procesos y productos tecnológicos en mi entorno y argumento mis planteamientos (energía, agricultura, antibióticos, etc.)». El caso trae las tres claves: un artefacto del entorno ligado a la agricultura, la pregunta por lo que pasaría con su uso o sin él, y la exigencia de argumentar. La campaña de normas (opción A) responde a otro desempeño del mismo componente, y la línea de tiempo (opción C) a otro componente. En la CNSC, la opción correcta cumple todas las partes del desempeño que describe el caso.",
     U_TS45, "Tecnología y sociedad (4.°-5.°): discutir y predecir efectos del uso o no de la tecnología del entorno, argumentando.",
     [(G30, "Participo en discusiones que  involucran predicciones sobre los posibles efectos relacionados con el uso o no de artefactos, procesos y productos tecnológicos en mi entorno y argumento mis planteamientos (energía, agricultura, antibióticos, etc.).", U_TS45),
      (G30, "Indico la importancia de acatar las normas para la prevención de enfermedades y accidentes y promuevo su cumplimiento.", U_TS45)])

caso("C465", "La visita a la extractora",
     "Los estudiantes de 11.° de una institución de Yopal visitan una planta extractora de aceite de palma ubicada cerca de un caño del que se abastecen varias familias de la vereda. Antes de la salida, la docente de Tecnología escribe en su planeación: «Propósito: que los estudiantes valoren el proceso productivo de la planta según lo que causa en el caño y en las familias vecinas».")
item("caso", "Q591", "C465", "DIS-CTS", 3, "Evaluar procesos productivos según sus efectos sobre el ambiente y las comunidades",
     "Según los desempeños de la Guía 30 para 10.° y 11.° en Tecnología y sociedad, la tarea más coherente con ese propósito es que los estudiantes",
     [("A", "evalúen el proceso productivo de la planta teniendo en cuenta sus efectos sobre el caño y sobre las familias vecinas.",
       "Es correcta. La Guía 30 incluye para 10.° y 11.° el desempeño «Evalúo los procesos productivos de diversos artefactos y sistemas tecnológicos, teniendo en cuenta sus efectos sobre el medio ambiente y las comunidades implicadas». La tarea responde exactamente al propósito de la planeación."),
      ("B", "analicen el potencial del fruto de la palma y de los nuevos materiales que la planta emplea en su producción.",
       "Es incorrecta. Es un desempeño real del mismo grupo de grados: analizar el potencial de los recursos naturales y de los nuevos materiales de la producción. Pero el propósito no pregunta por el potencial de los recursos, sino por los efectos del proceso en el caño y en las familias."),
      ("C", "elaboren un diagrama de flujo con cada una de las etapas que sigue la planta para extraer el aceite de la palma.",
       "Es incorrecta. Describir las etapas del proceso es útil como paso previo, pero por sí solo no valora el proceso según lo que causa en el ambiente y en la comunidad. La tarea se queda en el funcionamiento y no llega a la evaluación que pide el propósito.")],
     "A",
     "La Guía 30 incluye, para 10.° y 11.° en Tecnología y sociedad, el desempeño «Evalúo los procesos productivos de diversos artefactos y sistemas tecnológicos, teniendo en cuenta sus efectos sobre el medio ambiente y las comunidades implicadas». El propósito de la docente pide valorar el proceso de la extractora según lo que causa en el caño (medio ambiente) y en las familias vecinas (comunidades implicadas). Las opciones A y B son desempeños del mismo grupo de grados, pero solo A evalúa efectos; B mira el potencial de los recursos. El diagrama de flujo de C describe, pero no evalúa. En la CNSC, empareje el verbo del propósito (valorar, evaluar) con el verbo del desempeño.",
     U_TS1011, "Tecnología y sociedad (10.°-11.°): evaluar procesos productivos según sus efectos sobre el ambiente y las comunidades.",
     [(G30, "Evalúo los procesos productivos de diversos artefactos y sistemas tecnológicos, teniendo en cuenta sus efectos sobre el medio ambiente y las comunidades implicadas.", U_TS1011),
      (G30, "Analizo el potencial de los recursos naturales y de los nuevos materiales utilizados en la producción tecnológica en diferentes contextos.", U_TS1011)])

caso("C466", "La factura de la luz",
     "Un docente de 9.° de una institución de Yopal pide a sus estudiantes que lleven la factura de energía de su casa. En clase, cada uno identifica el periodo facturado, el consumo en kilovatios hora, el valor del kilovatio y los cargos que componen el total a pagar. En el formato de planeación escribe: «Componente: Tecnología y sociedad». La coordinadora le sugiere revisar la ubicación de la actividad en la Guía 30.")
item("caso", "Q592", "C466", "DIS-COMP", 3, "Ubicar una actividad en el componente y el desempeño del grupo de grados",
     "Según la Guía 30, para 8.° y 9.°, la actividad corresponde mejor al componente",
     [("A", "Tecnología y sociedad, en el que el estudiante ejerce su papel de ciudadano responsable con el ahorro de energía.",
       "Es incorrecta. Es la ubicación que hizo el docente, y el desempeño citado sí existe en ese componente para 8.° y 9.°. Pero la actividad no trabaja el uso responsable ni el ahorro: se limita a leer e interpretar los datos de la factura."),
      ("B", "Apropiación y uso de la tecnología, en el que el estudiante interpreta el contenido de una factura de servicios públicos.",
       "Es correcta. La Guía 30 incluye para 8.° y 9.°, en Apropiación y uso de la tecnología, el desempeño «Interpreto el contenido de una factura de servicios públicos». Identificar el periodo, el consumo, el valor unitario y los cargos es justamente interpretar la factura."),
      ("C", "Solución de problemas con tecnología, en el que el estudiante compara soluciones según costos y eficiencia.",
       "Es incorrecta. Comparar distintas soluciones tecnológicas frente a un mismo problema según sus costos y eficiencia es un desempeño de ese componente para 8.° y 9.°. Pero en la actividad no hay un problema ni soluciones que comparar; solo se leen los datos de una factura.")],
     "B",
     "La Guía 30 incluye, para 8.° y 9.° en Apropiación y uso de la tecnología, el desempeño «Interpreto el contenido de una factura de servicios públicos», dentro de la competencia de tener en cuenta normas de mantenimiento y utilización de artefactos, productos, servicios, procesos y sistemas del entorno para su uso eficiente y seguro. La actividad del caso hace exactamente eso: leer el periodo, el consumo, el valor del kilovatio y los cargos. Si después los estudiantes propusieran cómo reducir el consumo, la actividad se acercaría a Tecnología y sociedad. En la CNSC, ubique la actividad por lo que hacen los estudiantes en ese momento, no por el tema que podría desarrollarse después.",
     U_AU89, "Apropiación y uso (8.°-9.°): interpretar el contenido de una factura de servicios públicos.",
     [(G30, "Interpreto el contenido de una factura de servicios públicos.", U_AU89),
      (G30, "Ejerzo mi papel de ciudadano responsable con el uso adecuado de los sistemas tecnológicos (transporte, ahorro de energía, etc.).", U_TS89)])

lote = {"id": "2026-12-09", "fecha": "2026-12-09", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-09.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
