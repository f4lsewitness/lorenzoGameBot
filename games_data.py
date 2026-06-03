"""
Base de conocimiento de videojuegos.

Cada juego es una FICHA DESCRIPTIVA en prosa. Al ingerirla a Qdrant se convierte
en un vector y la recuperacion es semantica: el usuario describe sus gustos en
lenguaje natural y el sistema encuentra los juegos mas afines.

CRITERIOS FIJOS DE ESCRITURA (aplicar a cada ficha nueva, en este orden):
  1. Genero y mecanica central  -> que ES el juego.
  2. Ambientacion y tono         -> como se SIENTE (mood, estetica, atmosfera).
  3. Mecanicas y actividades     -> que HACES (verbos concretos).
  4. Modo con vocabulario coloquial -> con quien/como, usando terminos reales
     del usuario ademas de la jerga: "con amigos", "en pareja", "para dos",
     "en grupo", "solo", no solo "cooperativo" o "multijugador".
  5. Perfil del jugador          -> PARA QUIEN ("para quien busca / disfruta...").

REGLAS TRANSVERSALES:
  - Longitud pareja: 5-6 frases, ~60-90 palabras por ficha.
  - Incluir vocabulario coloquial ademas del tecnico (mood y modo).
  - Sin acentos (el texto se normaliza al ingerir; mantener consistencia).

Para agregar juegos: anade un diccionario siguiendo los criterios y re-ejecuta
ingest_games.py. No hay que tocar ningun otro archivo.
"""

