"""Lote 2026-12-24 (lecturas L204, L205, L206, L207, L208; ficha F67 sobre L208; NOR-SERV, NOR-DERECHOS)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L1098 = "ley_1098_2006"; L115 = "ley_115_1994"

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


# ---------------- L204 · Ley 115 de 1994, arts. 157 a 158 ----------------
U157 = "Ley 115 de 1994, art. 157"; U158 = "Ley 115 de 1994, art. 158"
T157a = "Ser órgano consultivo permanente en materias relacionadas con la prestación y organización del servicio público de la educación;"
T157b = "Proponer al Gobierno Nacional políticas, programas y proyectos conducentes al mejoramiento de la calidad, cobertura y gestión del servicio educativo;"
T157c = "Formular propuestas al Gobierno Nacional sobre proyectos de ley y reglamentaciones que faciliten el cabal desarrollo de la educación;"
T158b = "Verificar que los currículos que presenten las instituciones educativas, individualmente o por asociaciones de instituciones, se ajusten a los criterios establecidos por la presente ley, previo estudio y recomendación de la Secretaría de Educación respectiva o del organismo que haga sus veces;"
T158d = "Aprobar planes de profesionalización, especialización, actualización y perfeccionamiento para el personal docente y administrativo que presente la Secretaría de Educación, o el organismo que haga sus veces, de acuerdo con las necesidades de la región;"
T158g = "Emitir concepto previo para los traslados del personal docente y administrativo entre los municipios del departamento o dentro del distrito"
T158a = "Verificar que las políticas, objetivos, metas y planes que trace el Ministerio de Educación Nacional, con la asesoría de la Junta Nacional de Educación, June, se cumplan cabalmente en el departamento o en el distrito;"

caso("C721", "Una propuesta nacional de conectividad",
     "En un foro virtual con docentes de todo el país, la docente de Tecnología de una institución oficial de Yopal escucha que la Junta Nacional de Educación (JUNE) estudia una propuesta para mejorar la cobertura y la calidad de la conectividad escolar. Un colega afirma que la JUNE «ejecuta directamente los programas en los colegios»; otro sostiene que «solo puede opinar si el Congreso se lo pide». Ella revisa las funciones que le asigna la Ley 115 de 1994.")
item("caso", "Q847", "C721", "NOR-SERV", 2, "Funciones generales de la Junta Nacional de Educación",
     "Según el artículo 157 de la Ley 115 de 1994, frente a la propuesta de conectividad, a la JUNE le corresponde",
     [("A", "ejecutar en los colegios los programas de conectividad que apruebe, con recursos que le gira el Ministerio.",
       "Es incorrecta. Es la idea del primer colega. El artículo 157 no asigna a la JUNE la ejecución de programas en los colegios; la define como órgano consultivo permanente que propone al Gobierno Nacional políticas, programas y proyectos para mejorar el servicio."),
      ("B", "proponer al Gobierno Nacional programas y proyectos para mejorar la calidad y la cobertura del servicio.",
       "Es correcta. El literal b) del artículo 157 asigna a la JUNE proponer al Gobierno Nacional políticas, programas y proyectos conducentes al mejoramiento de la calidad, cobertura y gestión del servicio educativo, que es lo que hace con la propuesta de conectividad."),
      ("C", "emitir conceptos sobre conectividad escolar solo cuando el Congreso de la República se lo solicite.",
       "Es incorrecta. Es la idea del segundo colega. El artículo 157 la define como órgano consultivo permanente en materias del servicio educativo y le permite proponer por iniciativa propia; no condiciona su actuación a una solicitud del Congreso.")],
     "B",
     "El artículo 157 de la Ley 115 de 1994 enumera las funciones generales de la Junta Nacional de Educación. Entre ellas están ser órgano consultivo permanente en materias de prestación y organización del servicio público educativo; proponer al Gobierno Nacional políticas, programas y proyectos conducentes al mejoramiento de la calidad, cobertura y gestión del servicio; formular propuestas sobre proyectos de ley y reglamentaciones; y plantear acciones de investigación. Ninguna de esas funciones es ejecutar programas en los colegios, y su papel consultivo es permanente, no sujeto a una petición del Congreso. En la CNSC, distinga los órganos que proponen y asesoran de los que ejecutan.",
     U157, "JUNE: órgano consultivo permanente; propone al Gobierno políticas y programas de calidad, cobertura y gestión.",
     [(L115, T157b, U157), (L115, T157a, U157), (L115, T157c, U157)])

caso("C722", "El currículo de una asociación de colegios",
     "Cuatro instituciones oficiales de Casanare se asociaron y construyeron un currículo común de Tecnología e Informática con énfasis en programación y robótica. Quieren que la Junta Departamental de Educación verifique que el currículo se ajusta a los criterios de la Ley 115 de 1994. Un rector propone radicarlo directamente en la Junta esa misma semana; otro dice que la Junta no revisa currículos presentados por asociaciones, sino solo los de cada colegio por separado.")
item("caso", "Q848", "C722", "NOR-SERV", 3, "Verificación de currículos por la Junta Departamental de Educación",
     "Según el artículo 158 de la Ley 115 de 1994, la Junta Departamental verifica que el currículo se ajuste a la ley",
     [("A", "previo estudio y recomendación de la Secretaría de Educación, aunque lo presente una asociación de colegios.",
       "Es correcta. El literal b) del artículo 158 asigna a la Junta verificar que los currículos que presenten las instituciones, individualmente o por asociaciones, se ajusten a la ley, previo estudio y recomendación de la Secretaría de Educación respectiva."),
      ("B", "de manera directa y sin trámite previo, porque lo presenta una asociación de varias instituciones educativas.",
       "Es incorrecta. Es la propuesta del primer rector. Acierta en que la Junta revisa currículos de asociaciones, pero el literal b) del artículo 158 exige el estudio y la recomendación previos de la Secretaría de Educación respectiva o del organismo que haga sus veces."),
      ("C", "solo si cada institución lo presenta por separado, porque la norma no contempla currículos de asociaciones.",
       "Es incorrecta. Es la idea del segundo rector. El literal b) del artículo 158 menciona expresamente los currículos que presenten las instituciones individualmente o por asociaciones de instituciones; no exige que cada colegio lo radique por separado.")],
     "A",
     "El artículo 158 de la Ley 115 de 1994 crea en cada departamento y distrito una Junta de Educación. Su literal b) le asigna verificar que los currículos que presenten las instituciones educativas, individualmente o por asociaciones de instituciones, se ajusten a los criterios de la ley, previo estudio y recomendación de la Secretaría de Educación respectiva o del organismo que haga sus veces. El caso tiene dos condiciones: quién presenta (una asociación, que la norma admite) y qué trámite previo se necesita (el estudio de la Secretaría). Cada distractor acierta o falla en una de ellas. En la CNSC, verifique todas las condiciones de la norma, no solo la primera.",
     U158, "Junta Departamental: verifica currículos de instituciones o asociaciones, previo estudio de la Secretaría.",
     [(L115, T158b, U158)])

caso("C723", "Un plan de actualización en pensamiento computacional",
     "La Secretaría de Educación de Casanare diseñó un plan de actualización en pensamiento computacional para los docentes de Tecnología del departamento, de acuerdo con las necesidades detectadas en la región. Antes de ponerlo en marcha, debe someterlo a la instancia que lo aprueba según la Ley 115 de 1994. En una reunión, la docente de Tecnología escucha que el plan lo aprueba la JUNE y, en otra versión, que lo aprueba cada consejo académico.")
item("caso", "Q849", "C723", "NOR-SERV", 2, "Aprobación de planes de formación docente en el departamento",
     "Según el artículo 158 de la Ley 115 de 1994, el plan de actualización que presenta la Secretaría lo aprueba",
     [("A", "la Junta Nacional de Educación, que propone al Gobierno los programas para mejorar la calidad educativa.",
       "Es incorrecta. La JUNE propone al Gobierno Nacional políticas y programas, según el artículo 157, pero no aprueba los planes departamentales. El literal d) del artículo 158 asigna esa aprobación a la Junta Departamental de Educación."),
      ("B", "el consejo académico de cada institución, que organiza la formación de sus docentes según el plan de estudios.",
       "Es incorrecta. El consejo académico actúa dentro de cada colegio, pero el plan es departamental y lo presenta la Secretaría. Según el literal d) del artículo 158, los planes de actualización del personal docente los aprueba la Junta Departamental."),
      ("C", "la Junta Departamental de Educación, que aprueba planes de actualización del personal docente de la región.",
       "Es correcta. El literal d) del artículo 158 asigna a la Junta Departamental aprobar planes de profesionalización, especialización, actualización y perfeccionamiento del personal docente que presente la Secretaría, de acuerdo con las necesidades de la región.")],
     "C",
     "El literal d) del artículo 158 de la Ley 115 de 1994 asigna a las Juntas Departamentales y Distritales de Educación la función de aprobar planes de profesionalización, especialización, actualización y perfeccionamiento para el personal docente y administrativo que presente la Secretaría de Educación, o el organismo que haga sus veces, de acuerdo con las necesidades de la región. El plan del caso cumple esas características: lo presenta la Secretaría, es de actualización y responde a necesidades regionales. La JUNE actúa en el nivel nacional como órgano consultivo y el consejo académico dentro de cada colegio. En la CNSC, relacione quién presenta y quién aprueba según el nivel territorial.",
     U158, "Junta Departamental: aprueba los planes de actualización docente que presenta la Secretaría de Educación.",
     [(L115, T158d, U158), (L115, T158a, U158)])

caso("C724", "Traslado de Aguazul a Yopal",
     "Un docente de Tecnología vinculado a una institución oficial de Aguazul solicita traslado a una institución de Yopal, ambos municipios del departamento de Casanare. En la sala de profesores, una colega dice que el traslado lo decide sin más trámite el rector del colegio de destino; otro sostiene que, por tratarse de dos municipios, debe gestionarlo el Ministerio de Educación Nacional. El docente revisa qué papel le asigna la Ley 115 de 1994 a la Junta Departamental de Educación.")
item("caso", "Q850", "C724", "NOR-SERV", 3, "Concepto previo de la Junta Departamental para traslados entre municipios",
     "Según el artículo 158 de la Ley 115 de 1994, para un traslado entre municipios del mismo departamento, la Junta Departamental",
     [("A", "solicita al Ministerio de Educación que gestione el traslado, porque el docente cambia de municipio.",
       "Es incorrecta. Es una verdad a medias: el literal g) del artículo 158 sí prevé solicitar al Ministerio que gestione traslados, pero solo entre departamentos y distritos. Para traslados entre municipios del mismo departamento, la Junta emite concepto previo."),
      ("B", "emite concepto previo para el traslado del docente entre los municipios del mismo departamento.",
       "Es correcta. El literal g) del artículo 158 asigna a la Junta Departamental emitir concepto previo para los traslados del personal docente y administrativo entre los municipios del departamento, como ocurre entre Aguazul y Yopal."),
      ("C", "no interviene, porque el traslado lo decide el rector de la institución que recibirá al docente.",
       "Es incorrecta. Es la idea de la primera colega. El rector no decide los traslados entre municipios, y el literal g) del artículo 158 da a la Junta Departamental un papel expreso: emitir concepto previo para los traslados entre municipios del departamento.")],
     "B",
     "El literal g) del artículo 158 de la Ley 115 de 1994 distingue dos situaciones. Para los traslados del personal docente y administrativo entre los municipios del departamento o dentro del distrito, la Junta Departamental emite concepto previo. Para los traslados entre departamentos y distritos, solicita al Ministerio de Educación Nacional que los gestione, conforme a la Ley 60 de 1993, el Estatuto Docente y la Carrera Administrativa. Aguazul y Yopal están en el mismo departamento, de modo que corresponde el concepto previo. El distractor del Ministerio usa la regla correcta en el supuesto equivocado. En la CNSC, identifique primero el supuesto (municipios o departamentos) y después la regla.",
     U158, "Traslado entre municipios del departamento: concepto previo de la Junta; entre departamentos: se pide al Ministerio.",
     [(L115, T158g, U158)])

# ---------------- L205 · Ley 1098 de 2006, arts. 89 (num. 14 a 17) a 92 ----------------
U89 = "Ley 1098 de 2006, art. 89"; U90 = "Ley 1098 de 2006, art. 90"; U92 = "Ley 1098 de 2006, art. 92"
T89_14 = "Recibir las quejas y denuncias de la ciudadanía sobre amenazas o vulneraciones de los derechos del niño, niña o adolescente, actuar de manera inmediata para garantizar los derechos amenazados y para prevenir su vulneración cuando sea del caso, o correr traslado a las autoridades competentes."
T89_15 = "Garantizar los derechos de los niños, niñas y adolescentes en todos los procedimientos policiales."
T90a = "La Dirección General de la Policía Nacional creará e integrará en el programa académico de las escuelas de formación de la Policía, para ingreso y ascensos, con carácter obligatorio, la formación y capacitación en derechos de la infancia y la adolescencia"
T90b = "El Instituto Colombiano de Bienestar Familiar, en coordinación con la Dirección Nacional de Escuelas de la Policía Nacional, organizará los cursos necesarios para capacitar los miembros de la Policía de Infancia y Adolescencia."
T92a = "el personal de la Policía de Infancia y Adolescencia deberá tener estudios profesionales en áreas relacionadas con las ciencias humanas y sociales, tener formación y capacitación en derechos humanos y legislación de la infancia y la adolescencia"
T92b = "Salvo circunstancias excepcionales determinadas por la Dirección General de la Policía, los miembros de la Policía de Infancia y Adolescencia que hayan sido seleccionados y capacitados en la especialidad, no podrán ser destinados a actividades diferentes a las señaladas en el presente Código."

caso("C725", "La queja en el parque",
     "Un sábado, durante una salida pedagógica de 7.° para fotografiar con tabletas el patrimonio arquitectónico de Yopal, la docente de Tecnología observa en un parque a un adulto que obliga a un niño de unos ocho años a vender dulces entre los carros mientras lo amenaza. Ella se acerca a una patrulla de la Policía de Infancia y Adolescencia y presenta la queja. Un acompañante opina que la Policía solo puede tomar nota y esperar a que actúe la Comisaría el lunes.")
item("caso", "Q851", "C725", "NOR-DERECHOS", 2, "Actuación inmediata de la Policía ante quejas de vulneración de derechos",
     "Según el numeral 14 del artículo 89 de la Ley 1098 de 2006, ante la queja de la docente, la Policía debe",
     [("A", "recibir la queja, actuar de inmediato para garantizar los derechos amenazados o trasladarla a la autoridad competente.",
       "Es correcta. El numeral 14 del artículo 89 asigna a la Policía recibir las quejas y denuncias sobre amenazas o vulneraciones de derechos de los niños, actuar de manera inmediata para garantizarlos o correr traslado a las autoridades competentes."),
      ("B", "registrar la queja y remitirla a la Comisaría de Familia, que es la única autoridad que puede actuar en el caso.",
       "Es incorrecta. Es la opinión del acompañante. El numeral 14 del artículo 89 sí permite correr traslado a las autoridades competentes, pero también obliga a la Policía a actuar de manera inmediata para garantizar los derechos amenazados."),
      ("C", "recibir la queja solo si la presenta el padre o la madre del niño, porque la docente no tiene vínculo con él.",
       "Es incorrecta. El numeral 14 del artículo 89 se refiere a las quejas y denuncias de la ciudadanía, sin exigir parentesco con el niño. La docente, como cualquier ciudadano, puede presentar la queja y la Policía debe recibirla y actuar.")],
     "A",
     "El numeral 14 del artículo 89 de la Ley 1098 de 2006 asigna a la Policía Nacional, y en especial a la Policía de Infancia y Adolescencia, la función de recibir las quejas y denuncias de la ciudadanía sobre amenazas o vulneraciones de los derechos del niño, niña o adolescente, actuar de manera inmediata para garantizar los derechos amenazados y prevenir su vulneración cuando sea del caso, o correr traslado a las autoridades competentes. El numeral 15 agrega que debe garantizar sus derechos en todos los procedimientos policiales. Por eso, la Policía no se limita a tomar nota. En la CNSC, ante una amenaza actual a un niño, privilegie la actuación inmediata de la autoridad.",
     U89, "Policía: recibe quejas de la ciudadanía, actúa de inmediato para garantizar derechos o corre traslado.",
     [(L1098, T89_14, U89), (L1098, T89_15, U89)])

caso("C726", "Charla sobre la Policía de Infancia",
     "En 10.°, los estudiantes preparan un pódcast sobre las autoridades que protegen a la niñez. Un equipo entrevista a un estudiante de derecho que asegura que «cualquier agente puede pasar a la Policía de Infancia y Adolescencia sin estudios adicionales». La docente de Tecnología, que acompaña la edición del pódcast, pide verificar en el Código de la Infancia y la Adolescencia qué calidades se exigen a ese personal antes de publicar el episodio.")
item("caso", "Q852", "C726", "NOR-DERECHOS", 1, "Calidades del personal de la Policía de Infancia y Adolescencia",
     "Según el artículo 92 de la Ley 1098 de 2006, además de los requisitos de ley, el personal de la Policía de Infancia y Adolescencia debe",
     [("A", "acreditar experiencia mínima en patrullaje urbano y un curso básico de primeros auxilios con niños.",
       "Es incorrecta. El artículo 92 no menciona experiencia en patrullaje ni un curso de primeros auxilios. Exige estudios profesionales en áreas de ciencias humanas y sociales y formación en derechos humanos y legislación de la infancia y la adolescencia."),
      ("B", "tener estudios profesionales en ciencias humanas y sociales y formación en legislación de la infancia.",
       "Es correcta. El artículo 92 exige al personal de la Policía de Infancia y Adolescencia estudios profesionales en áreas relacionadas con las ciencias humanas y sociales y formación y capacitación en derechos humanos y legislación de la infancia y la adolescencia."),
      ("C", "cumplir únicamente los requisitos generales de la Policía, sin ninguna formación profesional adicional.",
       "Es incorrecta. Es la afirmación del entrevistado. El artículo 92 dispone que, además de los requisitos de la ley y los reglamentos, ese personal debe tener estudios profesionales en ciencias humanas y sociales y formación en derechos de la infancia.")],
     "B",
     "El artículo 92 de la Ley 1098 de 2006 fija las calidades de la Policía de Infancia y Adolescencia. Además de los requisitos establecidos en la ley y en los reglamentos, su personal deberá tener estudios profesionales en áreas relacionadas con las ciencias humanas y sociales, y formación y capacitación en derechos humanos y legislación de la infancia y la adolescencia, en procedimientos de atención y en otras materias que permitan la protección integral. Por eso, la afirmación del entrevistado es falsa y el episodio debe corregirse. Verificar la fuente antes de publicar es, además, una práctica de ciudadanía digital. En la CNSC, reconozca que la protección de la niñez exige personal especializado.",
     U92, "Policía de Infancia: estudios profesionales en ciencias humanas y sociales y formación en derechos de la infancia.",
     [(L1098, T92a, U92)])

caso("C727", "El agente que ya no viene",
     "Un agente de la Policía de Infancia y Adolescencia, seleccionado y capacitado en la especialidad, acompañaba cada semana el proyecto de seguridad digital que lidera la docente de Tecnología en una institución oficial de Yopal. Un día informa que su comandante de estación lo asignó de forma permanente a controles de tránsito en la vía al aeropuerto. La rectora quiere saber si esa reasignación se ajusta al Código de la Infancia y la Adolescencia.")
item("caso", "Q853", "C727", "NOR-DERECHOS", 3, "Destinación exclusiva del personal especializado de Infancia y Adolescencia",
     "Según el artículo 92 de la Ley 1098 de 2006, la reasignación permanente del agente a controles de tránsito",
     [("A", "es válida, porque cada comandante de estación decide libremente las actividades de los agentes a su cargo.",
       "Es incorrecta. El artículo 92 limita esa decisión: los miembros seleccionados y capacitados en la especialidad no pueden destinarse a otras actividades, y las excepciones solo las determina la Dirección General, no cada comandante de estación."),
      ("B", "es válida solo si el agente acepta el cambio por escrito, porque se trata de una decisión que lo afecta.",
       "Es incorrecta. El artículo 92 no hace depender la destinación del consentimiento del agente. Establece que no podrá destinarse a actividades diferentes a las del Código, salvo circunstancias excepcionales determinadas por la Dirección General de la Policía."),
      ("C", "no se ajusta, salvo que obedezca a circunstancias excepcionales determinadas por la Dirección General.",
       "Es correcta. El artículo 92 dispone que, salvo circunstancias excepcionales determinadas por la Dirección General de la Policía, los miembros de la Policía de Infancia y Adolescencia seleccionados y capacitados en la especialidad no podrán destinarse a otras actividades.")],
     "C",
     "El artículo 92 de la Ley 1098 de 2006, además de fijar las calidades de la Policía de Infancia y Adolescencia, protege la especialización de su personal: salvo circunstancias excepcionales determinadas por la Dirección General de la Policía, los miembros que hayan sido seleccionados y capacitados en la especialidad no podrán ser destinados a actividades diferentes a las señaladas en el Código. El caso exige dos pasos: reconocer la regla general (no se destinan a otras actividades) e identificar quién puede autorizar la excepción (la Dirección General, no el comandante de estación). Los distractores trasladan la decisión a otra persona. En la CNSC, cuando una norma tenga excepción, fíjese en quién la determina.",
     U92, "Personal especializado de Infancia: no se destina a otras actividades, salvo excepción que fije la Dirección General.",
     [(L1098, T92b, U92), (L1098, T92a, U92)])

caso("C728", "Los cursos para la Policía de Infancia",
     "La docente de Tecnología de una institución oficial de Yopal participa en una mesa municipal de protección de la niñez. Allí se discute quién organiza los cursos para capacitar a los miembros de la Policía de Infancia y Adolescencia en temas como la protección de niños en entornos digitales. Un funcionario municipal propone que los organice la secretaría de educación con los docentes; otro afirma que esa capacitación es asunto exclusivo de cada estación de policía.")
item("caso", "Q854", "C728", "NOR-DERECHOS", 2, "Capacitación de la Policía de Infancia y Adolescencia",
     "Según el artículo 90 de la Ley 1098 de 2006, los cursos para capacitar a los miembros de la Policía de Infancia y Adolescencia los organiza",
     [("A", "el ICBF, en coordinación con la Dirección Nacional de Escuelas de la Policía Nacional.",
       "Es correcta. El artículo 90 dispone que el Instituto Colombiano de Bienestar Familiar, en coordinación con la Dirección Nacional de Escuelas de la Policía Nacional, organizará los cursos necesarios para capacitar a los miembros de la Policía de Infancia y Adolescencia."),
      ("B", "la secretaría de educación municipal, en coordinación con los docentes de las instituciones oficiales.",
       "Es incorrecta. Es la propuesta del primer funcionario. Los docentes pueden aportar desde la corresponsabilidad, pero el artículo 90 asigna la organización de esos cursos al ICBF en coordinación con la Dirección Nacional de Escuelas de la Policía Nacional."),
      ("C", "cada estación de policía de forma autónoma, según las necesidades que identifique su comandante.",
       "Es incorrecta. Es la idea del segundo funcionario. El artículo 90 no deja la capacitación a cada estación: dispone que la organizan el ICBF y la Dirección Nacional de Escuelas, y que la formación en derechos de la infancia es obligatoria en las escuelas policiales.")],
     "A",
     "El artículo 90 de la Ley 1098 de 2006 establece la obligación de formación y capacitación de la Policía. La Dirección General de la Policía Nacional debe integrar en el programa académico de sus escuelas de formación, para ingreso y ascensos y con carácter obligatorio, la formación en derechos de la infancia y la adolescencia, desarrollo infantil y procedimientos de atención y protección integral. Además, el ICBF, en coordinación con la Dirección Nacional de Escuelas de la Policía Nacional, organizará los cursos necesarios para capacitar a los miembros de la Policía de Infancia y Adolescencia. Por eso, ni la secretaría de educación ni cada estación tienen esa función. En la CNSC, identifique la entidad que la norma nombra expresamente.",
     U90, "Cursos para la Policía de Infancia: los organiza el ICBF con la Dirección Nacional de Escuelas de la Policía.",
     [(L1098, T90b, U90), (L1098, T90a, U90)])

# ---------------- L206 · Ley 115 de 1994, arts. 159 a 161 ----------------
U159 = "Ley 115 de 1994, art. 159"; U161 = "Ley 115 de 1994, art. 161"
T159_1 = "El Gobernador del departamento o su delegado quien la presidirá."
T159_7 = "Dos representantes de los educadores designados por la organización sindical de educadores que acredite el mayor número de afiliados en el departamento."
T159_5 = "El Representante del Ministro de Educación Nacional."
T161c = "Coordinar y asesorar a las instituciones educativas para la elaboración y desarrollo del currículo;"
T161g = "Recomendar la construcción, dotación y mantenimiento de las instituciones educativas estatales que funcionen en su municipio;"
T161b = "Fomentar, evaluar y controlar el servicio educativo en su municipio;"

caso("C729", "La sesión de la Junta Departamental",
     "En 9.°, los estudiantes diseñan en una hoja de cálculo la ficha de cada miembro de la Junta Departamental de Educación de Casanare para una exposición sobre participación. Al llenar la casilla «preside», un equipo escribe «el Secretario de Educación Departamental» y otro «el Representante del Ministro de Educación». La docente de Tecnología pide verificar la composición en la Ley 115 de 1994.")
item("caso", "Q855", "C729", "NOR-SERV", 1, "Presidencia de la Junta Departamental de Educación",
     "Según el artículo 159 de la Ley 115 de 1994, la Junta Departamental de Educación la preside",
     [("A", "el Secretario de Educación Departamental, que es uno de los miembros que fija la ley.",
       "Es incorrecta. Es la idea del primer equipo. El Secretario de Educación Departamental integra la Junta, según el numeral 2 del artículo 159, pero la norma asigna la presidencia al Gobernador del departamento o a su delegado."),
      ("B", "el Representante del Ministro de Educación, que es uno de los miembros que fija la ley.",
       "Es incorrecta. Es la idea del segundo equipo. El Representante del Ministro de Educación Nacional es miembro de la Junta, según el numeral 5 del artículo 159, pero no la preside: la preside el Gobernador o su delegado."),
      ("C", "el Gobernador del departamento o su delegado, que es uno de los miembros que fija la ley.",
       "Es correcta. El numeral 1 del artículo 159 dispone que las Juntas Departamentales de Educación estarán conformadas, en primer lugar, por el Gobernador del departamento o su delegado, quien la presidirá.")],
     "C",
     "El artículo 159 de la Ley 115 de 1994 fija la composición de las Juntas Departamentales de Educación. En primer lugar está el Gobernador del departamento o su delegado, quien la presidirá. La integran además el Secretario de Educación Departamental, el Secretario de Hacienda o su delegado, el Director de Planeación, el Representante del Ministro de Educación Nacional, un alcalde designado por los alcaldes, dos representantes de los educadores, un representante de los directivos docentes, uno de las instituciones privadas, uno de las comunidades étnicas o campesinas si las hubiere y uno del sector productivo. Los dos distractores nombran miembros reales que no presiden. En la CNSC, distinga ser miembro de un órgano de presidirlo.",
     U159, "Junta Departamental de Educación: la preside el Gobernador o su delegado.",
     [(L115, T159_1, U159), (L115, T159_5, U159)])

caso("C730", "¿Quién designa a los educadores?",
     "La docente de Tecnología de una institución oficial de Yopal quiere postularse para representar a los educadores en la Junta Departamental de Educación de Casanare. Una compañera le dice que basta con que la elijan los docentes de su colegio en asamblea; otro colega asegura que esos puestos los designa directamente el Gobernador entre quienes se inscriban. Ella revisa el artículo de la Ley 115 de 1994 sobre la composición de la Junta.")
item("caso", "Q856", "C730", "NOR-SERV", 2, "Designación de los representantes de los educadores en la Junta Departamental",
     "Según el artículo 159 de la Ley 115 de 1994, los representantes de los educadores en la Junta Departamental son",
     [("A", "dos, designados por la organización sindical de educadores con el mayor número de afiliados en el departamento.",
       "Es correcta. El numeral 7 del artículo 159 dispone que la Junta tendrá dos representantes de los educadores designados por la organización sindical de educadores que acredite el mayor número de afiliados en el departamento."),
      ("B", "dos, elegidos en asamblea por los docentes de la institución educativa oficial con más estudiantes matriculados.",
       "Es incorrecta. Es la idea de la compañera. El numeral 7 del artículo 159 no deja la designación en manos de una asamblea institucional; la asigna a la organización sindical de educadores que acredite el mayor número de afiliados en el departamento."),
      ("C", "dos, designados directamente por el Gobernador entre los docentes que se inscriban para ese fin.",
       "Es incorrecta. Es la idea del colega. El Gobernador preside la Junta, pero el numeral 7 del artículo 159 no le asigna la designación de los educadores: los designa la organización sindical de educadores con mayor número de afiliados en el departamento.")],
     "A",
     "El artículo 159 de la Ley 115 de 1994 fija la composición de las Juntas Departamentales de Educación, y su numeral 7 incluye dos representantes de los educadores designados por la organización sindical de educadores que acredite el mayor número de afiliados en el departamento. Un criterio parecido se usa para otros miembros: el representante de los directivos docentes lo designa la organización de directivos con más afiliados, y el de las instituciones privadas, la asociación con más afiliados. Por eso, ni una asamblea de un colegio ni el Gobernador designan a esos representantes. En la CNSC, fíjese en quién designa a cada representante y con qué criterio.",
     U159, "Junta Departamental: dos representantes de los educadores, designados por el sindicato con más afiliados.",
     [(L115, T159_7, U159)])

caso("C731", "Apoyo para el currículo de Tecnología",
     "Una institución oficial rural de un municipio de Casanare está rediseñando su currículo de Tecnología e Informática y necesita orientación para integrar el pensamiento computacional. El rector pregunta qué instancia municipal tiene entre sus funciones coordinar y asesorar a las instituciones en la elaboración del currículo. Un docente sugiere acudir a la Junta Departamental de Educación; otro, a la comisaría de familia, «porque trabaja con niños».")
item("caso", "Q857", "C731", "NOR-SERV", 2, "Funciones de la Junta Municipal de Educación sobre el currículo",
     "Según el artículo 161 de la Ley 115 de 1994, coordinar y asesorar a las instituciones para elaborar y desarrollar el currículo corresponde a",
     [("A", "la Junta Departamental de Educación, que verifica que los currículos se ajusten a la ley.",
       "Es incorrecta. Es una función cercana pero de otro nivel: el artículo 158 asigna a la Junta Departamental verificar que los currículos se ajusten a la ley. Coordinar y asesorar a las instituciones del municipio en su elaboración corresponde a la Junta Municipal, según el literal c) del artículo 161."),
      ("B", "la Junta Municipal de Educación, JUME, que también fomenta y evalúa el servicio en el municipio.",
       "Es correcta. El literal c) del artículo 161 asigna a la Junta Municipal de Educación coordinar y asesorar a las instituciones educativas para la elaboración y desarrollo del currículo, y el literal b), fomentar, evaluar y controlar el servicio educativo."),
      ("C", "la comisaría de familia, que garantiza los derechos de los niños y las familias del municipio.",
       "Es incorrecta. La comisaría de familia protege a la familia frente a la violencia intrafamiliar, pero no tiene funciones curriculares. El literal c) del artículo 161 asigna la asesoría sobre el currículo a la Junta Municipal de Educación.")],
     "B",
     "El artículo 161 de la Ley 115 de 1994 ordena conformar en cada municipio una Junta Municipal de Educación, JUME, con funciones como verificar que las políticas y programas nacionales y departamentales se cumplan en el municipio; fomentar, evaluar y controlar el servicio educativo; coordinar y asesorar a las instituciones educativas para la elaboración y desarrollo del currículo; proponer la planta de personal; y recomendar la construcción, dotación y mantenimiento de las instituciones estatales. Por eso, la institución rural puede acudir a la JUME para orientar el rediseño de su currículo. La Junta Departamental verifica currículos en el nivel departamental y la comisaría protege a la familia: funciones distintas. En la CNSC, asocie cada función con la instancia que la ley nombra.",
     U161, "JUME: coordina y asesora a las instituciones para elaborar y desarrollar el currículo.",
     [(L115, T161c, U161), (L115, T161b, U161)])

caso("C732", "La sala de informática que se cae",
     "La sala de informática de una institución oficial de un municipio de Casanare tiene el techo deteriorado y los equipos dañados por la humedad. La docente de Tecnología quiere que una instancia municipal de educación recomiende formalmente la reparación y la nueva dotación. En el consejo directivo, alguien propone acudir a la Junta Departamental de Educación, porque «propone las plantas y vigila los fondos»; otro dice que la Junta Municipal solo emite conceptos sobre traslados.")
item("caso", "Q858", "C732", "NOR-SERV", 3, "Junta Municipal de Educación: recomendar construcción, dotación y mantenimiento",
     "Según el artículo 161 de la Ley 115 de 1994, recomendar la dotación y el mantenimiento de esa sala corresponde a",
     [("A", "la Junta Departamental de Educación, porque propone las plantas de personal y vigila los fondos educativos.",
       "Es incorrecta. La Junta Departamental sí propone plantas de personal y vigila los Fondos Educativos Regionales, según el artículo 158, pero el literal g) del artículo 161 asigna a la Junta Municipal recomendar la construcción, dotación y mantenimiento."),
      ("B", "la Junta Municipal de Educación, porque recomienda la construcción, dotación y mantenimiento de las sedes.",
       "Es correcta. El literal g) del artículo 161 asigna a la Junta Municipal de Educación recomendar la construcción, dotación y mantenimiento de las instituciones educativas estatales que funcionen en su municipio, como la sala de informática deteriorada."),
      ("C", "ninguna junta, porque la Junta Municipal solo emite concepto previo para los traslados del personal docente.",
       "Es incorrecta. Es una verdad a medias: el literal e) del artículo 161 sí asigna a la Junta Municipal emitir concepto previo para traslados, pero no es su única función. El literal g) le asigna recomendar la construcción, dotación y mantenimiento.")],
     "B",
     "El artículo 161 de la Ley 115 de 1994 enumera las funciones de la Junta Municipal de Educación, JUME. Entre ellas están fomentar, evaluar y controlar el servicio educativo, emitir concepto previo para los traslados dentro del municipio y, en el literal g), recomendar la construcción, dotación y mantenimiento de las instituciones educativas estatales que funcionen en su municipio. La sala de informática deteriorada encaja en esa última función. Los distractores son cercanos: uno atribuye la tarea a la Junta Departamental, que tiene otras funciones en el artículo 158, y otro reduce la JUME a una sola de sus funciones. En la CNSC, no tome una función de la lista como si fuera la única.",
     U161, "JUME: recomienda la construcción, dotación y mantenimiento de las instituciones estatales del municipio.",
     [(L115, T161g, U161), (L115, T161b, U161)])

# ---------------- L207 · Ley 115 de 1994, arts. 162 a 166 ----------------
U162 = "Ley 115 de 1994, art. 162"; U164 = "Ley 115 de 1994, art. 164"; U165 = "Ley 115 de 1994, art. 165"; U166 = "Ley 115 de 1994, art. 166"
T162_1 = "El Alcalde, quien la presidirá."
T162_6 = "Un representante de los padres de familia."
T162_5 = "Dos (2) representantes de los educadores, uno de los cuales será directivo docente"
T164a = "Créanse los Foros Educativos municipales, distritales, departamentales y nacional con el fin de reflexionar sobre el estado de la educación y hacer recomendaciones a las autoridades educativas respectivas para el mejoramiento y cobertura de la educación."
T164b = "Serán organizados anualmente por las respectivas autoridades y reunirán a las comunidades educativas de su jurisdicción."
T164c = "Los foros se iniciarán en el primer trimestre del año en cada uno de los municipios y distritos, de manera que sus recomendaciones sean estudiadas posteriormente por los foros departamentales y las de éstos, por el Foro Nacional."
T165 = "Los foros educativos distritales y municipales serán convocados y presididos por los alcaldes y en ellos participarán los miembros de la Junta Municipal de Educación, Jume, y de la Junta Distrital de Educación, Judi, por derecho propio"
T166 = "Los foros educativos departamentales serán convocados y presididos por los gobernadores"

caso("C733", "La silla de las familias",
     "En una institución oficial de un municipio de Casanare, la asociación de padres de familia pregunta a la docente de Tecnología, que es su enlace con el consejo directivo, si las familias tienen algún asiento en la Junta Municipal de Educación. Un docente responde que en la JUME solo participan autoridades y educadores; otro cree que las familias participan, pero solo a través del representante del concejo municipal.")
item("caso", "Q859", "C733", "NOR-SERV", 1, "Composición de la Junta Municipal de Educación",
     "Según el artículo 162 de la Ley 115 de 1994, sobre la participación de las familias en la Junta Municipal de Educación es cierto que",
     [("A", "las familias están representadas por el delegado del concejo municipal o de las juntas administradoras locales.",
       "Es incorrecta. Es la idea del segundo docente. El numeral 4 del artículo 162 incluye un representante del concejo municipal o de las juntas administradoras locales, pero el numeral 6 prevé además un representante propio de los padres de familia."),
      ("B", "las familias no tienen asiento, porque la Junta solo la integran autoridades locales y educadores.",
       "Es incorrecta. Es la respuesta del primer docente. El artículo 162 no limita la JUME a autoridades y educadores: su numeral 6 incluye un representante de los padres de familia, y otros numerales incluyen a comunidades étnicas e instituciones privadas."),
      ("C", "la Junta incluye un representante de los padres de familia, y la preside el alcalde del municipio.",
       "Es correcta. El artículo 162 dispone que la Junta Municipal de Educación la preside el alcalde y que entre sus miembros está un representante de los padres de familia, de modo que las familias sí tienen un asiento propio.")],
     "C",
     "El artículo 162 de la Ley 115 de 1994 fija la composición de la Junta Municipal de Educación, JUME: el alcalde, quien la presidirá; el secretario de educación municipal o quien haga sus veces; un director de núcleo; un representante del concejo municipal o de las juntas administradoras locales; dos representantes de los educadores, uno de ellos directivo docente; un representante de los padres de familia; un representante de las comunidades indígenas, negras o campesinas, si las hubiere; y uno de las instituciones privadas del municipio, si las hubiere. Por eso, las familias tienen un asiento propio. En la CNSC, recuerde que la participación de la comunidad educativa se expresa también en los órganos territoriales.",
     U162, "JUME: la preside el alcalde e incluye un representante de los padres de familia.",
     [(L115, T162_6, U162), (L115, T162_1, U162), (L115, T162_5, U162)])

caso("C734", "Para qué sirve el foro",
     "La rectora de una institución oficial de Yopal pide a la docente de Tecnología que transmita en vivo el foro educativo municipal y publique un resumen en la página del colegio. Al redactar la invitación, un estudiante del equipo de comunicaciones escribe que el foro «sirve para aprobar el presupuesto de educación del municipio» y otro que «se hace cada cuatro años para elegir al secretario de educación». La docente pide revisar la Ley 115 de 1994 antes de publicar.")
item("caso", "Q860", "C734", "NOR-SERV", 2, "Objeto y periodicidad de los foros educativos",
     "Según el artículo 164 de la Ley 115 de 1994, los foros educativos",
     [("A", "aprueban el presupuesto de educación del municipio, y se reúnen cada vez que lo convoca el concejo.",
       "Es incorrecta. Es el borrador del primer estudiante. El artículo 164 no asigna a los foros la aprobación del presupuesto; su fin es reflexionar sobre el estado de la educación y recomendar a las autoridades. Además, se organizan anualmente."),
      ("B", "reflexionan sobre el estado de la educación y hacen recomendaciones, y se organizan anualmente.",
       "Es correcta. El artículo 164 crea los foros educativos con el fin de reflexionar sobre el estado de la educación y hacer recomendaciones a las autoridades para su mejoramiento y cobertura, y dispone que serán organizados anualmente por las respectivas autoridades."),
      ("C", "eligen al secretario de educación entre los candidatos, y se realizan una vez cada cuatro años.",
       "Es incorrecta. Es el borrador del segundo estudiante. El artículo 164 no asigna a los foros la elección de funcionarios ni fija una periodicidad de cuatro años; los crea para reflexionar y recomendar, y ordena organizarlos anualmente.")],
     "B",
     "El artículo 164 de la Ley 115 de 1994 crea los Foros Educativos municipales, distritales, departamentales y nacional con el fin de reflexionar sobre el estado de la educación y hacer recomendaciones a las autoridades educativas respectivas para el mejoramiento y cobertura de la educación. Serán organizados anualmente por las respectivas autoridades y reunirán a las comunidades educativas de su jurisdicción. Por eso, el foro no aprueba presupuestos ni elige funcionarios: es un espacio de reflexión y recomendación. La transmisión que propone la rectora ayuda a que la comunidad participe y conozca las recomendaciones. En la CNSC, distinga los espacios de participación y recomendación de los órganos que deciden.",
     U164, "Foros educativos: reflexionan y recomiendan a las autoridades; se organizan anualmente.",
     [(L115, T164a, U164), (L115, T164b, U164)])

caso("C735", "El calendario de los foros",
     "En 11.°, la docente de Tecnología propone a los estudiantes programar una aplicación de calendario que muestre en qué orden y época se realizan los foros educativos según la Ley 115 de 1994. Un equipo propone empezar por el Foro Nacional en enero, para que fije los temas de los foros municipales; otro propone que los municipales se hagan al final del año y envíen sus recomendaciones directamente al Foro Nacional.")
item("caso", "Q861", "C735", "NOR-SERV", 3, "Secuencia de los foros educativos",
     "Según el artículo 164 de la Ley 115 de 1994, la aplicación debe mostrar que",
     [("A", "el Foro Nacional se hace primero, en enero, y fija los temas que luego tratan los foros municipales.",
       "Es incorrecta. Es la propuesta del primer equipo e invierte la secuencia. El artículo 164 dispone que los foros comienzan en los municipios y distritos, cuyas recomendaciones estudian luego los foros departamentales y, después, el Foro Nacional."),
      ("B", "los foros municipales se hacen al final del año y envían sus recomendaciones directamente al Foro Nacional.",
       "Es incorrecta. Es la propuesta del segundo equipo y falla en dos puntos: el artículo 164 ordena iniciar los foros municipales en el primer trimestre del año, y sus recomendaciones pasan primero a los foros departamentales antes del Foro Nacional."),
      ("C", "los foros municipales se inician en el primer trimestre, y sus recomendaciones pasan al foro departamental.",
       "Es correcta. El artículo 164 dispone que los foros se iniciarán en el primer trimestre del año en cada municipio y distrito, de manera que sus recomendaciones sean estudiadas por los foros departamentales, y las de estos por el Foro Nacional.")],
     "C",
     "El artículo 164 de la Ley 115 de 1994 ordena una secuencia ascendente para los foros educativos. Los foros se iniciarán en el primer trimestre del año en cada uno de los municipios y distritos, de manera que sus recomendaciones sean estudiadas posteriormente por los foros departamentales, y las de estos, por el Foro Nacional. Por eso, la aplicación debe empezar por los foros municipales, en el primer trimestre, seguir con el departamental y terminar con el nacional. El caso exige revisar dos datos a la vez: la época del año y el orden de los niveles. Cada distractor falla en uno o en ambos. En la CNSC, cuando una norma fije una secuencia, verifique el orden y los plazos.",
     U164, "Foros: empiezan en los municipios en el primer trimestre; luego el departamental y, por último, el Nacional.",
     [(L115, T164c, U164)])

caso("C736", "Quién convoca el foro municipal",
     "Un docente de Tecnología de Yopal integra la Junta Municipal de Educación como representante de los educadores. Cuando se acerca el foro educativo municipal, el secretario de una institución le dice que para asistir debe ser elegido por los docentes de su colegio, y otro colega asegura que el foro lo convoca y preside el gobernador. El docente revisa la Ley 115 de 1994.")
item("caso", "Q862", "C736", "NOR-SERV", 3, "Convocatoria del foro municipal y participación de la JUME",
     "Según el artículo 165 de la Ley 115 de 1994, sobre el foro educativo municipal es cierto que",
     [("A", "lo convoca y preside el alcalde, y el docente participa por derecho propio como miembro de la JUME.",
       "Es correcta. El artículo 165 dispone que los foros educativos municipales serán convocados y presididos por los alcaldes, y que en ellos participarán por derecho propio los miembros de la Junta Municipal de Educación, como el docente del caso."),
      ("B", "lo convoca y preside el alcalde, pero el docente debe ser elegido por los educadores de su colegio.",
       "Es incorrecta. Acierta en que lo convoca y preside el alcalde, pero falla en la segunda parte: el artículo 165 establece que los miembros de la Junta Municipal de Educación participan por derecho propio, sin necesidad de otra elección."),
      ("C", "lo convoca y preside el gobernador, y el docente participa por derecho propio como miembro de la JUME.",
       "Es incorrecta. Acierta en la participación por derecho propio, pero falla en quién convoca: el gobernador convoca y preside los foros departamentales, según el artículo 166. Los foros municipales los convocan y presiden los alcaldes.")],
     "A",
     "El artículo 165 de la Ley 115 de 1994 dispone que los foros educativos distritales y municipales serán convocados y presididos por los alcaldes, y que en ellos participarán, por derecho propio, los miembros de la Junta Municipal de Educación, JUME, y de la Junta Distrital de Educación, JUDI, además de las autoridades educativas de la entidad territorial y los representantes de la comunidad educativa seleccionados por sus integrantes. Los foros departamentales, en cambio, los convocan y presiden los gobernadores, según el artículo 166. Cada distractor tiene una parte correcta y otra equivocada. En la CNSC, cuando la opción tenga dos afirmaciones, compruebe ambas contra la norma.",
     U165, "Foro municipal: lo convoca y preside el alcalde; los miembros de la JUME participan por derecho propio.",
     [(L115, T165, U165), (L115, T166, U166)])

# ---------------- L208 · Ley 1098 de 2006, arts. 93 a 95 ----------------
U93 = "Ley 1098 de 2006, art. 93"; U94 = "Ley 1098 de 2006, art. 94"; U95 = "Ley 1098 de 2006, art. 95"; U95p = "Ley 1098 de 2006, art. 95, parágrafo"
T93 = "la Inspección General de la Policía Nacional se encargará de adelantar los procesos disciplinarios relacionados con infracciones a las disposiciones de este Código, cometidas por los miembros de la Policía Nacional."
T93a = "Sin perjuicio de la competencia preferente de la Procuraduría General de la Nación consagrada en el artículo 277 de la Constitución Política"
T94a = "Se prohíbe la conducción de niños, niñas y adolescentes mediante la utilización de esposas o cualquier otro medio que atente contra su dignidad."
T94b = "La infracción a esta disposición será causal de mala conducta."
T95 = "El Ministerio Público está integrado por la Procuraduría General de la Nación, la Defensoría del Pueblo, y las personerías distritales y municipales"
T95_3 = "Tramitar de oficio o por solicitud de cualquier persona, las peticiones y quejas relacionadas con amenazas o vulneraciones de derechos de los niños, las niñas y los adolescentes y su contexto familiar"
T95p = "Las personerías distritales y municipales deberán vigilar y actuar en todos los procesos judiciales y administrativos de restablecimiento de los derechos de los niños, las niñas y los adolescentes, en aquellos municipios en los que no haya procuradores judiciales de familia."

caso("C737", "El video de la conducción",
     "En una institución oficial de Yopal, unos estudiantes de 10.° graban con el celular, a la salida del colegio, cómo un agente conduce esposado hacia la patrulla a un compañero de 15 años que no opuso resistencia ni amenazó a nadie. En la clase de Tecnología, mientras se discute si es ético publicar el video, un estudiante afirma que esposar a un adolescente «es normal si lo llevan ante una autoridad». La docente propone revisar el Código de la Infancia y la Adolescencia.")
item("caso", "Q863", "C737", "NOR-DERECHOS", 2, "Prohibición de conducir adolescentes con esposas",
     "Según el artículo 94 de la Ley 1098 de 2006, conducir esposado al adolescente",
     [("A", "está permitido cuando se le lleva ante una autoridad competente, porque así se previene que se evada.",
       "Es incorrecta. Es la afirmación del estudiante. El artículo 94 prohíbe la conducción de niños, niñas y adolescentes con esposas o con cualquier medio que atente contra su dignidad, aun cuando se les lleve ante una autoridad competente."),
      ("B", "está prohibido, y la infracción de esa prohibición es causal de mala conducta para el agente.",
       "Es correcta. El artículo 94 prohíbe la conducción de niños, niñas y adolescentes mediante la utilización de esposas o cualquier otro medio que atente contra su dignidad, y dispone que la infracción a esta disposición será causal de mala conducta."),
      ("C", "está prohibido solo en niños menores de catorce años, y en adolescentes depende del comandante.",
       "Es incorrecta. El artículo 94 no distingue por edad: la prohibición cubre a niños, niñas y adolescentes. La edad de catorce años aparece en otras normas del Código, como la vigilancia de salas de juegos, pero no en esta prohibición.")],
     "B",
     "El artículo 94 de la Ley 1098 de 2006 establece prohibiciones especiales para la conducción de niños, niñas y adolescentes. Se prohíbe conducirlos mediante la utilización de esposas o cualquier otro medio que atente contra su dignidad, y también se prohíbe el uso de armas para impedir su evasión, salvo que sea necesario para proteger la integridad física del encargado ante un peligro grave e inminente. La infracción a esta disposición será causal de mala conducta. En el caso, el adolescente no opuso resistencia ni amenazó, de modo que la conducción con esposas desconoce la norma. En la CNSC, recuerde que la dignidad del niño limita también los procedimientos de las autoridades.",
     U94, "Prohibido conducir a niños y adolescentes con esposas o medios contra su dignidad; infringirlo es mala conducta.",
     [(L1098, T94a, U94), (L1098, T94b, U94)])

caso("C738", "Un municipio sin procurador de familia",
     "En un municipio pequeño de Casanare se adelanta un proceso administrativo de restablecimiento de derechos a favor de un estudiante de 6.° de la institución donde trabaja la docente de Tecnología. En el municipio no hay procurador judicial de familia. La rectora pregunta qué entidad debe vigilar y actuar en ese proceso. Un docente responde que, sin procurador, el proceso queda sin vigilancia del Ministerio Público; otro cree que la vigilancia le corresponde al comité escolar de convivencia.")
item("caso", "Q864", "C738", "NOR-DERECHOS", 3, "Personerías en procesos de restablecimiento de derechos",
     "Según el parágrafo del artículo 95 de la Ley 1098 de 2006, en ese municipio debe vigilar y actuar en el proceso",
     [("A", "el comité escolar de convivencia, porque el estudiante pertenece a la institución educativa.",
       "Es incorrecta. Es la idea del segundo docente. El comité escolar de convivencia actúa en la ruta escolar, pero el parágrafo del artículo 95 asigna a las personerías vigilar y actuar en los procesos de restablecimiento cuando no hay procuradores de familia."),
      ("B", "ninguna entidad del Ministerio Público, porque en el municipio no hay procurador judicial de familia.",
       "Es incorrecta. Es la respuesta del primer docente. El parágrafo del artículo 95 prevé precisamente esa situación: en los municipios en los que no haya procuradores judiciales de familia, las personerías deben vigilar y actuar en esos procesos."),
      ("C", "la personería municipal, porque en el municipio no hay procurador judicial de familia.",
       "Es correcta. El parágrafo del artículo 95 dispone que las personerías distritales y municipales deberán vigilar y actuar en todos los procesos judiciales y administrativos de restablecimiento de derechos en los municipios en los que no haya procuradores judiciales de familia.")],
     "C",
     "El artículo 95 de la Ley 1098 de 2006 dispone que el Ministerio Público está integrado por la Procuraduría General de la Nación, la Defensoría del Pueblo y las personerías distritales y municipales. Su parágrafo establece que las personerías deberán vigilar y actuar en todos los procesos judiciales y administrativos de restablecimiento de los derechos de los niños, niñas y adolescentes en aquellos municipios en los que no haya procuradores judiciales de familia. El caso combina dos condiciones: un proceso de restablecimiento y la ausencia de procurador de familia. Esa ausencia no deja el proceso sin vigilancia, sino que activa la competencia de la personería. En la CNSC, fíjese en las condiciones que activan la competencia de una entidad.",
     U95p, "Sin procurador judicial de familia, la personería vigila y actúa en los procesos de restablecimiento de derechos.",
     [(L1098, T95p, U95p), (L1098, T95, U95)])

ficha = {
    "id": "F67", "familia": "NOR-DERECHOS",
    "titulo": "Control a la Policía y Ministerio Público en la protección de la niñez (Ley 1098, arts. 93 a 95)",
    "lectura": "El artículo 93 del Código de la Infancia y la Adolescencia regula el control disciplinario de la Policía: sin perjuicio de la competencia preferente de la Procuraduría General de la Nación y de las acciones penales a que haya lugar, la Inspección General de la Policía Nacional adelanta los procesos disciplinarios por infracciones a ese Código cometidas por miembros de la Policía. El artículo 94 prohíbe conducir a niños, niñas y adolescentes con esposas o cualquier medio que atente contra su dignidad, y prohíbe usar armas para impedir su evasión, salvo para proteger la integridad física del encargado ante un peligro grave e inminente; infringirlo es causal de mala conducta. El artículo 95 dispone que el Ministerio Público está integrado por la Procuraduría General de la Nación, la Defensoría del Pueblo y las personerías distritales y municipales. Entre sus funciones están promover y defender los derechos de la infancia, promover la formación de los niños para el ejercicio responsable de sus derechos y tramitar, de oficio o a solicitud de cualquier persona, las peticiones y quejas por amenazas o vulneraciones de sus derechos. Donde no hay procuradores judiciales de familia, las personerías vigilan los procesos de restablecimiento.",
    "puntos": [
        "Control disciplinario de policías que infrinjan el Código: Inspección General de la Policía, sin perjuicio de la Procuraduría.",
        "Prohibido conducir niños y adolescentes con esposas; la infracción es causal de mala conducta.",
        "Ministerio Público: Procuraduría General, Defensoría del Pueblo y personerías distritales y municipales.",
        "Sin procuradores judiciales de familia, las personerías vigilan los procesos de restablecimiento."
    ],
    "citas": [
        {"doc": L1098, "texto": T93, "ubicacion": U93},
        {"doc": L1098, "texto": T94a, "ubicacion": U94},
        {"doc": L1098, "texto": T95, "ubicacion": U95},
        {"doc": L1098, "texto": T95p, "ubicacion": U95p}
    ]
}

item("conocimiento", "K133", "F67", "NOR-DERECHOS", 1, "Integración del Ministerio Público",
     "Según el artículo 95 de la Ley 1098 de 2006, el Ministerio Público está integrado por",
     [("A", "la Procuraduría General, la Defensoría del Pueblo y las personerías distritales y municipales.",
       "Es correcta. El artículo 95 dispone que el Ministerio Público está integrado por la Procuraduría General de la Nación, la Defensoría del Pueblo y las personerías distritales y municipales, que tienen funciones de defensa de los derechos de la infancia."),
      ("B", "la Fiscalía General, la Defensoría del Pueblo y las comisarías de familia de cada municipio del país.",
       "Es incorrecta. El artículo 95 no incluye a la Fiscalía ni a las comisarías de familia en el Ministerio Público. Las comisarías son autoridades administrativas de familia; el Ministerio Público lo integran la Procuraduría, la Defensoría y las personerías."),
      ("C", "la Procuraduría General, el ICBF y las defensorías de familia de cada centro zonal del país.",
       "Es incorrecta. El ICBF y sus defensorías de familia forman parte del Sistema Nacional de Bienestar Familiar, no del Ministerio Público. Según el artículo 95, este lo integran la Procuraduría, la Defensoría del Pueblo y las personerías.")],
     "A",
     "El artículo 95 de la Ley 1098 de 2006 dispone que el Ministerio Público está integrado por la Procuraduría General de la Nación, la Defensoría del Pueblo y las personerías distritales y municipales. Además de las funciones que le asignan la Constitución y la ley, debe promover, divulgar, proteger y defender los derechos humanos de la infancia; promover la formación de los niños para el ejercicio responsable de sus derechos; tramitar peticiones y quejas por amenazas o vulneraciones; y hacer observaciones y recomendaciones a autoridades y particulares. No lo integran la Fiscalía, el ICBF, las defensorías ni las comisarías de familia, que cumplen otros papeles. En la CNSC, no confunda el Ministerio Público con las autoridades administrativas de familia.",
     U95, "Ministerio Público: Procuraduría General, Defensoría del Pueblo y personerías distritales y municipales.",
     [(L1098, T95, U95), (L1098, T95_3, U95)])

item("conocimiento", "K134", "F67", "NOR-DERECHOS", 3, "Control disciplinario de la Policía por infracciones al Código",
     "Según el artículo 93 de la Ley 1098 de 2006, si un policía infringe el Código de la Infancia, los procesos disciplinarios",
     [("A", "los adelanta la Inspección General de la Policía, sin perjuicio de la competencia preferente de la Procuraduría.",
       "Es correcta. El artículo 93 dispone que, sin perjuicio de la competencia preferente de la Procuraduría General de la Nación y de las acciones penales, la Inspección General de la Policía Nacional adelanta los procesos disciplinarios por infracciones al Código."),
      ("B", "los adelanta solo la Procuraduría General, de modo que la Inspección General de la Policía no puede actuar.",
       "Es incorrecta. Es una verdad a medias: la Procuraduría tiene competencia preferente, pero el artículo 93 asigna a la Inspección General de la Policía Nacional adelantar esos procesos disciplinarios, sin perjuicio de aquella competencia."),
      ("C", "los adelanta la Inspección General de la Policía, y por eso se excluyen las acciones penales que procedan.",
       "Es incorrecta. Acierta en que la Inspección General adelanta los procesos disciplinarios, pero falla en la segunda parte: el artículo 93 dice que eso es sin perjuicio de las acciones penales a que haya lugar, de modo que no las excluye.")],
     "A",
     "El artículo 93 de la Ley 1098 de 2006 regula el control disciplinario de la Policía por infracciones a ese Código. Dispone que, sin perjuicio de la competencia preferente de la Procuraduría General de la Nación consagrada en el artículo 277 de la Constitución, y de las acciones penales a que haya lugar, la Inspección General de la Policía Nacional se encargará de adelantar los procesos disciplinarios por infracciones cometidas por miembros de la Policía Nacional. La expresión «sin perjuicio de» significa que la regla no elimina las otras competencias: la Procuraduría puede ejercer su poder preferente y las acciones penales siguen procediendo. En la CNSC, lea con cuidado las expresiones que conservan otras competencias.",
     U93, "Disciplinario de policías por infringir el Código: Inspección General, sin perjuicio de Procuraduría y acciones penales.",
     [(L1098, T93, U93), (L1098, T93a, U93)])

# Verificación ciega: ítems que fallen -> cuarentena
CUARENTENA = set()
cq = [i for i in items if i["id"] in CUARENTENA]
items = [i for i in items if i["id"] not in CUARENTENA]
casos_q = [c for c in casos if c["id"] in {i["caso"] for i in cq if i["tipo"] == "caso"}]
casos = [c for c in casos if c not in casos_q]
fichas = [ficha] if any(i.get("ficha") == "F67" for i in items) else []
lote = {"id": "2026-12-24", "fecha": "2026-12-24", "casos": casos, "fichas": fichas, "items": items}
json.dump(lote, open(os.path.join(RAIZ, "data", "lotes", "2026-12-24.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if cq:
    fq = [ficha] if any(i.get("ficha") == "F67" for i in cq) else []
    cuar = {"id": "2026-12-24", "fecha": "2026-12-24", "casos": casos_q, "fichas": fq, "items": cq}
    json.dump(cuar, open(os.path.join(RAIZ, "data", "cuarentena", "2026-12-24.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(items), "ítems;", len(cq), "en cuarentena")
