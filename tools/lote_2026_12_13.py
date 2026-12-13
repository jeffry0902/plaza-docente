"""Lote 2026-12-13 (lecturas L159, L160, L161, L162; ficha F56 sobre L159; DIS-DIDAC, DIS-SIST, DIS-DISENO; PSI-NEGM)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"; D1278 = "decreto_1278_2002"; R3842 = "resolucion_3842_2022_ocr"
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


# ---------------- L159 · Ley 115 de 1994, arts. 50 a 55 ----------------
U50 = "Ley 115 de 1994, art. 50"; U51 = "Ley 115 de 1994, art. 51"; U52 = "Ley 115 de 1994, art. 52"; U53 = "Ley 115 de 1994, art. 53"; U55 = "Ley 115 de 1994, art. 55"
T50 = "El Estado facilitará las condiciones y promoverá especialmente la educación a distancia y semipresencial para los adultos."
T51 = "Son objetivos específicos de la educación de adultos: a) Adquirir y actualizar su formación básica y facilitar el acceso a los distintos niveles educativos; b) Erradicar el analfabetismo; c) Actualizar los conocimientos, según el nivel de educación, y d) Desarrollar la capacidad de participación en la vida económica, política, social, cultural y comunitaria."
T52 = "Las instituciones educativas autorizadas podrán reconocer y validar los conocimientos, experiencias y prácticas de los adultos, sin la exigencia de haber cursado determinado grado de escolaridad formal"
T52b = "cumpliendo los requisitos que para tal fin establezca el Gobierno Nacional"
T53 = "Los establecimientos educativos de acuerdo con su Proyecto Educativo Institucional, podrán ofrecer programas semipresenciales de educación formal o de educación no formal de carácter especial, en jornada nocturna, dirigidos a personas adultas, con propósitos laborales."
T55 = "Se entiende por educación para grupos étnicos la que se ofrece a grupos o comunidades que integran la nacionalidad y que poseen una cultura, una lengua, unas tradiciones y unos fueros propios y autóctonos."
T55b = "Esta educación debe estar ligada al ambiente, al proceso productivo, al proceso social y cultural, con el debido respeto de sus creencias y tradiciones."

ficha = {
    "id": "F56", "familia": "NOR-SERV",
    "titulo": "Educación para adultos y para grupos étnicos (Ley 115, arts. 50 a 55)",
    "lectura": "La Ley 115 de 1994 define la educación de adultos como la que se ofrece a personas en edad relativamente mayor a la aceptada regularmente en la educación por niveles y grados, que deseen suplir y completar su formación o validar sus estudios; el Estado promueve especialmente la educación a distancia y semipresencial para ellos. El artículo 51 fija sus objetivos específicos: adquirir y actualizar la formación básica, erradicar el analfabetismo, actualizar los conocimientos y desarrollar la capacidad de participación en la vida económica, política, social, cultural y comunitaria. El artículo 52 permite a las instituciones autorizadas validar los conocimientos, experiencias y prácticas de los adultos sin exigir un grado de escolaridad formal, y el 53 permite programas semipresenciales en jornada nocturna con propósitos laborales, de acuerdo con el PEI. El artículo 55 abre el capítulo de etnoeducación: la educación para grupos con cultura, lengua, tradiciones y fueros propios, ligada al ambiente, al proceso productivo y al proceso social y cultural.",
    "puntos": [
        "Adultos (art. 50): personas que desean suplir y completar su formación o validar sus estudios; se promueve la educación a distancia y semipresencial.",
        "Objetivos (art. 51): formación básica, erradicar el analfabetismo, actualizar conocimientos y participar en la vida económica, política, social, cultural y comunitaria.",
        "Validación (art. 52): instituciones autorizadas reconocen conocimientos y experiencias sin exigir un grado de escolaridad formal, con los requisitos del Gobierno Nacional.",
        "Etnoeducación (art. 55): ligada al ambiente, al proceso productivo y al proceso social y cultural, respetando creencias y tradiciones.",
    ],
    "citas": [
        {"doc": L115, "texto": T51, "ubicacion": U51},
        {"doc": L115, "texto": T55b, "ubicacion": U55},
    ],
}

item("conocimiento", "K111", "F56", "NOR-SERV", 1, "Objetivos específicos de la educación de adultos",
     "Según el artículo 51 de la Ley 115 de 1994, uno de los objetivos específicos de la educación de adultos es",
     [("A", "erradicar el analfabetismo y actualizar los conocimientos de las personas según su nivel de educación.",
       "Es correcta. El artículo 51 enumera como objetivos específicos de la educación de adultos, entre otros, erradicar el analfabetismo y actualizar los conocimientos según el nivel de educación de cada persona."),
      ("B", "reemplazar la educación por niveles y grados con cursos cortos de formación técnica para el empleo.",
       "Es incorrecta. La educación de adultos no reemplaza la educación por niveles y grados: busca que el adulto adquiera y actualice su formación básica y acceda a los distintos niveles educativos, no sustituirlos por cursos cortos."),
      ("C", "otorgar el título de bachiller a los adultos que demuestren experiencia laboral en cualquier oficio.",
       "Es incorrecta. El artículo 51 no habla de otorgar títulos por experiencia laboral. La validación de conocimientos existe, pero la regula el artículo 52 y exige cumplir los requisitos que establezca el Gobierno Nacional.")],
     "A",
     "El artículo 51 de la Ley 115 de 1994 establece cuatro objetivos específicos de la educación de adultos: adquirir y actualizar su formación básica y facilitar el acceso a los distintos niveles educativos; erradicar el analfabetismo; actualizar los conocimientos según el nivel de educación, y desarrollar la capacidad de participación en la vida económica, política, social, cultural y comunitaria. La opción A recoge literalmente dos de ellos. Las otras dos describen ideas frecuentes pero ajenas a la norma: la educación de adultos complementa los niveles y grados, no los reemplaza, y la validación tiene requisitos propios. En la CNSC, memorice los cuatro objetivos: formación básica, analfabetismo, actualización y participación.",
     U51, "Educación de adultos: formación básica, erradicar el analfabetismo, actualizar conocimientos y participación.",
     [(L115, T51, U51)])

item("conocimiento", "K112", "F56", "NOR-SERV", 1, "Definición y vínculos de la etnoeducación",
     "De acuerdo con el artículo 55 de la Ley 115 de 1994, la educación para grupos étnicos debe estar ligada",
     [("A", "al currículo nacional común, sin variaciones que dependan de las creencias o tradiciones del grupo.",
       "Es incorrecta. El artículo 55 dice lo contrario: la educación para grupos étnicos debe respetar sus creencias y tradiciones. Un currículo sin ninguna variación desconoce la cultura, la lengua y los fueros propios que definen a estos grupos."),
      ("B", "a programas de castellanización que reemplacen poco a poco la lengua propia de cada comunidad.",
       "Es incorrecta. La norma define a los grupos étnicos justamente por poseer una lengua propia, y el artículo 57 establece que su enseñanza será bilingüe. Reemplazar esa lengua iría contra el sentido de la etnoeducación."),
      ("C", "al ambiente, al proceso productivo y al proceso social y cultural, con respeto de sus creencias y tradiciones.",
       "Es correcta. El artículo 55 dice textualmente que esta educación debe estar ligada al ambiente, al proceso productivo, al proceso social y cultural, con el debido respeto de sus creencias y tradiciones.")],
     "C",
     "El artículo 55 de la Ley 115 de 1994 define la educación para grupos étnicos como la que se ofrece a grupos o comunidades que integran la nacionalidad y que poseen una cultura, una lengua, unas tradiciones y unos fueros propios y autóctonos. Agrega que esta educación debe estar ligada al ambiente, al proceso productivo, al proceso social y cultural, con el debido respeto de sus creencias y tradiciones. Por eso la opción C es la única que coincide con la norma. Las opciones A y B describen enfoques homogeneizadores que la ley rechaza. En la CNSC, la etnoeducación siempre se asocia con el contexto, la cultura y el respeto por la identidad del grupo.",
     U55, "Etnoeducación: ligada al ambiente, a lo productivo, a lo social y cultural, respetando creencias y tradiciones.",
     [(L115, T55, U55), (L115, T55b, U55)])

caso("C521", "Don Arnulfo quiere su bachillerato",
     "Don Arnulfo tiene 45 años, es mecánico de motos en Yopal y solo cursó hasta tercero de primaria. Su hijo estudia en una institución oficial que está autorizada para atender educación de adultos. Don Arnulfo pregunta a la docente de Tecnología, que hace parte del programa, cómo puede terminar sus estudios. Un compañero de ella le responde de inmediato: «Tiene que matricularse en cuarto de primaria en la jornada regular y avanzar grado por grado»." )
item("caso", "Q647", "C521", "NOR-SERV", 3, "Validación de conocimientos y experiencias de los adultos",
     "Con base en el artículo 52 de la Ley 115 de 1994, la orientación más ajustada a la norma es que",
     [("A", "debe cursar los grados que le faltan en la jornada regular, porque la validación exige haber terminado la primaria.",
       "Es incorrecta. Es la idea del compañero, pero el artículo 52 permite validar conocimientos, experiencias y prácticas de los adultos sin la exigencia de haber cursado determinado grado de escolaridad formal. Cursar grado por grado es posible, pero no es la única vía."),
      ("B", "una institución autorizada puede validar sus saberes sin exigirle un grado escolar, con los requisitos del Gobierno.",
       "Es correcta. El artículo 52 dice que las instituciones educativas autorizadas podrán reconocer y validar los conocimientos, experiencias y prácticas de los adultos sin exigir determinado grado de escolaridad, cumpliendo los requisitos que establezca el Gobierno Nacional."),
      ("C", "cualquier docente de la institución puede certificar sus saberes, porque para adultos la ley no fija requisitos.",
       "Es incorrecta. Es una verdad a medias: la validación existe, pero la hacen las instituciones autorizadas, no un docente a título personal, y siempre cumpliendo los requisitos que para tal fin establezca el Gobierno Nacional.")],
     "B",
     "El artículo 52 de la Ley 115 de 1994 dice que el Estado ofrecerá a los adultos la posibilidad de validar la educación básica o media, y que las instituciones educativas autorizadas podrán reconocer y validar los conocimientos, experiencias y prácticas de los adultos, sin la exigencia de haber cursado determinado grado de escolaridad formal, cumpliendo los requisitos que establezca el Gobierno Nacional. El caso tiene dos condiciones: la institución está autorizada y don Arnulfo tiene experiencia como mecánico. La opción A desconoce que no se exige un grado previo; la C olvida que hay requisitos y que valida la institución. En la CNSC, fíjese en quién está facultado y en las condiciones que la norma pone.",
     U52, "Validación de adultos: institución autorizada, sin exigir grado previo, con requisitos del Gobierno Nacional.",
     [(L115, T52, U52), (L115, T52b, U52)])

caso("C522", "Ofimática en la jornada nocturna",
     "Una institución oficial de Yopal ofrece, de acuerdo con su PEI, un programa semipresencial en jornada nocturna para adultos. Muchos de los estudiantes tienen pequeños negocios, trabajan en el comercio o hacen parte de juntas de acción comunal. La docente de Tecnología debe planear el módulo de herramientas ofimáticas y un colega le sugiere usar exactamente el mismo plan y las mismas actividades que usa con noveno en la jornada de la mañana.")
item("caso", "Q648", "C522", "NOR-SERV", 2, "Objetivos de la educación de adultos aplicados a la planeación",
     "Según los objetivos específicos de la educación de adultos de la Ley 115 de 1994, la planeación más pertinente es",
     [("A", "aplicar el mismo plan de noveno, porque así los adultos reciben el mismo nivel de exigencia que los jóvenes.",
       "Es incorrecta. La igualdad de exigencia parece razonable, pero copiar el plan de noveno ignora que la educación de adultos tiene objetivos propios, como actualizar conocimientos y desarrollar su participación en la vida económica y comunitaria."),
      ("B", "reducir el módulo a la asistencia y a un taller final, porque los adultos solo necesitan obtener el título.",
       "Es incorrecta. Reducir el módulo a la asistencia desconoce los objetivos del artículo 51: los adultos deben adquirir y actualizar su formación básica. El programa no es un trámite para obtener un título, sino una oferta educativa formal."),
      ("C", "usar hojas de cálculo y documentos para sus negocios y para la gestión de las juntas de acción comunal.",
       "Es correcta. Conectar la ofimática con los negocios y con las juntas de acción comunal actualiza la formación básica de los adultos y desarrolla su capacidad de participación en la vida económica y comunitaria, como pide el artículo 51.")],
     "C",
     "El artículo 51 de la Ley 115 de 1994 fija como objetivos específicos de la educación de adultos adquirir y actualizar su formación básica, erradicar el analfabetismo, actualizar los conocimientos según el nivel de educación y desarrollar la capacidad de participación en la vida económica, política, social, cultural y comunitaria. El artículo 53 agrega que los programas nocturnos para adultos pueden tener propósitos laborales. Por eso la planeación pertinente vincula la ofimática con los negocios y la vida comunitaria de los estudiantes. Copiar el plan de noveno o reducirlo a la asistencia no responde a esos objetivos. En la CNSC, la respuesta correcta adapta la enseñanza a la población y a los fines que la ley le asigna.",
     U51, "Adultos: planear desde sus objetivos propios (actualización y participación económica y comunitaria).",
     [(L115, T51, U51), (L115, T53, U53)])

# ---------------- L160 · Decreto 1278 de 2002, arts. 36 a 38 ----------------
U36 = "Decreto 1278 de 2002, art. 36"; U37 = "Decreto 1278 de 2002, art. 37"
T36_1 = "El docente que obtenga una calificación inferior al sesenta por ciento (60%), la cual se considera no satisfactoria, durante dos (2) años consecutivos en evaluación de desempeño, será excluido del escalafón y, por lo tanto, retirado del servicio."
T36_2 = "Serán candidatos a ser reubicados en un nivel salarial superior, o a ascender en el escalafón docente, si reúnen los requisitos para ello, quienes obtengan más de 80% en la evaluación de competencias. Para las reubicaciones y ascensos se procederá en estricto orden de puntaje hasta el monto de las disponibilidades presupuestales anuales."
T36_P = "Las evaluaciones de desempeño son susceptibles de los recursos de reposición y apelación, los cuales deben ser resueltas dentro de los quince (15) días hábiles siguientes a su presentación, por el inmediato superior y por el superior jerárquico respectivamente."
T37a = "Asociarse libremente."
T37b = "Participar en el gobierno escolar directamente o por medio de sus representantes en los órganos escolares."

caso("C523", "El 55 % de la primera evaluación",
     "Lorena es docente de Tecnología en una institución oficial de Yopal, nombrada en propiedad con el Decreto 1278 de 2002. En su primera evaluación ordinaria anual de desempeño obtuvo una calificación de 55 %. Un compañero le dice que con ese resultado será retirada del servicio de inmediato y que lo mejor es renunciar antes de que la excluyan del escalafón.")
item("caso", "Q649", "C523", "NOR-ESTATUTO", 2, "Consecuencias de la evaluación de desempeño no satisfactoria",
     "De acuerdo con el artículo 36 del Decreto 1278 de 2002, la situación de Lorena es que",
     [("A", "será retirada este año, porque una calificación inferior al 60 % se considera no satisfactoria en el desempeño.",
       "Es incorrecta. Acierta en que una calificación inferior al 60 % se considera no satisfactoria, pero omite la segunda condición del artículo 36: la exclusión del escalafón y el retiro ocurren cuando ese resultado se repite durante dos años consecutivos."),
      ("B", "su resultado no tiene consecuencias, porque la evaluación de desempeño solo sirve para ascender en el escalafón.",
       "Es incorrecta. La evaluación de desempeño sí tiene consecuencias: el artículo 36 prevé la exclusión del escalafón y el retiro del servicio si la calificación no satisfactoria se repite dos años consecutivos. El ascenso depende de la evaluación de competencias."),
      ("C", "solo sería excluida y retirada si vuelve a obtener menos del 60 % en la evaluación del año siguiente.",
       "Es correcta. El artículo 36 dice que el docente que obtenga una calificación inferior al 60 % durante dos años consecutivos en evaluación de desempeño será excluido del escalafón y retirado del servicio. Un solo año no produce ese efecto.")],
     "C",
     "El artículo 36 del Decreto 1278 de 2002 señala que el docente que obtenga una calificación inferior al sesenta por ciento, la cual se considera no satisfactoria, durante dos años consecutivos en evaluación de desempeño, será excluido del escalafón y, por lo tanto, retirado del servicio. La norma tiene dos condiciones que se deben cumplir juntas: calificación inferior al 60 % y dos años consecutivos. Lorena cumple solo la primera, así que su resultado es una alerta para mejorar, no una causa de retiro. La opción A toma una sola condición y la B niega cualquier consecuencia. En la CNSC, lea completas las condiciones de la norma antes de aplicar la consecuencia.",
     U36, "Desempeño: menos de 60 % durante dos años consecutivos → exclusión del escalafón y retiro.",
     [(D1278, T36_1, U36)])

caso("C524", "No estoy de acuerdo con mi calificación",
     "Andrés, docente de Tecnología de una institución oficial de Yopal regido por el Decreto 1278 de 2002, recibe la calificación de su evaluación anual de desempeño. Considera que el rector no tuvo en cuenta las evidencias del proyecto de robótica que lideró con 9.° y quiere controvertir el resultado. Un colega le asegura que solo puede reclamar ante la CNSC.")
item("caso", "Q650", "C524", "NOR-ESTATUTO", 3, "Recursos contra la evaluación de desempeño",
     "Según el parágrafo del artículo 36 del Decreto 1278 de 2002, Andrés puede",
     [("A", "interponer reposición ante el superior jerárquico y apelación ante el rector, resueltas en quince días hábiles.",
       "Es incorrecta. Menciona los dos recursos y el plazo correctos, pero invierte las instancias. El parágrafo dice que la reposición la resuelve el inmediato superior y la apelación el superior jerárquico, y no al revés."),
      ("B", "interponer reposición ante el inmediato superior y apelación ante el superior jerárquico, en quince días hábiles.",
       "Es correcta. El parágrafo del artículo 36 dice que las evaluaciones de desempeño admiten los recursos de reposición y apelación, que se resuelven dentro de los quince días hábiles siguientes, por el inmediato superior y por el superior jerárquico, respectivamente."),
      ("C", "acudir en única instancia ante la CNSC, que debe resolver su reclamación dentro de los quince días hábiles.",
       "Es incorrecta. Es la idea del colega, pero el Decreto 1278 no asigna esa función a la CNSC. Los recursos contra la evaluación de desempeño son la reposición y la apelación ante el inmediato superior y el superior jerárquico.")],
     "B",
     "El parágrafo del artículo 36 del Decreto 1278 de 2002 dice que las evaluaciones de desempeño son susceptibles de los recursos de reposición y apelación, que deben ser resueltos dentro de los quince días hábiles siguientes a su presentación, por el inmediato superior y por el superior jerárquico, respectivamente. La palabra «respectivamente» ordena las instancias: reposición ante el inmediato superior y apelación ante el superior jerárquico. Por eso la opción A, que invierte el orden, es el distractor más cercano. La opción C inventa una instancia que la norma no menciona. En la CNSC, cuando dos opciones se parecen, revise el orden exacto de las instancias y el plazo.",
     U36, "Recursos contra la evaluación de desempeño: reposición (inmediato superior) y apelación (superior jerárquico), 15 días hábiles.",
     [(D1278, T36_P, U36)])

caso("C525", "El 85 % en la evaluación de competencias",
     "Patricia, docente de Tecnología regida por el Decreto 1278 de 2002, presentó la evaluación de competencias para ascender en el escalafón y obtuvo 85 %. Cumple los demás requisitos para el ascenso. Al conocer el resultado, comenta en la sala de profesores que desde el mes siguiente recibirá el salario del nuevo grado, sin importar lo que pase con los demás docentes evaluados en la entidad territorial.")
item("caso", "Q651", "C525", "NOR-ESTATUTO", 3, "Consecuencias de la evaluación de competencias",
     "Con base en el artículo 36 del Decreto 1278 de 2002, la afirmación correcta sobre la situación de Patricia es que",
     [("A", "es candidata al ascenso, que se otorga en estricto orden de puntaje hasta el monto del presupuesto anual.",
       "Es correcta. El artículo 36 dice que quienes obtengan más de 80 % y reúnan los requisitos serán candidatos a ascender, y que los ascensos se hacen en estricto orden de puntaje hasta el monto de las disponibilidades presupuestales anuales."),
      ("B", "asciende de forma automática, porque superó el 80 % exigido y además cumple los demás requisitos del grado.",
       "Es incorrecta. Acierta en que Patricia superó el 80 % y cumple los requisitos, pero la norma la convierte en candidata, no en ascendida. El ascenso depende del orden de puntaje entre los evaluados y de las disponibilidades presupuestales anuales."),
      ("C", "asciende cuando el consejo directivo de su institución apruebe el resultado de la evaluación de competencias.",
       "Es incorrecta. El artículo 36 no asigna al consejo directivo ninguna aprobación del ascenso. Lo que define el ascenso de los candidatos es el estricto orden de puntaje y el monto de las disponibilidades presupuestales anuales.")],
     "A",
     "El artículo 36 del Decreto 1278 de 2002 dice que serán candidatos a ser reubicados en un nivel salarial superior, o a ascender en el escalafón, si reúnen los requisitos, quienes obtengan más de 80 % en la evaluación de competencias. Luego agrega que para las reubicaciones y ascensos se procederá en estricto orden de puntaje hasta el monto de las disponibilidades presupuestales anuales. Patricia cumple las condiciones para ser candidata, pero su ascenso efectivo depende de su lugar en la lista y del presupuesto. La opción B confunde candidata con ascendida, y la C inventa una aprobación del consejo directivo. En la CNSC, distinga entre cumplir requisitos y obtener efectivamente el beneficio.",
     U36, "Competencias: más de 80 % = candidato; el ascenso va en orden de puntaje y según el presupuesto anual.",
     [(D1278, T36_2, U36)])

caso("C526", "Sindicato y consejo directivo",
     "En una institución oficial de Yopal se convoca la elección de los representantes de los docentes al consejo directivo. La docente de Tecnología, que está afiliada a un sindicato del magisterio, quiere postularse. El rector le dice que debe escoger: o renuncia al sindicato o renuncia a la postulación, porque «no se puede estar en los dos lados al mismo tiempo».")
item("caso", "Q652", "C526", "NOR-ESTATUTO", 2, "Derechos del docente: asociación y participación en el gobierno escolar",
     "Según el artículo 37 del Decreto 1278 de 2002, la respuesta correcta es que la docente",
     [("A", "puede afiliarse al sindicato, pero debe renunciar a él mientras actúe como representante en el consejo directivo.",
       "Es incorrecta. Reconoce el derecho de asociación, pero lo condiciona sin base en la norma. El artículo 37 enumera la libre asociación y la participación en el gobierno escolar como derechos del docente, sin exigir renunciar a uno para ejercer el otro."),
      ("B", "tiene derecho a asociarse libremente y a participar en el gobierno escolar, y puede ejercer ambos a la vez.",
       "Es correcta. El artículo 37 reconoce a los docentes, entre otros, los derechos de asociarse libremente y de participar en el gobierno escolar directamente o por medio de sus representantes. La afiliación sindical no le impide postularse."),
      ("C", "puede participar en el gobierno escolar solo por medio de representantes, y nunca de manera directa como candidata.",
       "Es incorrecta. Contradice el texto del artículo 37, que reconoce el derecho a participar en el gobierno escolar directamente o por medio de sus representantes en los órganos escolares. Postularse es una forma de participación directa.")],
     "B",
     "El artículo 37 del Decreto 1278 de 2002 establece los derechos de los docentes y directivos docentes al servicio del Estado, además de los que les reconocen la Constitución y la ley. Entre ellos están asociarse libremente y participar en el gobierno escolar directamente o por medio de sus representantes en los órganos escolares. Son derechos que se ejercen de manera simultánea: la norma no obliga a escoger entre ellos. Por eso la exigencia del rector no tiene fundamento. La opción A pone una condición que no existe y la C contradice la palabra «directamente». En la CNSC, desconfíe de las opciones que limitan un derecho con condiciones que la norma no establece.",
     U37, "Derechos del docente: asociarse libremente y participar en el gobierno escolar, de forma directa o por representantes.",
     [(D1278, T37a, U37), (D1278, T37b, U37)])

# ---------------- L161 · Ley 1098 de 2006, arts. 40 y 41 ----------------
U40 = "Ley 1098 de 2006, art. 40"; U41 = "Ley 1098 de 2006, art. 41"
T40 = "En cumplimiento de los principios de corresponsabilidad y solidaridad, las organizaciones de la sociedad civil, las asociaciones, las empresas, el comercio organizado, los gremios económicos y demás personas jurídicas, así como las personas naturales, tienen la obligación y la responsabilidad de tomar parte activa en el logro de la vigencia efectiva de los derechos y garantías de los niños, las niñas y los adolescentes."
T40_2 = "Responder con acciones que procuren la protección inmediata ante situaciones que amenacen o menoscaben estos derechos."
T40_4 = "Dar aviso o denunciar por cualquier medio, los delitos o las acciones que los vulneren o amenacen."
T41_7 = "Resolver con carácter prevalente los recursos, peticiones o acciones judiciales que presenten los niños, las niñas y los adolescentes, su familia o la sociedad para la protección de sus derechos."
T41_9 = "Formar a los niños, las niñas y los adolescentes y a las familias en la cultura del respeto a la dignidad, el reconocimiento de los derechos de los demás, la convivencia democrática y los valores humanos y en la solución pacífica de los conflictos."

caso("C527", "Los cargadores de la bodega",
     "El dueño de una papelería ubicada frente a una institución oficial de Yopal observa que, varias mañanas a la semana, una bodega vecina contrata a estudiantes de 7.° para descargar bultos durante el horario de clases. Cuando la docente de Tecnología, que compra materiales en la papelería, le comenta su preocupación, él responde: «Eso es asunto del colegio, de los papás y de la Policía; yo soy un simple comerciante».")
item("caso", "Q653", "C527", "NOR-DERECHOS", 2, "Corresponsabilidad de la sociedad: deber de dar aviso",
     "Según el artículo 40 de la Ley 1098 de 2006, la posición del comerciante",
     [("A", "es correcta, porque la protección de los niños, las niñas y los adolescentes corresponde a la familia y al Estado.",
       "Es incorrecta. La familia y el Estado tienen obligaciones, pero el artículo 40 extiende la responsabilidad a la sociedad: empresas, comercio organizado y personas naturales deben tomar parte activa en la vigencia de los derechos de los menores."),
      ("B", "es incorrecta, porque como persona natural también debe dar aviso o denunciar las acciones que vulneren sus derechos.",
       "Es correcta. Por los principios de corresponsabilidad y solidaridad, el artículo 40 obliga también a las personas naturales y al comercio a dar aviso o denunciar por cualquier medio los delitos o las acciones que vulneren o amenacen los derechos de los menores."),
      ("C", "es correcta, porque un particular solo debe informar cuando tenga pruebas suficientes de la vulneración de derechos.",
       "Es incorrecta. El artículo 40 no exige pruebas para dar aviso: obliga a avisar o denunciar por cualquier medio. Reunir pruebas corresponde a las autoridades; exigirlas al ciudadano retrasa la protección de los estudiantes.")],
     "B",
     "El artículo 40 de la Ley 1098 de 2006 dice que, en cumplimiento de los principios de corresponsabilidad y solidaridad, las organizaciones de la sociedad civil, las empresas, el comercio organizado y demás personas jurídicas, así como las personas naturales, tienen la obligación de tomar parte activa en el logro de la vigencia efectiva de los derechos de los niños, las niñas y los adolescentes. Una de sus obligaciones es dar aviso o denunciar por cualquier medio los delitos o las acciones que los vulneren o amenacen. El comerciante es una persona natural que conoce una posible vulneración, así que también debe avisar. En la CNSC recuerde: la protección de la infancia es corresponsabilidad de familia, sociedad y Estado.",
     U40, "Corresponsabilidad: empresas, comercio y personas naturales deben avisar o denunciar por cualquier medio.",
     [(L1098, T40, U40), (L1098, T40_4, U40)])

caso("C528", "La parada del bus escolar",
     "Una empresa de transporte contratada para el transporte escolar de una institución de Yopal deja a los niños de primaria de una vereda en una parada desde la cual deben cruzar solos una vía nacional con tráfico pesado. La docente de Tecnología, que acompaña la ruta una vez por semana, informa la situación al gerente. Él contesta que la empresa cumple el contrato y que lo que pase después de que los niños bajan del bus no es asunto suyo.")
item("caso", "Q654", "C528", "NOR-DERECHOS", 3, "Corresponsabilidad de las empresas: protección inmediata",
     "Con base en el artículo 40 de la Ley 1098 de 2006, lo que corresponde a la empresa es",
     [("A", "informar al rector sobre el riesgo, porque la protección de los niños fuera del bus es obligación exclusiva del Estado.",
       "Es incorrecta. Informar al rector es útil, pero el argumento es errado: el artículo 40 no deja la protección solo al Estado. Las empresas deben tomar parte activa y responder con acciones de protección inmediata, no solo trasladar el problema."),
      ("B", "mantener la parada acordada, porque después del descenso la responsabilidad de los niños es solo de sus familias.",
       "Es incorrecta. La familia tiene obligaciones, pero el artículo 40 hace corresponsables a las empresas. Mantener una parada que expone a los niños a un riesgo conocido desconoce el deber de responder ante situaciones que amenacen sus derechos."),
      ("C", "ajustar la parada para evitar el cruce y avisar a la institución, porque debe responder ante la amenaza a sus derechos.",
       "Es correcta. El artículo 40 obliga a las empresas a responder con acciones que procuren la protección inmediata ante situaciones que amenacen o menoscaben los derechos de los menores. Cambiar la parada y avisar a la institución cumple ese deber.")],
     "C",
     "El artículo 40 de la Ley 1098 de 2006 obliga a las empresas, al comercio organizado y a las personas naturales a tomar parte activa en la vigencia de los derechos de los niños, las niñas y los adolescentes, en cumplimiento de los principios de corresponsabilidad y solidaridad. Entre sus deberes está responder con acciones que procuren la protección inmediata ante situaciones que amenacen o menoscaben estos derechos. La empresa conoce un riesgo concreto y tiene en sus manos una acción inmediata: mover la parada. La opción A parece razonable porque informa, pero se queda en trasladar el problema con un argumento falso. En la CNSC, la respuesta correcta suele combinar la acción de protección inmediata con el aviso a quien corresponde.",
     U40, "Empresas corresponsables: actuar de inmediato ante una amenaza a los derechos, no solo trasladar el problema.",
     [(L1098, T40, U40), (L1098, T40_2, U40)])

caso("C529", "Familias que resuelven conflictos",
     "La Secretaría de Educación de Yopal diseña un programa para las instituciones oficiales con talleres para estudiantes y familias sobre el respeto a la dignidad, la convivencia democrática y la solución pacífica de los conflictos. En la reunión de presentación, un docente pregunta en qué obligación del Estado, según el Código de la Infancia y la Adolescencia, se fundamenta el programa.")
item("caso", "Q655", "C529", "NOR-DERECHOS", 1, "Obligaciones del Estado: formar en convivencia y solución pacífica de conflictos",
     "El programa de la Secretaría desarrolla directamente la obligación del artículo 41 de la Ley 1098 de 2006 de",
     [("A", "investigar y sancionar severamente los delitos en los cuales los niños, las niñas y los adolescentes son víctimas.",
       "Es incorrecta. Investigar y sancionar los delitos contra menores es una obligación del Estado en el artículo 41, pero corresponde a las autoridades judiciales y no describe un programa formativo de talleres para estudiantes y familias."),
      ("B", "formar a los menores y a las familias en el respeto a la dignidad y en la solución pacífica de los conflictos.",
       "Es correcta. El numeral 9 del artículo 41 obliga al Estado a formar a los niños, las niñas, los adolescentes y las familias en la cultura del respeto a la dignidad, la convivencia democrática y la solución pacífica de los conflictos."),
      ("C", "garantizar la inscripción y el trámite del registro civil de nacimiento mediante un procedimiento eficaz y gratuito.",
       "Es incorrecta. El registro civil gratuito es otra obligación del Estado en el artículo 41, pero se refiere a la identidad de los niños desde su nacimiento y no a la formación en convivencia que propone el programa.")],
     "B",
     "El artículo 41 de la Ley 1098 de 2006 enumera las obligaciones del Estado en los niveles nacional, departamental, distrital y municipal. Su numeral 9 dice que debe formar a los niños, las niñas y los adolescentes y a las familias en la cultura del respeto a la dignidad, el reconocimiento de los derechos de los demás, la convivencia democrática y los valores humanos y en la solución pacífica de los conflictos. El programa de la Secretaría de Educación, que es una entidad del Estado en el nivel municipal, coincide punto por punto con ese numeral. Las otras opciones son obligaciones reales del mismo artículo, pero con otro objeto. En la CNSC, relacione la acción del caso con el contenido específico de cada numeral.",
     U41, "Estado: formar a menores y familias en dignidad, convivencia democrática y solución pacífica de conflictos.",
     [(L1098, T41_9, U41)])

caso("C530", "La petición de décimo",
     "Valentina, estudiante de 10.° de una sede rural de Yopal, envía un derecho de petición a la Secretaría de Educación porque su sede lleva un año sin conexión a internet y no pueden hacer las actividades de Tecnología. Un funcionario le dice a la docente del área que la petición se atenderá en el turno normal, después de las de los adultos que llegaron antes, y que además debió firmarla un padre de familia.")
item("caso", "Q656", "C530", "NOR-DERECHOS", 2, "Obligaciones del Estado: trámite prevalente de las peticiones de menores",
     "Según el artículo 41 de la Ley 1098 de 2006, la respuesta del funcionario",
     [("A", "es correcta, porque todas las peticiones ante el Estado se atienden por orden de llegada, sin preferencias.",
       "Es incorrecta. El orden de llegada es la regla general, pero el numeral 7 del artículo 41 establece una excepción: las peticiones que presentan los niños, las niñas y los adolescentes para proteger sus derechos se resuelven con carácter prevalente."),
      ("B", "es incorrecta, porque el Estado debe resolver con carácter prevalente las peticiones que presentan los menores.",
       "Es correcta. El numeral 7 del artículo 41 obliga al Estado a resolver con carácter prevalente los recursos, peticiones o acciones judiciales que presenten los niños, las niñas y los adolescentes, su familia o la sociedad para proteger sus derechos."),
      ("C", "es correcta en parte, porque la petición debe atenderse primero, pero solo si la firma uno de los padres de familia.",
       "Es incorrecta. Reconoce la prevalencia, pero agrega un requisito que la norma no exige: el numeral 7 se refiere a las peticiones que presenten los propios niños, niñas y adolescentes, además de su familia o la sociedad.")],
     "B",
     "El artículo 41 de la Ley 1098 de 2006 establece las obligaciones del Estado frente a la niñez. Su numeral 7 dice que debe resolver con carácter prevalente los recursos, peticiones o acciones judiciales que presenten los niños, las niñas y los adolescentes, su familia o la sociedad para la protección de sus derechos. Esto responde a las dos afirmaciones del funcionario: la petición no va en el turno normal, sino de manera prevalente, y la puede presentar la propia estudiante. La opción C es el distractor más fino porque acepta la prevalencia pero inventa la firma de los padres. En la CNSC, los derechos de los menores prevalecen también en los trámites ante la administración.",
     U41, "Peticiones de menores: el Estado las resuelve con carácter prevalente; pueden presentarlas ellos mismos.",
     [(L1098, T41_7, U41)])

# ---------------- L162 · Ley 115 de 1994, arts. 56 a 62 ----------------
U56 = "Ley 115 de 1994, art. 56"; U57 = "Ley 115 de 1994, art. 57"; U60 = "Ley 115 de 1994, art. 60"; U62 = "Ley 115 de 1994, art. 62"; U21 = "Ley 115 de 1994, art. 21, lit. c)"
T56a = "La educación en los grupos étnicos estará orientada por los principios y fines generales de la educación establecidos en la integralidad, interculturalidad, diversidad lingüística, participación comunitaria, flexibilidad y progresividad."
T56b = "Tendrá como finalidad afianzar los procesos de identidad, conocimiento, socialización, protección y uso adecuado de la naturaleza, sistemas y prácticas comunitarias de organización, uso de las lenguas vernáculas, formación docente e investigación en todos los ámbitos de la cultura."
T57 = "En sus respectivos territorios, la enseñanza de los grupos étnicos con tradición lingüística, propia será bilingüe, tomando como fundamento escolar la lengua materna del respectivo grupo, sin detrimento de lo dispuesto en el literal c) del artículo 21 de la presente Ley."
T21c = "El desarrollo de las habilidades comunicativas básicas para leer, comprender, escribir, escuchar, hablar y expresarse correctamente en lengua castellana y también en la lengua materna, en el caso de los grupos étnicos con tradición lingüística propia"
T60 = "No podrá haber injerencia de organismos internacionales, públicos o privados en la educación de los grupos étnicos, sin la aprobación del Ministerio de Educación Nacional y sin el consentimiento de las comunidades interesadas."
T62 = "Las autoridades competentes, en concertación con los grupos étnicos, seleccionarán a los educadores que laboren en sus territorios, preferiblemente, entre los miembros de las comunidades en ellas radicados. Dichos educadores deberán acreditar formación en etnoeducación, poseer conocimientos básicos del respectivo grupo étnico, en especial de su lengua materna, además del castellano."

caso("C531", "Las guías solo en castellano",
     "Una docente de Tecnología es trasladada a una sede etnoeducativa ubicada en un resguardo indígena del Casanare, cuya comunidad conserva su lengua propia. Para su primer periodo prepara todas las guías, las explicaciones y las evaluaciones únicamente en castellano, porque, según dice, «las pruebas Saber y la vida laboral son en castellano y no hay tiempo para más».")
item("caso", "Q657", "C531", "NOR-SERV", 3, "Enseñanza bilingüe en territorios de grupos étnicos",
     "De acuerdo con el artículo 57 de la Ley 115 de 1994, la decisión de la docente debe ajustarse para que la enseñanza",
     [("A", "sea bilingüe, con fundamento escolar en la lengua materna y sin dejar de desarrollar el castellano.",
       "Es correcta. El artículo 57 dice que en sus territorios la enseñanza de los grupos con tradición lingüística propia será bilingüe, con fundamento en la lengua materna y sin detrimento del literal c) del artículo 21, que incluye el castellano."),
      ("B", "se dé solo en la lengua materna del grupo, y deje el castellano para los grados de la educación media.",
       "Es incorrecta. Reconoce la lengua materna, pero desconoce que la enseñanza es bilingüe. El literal c) del artículo 21 exige desarrollar las habilidades comunicativas en lengua castellana y también en la lengua materna, no solo en una de ellas."),
      ("C", "siga en castellano, y que la lengua materna se trabaje en espacios culturales fuera de las áreas obligatorias.",
       "Es incorrecta. Parece un punto medio, pero mantiene el castellano como base. El artículo 57 dispone lo contrario: la lengua materna del grupo es el fundamento escolar de la enseñanza, y el castellano se desarrolla junto a ella.")],
     "A",
     "El artículo 57 de la Ley 115 de 1994 dispone que, en sus respectivos territorios, la enseñanza de los grupos étnicos con tradición lingüística propia será bilingüe, tomando como fundamento escolar la lengua materna del respectivo grupo, sin detrimento de lo dispuesto en el literal c) del artículo 21. Ese literal pide desarrollar las habilidades comunicativas en lengua castellana y también en la lengua materna. Hay entonces dos condiciones: la base es la lengua materna y el castellano no se abandona. La opción B cumple la primera y olvida la segunda; la C hace lo contrario. En la CNSC, en contextos etnoeducativos la respuesta correcta integra la lengua y la cultura propias con lo común.",
     U57, "Grupos con lengua propia: enseñanza bilingüe con base en la lengua materna, sin abandonar el castellano.",
     [(L115, T57, U57), (L115, T21c, U21)])

caso("C532", "El laboratorio de la fundación extranjera",
     "Una fundación internacional ofrece a una sede etnoeducativa de un resguardo indígena del Casanare un laboratorio de computadores con un currículo digital propio, diseñado en otro país, que reemplazaría el plan de Tecnología. El rector quiere firmar el convenio esa misma semana y le pide a la docente de Tecnología que lo acompañe a la reunión.")
item("caso", "Q658", "C532", "NOR-SERV", 3, "Intervención de organismos internacionales en la etnoeducación",
     "Según el artículo 60 de la Ley 115 de 1994, la intervención de la fundación en la educación de esta comunidad",
     [("A", "puede hacerse con el consentimiento de la comunidad, porque la decisión sobre su educación le corresponde solo a ella.",
       "Es incorrecta. El consentimiento de la comunidad es indispensable, pero no basta: el artículo 60 exige también la aprobación del Ministerio de Educación Nacional. La opción toma una sola de las dos condiciones que pone la norma."),
      ("B", "puede hacerse con la aprobación del Ministerio, aunque la comunidad no la consienta, por ser un servicio público.",
       "Es incorrecta. La aprobación del Ministerio es necesaria, pero el artículo 60 exige además el consentimiento de las comunidades interesadas. Sin él, la intervención sería una injerencia que la ley no permite en la educación de los grupos étnicos."),
      ("C", "requiere la aprobación del Ministerio de Educación Nacional y también el consentimiento de la comunidad.",
       "Es correcta. El artículo 60 dice que no podrá haber injerencia de organismos internacionales, públicos o privados, en la educación de los grupos étnicos sin la aprobación del Ministerio de Educación Nacional y sin el consentimiento de las comunidades interesadas.")],
     "C",
     "El artículo 60 de la Ley 115 de 1994 establece que no podrá haber injerencia de organismos internacionales, públicos o privados en la educación de los grupos étnicos, sin la aprobación del Ministerio de Educación Nacional y sin el consentimiento de las comunidades interesadas. La norma pone dos condiciones que deben cumplirse juntas. Las opciones A y B son atractivas porque cada una menciona una condición verdadera, pero dejan por fuera la otra. Por eso el rector no puede firmar solo: se requiere el aval del Ministerio y la consulta a la comunidad. En la CNSC, cuando la norma une dos requisitos con «y», una opción que cumple solo uno de ellos es incorrecta.",
     U60, "Organismos internacionales en etnoeducación: aprobación del MEN y consentimiento de la comunidad (las dos).",
     [(L115, T60, U60)])

caso("C533", "Quiero trabajar en el resguardo",
     "Mauricio es ingeniero de sistemas y docente de Tecnología en una institución urbana de Yopal. Quiere ser trasladado a una sede etnoeducativa de un resguardo indígena del Casanare para llevar allí un proyecto de energía solar. Un compañero le dice que es imposible, porque «en los resguardos solo pueden trabajar docentes que sean miembros de la comunidad».")
item("caso", "Q659", "C533", "NOR-SERV", 3, "Selección de educadores para grupos étnicos",
     "De acuerdo con el artículo 62 de la Ley 115 de 1994, la afirmación correcta es que",
     [("A", "el compañero tiene razón, porque la ley exige que los educadores de esos territorios pertenezcan a la comunidad.",
       "Es incorrecta. La ley no lo exige: dice que la selección se hará preferiblemente entre los miembros de las comunidades radicados en esos territorios. Es una preferencia, no una prohibición para quienes no pertenecen al grupo."),
      ("B", "Mauricio podría ser seleccionado si acredita formación en etnoeducación y conoce el grupo y su lengua.",
       "Es correcta. El artículo 62 dice que los educadores se seleccionan preferiblemente entre los miembros de la comunidad y que deben acreditar formación en etnoeducación y conocimientos básicos del grupo, en especial de su lengua materna, además del castellano."),
      ("C", "Mauricio puede ser trasladado por decisión de la secretaría, porque basta su formación profesional en el área.",
       "Es incorrecta. La formación en el área no basta y la secretaría no decide sola: el artículo 62 exige que la selección se haga en concertación con los grupos étnicos y que el educador acredite formación en etnoeducación.")],
     "B",
     "El artículo 62 de la Ley 115 de 1994 dice que las autoridades competentes, en concertación con los grupos étnicos, seleccionarán a los educadores que laboren en sus territorios, preferiblemente entre los miembros de las comunidades allí radicados. También exige que esos educadores acrediten formación en etnoeducación y conocimientos básicos del respectivo grupo, en especial de su lengua materna, además del castellano. La palabra «preferiblemente» es la clave: hay prioridad para los miembros de la comunidad, pero no una exclusión de los demás. La opción A convierte la preferencia en prohibición y la C ignora la concertación y los requisitos. En la CNSC, atienda a palabras como «preferiblemente», «podrá» o «deberá».",
     U62, "Educadores en territorios étnicos: preferiblemente de la comunidad; todos con formación en etnoeducación y lengua.",
     [(L115, T62, U62)])

caso("C534", "Las nasas del caño",
     "En una sede etnoeducativa de un resguardo indígena del Casanare, la docente de Tecnología de 7.° debe proponer un proyecto del área. La comunidad pesca en los caños con nasas tejidas según técnicas transmitidas por los mayores, y el cabildo ha manifestado interés en que la escuela fortalezca esos saberes.")
item("caso", "Q660", "C534", "NOR-SERV", 2, "Principios y fines de la educación para grupos étnicos",
     "Según los principios y fines del artículo 56 de la Ley 115 de 1994, el proyecto más pertinente es",
     [("A", "reemplazar las nasas por redes industriales, para que los estudiantes conozcan técnicas de pesca más productivas.",
       "Es incorrecta. Conocer otras técnicas puede ser útil, pero reemplazar las propias desconoce la finalidad de afianzar los procesos de identidad y las prácticas comunitarias. Comparar ambas técnicas sí podría ser parte de un proyecto intercultural."),
      ("B", "analizar con los mayores el diseño y los materiales de las nasas, y documentar la técnica con los estudiantes.",
       "Es correcta. Trabajar con los mayores aplica la participación comunitaria y la interculturalidad, y documentar la técnica afianza la identidad, el conocimiento y el uso adecuado de la naturaleza, que son finalidades de la etnoeducación."),
      ("C", "aplicar el mismo proyecto de las sedes urbanas, para garantizar que todos aprendan los mismos contenidos del área.",
       "Es incorrecta. La igualdad de contenidos parece justa, pero el artículo 56 orienta la etnoeducación por la flexibilidad, la interculturalidad y la participación comunitaria. Un proyecto idéntico ignora el contexto cultural de la comunidad.")],
     "B",
     "El artículo 56 de la Ley 115 de 1994 dice que la educación en los grupos étnicos se orienta por los principios de integralidad, interculturalidad, diversidad lingüística, participación comunitaria, flexibilidad y progresividad. Su finalidad es afianzar los procesos de identidad, conocimiento, socialización, protección y uso adecuado de la naturaleza, y las prácticas comunitarias de organización. Un proyecto de Tecnología que analiza con los mayores las nasas tradicionales integra el área con esos fines: estudia un artefacto real, valora el saber de la comunidad y la hace partícipe. Las otras opciones imponen modelos externos. En la CNSC, en contextos etnoeducativos la respuesta correcta parte de los saberes y la participación de la comunidad.",
     U56, "Etnoeducación: interculturalidad, participación comunitaria y flexibilidad; afianzar identidad y saberes propios.",
     [(L115, T56a, U56), (L115, T56b, U56)])

# ---------------- DIS ----------------
U_OC39 = "Orientaciones Curriculares T&I (MEN, 2022), cap. 1, relaciones entre tecnología, informática y TIC"
T_MEDIO = "Cuando usamos la informática como medio. Por ejemplo, usamos el correo electrónico para estudiar el modo en que se envía un mail y sus diferencias con la carta de lápiz y papel."
T_MEDIO2 = "nos interesa en realidad reconocer los procesos, sistemas y modos de generación de una y otra solución, comparando su velocidad de entrega, privacidad, replicabilidad, etc."
T_MEDIO3 = "el envío del mensaje electrónico, pero no nos interesa reconocer la programación sino solo su uso como medio de transmisión"

caso("C535", "La carta y el correo",
     "La docente de Tecnología de 6.° de una institución de Yopal planea una unidad en la que los estudiantes escriben una carta en papel a un estudiante de otra sede y le envían el mismo mensaje por correo electrónico. Luego comparan cuánto tardó cada uno, quién más pudo leerlo y cuántas copias se podían hacer. Un colega le dice que eso no es informática, porque los estudiantes no están programando nada.")
item("caso", "Q661", "C535", "DIS-DIDAC", 2, "La informática como medio: comparar soluciones analógicas y digitales",
     "Según las Orientaciones Curriculares de Tecnología e Informática, en esta unidad la informática se usa",
     [("A", "como objeto de estudio, porque los estudiantes deben comprender cómo está programado el servidor de correo.",
       "Es incorrecta. Cuando la informática es objeto de estudio interesa cómo funciona el sistema por dentro. En esta unidad no se busca entender la programación del correo, sino compararlo con la carta como solución tecnológica."),
      ("B", "como medio, porque el interés es comparar los procesos de la carta y del correo, no su programación.",
       "Es correcta. Las Orientaciones ponen este mismo ejemplo: usar el correo electrónico para estudiar sus diferencias con la carta, comparando velocidad de entrega, privacidad y replicabilidad, sin interesarse por la programación."),
      ("C", "como recurso de apoyo, porque el correo electrónico solo facilita la entrega de las tareas de la unidad.",
       "Es incorrecta. Si el correo solo sirviera para entregar tareas, sería un recurso de apoyo. Aquí el correo y la carta son lo que se analiza: los estudiantes comparan sus procesos y sistemas, que es el uso de la informática como medio.")],
     "B",
     "Las Orientaciones Curriculares de Tecnología e Informática (MEN, 2022) describen varios modos de relación entre tecnología, informática y TIC. Uno de ellos es usar la informática como medio, y su ejemplo es casi idéntico al caso: usar el correo electrónico para estudiar cómo se envía un mensaje y sus diferencias con la carta de lápiz y papel, comparando velocidad de entrega, privacidad y replicabilidad. El documento aclara que en ese caso no interesa reconocer la programación, sino solo su uso como medio de transmisión. Por eso la objeción del colega no se sostiene. En la CNSC, identifique si la informática es objeto de estudio, medio o recurso según lo que realmente se analiza en la actividad.",
     U_OC39, "Informática como medio: se compara la solución digital con la analógica; no se estudia su programación.",
     [(OC, T_MEDIO, U_OC39), (OC, T_MEDIO2, U_OC39), (OC, T_MEDIO3, U_OC39)])

U_G30_1011 = "Guía 30 MEN, desempeños de 10.° a 11.°, Naturaleza y evolución de la tecnología"
T_REAL = "Analizo los sistemas de control basados en la realimentación de artefactos y procesos, y explico su funcionamiento y efecto."

caso("C536", "La incubadora de la granja",
     "En 10.° de una institución agropecuaria de Yopal, la docente de Tecnología quiere trabajar con la incubadora de huevos de la granja escolar. La incubadora tiene un sensor que mide la temperatura y un controlador que enciende o apaga una resistencia para mantenerla cerca de un valor fijado. La docente debe escoger la actividad central de la unidad.")
item("caso", "Q662", "C536", "DIS-SIST", 3, "Analizar sistemas de control basados en realimentación",
     "La actividad más coherente con el desempeño de 10.° y 11.° de la Guía 30 sobre sistemas de control es",
     [("A", "que los estudiantes elaboren un inventario de las partes de la incubadora, con sus materiales y sus costos.",
       "Es incorrecta. Un inventario de partes, materiales y costos describe los componentes, pero no analiza cómo se relacionan ni cómo la información de la temperatura vuelve al controlador. Sería útil para un desempeño sobre materiales o costos."),
      ("B", "que los estudiantes programen la resistencia para encenderse cada media hora durante un tiempo fijo.",
       "Es incorrecta. Programar un encendido por tiempo parece una actividad avanzada, pero es un control sin realimentación: la resistencia actúa sin tener en cuenta la temperatura medida. Así no se analiza el sistema de control que pide el desempeño."),
      ("C", "que los estudiantes expliquen cómo el sensor informa la temperatura y qué ocurre si el sensor deja de medir.",
       "Es correcta. Explicar cómo el sensor informa la temperatura al controlador y qué pasa cuando falla analiza el sistema de control basado en realimentación y explica su funcionamiento y su efecto, como pide la Guía 30.")],
     "C",
     "Para los grados 10.° y 11.°, la Guía 30 incluye el desempeño «Analizo los sistemas de control basados en la realimentación de artefactos y procesos, y explico su funcionamiento y efecto». En la incubadora, la realimentación ocurre cuando el sensor mide la temperatura y esa información vuelve al controlador, que decide encender o apagar la resistencia. Explicar ese ciclo y lo que pasa si el sensor falla cubre las dos partes del desempeño: funcionamiento y efecto. La opción B es el distractor más fuerte porque implica programar, pero un encendido por tiempo no usa la información de la salida. En la CNSC, distinga el control con realimentación del control por tiempo.",
     U_G30_1011, "Realimentación: la información de la salida vuelve al controlador; un encendido por tiempo no la usa.",
     [(G30, T_REAL, U_G30_1011)])

U_OC51 = "Orientaciones Curriculares T&I (MEN, 2022), formas de pensar en T&I: pensamiento tecnológico"
T_PT = "Materializar el diseño a través de construcciones tecnológicas adecuadas, por ejemplo, programar para obtener una aplicación de software, usar herramientas y materiales de madera para obtener un armario y, finalmente, f) Evaluar la solución, su factibilidad y utilidad en relación con el problema que se previó resolver."

caso("C537", "El filtro ya está listo",
     "En 9.° de una institución de Yopal, un equipo de estudiantes identificó que el agua del tanque de la sede rural llega turbia, definió las variables del problema, diseñó un filtro con arena, carbón y grava, planeó su fabricación y lo construyó. Al terminar la construcción, el equipo le dice a la docente de Tecnología que el proyecto está completo y que quieren pasar a otro tema.")
item("caso", "Q663", "C537", "DIS-DISENO", 2, "Fases del pensamiento tecnológico: evaluar la solución",
     "De acuerdo con el pensamiento tecnológico descrito en las Orientaciones Curriculares, lo que falta al equipo es",
     [("A", "planear los procedimientos, para escribir el paso a paso que otros equipos deberían seguir al fabricarlo.",
       "Es incorrecta. Planear es una fase del pensamiento tecnológico, pero el equipo ya la cumplió antes de construir. Escribir instrucciones para otros puede ser útil, pero no reemplaza la fase final que las Orientaciones señalan."),
      ("B", "evaluar la solución, para comprobar su factibilidad y su utilidad frente al problema del agua turbia.",
       "Es correcta. Según las Orientaciones, después de materializar el diseño, el pensamiento tecnológico termina con evaluar la solución, su factibilidad y utilidad en relación con el problema que se previó resolver."),
      ("C", "conceptualizar las variables, para describir con más precisión los materiales que se usaron en el filtro.",
       "Es incorrecta. Conceptualizar las variables es una fase previa al diseño, y el equipo ya la cumplió. Describir con más precisión los materiales no comprueba si el filtro resuelve el problema del agua turbia del tanque.")],
     "B",
     "Las Orientaciones Curriculares de Tecnología e Informática describen el pensamiento tecnológico en seis momentos: problematizar, conceptualizar las variables, diseñar, planear, materializar el diseño y, finalmente, evaluar la solución, su factibilidad y utilidad en relación con el problema que se previó resolver. El equipo ya identificó el problema, definió variables, diseñó, planeó y construyó el filtro, así que solo falta la evaluación: comprobar si el agua sale más clara y si el filtro es viable para el tanque. Las opciones A y C nombran fases reales, pero ya cumplidas. En la CNSC, recuerde que un proyecto tecnológico no termina con el producto construido, sino con su evaluación frente al problema.",
     U_OC51, "Pensamiento tecnológico: el proceso termina al evaluar la solución frente al problema, no al construirla.",
     [(OC, T_PT, U_OC51)])

# ---------------- PSI ----------------
T_PSI = "Estas competencias son: liderazgo; comunicación y relaciones interpersonales; trabajo en equipo; negociación y mediación; compromiso social e institucional; iniciativa; y orientación al logro."
T_F18 = "Apoyar las estrategias para la resolución de conflictos entre los estudiantes, teniendo como referente el manual de convivencia de la institución."

caso("C538", "¿Quién programa el robot?",
     "Dos estudiantes de 9.° del semillero de robótica de una institución de Yopal discuten en voz alta durante la clase de Tecnología porque ambos quieren encargarse de programar el robot para el torneo departamental. Cada uno dice que el otro «no sabe nada» y el resto del equipo está detenido esperando que se pongan de acuerdo. No ha habido agresiones físicas ni ofensas graves.")
item("caso", "Q664", "C538", "PSI-NEGM", 2, "Negociación y mediación en un conflicto entre estudiantes",
     "La actuación de la docente que mejor demuestra la competencia de negociación y mediación es",
     [("A", "decidir ella quién programa, según las notas del periodo, para que el equipo pueda avanzar sin perder más tiempo.",
       "Es incorrecta. Decidir por ellos resuelve rápido el bloqueo, pero no es mediación: impone una salida sin que los estudiantes expresen sus intereses ni construyan un acuerdo. Sería pertinente solo si el diálogo ya se hubiera agotado."),
      ("B", "remitir a los dos a coordinación, para que el conflicto se trate según lo que establece el manual de convivencia.",
       "Es incorrecta. Seguir el manual es importante, pero esta es una discusión sin agresiones que la docente puede mediar en el aula. Remitirla de inmediato a coordinación evita el conflicto en lugar de manejarlo y le quita a los estudiantes la oportunidad de acordar."),
      ("C", "escuchar a cada uno, ayudarlos a ver el interés común y acordar con ellos roles y turnos para la programación.",
       "Es correcta. Escuchar a las partes, identificar el interés común, que es ganar el torneo, y construir con ellos un acuerdo sobre roles y turnos es lo que caracteriza la negociación y la mediación como competencia comportamental del docente.")],
     "C",
     "La Resolución 3842 de 2022 incluye la negociación y la mediación entre las competencias comportamentales del docente, y entre sus funciones está apoyar las estrategias para la resolución de conflictos entre los estudiantes, teniendo como referente el manual de convivencia. Mediar no es decidir por las partes ni trasladar el problema: es facilitar que ellas expresen sus intereses, reconozcan lo que tienen en común y construyan un acuerdo. En el caso, ambos estudiantes quieren que el equipo gane, y repartir roles y turnos les permite aportar. La opción A impone y la B escala un conflicto que no lo exige. En la CNSC, ante conflictos sin agresión, la respuesta correcta suele ser el diálogo y el acuerdo construido por las partes.",
     "Res. 3842 de 2022 (competencia comportamental: negociación y mediación; función 18 del docente de aula).", "Mediar: escuchar a las partes, encontrar el interés común y construir con ellas el acuerdo.",
     [(R3842, T_PSI, "Resolución 3842 de 2022, competencias comportamentales"),
      (R3842, T_F18, "Resolución 3842 de 2022, 2.1.3 Funciones del docente de aula, num. 18")])

lote = {"id": "2026-12-13", "fecha": "2026-12-13", "casos": casos, "fichas": [ficha], "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-13.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(casos), "casos ·", len(items), "ítems")