GAMES = [
    # -- RPG ---------------------------------------------------
    {
        "name": "The Witcher 3: Wild Hunt",
        "genre": "RPG",
        "mode": "un jugador",
        "text": (
            "RPG de mundo abierto de fantasia oscura y medieval, con una narrativa "
            "profunda y decisiones morales que cambian la historia. Exploras un mundo "
            "enorme, combates con espada y magia, y resuelves misiones secundarias muy "
            "elaboradas. Es un juego para jugar solo, de una sola persona, con muchas "
            "horas de duracion. Ideal para quien busca una buena historia, personajes "
            "complejos, decisiones que importen y libertad para explorar a su ritmo."
        ),
    },
    {
        "name": "Elden Ring",
        "genre": "RPG de accion",
        "mode": "un jugador y cooperativo",
        "text": (
            "RPG de accion de mundo abierto y fantasia oscura, con dificultad exigente "
            "y combate metodico contra jefes memorables. Exploras un mundo misterioso "
            "sin guias que te lleven de la mano, mejorando tu personaje poco a poco. "
            "Se juega solo, pero puedes invocar a un amigo para cooperar en las zonas "
            "dificiles. Para quien busca un reto duro, sensacion de logro y descubrir "
            "secretos por su cuenta, solo o acompanado."
        ),
    },
    {
        "name": "Final Fantasy VII",
        "genre": "JRPG",
        "mode": "un jugador",
        "text": (
            "RPG japones clasico por turnos, con una historia epica y emotiva, "
            "personajes iconicos y una mezcla de ciencia ficcion y fantasia. Exploras "
            "un mundo amplio, libras combates estrategicos por turnos y sigues una "
            "trama memorable con mucha carga emocional. Es un juego para una persona, "
            "para jugar solo. Ideal para quien ama las historias largas, conmovedoras "
            "y el combate por turnos pausado y tactico."
        ),
    },
    {
        "name": "Disco Elysium",
        "genre": "RPG narrativo",
        "mode": "un jugador",
        "text": (
            "RPG narrativo centrado casi por completo en el dialogo y las decisiones, "
            "sin combate tradicional. Eres un detective que resuelve un caso mientras "
            "lidia con su propia mente, en un mundo de tono adulto y melancolico. "
            "Lees, eliges y moldeas tu personalidad a traves de conversaciones. Es un "
            "juego para jugar solo. Para quien disfruta leer, pensar, las historias "
            "originales y profundas, y la libertad de elegir como actuar."
        ),
    },

    # -- Estrategia --------------------------------------------
    {
        "name": "Age of Empires II",
        "genre": "estrategia",
        "mode": "multijugador",
        "text": (
            "Juego de estrategia en tiempo real con ambientacion historica medieval, "
            "de tono epico y belico. Recolectas recursos, construyes tu base, "
            "desarrollas tecnologia y libras batallas tacticas entre civilizaciones reales. Tiene un "
            "fuerte componente competitivo en linea para jugar con amigos o contra "
            "otros jugadores, y tambien partidas en solitario. Para quien disfruta "
            "planificar, administrar economias, la historia y la estrategia militar."
        ),
    },
    {
        "name": "Civilization VI",
        "genre": "estrategia por turnos",
        "mode": "un jugador y multijugador",
        "text": (
            "Estrategia por turnos donde guias a una civilizacion desde la antiguedad "
            "hasta el futuro, con un tono historico y reposado. Gestionas diplomacia, "
            "ciencia, cultura y guerra en partidas largas y profundas que enganchan. "
            "Se juega solo contra la maquina o en partidas con amigos en multijugador. "
            "Para quien le gusta pensar a largo plazo, planificar con calma y el "
            "clasico vicio de 'un turno mas'."
        ),
    },
    {
        "name": "StarCraft II",
        "genre": "estrategia en tiempo real",
        "mode": "multijugador",
        "text": (
            "Estrategia en tiempo real de ciencia ficcion, rapida y muy competitiva. "
            "Eliges entre tres razas distintas, gestionas recursos y controlas tus "
            "unidades con precision a gran velocidad. Es un referente del deporte "
            "electronico, pensado para competir en linea contra otros jugadores. Para "
            "quien busca reflejos, estrategia veloz, micromanejo intenso y un reto "
            "competitivo exigente."
        ),
    },

    # -- Accion / Shooters -------------------------------------
    {
        "name": "Call of Duty: Modern Warfare",
        "genre": "accion",
        "mode": "multijugador",
        "text": (
            "Shooter en primera persona de accion rapida y frenetica, con ambientacion "
            "belica moderna y realista. Partidas cortas e intensas de disparos donde "
            "todo se decide en segundos. Su fuerte es el multijugador competitivo en "
            "linea, ideal para jugar con amigos o contra otros. Para quien busca "
            "reflejos, adrenalina, accion sin pausa y competir disparando en equipo "
            "contra otros jugadores."
        ),
    },
    {
        "name": "Counter-Strike 2",
        "genre": "accion tactica",
        "mode": "multijugador",
        "text": (
            "Shooter tactico en primera persona, totalmente multijugador y competitivo. "
            "Dos equipos se enfrentan por rondas, con enfasis en la punteria, la "
            "coordinacion y la economia de armas. Pensado para jugar en equipo con "
            "amigos o competir en linea contra otros jugadores. Para quien disfruta la "
            "competencia intensa, el trabajo en equipo, la puesta a prueba de la "
            "punteria y dominar cada detalle del juego."
        ),
    },
    {
        "name": "DOOM Eternal",
        "genre": "accion",
        "mode": "un jugador",
        "text": (
            "Shooter en primera persona ultrarrapido y agresivo contra hordas de "
            "demonios, con ritmo implacable y musica metal. Te mueves sin parar, "
            "saltas y disparas en un combate acrobatico y violento de tono oscuro. "
            "Es una campana para jugar solo, de una sola persona. Para quien busca "
            "accion pura, velocidad, adrenalina al maximo y un desafio constante en "
            "solitario."
        ),
    },
    {
        "name": "Grand Theft Auto V",
        "genre": "accion de mundo abierto",
        "mode": "un jugador y multijugador",
        "text": (
            "Accion y aventura en un enorme mundo abierto urbano, vibrante y caotico, "
            "con total libertad para hacer lo que quieras. Sigues una historia con tres protagonistas, "
            "conduces, disparas y completas misiones variadas en una ciudad viva. "
            "Tiene campana en solitario y un modo en linea masivo para jugar con "
            "amigos. Para quien disfruta explorar, el caos sandbox sin reglas y "
            "alternar entre jugar solo y con otros."
        ),
    },

    # -- Roguelike ---------------------------------------------
    {
        "name": "Hades",
        "genre": "roguelike de accion",
        "mode": "un jugador",
        "text": (
            "Roguelike de accion frenetica con combate rapido y vibrante en mazmorras "
            "que cambian cada intento, ambientado con estilo en la mitologia griega. Cada partida es "
            "distinta; mueres, vuelves a empezar y te haces mas fuerte poco a poco. "
            "Es un juego para jugar solo. Para quien disfruta el reto, la altisima "
            "rejugabilidad, mejorar partida tras partida y un combate vistoso y "
            "adictivo en solitario."
        ),
    },
    {
        "name": "The Binding of Isaac",
        "genre": "roguelike de accion",
        "mode": "un jugador",
        "text": (
            "Roguelike de accion con vista desde arriba, mazmorras aleatorias y "
            "cientos de objetos que se combinan de formas impredecibles, con tono "
            "oscuro y simbolico. Cada partida es diferente, con muerte permanente y "
            "una dificultad exigente. Es un juego para jugar solo. Para quien ama el "
            "reto duro, la variedad infinita entre partidas y descubrir combinaciones "
            "y sinergias nuevas en solitario."
        ),
    },
    {
        "name": "Slay the Spire",
        "genre": "roguelike de cartas",
        "mode": "un jugador",
        "text": (
            "Roguelike de cartas por turnos, pausado y muy estrategico, donde armas "
            "tu mazo mientras subes una torre. Cada decision cuenta y cada partida es "
            "distinta gracias a las cartas y reliquias que encuentras. Es un juego "
            "para pensar con calma, para jugar solo. Para quien prefiere el reto "
            "mental tranquilo, planificar jugadas, resolver y la rejugabilidad sin "
            "accion frenetica."
        ),
    },

    # -- Supervivencia / Construccion --------------------------
    {
        "name": "Minecraft",
        "genre": "supervivencia y creatividad",
        "mode": "un jugador y multijugador",
        "text": (
            "Juego de mundo abierto de bloques donde tienes libertad total para "
            "construir, crear, explorar y minar a tu manera, sin objetivos impuestos. "
            "Tiene un modo creativo relajado y un modo supervivencia con enemigos. "
            "Se puede jugar solo o con amigos en cooperativo, en grupo. Para quien "
            "valora la creatividad libre, construir sin presion, explorar tranquilo "
            "y hacer lo que quiera a su propio ritmo."
        ),
    },
    {
        "name": "Terraria",
        "genre": "aventura y construccion",
        "mode": "un jugador y multijugador",
        "text": (
            "Aventura de exploracion y construccion en dos dimensiones con estetica "
            "pixelada. Minas, fabricas objetos, construyes y combates contra jefes en "
            "un mundo enorme lleno de secretos. Se puede jugar solo o con amigos en "
            "cooperativo, en grupo. Para quien disfruta explorar, crear, construir y "
            "combatir a la vez, con libertad y mucho contenido, en solitario o "
            "acompanado."
        ),
    },
    {
        "name": "Don't Starve Together",
        "genre": "supervivencia",
        "mode": "cooperativo",
        "text": (
            "Juego de supervivencia de tono oscuro y estetica peculiar dibujada a "
            "mano, dificil y castigador. Gestionas hambre, cordura y peligros en un "
            "mundo hostil donde cualquier error se paga caro. Esta pensado para jugar "
            "con amigos en cooperativo, en grupo, ayudandose entre todos. Para quien "
            "busca un reto de supervivencia en equipo, con tension y un toque tetrico "
            "y original."
        ),
    },

    # -- Simulacion / Relajante --------------------------------
    {
        "name": "Stardew Valley",
        "genre": "simulacion",
        "mode": "un jugador y multijugador",
        "text": (
            "Simulador de granja relajante y acogedor, con estetica pixelada y elementos "
            "de rol. Cultivas, crias animales, pescas, minas y socializas con la gente "
            "del pueblo a un ritmo pausado y sin presion. Se puede jugar solo o con "
            "amigos en cooperativo. Para quien busca algo tranquilo para desconectar, "
            "relajarse, desestresarse y disfrutar de una experiencia calmada y de "
            "largo plazo."
        ),
    },
    {
        "name": "The Sims 4",
        "genre": "simulacion de vida",
        "mode": "un jugador",
        "text": (
            "Simulador de vida relajado y creativo donde creas personas, construyes "
            "y decoras casas, y gestionas sus rutinas, relaciones y emociones. No hay "
            "objetivos estrictos: juegas a tu aire y cuentas tus propias historias. "
            "Es un juego tranquilo para jugar solo. Para quien disfruta crear, "
            "personalizar, contar historias propias y un juego personal, calmado y "
            "sin presion."
        ),
    },
    {
        "name": "Cities: Skylines",
        "genre": "simulacion de gestion",
        "mode": "un jugador",
        "text": (
            "Simulador de construccion y gestion de ciudades, pausado y profundo. "
            "Planificas zonas, carreteras, transporte, servicios y economia para que "
            "una gran ciudad funcione y crezca sin colapsar. Es un juego tranquilo "
            "para jugar solo, de pensar con calma. Para quien disfruta organizar, "
            "optimizar sistemas complejos, construir desde cero y la satisfaccion de "
            "ver crecer algo propio."
        ),
    },

    # -- Terror ------------------------------------------------
    {
        "name": "Resident Evil 4",
        "genre": "terror y accion",
        "mode": "un jugador",
        "text": (
            "Survival horror de accion en tercera persona, con tension constante y "
            "ambiente oscuro y claustrofobico. Administras recursos limitados mientras "
            "enfrentas enemigos amenazantes que te acechan. Es un juego para jugar "
            "solo, de una sola persona. Para quien busca pasar miedo, sustos, tension "
            "y una mezcla de terror y accion intensa en solitario."
        ),
    },
    {
        "name": "Phasmophobia",
        "genre": "terror cooperativo",
        "mode": "cooperativo",
        "text": (
            "Juego de terror de investigacion paranormal pensado para pasar miedo en "
            "grupo. Junto a tus amigos exploras lugares embrujados buscando pruebas de "
            "fantasmas, con comunicacion por voz y mucha tension. Esta hecho para "
            "jugar con amigos en cooperativo, en grupo, varias personas a la vez. "
            "Para quien disfruta los sustos, el terror compartido, asustarse "
            "acompanado y la cooperacion bajo presion."
        ),
    },

    # -- Plataformas / Aventura --------------------------------
    {
        "name": "Hollow Knight",
        "genre": "metroidvania",
        "mode": "un jugador",
        "text": (
            "Metroidvania de accion y exploracion en un mundo subterraneo "
            "interconectado, con estetica dibujada a mano y atmosfera melancolica y "
            "oscura. Combate exigente contra jefes dificiles y exploracion no lineal "
            "donde desbloqueas habilidades para llegar mas lejos. Es un juego para "
            "jugar solo. Para quien disfruta explorar con paciencia, superar retos "
            "dificiles y descubrir secretos en solitario."
        ),
    },
    {
        "name": "Celeste",
        "genre": "plataformas",
        "mode": "un jugador",
        "text": (
            "Juego de plataformas de precision exigente, con estetica pixelada y una "
            "historia emotiva sobre superacion personal y ansiedad. Saltas, esquivas "
            "y mides cada movimiento en niveles dificiles pero justos, con una banda "
            "sonora preciosa. Es un juego para jugar solo. Para quien busca un reto de "
            "habilidad, control preciso y una narrativa conmovedora en solitario."
        ),
    },
    {
        "name": "Super Mario Odyssey",
        "genre": "plataformas 3D",
        "mode": "un jugador y cooperativo",
        "text": (
            "Plataformas en tres dimensiones colorido, alegre y luminoso, con mundos "
            "variados llenos de secretos y creatividad. Saltas y exploras niveles "
            "imaginativos, accesibles para cualquiera pero con retos para expertos. "
            "Se juega solo o con un acompanante en cooperativo, ideal en familia o "
            "con ninos. Para quien busca diversion luminosa, exploracion relajada y "
            "una experiencia familiar y amable."
        ),
    },
    {
        "name": "Journey",
        "genre": "aventura artistica",
        "mode": "un jugador y cooperativo",
        "text": (
            "Aventura corta, contemplativa y visualmente bellisima sobre un viaje por "
            "el desierto hacia una montana lejana, sin dialogo ni violencia. Avanzas "
            "explorando y dejandote llevar por la atmosfera y la musica. Se puede "
            "jugar solo o con un companero anonimo en un cooperativo emotivo. Para "
            "quien busca una experiencia artistica, relajante, emocional y tranquila "
            "para desconectar, mas que un reto."
        ),
    },

    # -- Cooperativo / Fiesta ----------------------------------
    {
        "name": "It Takes Two",
        "genre": "aventura cooperativa",
        "mode": "cooperativo",
        "text": (
            "Aventura disenada exclusivamente para dos jugadores, para jugar de a dos, "
            "en pareja o con un amigo, con una historia encantadora y divertida. Las "
            "mecanicas cambian constantemente y los dos jugadores deben colaborar todo "
            "el tiempo para avanzar. No se puede jugar solo: es un juego para dos "
            "personas en cooperativo. Para quien quiere jugar acompanado, en pareja, "
            "con la novia, el novio o un amigo, y vivir una aventura compartida."
        ),
    },
    {
        "name": "Overcooked 2",
        "genre": "fiesta cooperativo",
        "mode": "cooperativo",
        "text": (
            "Juego de fiesta cooperativo, caotico y divertidisimo, donde cocinais a "
            "contrarreloj coordinandoos entre todos. Es sencillo de aprender, "
            "hilarante y estresante a partes iguales, con partidas cortas. Pensado "
            "para jugar con amigos o en familia, en grupo, de dos a cuatro personas. "
            "Para quien busca risas, diversion en grupo, cooperacion frenetica y un "
            "juego ideal para reuniones."
        ),
    },

    # -- Deportes / Carreras -----------------------------------
    {
        "name": "Rocket League",
        "genre": "deportes y conduccion",
        "mode": "multijugador",
        "text": (
            "Mezcla loca de futbol y coches a reaccion, competitiva, vistosa y de "
            "ritmo rapido. Conduces un coche para meter goles con una pelota gigante, "
            "facil de entender pero dificil de dominar. Es multijugador en equipo, "
            "ideal para jugar con amigos o competir en linea contra otros. Para quien "
            "busca competencia veloz, juego en equipo, partidas cortas y un deporte "
            "arcade adictivo."
        ),
    },
    {
        "name": "Mario Kart 8 Deluxe",
        "genre": "carreras arcade",
        "mode": "multijugador",
        "text": (
            "Juego de carreras arcade colorido y caotico, con objetos disparatados y "
            "circuitos imaginativos. Compites en carreras divertidas donde cualquiera "
            "puede ganar, sin complicaciones. Es ideal para jugar con amigos o en "
            "familia, en grupo, en el mismo sofa o en linea. Para quien busca "
            "diversion inmediata, partidas rapidas, risas y competir con amigos de "
            "forma ligera y accesible."
        ),
    },

    # -- Puzzle / Mente ----------------------------------------
    {
        "name": "Portal 2",
        "genre": "puzzle en primera persona",
        "mode": "un jugador y cooperativo",
        "text": (
            "Juego de puzzles en primera persona basado en portales y fisica, con un "
            "humor brillante y un diseno muy ingenioso. Resuelves acertijos creativos "
            "abriendo portales para moverte por cada sala. Tiene campana en solitario "
            "y un modo cooperativo excelente para jugar de a dos, con un amigo. Para "
            "quien disfruta resolver acertijos, pensar de forma creativa, los retos "
            "mentales y un guion con mucho ingenio."
        ),
    },

    # -- Shooters 2D / top-down --------------------------------
    {
        "name": "Enter the Gungeon",
        "genre": "shooter roguelike",
        "mode": "un jugador y cooperativo",
        "text": (
            "Shooter en dos dimensiones con vista desde arriba y estructura roguelike, "
            "rapido, fenetico y desafiante. Disparas y esquivas balas en mazmorras "
            "aleatorias llenas de armas disparatadas, con muerte permanente. Se juega "
            "solo o de a dos en cooperativo local. Para quien busca accion 2D intensa, "
            "violencia arcade, mucha rejugabilidad y un reto exigente, solo o con un amigo."
        ),
    },
    {
        "name": "Nuclear Throne",
        "genre": "shooter roguelike",
        "mode": "un jugador",
        "text": (
            "Shooter de accion en dos dimensiones con vista cenital y estilo pixelado "
            "crudo, rapido y muy violento. Avanzas por niveles generados al azar "
            "disparando a mutantes en un mundo postapocaliptico, con muerte permanente. "
            "Es un juego para jugar solo. Para quien busca accion 2D brutal, partidas "
            "cortas, dificultad alta y la adrenalina de empezar de nuevo cada vez."
        ),
    },
    {
        "name": "Hotline Miami",
        "genre": "accion top-down",
        "mode": "un jugador",
        "text": (
            "Juego de accion en dos dimensiones con vista desde arriba, ultraviolento y "
            "de ritmo frenetico, con estetica neon y banda sonora hipnotica. Limpias "
            "pisos llenos de enemigos a golpes y disparos en segundos, muriendo y "
            "reintentando sin parar. Es para jugar solo. Para quien busca violencia "
            "estilizada 2D, accion rapidisima, tension y un reto adictivo en solitario."
        ),
    },

    # -- Pelea -------------------------------------------------
    {
        "name": "Street Fighter 6",
        "genre": "pelea",
        "mode": "multijugador",
        "text": (
            "Juego de lucha uno contra uno con personajes carismaticos, combos y un "
            "tono vibrante y competitivo. Aprendes movimientos, lees al rival y mides "
            "cada golpe en combates rapidos. Pensado para jugar con amigos en el mismo "
            "sofa o competir en linea contra otros. Para quien disfruta los versus, "
            "la habilidad tecnica, la competencia y picarse con un amigo."
        ),
    },
    {
        "name": "Super Smash Bros. Ultimate",
        "genre": "pelea de plataformas",
        "mode": "multijugador",
        "text": (
            "Juego de pelea festivo y caotico donde personajes famosos se enfrentan en "
            "escenarios con plataformas, colorido y para todas las edades. Golpeas y "
            "sacas a los rivales del escenario en combates de hasta cuatro. Ideal para "
            "jugar con amigos o en familia, en grupo, en el mismo sofa. Para quien "
            "busca diversion en grupo, partidas locas y competir entre amigos sin "
            "complicaciones."
        ),
    },

    # -- Deportes reales ---------------------------------------
    {
        "name": "EA Sports FC 24",
        "genre": "deportes de futbol",
        "mode": "multijugador",
        "text": (
            "Simulador de futbol realista y emocionante con equipos y jugadores reales, modos de "
            "carrera y un fuerte componente en linea. Juegas partidos, gestionas tu "
            "equipo y compites por ser el mejor. Ideal para jugar con amigos en el "
            "sofa o competir en linea contra otros. Para quien le gusta el futbol, "
            "la competencia deportiva y picarse partidos con los amigos."
        ),
    },
    {
        "name": "NBA 2K24",
        "genre": "deportes de baloncesto",
        "mode": "multijugador",
        "text": (
            "Simulador de baloncesto realista y trepidante con equipos y estrellas de la NBA, "
            "modos de carrera y partidos en linea. Controlas a tu equipo en partidos "
            "llenos de tecnica y estrategia deportiva. Se juega solo, con amigos en el "
            "sofa o en linea contra otros. Para quien le gusta el baloncesto, los "
            "deportes realistas y competir en cancha con los amigos."
        ),
    },

    # -- Ritmo / Musica ----------------------------------------
    {
        "name": "Beat Saber",
        "genre": "ritmo y musica",
        "mode": "un jugador",
        "text": (
            "Juego de ritmo en realidad virtual donde cortas bloques al compas de la "
            "musica con dos sables de luz, energico y muy divertido. Sigues el ritmo "
            "de las canciones moviendo los brazos, sudando y mejorando tu puntaje. "
            "Es para jugar solo (aunque divierte con publico mirando). Para quien "
            "busca musica, movimiento, energia y un juego activo que pone a sudar."
        ),
    },
    {
        "name": "Guitar Hero III",
        "genre": "ritmo y musica",
        "mode": "un jugador y multijugador",
        "text": (
            "Juego de ritmo donde tocas canciones de rock con una guitarra de "
            "plastico siguiendo las notas en pantalla, festivo y nostalgico. Pulsas "
            "los botones al compas para sentirte una estrella del rock. Se juega solo "
            "o con amigos en duelos, en el sofa. Para quien busca musica, diversion festiva, "
            "nostalgia y picarse a quien toca mejor con un amigo."
        ),
    },

    # -- Battle royale / Multijugador masivo -------------------
    {
        "name": "Fortnite",
        "genre": "battle royale",
        "mode": "multijugador",
        "text": (
            "Battle royale colorido y desenfadado donde cien jugadores luchan hasta "
            "que queda uno, con construccion de estructuras y un tono alegre. "
            "Sobrevives, disparas y construyes en partidas dinamicas. Pensado para "
            "jugar con amigos en equipo o competir en linea contra otros. Para quien "
            "busca accion en linea, jugar en grupo con amigos y un ambiente animado "
            "y competitivo."
        ),
    },
    {
        "name": "League of Legends",
        "genre": "MOBA",
        "mode": "multijugador",
        "text": (
            "MOBA competitivo por equipos donde dos bandos de cinco luchan por "
            "destruir la base rival, con mucha estrategia y coordinacion. Eliges un "
            "campeon, subes de nivel y trabajas con tu equipo. Es totalmente en linea, "
            "ideal para jugar con amigos en grupo o competir contra otros. Para quien "
            "disfruta la estrategia en equipo, la competencia intensa y el juego "
            "coordinado en linea."
        ),
    },
    {
        "name": "Among Us",
        "genre": "deduccion social",
        "mode": "multijugador",
        "text": (
            "Juego de deduccion social en grupo donde la tripulacion hace tareas "
            "mientras un impostor sabotea y elimina en secreto, divertido y lleno de "
            "tension. Discutis, acusais y votais para descubrir al traidor. Pensado "
            "para jugar con amigos o en grupo, varias personas a la vez, con mucha "
            "charla. Para quien busca risas, enganos, jugar en grupo y picarse "
            "acusando a los amigos."
        ),
    },

    # -- MMO / Rol online --------------------------------------
    {
        "name": "World of Warcraft",
        "genre": "MMORPG",
        "mode": "multijugador",
        "text": (
            "MMORPG de fantasia epica y enorme donde miles de jugadores exploran un mundo "
            "persistente, hacen misiones, mazmorras y combaten juntos. Subes de nivel, "
            "mejoras tu personaje y te unes a otros en aventuras largas. Es un mundo en "
            "linea para jugar con amigos en grupo o conocer gente. Para quien busca un "
            "mundo enorme, progresion de personaje, rol y jugar acompanado por mucho "
            "tiempo."
        ),
    },
    {
        "name": "Final Fantasy XIV",
        "genre": "MMORPG",
        "mode": "multijugador",
        "text": (
            "MMORPG con una historia rica y emotiva, mundo de fantasia amplio y fuerte "
            "comunidad. Sigues una trama profunda mientras haces misiones, mazmorras y "
            "combates junto a otros jugadores. Es un mundo en linea pensado para jugar "
            "con amigos o en grupo. Para quien busca una buena historia, rol en linea, "
            "progresion larga y compartir aventuras con otra gente."
        ),
    },

    # -- Sigilo ------------------------------------------------
    {
        "name": "Dishonored",
        "genre": "sigilo y accion",
        "mode": "un jugador",
        "text": (
            "Juego de sigilo y accion en primera persona con poderes sobrenaturales, "
            "ambientado en una ciudad oscura y opresiva de estetica industrial. Eliges "
            "entre infiltrarte sin ser visto o luchar, con mucha libertad. Es para "
            "jugar solo. Para quien disfruta el sigilo, la libertad de enfoque, las "
            "decisiones y una atmosfera sombria y original en solitario."
        ),
    },
    {
        "name": "Metal Gear Solid V",
        "genre": "sigilo y accion",
        "mode": "un jugador",
        "text": (
            "Juego de sigilo y accion en un mundo abierto, con infiltracion tactica y "
            "una historia militar cinematografica. Planeas como colarte en bases "
            "enemigas, eliges tus herramientas y actuas con libertad total. Es para "
            "jugar solo. Para quien disfruta el sigilo, planear cada movimiento, la "
            "libertad tactica y una narrativa adulta en solitario."
        ),
    },

    # -- Soulslike ---------------------------------------------
    {
        "name": "Dark Souls III",
        "genre": "RPG de accion soulslike",
        "mode": "un jugador y cooperativo",
        "text": (
            "RPG de accion exigente y oscuro, con combate metodico, jefes durisimos y "
            "una atmosfera melancolica y decadente. Aprendes de cada muerte y avanzas "
            "con cautela por un mundo hostil. Se juega solo, con opcion de invocar "
            "ayuda cooperativa para los jefes. Para quien busca un reto muy dificil, "
            "sensacion de logro, atmosfera sombria y superar lo imposible, solo o "
            "acompanado."
        ),
    },
    {
        "name": "Sekiro: Shadows Die Twice",
        "genre": "accion soulslike",
        "mode": "un jugador",
        "text": (
            "Juego de accion exigente ambientado en un Japon feudal sombrio, con "
            "combate de espada basado en el ritmo y los reflejos, y jefes durisimos. "
            "Bloqueas, esquivas y atacas con precision en duelos intensos. Es para "
            "jugar solo. Para quien busca un reto altisimo, combate tecnico, "
            "ambientacion historica japonesa y la satisfaccion de dominar lo dificil."
        ),
    },

    # -- Novela visual / Narrativo -----------------------------
    {
        "name": "Doki Doki Literature Club",
        "genre": "novela visual",
        "mode": "un jugador",
        "text": (
            "Novela visual que empieza como un club de literatura escolar inocente y "
            "da un giro oscuro y perturbador, jugando con tus expectativas. Lees, "
            "eliges y avanzas una historia con mucho texto y sorpresas. Es para jugar "
            "solo. Para quien disfruta leer, las historias con giros, el terror "
            "psicologico y experiencias narrativas originales en solitario."
        ),
    },
    {
        "name": "Life is Strange",
        "genre": "aventura narrativa",
        "mode": "un jugador",
        "text": (
            "Aventura narrativa episodica sobre una adolescente que puede rebobinar el "
            "tiempo, con tono emotivo, melancolico y decisiones que pesan. Exploras, "
            "hablas y eliges, moldeando una historia intima y conmovedora. Es para "
            "jugar solo. Para quien disfruta las historias emocionales, los personajes "
            "humanos, decidir y una experiencia narrativa tranquila en solitario."
        ),
    },
    {
        "name": "Detroit: Become Human",
        "genre": "aventura narrativa",
        "mode": "un jugador",
        "text": (
            "Aventura narrativa cinematografica sobre androides que despiertan "
            "conciencia, con tono de ciencia ficcion adulto y muchas decisiones "
            "ramificadas. Tus elecciones cambian el destino de los personajes y el "
            "final. Es para jugar solo. Para quien disfruta las historias profundas, "
            "decidir, los dilemas morales y una experiencia tipo pelicula interactiva "
            "en solitario."
        ),
    },

    # -- Point and click / Aventura grafica --------------------
    {
        "name": "Return of the Obra Dinn",
        "genre": "misterio y deduccion",
        "mode": "un jugador",
        "text": (
            "Juego de misterio y deduccion con un estilo visual unico en blanco y "
            "negro, donde investigas que le paso a la tripulacion de un barco "
            "fantasma. Observas escenas congeladas y deduces la identidad y destino de "
            "cada persona. Es para jugar solo. Para quien disfruta resolver misterios, "
            "deducir, pensar con calma y un juego original e inteligente en solitario."
        ),
    },
    {
        "name": "Untitled Goose Game",
        "genre": "puzzle y humor",
        "mode": "un jugador y cooperativo",
        "text": (
            "Juego de puzzles con humor donde eres un ganso travieso que fastidia a "
            "los habitantes de un pueblo, ligero, gracioso y relajado. Resuelves "
            "pequenos retos haciendo travesuras. Se juega solo o de a dos en "
            "cooperativo. Para quien busca algo divertido, ligero, original y para "
            "reir un rato, solo o con un amigo."
        ),
    },

    # -- Cartas / Estrategia de mesa ---------------------------
    {
        "name": "Balatro",
        "genre": "roguelike de cartas",
        "mode": "un jugador",
        "text": (
            "Roguelike de cartas basado en el poker, adictivo y de tono relajado pero "
            "muy estrategico. Armas manos de poker y combinas comodines para sumar "
            "puntuaciones enormes, con cada partida distinta. Es para jugar solo. Para "
            "quien disfruta el reto mental tranquilo, combinar y optimizar, la "
            "rejugabilidad y picar 'una partida mas' en solitario."
        ),
    },
    {
        "name": "Inscryption",
        "genre": "roguelike de cartas",
        "mode": "un jugador",
        "text": (
            "Juego de cartas con un giro oscuro y perturbador que mezcla deckbuilding, "
            "escape room y misterio, de atmosfera inquietante. Juegas partidas de "
            "cartas mientras descubres secretos cada vez mas raros. Es para jugar "
            "solo. Para quien disfruta las cartas, los misterios, el terror sutil y "
            "las experiencias originales que rompen lo esperado, en solitario."
        ),
    },

    # -- Carreras / Conduccion ---------------------------------
    {
        "name": "Forza Horizon 5",
        "genre": "carreras de mundo abierto",
        "mode": "un jugador y multijugador",
        "text": (
            "Juego de carreras de mundo abierto ambientado en Mexico, vistoso y "
            "luminoso, con coches reales y total libertad para conducir. Compites en "
            "carreras o exploras paisajes preciosos a tu aire. Se juega solo o en "
            "linea con amigos. Para quien busca conduccion realista pero accesible, "
            "paisajes bonitos, libertad y competir o pasear con amigos."
        ),
    },

    # -- Simulacion / Gestion alternativa ----------------------
    {
        "name": "RimWorld",
        "genre": "simulacion de colonia",
        "mode": "un jugador",
        "text": (
            "Simulador de gestion de una colonia de naufragos en un planeta lejano, sombrio y "
            "profundo y generador de historias emergentes. Gestionas colonos, "
            "recursos, defensa y crisis inesperadas en partidas largas. Es para jugar "
            "solo. Para quien disfruta gestionar sistemas complejos, planificar, las "
            "historias que surgen solas y el reto de supervivencia a largo plazo."
        ),
    },
    {
        "name": "Factorio",
        "genre": "simulacion de automatizacion",
        "mode": "un jugador y multijugador",
        "text": (
            "Juego de construccion y automatizacion donde montas fabricas cada vez mas "
            "grandes y eficientes en un planeta alienigena, absorbente y adictivo. "
            "Diseas cintas, ensambladoras y logistica para producir a gran escala. Se "
            "juega solo o con amigos en cooperativo. Para quien disfruta optimizar, "
            "resolver problemas de ingenieria, construir sistemas y el vicio de "
            "'un paso mas', solo o en grupo."
        ),
    },

    # -- Plataformas / Metroidvania adicionales ----------------
    {
        "name": "Ori and the Blind Forest",
        "genre": "metroidvania",
        "mode": "un jugador",
        "text": (
            "Metroidvania de plataformas precioso y emotivo, con arte pintado a mano, "
            "musica conmovedora y una historia tierna y melancolica. Exploras un "
            "bosque magico, ganas habilidades y superas secciones de plataformas "
            "exigentes. Es para jugar solo. Para quien busca belleza visual, emocion, "
            "exploracion y un reto de plataformas con corazon, en solitario."
        ),
    },
    {
        "name": "Cuphead",
        "genre": "accion y plataformas",
        "mode": "un jugador y cooperativo",
        "text": (
            "Juego de accion y plataformas durisimo con un precioso estilo de dibujos "
            "animados de los anos 30, centrado en peleas contra jefes. Memorizas "
            "patrones y reaccionas rapido en combates exigentes y vistosos. Se juega "
            "solo o de a dos en cooperativo local. Para quien busca un reto muy "
            "dificil, estetica unica, jefes memorables y picarselas con un amigo."
        ),
    },

    # -- Indie narrativo / Experiencias unicas -----------------
    {
        "name": "Papers, Please",
        "genre": "simulacion e indie narrativo",
        "mode": "un jugador",
        "text": (
            "Juego indie donde eres un inspector de aduanas en un pais ficticio "
            "opresivo, revisando papeles y decidiendo a quien dejas pasar, de tono "
            "gris, tenso y moralmente dificil. Cada decision afecta a tu familia y a "
            "los viajeros. Es para jugar solo. Para quien disfruta las experiencias "
            "originales, los dilemas morales, las historias con peso y un juego "
            "reflexivo y distinto en solitario."
        ),
    },
    {
        "name": "Undertale",
        "genre": "RPG indie",
        "mode": "un jugador",
        "text": (
            "RPG indie con estilo retro donde puedes resolver los combates sin matar "
            "a nadie, con mucho humor, corazon y giros emotivos. Tus decisiones de "
            "perdonar o pelear cambian toda la historia. Es para jugar solo. Para "
            "quien busca una historia original y conmovedora, humor, personajes "
            "entranables y un juego con alma que rompe las reglas, en solitario."
        ),
    },
    {
        "name": "Outer Wilds",
        "genre": "aventura y exploracion",
        "mode": "un jugador",
        "text": (
            "Aventura de exploracion espacial donde revives el mismo ciclo de 22 "
            "minutos investigando los misterios de un sistema solar, contemplativa y "
            "fascinante. Avanzas solo con curiosidad y conocimiento, sin combate. Es "
            "para jugar solo. Para quien busca misterio, descubrir por su cuenta, una "
            "experiencia unica e inteligente y la maravilla de explorar lo desconocido."
        ),
    },
    {
        "name": "Hollow Knight: Silksong",
        "genre": "metroidvania",
        "mode": "un jugador",
        "text": (
            "Metroidvania de accion y exploracion, agil y exigente, con arte dibujado "
            "a mano y una atmosfera misteriosa y melancolica. Recorres un reino "
            "interconectado, ganas habilidades y enfrentas jefes dificiles. Es para "
            "jugar solo. Para quien disfruta explorar con paciencia, el combate "
            "preciso, los retos altos y descubrir secretos en solitario."
        ),
    },

    # -- Terror indie ------------------------------------------
    {
        "name": "Five Nights at Freddy's",
        "genre": "terror indie",
        "mode": "un jugador",
        "text": (
            "Juego de terror indie donde vigilas las camaras de una pizzeria de noche "
            "mientras animatronicos siniestros intentan alcanzarte, con sustos secos y "
            "mucha tension. Gestionas energia y puertas para sobrevivir hasta el "
            "amanecer. Es para jugar solo. Para quien busca pasar miedo, sustos, "
            "tension claustrofobica y un terror sencillo pero intenso en solitario."
        ),
    },
    {
        "name": "Outlast",
        "genre": "terror",
        "mode": "un jugador",
        "text": (
            "Survival horror en primera persona donde recorres un manicomio "
            "abandonado solo con una camara de vision nocturna, sin armas, huyendo del "
            "horror. Te escondes y corres en un ambiente oscuro y aterrador. Es para "
            "jugar solo. Para quien busca terror intenso, indefension, sustos fuertes "
            "y una experiencia angustiante de miedo puro en solitario."
        ),
    },
    {
        "name": "Amnesia: The Dark Descent",
        "genre": "terror psicologico",
        "mode": "un jugador",
        "text": (
            "Survival horror de terror psicologico donde exploras un castillo "
            "tenebroso sin poder defenderte, gestionando tu cordura en la oscuridad. "
            "Te escondes de criaturas y resuelves puzzles bajo tension constante. Es "
            "para jugar solo. Para quien busca miedo psicologico, atmosfera opresiva, "
            "indefension y un terror lento y angustiante en solitario."
        ),
    },
    {
        "name": "Lethal Company",
        "genre": "terror cooperativo",
        "mode": "cooperativo",
        "text": (
            "Juego de terror cooperativo donde un equipo recoge chatarra en lunas "
            "abandonadas para cumplir una cuota, esquivando monstruos, con humor y "
            "mucho caos. Os coordinais por voz mientras todo sale mal de formas "
            "graciosas y aterradoras. Pensado para jugar con amigos en grupo, varias "
            "personas. Para quien busca terror y risas a la vez, jugar en grupo y el "
            "caos compartido con los amigos."
        ),
    },

    # -- Casuales multijugador modernos ------------------------
    {
        "name": "R.E.P.O.",
        "genre": "terror cooperativo",
        "mode": "cooperativo",
        "text": (
            "Juego de terror cooperativo donde hasta seis jugadores recogen objetos "
            "fragiles con fisicas locas en lugares siniestros, cumpliendo una cuota, "
            "con humor y sustos. Os coordinais por voz para transportar el botin sin "
            "romperlo ni morir. Pensado para jugar con amigos en grupo, varias "
            "personas a la vez. Para quien busca terror divertido, fisicas caoticas, "
            "risas y jugar en grupo con los amigos."
        ),
    },
    {
        "name": "PEAK",
        "genre": "supervivencia cooperativa",
        "mode": "cooperativo",
        "text": (
            "Juego de escalada cooperativo donde hasta cuatro exploradores trepan una "
            "montana traicionera tras un accidente, donde el minimo error es fatal, "
            "con humor y mapas que cambian. Os ayudais entre todos a subir gestionando "
            "comida y objetos. Pensado para jugar con amigos en grupo. Para quien "
            "busca un reto cooperativo, caos divertido, depender de los amigos y "
            "partidas en grupo cargadas de risas."
        ),
    },
    {
        "name": "Content Warning",
        "genre": "terror cooperativo",
        "mode": "cooperativo",
        "text": (
            "Juego de terror cooperativo donde un grupo de amigos graba videos de "
            "miedo en un mundo subterraneo para hacerse virales, con humor absurdo y "
            "sustos. Os coordinais por voz buscando criaturas que filmar sin morir. "
            "Pensado para jugar con amigos en grupo, varias personas. Para quien busca "
            "terror gracioso, jugar en grupo, grabar tonterias y reir con los amigos."
        ),
    },
    {
        "name": "Fall Guys",
        "genre": "fiesta battle royale",
        "mode": "multijugador",
        "text": (
            "Juego de fiesta colorido y caotico donde decenas de munecos compiten en "
            "pruebas de obstaculos absurdas hasta que queda un ganador, alegre y "
            "desenfadado. Saltas, empujas y sobrevives a minijuegos locos. Pensado "
            "para jugar con amigos o en linea, en grupo. Para quien busca diversion "
            "ligera, risas, partidas rapidas y competir de forma boba con los amigos."
        ),
    },
    {
        "name": "Stumble Guys",
        "genre": "fiesta battle royale",
        "mode": "multijugador",
        "text": (
            "Juego de fiesta caotico y colorido para movil y PC donde muchos "
            "jugadores corren por circuitos de obstaculos eliminandose hasta que queda "
            "uno, ligero y accesible. Saltas y esquivas trampas en partidas rapidas. "
            "Pensado para jugar con amigos o en linea, en grupo. Para quien busca "
            "diversion inmediata, partidas cortas, risas y competir facil con amigos."
        ),
    },
    {
        "name": "Gang Beasts",
        "genre": "pelea de fiesta",
        "mode": "multijugador",
        "text": (
            "Juego de pelea de fiesta con munecos gelatinosos y fisicas ridiculas que "
            "se dan golpes torpes en escenarios peligrosos, hilarante y caotico. "
            "Forcejeas y lanzas a los rivales al vacio entre risas. Pensado para jugar "
            "con amigos en el sofa, en grupo. Para quien busca diversion boba, risas, "
            "caos fisico y picarse a golpes con los amigos."
        ),
    },
    {
        "name": "Human: Fall Flat",
        "genre": "puzzle de fisica cooperativo",
        "mode": "un jugador y cooperativo",
        "text": (
            "Juego de puzzles de fisica con un muneco torpe y blandengue que resuelve "
            "retos de forma tambaleante y graciosa, ligero y relajado. Manipulas el "
            "entorno con controles deliberadamente torpes. Se juega solo o con amigos "
            "en cooperativo, en grupo. Para quien busca diversion relajada, risas, "
            "resolver acertijos sin presion y el caos de jugar con amigos."
        ),
    },

    # -- Action RPG / Hack and slash ---------------------------
    {
        "name": "NieR: Automata",
        "genre": "RPG de accion",
        "mode": "un jugador",
        "text": (
            "RPG de accion y hack and slash con androides en un mundo postapocaliptico, "
            "de combate agil, banda sonora preciosa y una historia profunda y "
            "filosofica. Combates fluido, exploras y vives multiples finales que "
            "resignifican todo. Es para jugar solo. Para quien busca accion estilosa, "
            "una historia emotiva y reflexiva, y una experiencia memorable y unica en "
            "solitario."
        ),
    },
    {
        "name": "Stellar Blade",
        "genre": "RPG de accion",
        "mode": "un jugador",
        "text": (
            "Juego de accion y hack and slash con una protagonista en un mundo "
            "postapocaliptico, de combate elegante basado en esquivas y parries, "
            "vistoso y estiloso. Combates con tecnica, exploras y enfrentas jefes "
            "espectaculares. Es para jugar solo. Para quien busca accion fluida y "
            "vistosa, combate exigente, buen diseno visual y una aventura intensa en "
            "solitario."
        ),
    },
    {
        "name": "Devil May Cry 5",
        "genre": "accion hack and slash",
        "mode": "un jugador",
        "text": (
            "Hack and slash frenetico y estiloso donde encadenas combos espectaculares "
            "contra demonios, con tono exagerado, energico y muy vistoso. Combates con "
            "estilo buscando el maximo lucimiento. Es para jugar solo. Para quien "
            "busca accion pura, combate vistoso y profundo, adrenalina y sentirse "
            "genial mientras reparte en solitario."
        ),
    },
    {
        "name": "Bayonetta",
        "genre": "accion hack and slash",
        "mode": "un jugador",
        "text": (
            "Hack and slash exagerado y estiloso protagonizado por una bruja que "
            "combate angeles con magia y armas, de tono extravagante, energico y "
            "espectacular. Encadenas combos elegantes y esquivas con estilo. Es para "
            "jugar solo. Para quien busca accion vistosa, combate fluido y tecnico, "
            "espectaculo y personalidad desbordante en solitario."
        ),
    },
    {
        "name": "Monster Hunter: World",
        "genre": "RPG de accion y caza",
        "mode": "un jugador y cooperativo",
        "text": (
            "RPG de accion donde cazas enormes monstruos en ecosistemas vivos, mejoras "
            "tu equipo con sus materiales y repites para hacerte mas fuerte, profundo "
            "y absorbente. Estudias a cada bestia y planeas la caza. Se juega solo o "
            "con amigos en cooperativo, en grupo. Para quien busca combate tactico, "
            "progresion larga, cazar en equipo y el vicio de mejorar con los amigos."
        ),
    },

    # -- Aventura / Mundo abierto adicionales ------------------
    {
        "name": "Red Dead Redemption 2",
        "genre": "accion y aventura de mundo abierto",
        "mode": "un jugador y multijugador",
        "text": (
            "Aventura de mundo abierto en el lejano oeste con una historia profunda y "
            "emotiva, mundo vivo y detallado, y un ritmo pausado y cinematografico. "
            "Cabalgas, cazas y vives la decadencia de los forajidos. Tiene campana en "
            "solitario y modo en linea con amigos. Para quien busca una gran historia, "
            "inmersion, un mundo creible y explorar con calma, solo o acompanado."
        ),
    },
    {
        "name": "The Legend of Zelda: Breath of the Wild",
        "genre": "aventura de mundo abierto",
        "mode": "un jugador",
        "text": (
            "Aventura de mundo abierto luminosa y libre donde exploras un reino enorme "
            "trepando, planeando y resolviendo santuarios a tu manera, con tono "
            "sereno y maravilloso. Vas a donde quieras desde el primer momento. Es "
            "para jugar solo. Para quien busca exploracion libre, descubrir, paisajes "
            "bonitos, ingenio y la sensacion de aventura pura en solitario."
        ),
    },
    {
        "name": "Subnautica",
        "genre": "supervivencia y exploracion",
        "mode": "un jugador",
        "text": (
            "Juego de supervivencia y exploracion submarina en un planeta oceanico "
            "alienigena, fascinante y a ratos angustiante por las profundidades "
            "oscuras. Construyes bases, buscas recursos y descubres el misterio del "
            "fondo del mar. Es para jugar solo. Para quien busca explorar, "
            "supervivencia inmersiva, asombro y un punto de tension al adentrarse en "
            "lo desconocido en solitario."
        ),
    },
    {
        "name": "No Man's Sky",
        "genre": "exploracion espacial",
        "mode": "un jugador y multijugador",
        "text": (
            "Juego de exploracion espacial con un universo casi infinito de planetas "
            "generados, donde vuelas, construyes, comercias y sobrevives, relajado y "
            "vasto. Exploras mundos a tu ritmo sin rumbo fijo. Se juega solo o con "
            "amigos en linea. Para quien busca explorar sin limites, libertad, "
            "asombro espacial y perderse a su aire, solo o acompanado."
        ),
    },

    # -- Estrategia / Gestion adicionales ----------------------
    {
        "name": "Frostpunk",
        "genre": "estrategia de supervivencia",
        "mode": "un jugador",
        "text": (
            "Juego de estrategia y gestion de una ciudad helada al borde de la "
            "extincion, sombrio y angustiante, donde cada decision moral pesa. "
            "Administras recursos, gente y leyes para sobrevivir al frio extremo. Es "
            "para jugar solo. Para quien busca gestion dificil, dilemas morales, "
            "tension constante y un reto de supervivencia opresivo en solitario."
        ),
    },
    {
        "name": "XCOM 2",
        "genre": "estrategia por turnos",
        "mode": "un jugador",
        "text": (
            "Estrategia tactica por turnos donde diriges una resistencia contra una "
            "invasion alienigena, tensa y exigente, con muerte permanente de tus "
            "soldados. Planeas cada movimiento en combates donde un error se paga "
            "caro. Es para jugar solo. Para quien busca estrategia tactica profunda, "
            "decisiones tensas, planificar con cuidado y un reto cerebral en solitario."
        ),
    },
    {
        "name": "Don't Starve",
        "genre": "supervivencia",
        "mode": "un jugador",
        "text": (
            "Juego de supervivencia de tono oscuro y estetica peculiar dibujada a "
            "mano, dificil y castigador, donde gestionas hambre, cordura y peligros en "
            "un mundo hostil. Cada error puede ser el final. Es para jugar solo. Para "
            "quien busca un reto de supervivencia exigente, atmosfera tetrica, "
            "aprender a base de morir y la satisfaccion de aguantar mas, en solitario."
        ),
    },

    # -- Plataformas / Indie adicionales -----------------------
    {
        "name": "Cult of the Lamb",
        "genre": "roguelike y gestion",
        "mode": "un jugador",
        "text": (
            "Juego que mezcla accion roguelike con gestion de una secta, de estetica "
            "adorable pero macabra y tono gracioso y oscuro a la vez. Combates en "
            "mazmorras y luego administras a tus fieles en tu aldea. Es para jugar "
            "solo. Para quien busca algo original, mezcla de generos, humor negro, "
            "gestion ligera y accion con rejugabilidad en solitario."
        ),
    },
    {
        "name": "Spelunky 2",
        "genre": "plataformas roguelike",
        "mode": "un jugador y cooperativo",
        "text": (
            "Plataformas roguelike donde exploras cuevas generadas al azar llenas de "
            "trampas y enemigos, durisimo y de muerte permanente, pero adictivo. Cada "
            "partida es distinta y cualquier descuido te mata. Se juega solo o con "
            "amigos en cooperativo local. Para quien busca un reto altisimo, "
            "rejugabilidad, aprender de cada muerte y picarselas con un amigo."
        ),
    },
    {
        "name": "Vampire Survivors",
        "genre": "roguelike de accion",
        "mode": "un jugador",
        "text": (
            "Juego roguelike donde sobrevives a hordas enormes de enemigos con armas "
            "que se disparan solas y van haciendose brutales, adictivo, sencillo y "
            "relajante a la vez. Subes de nivel y arrasas pantallas enteras. Es para "
            "jugar solo. Para quien busca algo adictivo y barato de jugar, "
            "progresion satisfactoria, partidas cortas y desconectar sin complicarse, "
            "en solitario."
        ),
    },
]