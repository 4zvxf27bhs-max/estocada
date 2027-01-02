# Estocada

Juego de pelea de plataformas en pixel art para jugar entre amigos: plataformas y caos tipo Smash, esgrima tipo Nidhogg. De 1 a 5 combatientes (4 al abrir), u 8 en Equipos, La bomba y Personalizado (`CON8`, `cupo`); los lugares sin humano los llenan bots. Todo está en `index.html` (HTML + CSS + JS), sin dependencias, a 60 fps y con Web Audio (música hecha con código y efectos grabados).

Responde en español. El código, los comentarios y los textos del juego también van en español.

## Cómo trabajar

- Abrir `index.html` en el navegador basta para jugar. No hay paso de compilación.
- Los números de balance están en `CFG`, al inicio del script. También en `METAS` y `DONES`.
- Después de tocar combate, movimiento, bots o red, corre las pruebas de `pruebas/`.
- **El menú PvP se queda como está.** El dueño pidió no cambiar su estilo. Solo se agregan las opciones o líneas de ayuda que hagan falta.
- Los modos de juego no van sueltos en el menú: se agregan en `MODOS` y aparecen en el botón "Escoger modo", junto a Pelear.
- Al terminar y probar un cambio, súbelo a `main` sin preguntar, salvo que el dueño diga que no. La página de claude.ai solo se toca cuando la pida.
- El juego es muy rápido: evita mecánicas que obliguen a pensar demasiado. Es mejor exagerado y vistoso que sutil.
- Al cambiar una mecánica, actualiza también la ayuda del menú y a los bots.
- Si divides el archivo en módulos, conserva una versión de un solo archivo para compartir.

## Mapa del código (secciones numeradas en los comentarios)

1. Ajustes (`CFG`, personajes, arenas) · 2. Audio · 3. Entrada · 4. Estado (`G`, `iniciar`)
5. Física y combate (`pasoPJ`, `ataque`, `herir`, `morir`, `pasoArmas`) · 5a. Metas de daño · 5b. Reliquias · 5c. Golpes múltiples · 5d. Modo fantasma · 5e. Duelo final · 5f. Mapa: derrumbe y aparatos · 5g. Modos con reglas propias
6. Bots (`pensar`) · 7. Animación (`posar`) · 8. Escenario · 9. Cámara · 9b. Pixel art (`dibujarPx`)
10. HUD, menús y flujo · 10b. Historia · 11. Bucle · 12. En línea (`red`)

Todo se dibuja en pixel art (`dibujarPx`), también las peleas de fondo de los menús (`G.demo`), que van sin letreros ni barras. Un píxel de arte = 4 unidades del mundo (`PX`).

**Skins** (`SKINS`; botón "Escoger skin", `#bSkin`): 12 aspectos, solo cambian el dibujo; golpes y alcance son iguales.
- El Básico es una persona lisa de un color con ojos de rayita y tenis. El dueño no quiere cosas raras en el cuello ni parches de sombra.
- Cada skin lleva una prenda grande del color del jugador (letras `r` y `R`) para distinguirse de lejos. Uno nuevo debe cumplirlo; hay que verlo en los 8 colores.
- Un skin es una línea en `SKINS`: gorro dibujado con letras (`TELA` y `COL` dan los colores), ropa por partes y espada (`HOJAS`). Lo pinta `vestir`; capas y alas se mueven con la velocidad.
- Hoy todos están abiertos para pruebas (`TODO_ABIERTO`). Sin eso, solo el Básico está abierto al principio y los otros 11 se ganan pasando niveles de la Historia (`abierto`, `nivelSkin`), a petición del dueño. Los bots usan cualquiera.
- Se escoge por control (`misSkins`) y se guarda en el navegador. Los bots llevan uno al azar. En línea el amigo manda el suyo en la clave `k` y el anfitrión reparte todos al empezar (`h.k`).

**Espada, estela, parada y KO** (`LOOK`, `f.lk` = un número por lista; 0 es lo de siempre): se escogen aparte del skin, en las categorías de "Escoger skin" (solo se ven en PvP; valen también en la Historia). Salieron de un catálogo que mandó el dueño. Solo cambian el dibujo.
- Espadas: `hojaNueva` (todas miden lo mismo). Estelas: `estela`, terminan en la punta de la hoja para no engañar con el alcance. Parada: `parry`. KO: `hacerKO` y `dibujarKO` deshacen el propio dibujo de quien cae; se ve el KO de quien muere, no el de quien lo mata.
- Todo efecto lleva algo del color del jugador o del equipo (`pjFx`). Las miniaturas se mueven solas (`muestraPJ`).
- Se guarda en `LOOK_CLAVE`. En línea viaja en la clave `z` (y `h.z`); el KO y la parada, como eventos `k` e `y`. Los bots llevan uno al azar; en la Historia, lo de siempre.
- `TODO_ABIERTO` desbloquea todo, también los skins, de momento y a petición del dueño, para hacer pruebas. En el futuro se bloquearán: falta decidir cómo se ganan. No lo apagues sin que lo pida.

**Sonidos** (sección 2; grabaciones en `SONIDOS`, sección 13, al final del archivo): 32 efectos en mp3 guardados dentro de `index.html`, de OpenGameArt, todos CC0 (`CREDITOS.md`). El dueño los aprobó.
- Micro-variación obligatoria, a petición del dueño: todo sonido cambia de tono ±7 % (`VAR_TONO`) y de brillo (`TIMBRE`) cada vez, y nunca repite la misma toma dos veces seguidas. Los que más se oyen (pisada, corte, golpe, puño, choque…) llevan de 3 a 5 tomas; uno nuevo también debe llevarlas.
- El dueño pidió el golpe menos ruidoso: está en .34. No subirlo.
- Se tocan con `grabado`; si uno falta o no ha cargado, suena la versión hecha con código (`FX`). Siguen hechos con código: cuenta, tensión, imán, pulso, golpes múltiples y victoria.
- Para agregar sonidos, solo CC0 o con permiso de venta, y anotarlos en `CREDITOS.md`. La música la busca el dueño.

La simulación corre a pasos fijos, 52.8 por segundo; el dibujo interpola. Son 60 por `RITMO` (0.88): el dueño pidió todo el juego 4 % más lento, luego otro 3 % y otro 5 %, con la misma movilidad. Para hacerlo más lento o más rápido en general se cambia `RITMO`, no `CFG`. Los tiempos de `CFG` están en cuadros.

**Efectos calmados** (`FX`): el dueño los pidió menos saturados para entender la pelea. Nada debe parpadear rápido ni llenar la pantalla de color: quien está protegido al reaparecer se ve transparente y fijo. Los colores de las partículas pasan por `suave`. Esto manda sobre "mejor exagerado que sutil".

Arenas en `ARENAS`: Ruinas (todos los modos), Mazmorra (Batalla, Personalizado y Práctica) Molino (las mismas más Normal), Perrito (todos los modos) y los 10 mapas con tema (todos los modos, `CON_TEMA`). `mapas()` dice cuáles se pueden escoger en cada modo y cada modo recuerda la suya (`OP.mapas`). Por defecto sale **Aleatorio** (`AZAR`, `mapaJuega`), a petición del dueño: un mapa al azar en cada pelea, sin repetir el anterior. Su miniatura muestra máximo 3 mapas (`AZAR_MINI`), sorteados entre los del modo. Mazmorra no está en Normal porque al principio no hay agua donde caer. Se escoge con el botón "Escoger mapa" (`#bMapa`, `pintarMapas`), con una miniatura de cada uno que se dibuja sola al cargar (`hacerMinis`). El mapa en uso es `G.arenaN`.

## Historia (sección 10b)

- Es lo primero que se ve al abrir el juego, con su propio menú (`#historia`); el botón "Modo PvP" lleva al menú de siempre y "Historia" regresa (`vista`, `verVista`). Lo pidió el dueño, inspirado en Gun Mayhem. Quien abre un enlace de sala entra directo a PvP.
- `HIST`: 14 niveles, uno por mapa, cada uno con algo nuevo (1 contra 2, 2 contra 2, bomba, corona, jefe, aguantar 40 s, ser el juggernaut…). Un nivel nuevo es una línea; los campos se explican arriba de la lista.
- Usa las reglas del modo que diga `modo`. `G.H` es el nivel en juego. Uno o dos humanos en la misma computadora; no va en línea.
- **Tutorial** (`TUTO`, `tutorial`, `pasoTuto`; letrero `#tuto`): corto y sencillo, a petición del dueño. Diez pasos que se aprenden haciéndolos: moverse, doble salto, pegar, cubrirse, los cinco ataques especiales (una frase de para qué sirve cada uno) y una pelea fácil. Sale solo antes del nivel 1 la primera vez y se repite con el botón "Tutorial"; siempre se puede saltar. Corre sobre la Práctica (`G.tuto`) y muestra las teclas que tenga puestas cada quien, los botones del control o los táctiles. Si cambian los controles, revisa sus textos.
- El avance (`hechos`) se guarda en el navegador (`HIST_CLAVE`). Borrar los datos del navegador lo pierde.
- Dificultad medida solo con un bot Normal en lugar de la persona: falta que la prueben personas. Los jefes son el 7, el 13 y el 14.
- El último nivel es el Juggernaut (la Bestia, en la Mazmorra), a petición del dueño. Los niveles nuevos van antes de él; si cambia el orden, hay que convertir el avance guardado y subir el número de `HIST_CLAVE`.

## Reglas actuales

Las reglas de cada modo están en `REGM` (de la partida, sobre `REG0`) y `RM` (de cada jugador). Un modo nuevo va en `MODOS`, `REGM`, `RM` y al final de `MODOS_RED`.

**Modo Normal** (clave `agua`; el que sale al abrir el juego; antes se llamaba "Al agua"; `G.empuje`, ajustes `RA`)
- Te matan el agua y los golpes: cada vida aguanta 3, y sube 1 con cada eliminado hasta 6, igual que en Batalla (`RA` copia a `RN`), a petición del dueño. Cada golpe empuja más que el anterior (`AGUA_*`): el primero unos 450 de distancia y el último cruza el mapa, aguantes 3 o 6.
- La vida también mide el empuje; una reliquia la llena.

**Modo Batalla** (clave `normal`; antes se llamaba "Normal")
- La vida son golpes (`G.golpes`, ajustes `RN`): cada vida aguanta 3 y cualquier golpe quita uno, sea de espada, puño, reliquia o trampa. El HUD muestra un cuadro por golpe.
- Solo cuando alguien pierde su última vida, los demás suben 1 su máximo y se curan 1 (`GOLPES_ELIM`). Perder una vida que no es la última no da nada. Tope: 6 (`GOLPES_TOPE`).
- Hay reliquias, adrenalina (en la última vida, con 2 golpes restantes o menos; sus golpes quitan 2) y último duelo. No hay golpes múltiples ni metas de daño.
- El dueño lo cambió porque con mucha vida y mucho caos no se sentían las consecuencias: evita regresarle vida o efectos.

**Derrumbe** (automático en todos los mapas, presentes y futuros; no en Práctica ni en las peleas de fondo)
- El mapa se cae por etapas, de las orillas al centro y de arriba hacia abajo: `DERR_N` etapas en `DERR_T` cuadros (20 en 3 minutos, a petición del dueño; antes eran 10). Parpadea en rojo 3 segundos antes. La última etapa es la arena del duelo, y de ahí ya no se reduce.
- `arenaEn(A,k)` da el mapa de la etapa `k`. Todo sale del reloj del anfitrión (`G.reloj`), así que el invitado lo calcula solo. El último duelo salta directo a la última etapa.
- Un mapa nuevo solo necesita `duelo` (la mitad del ancho final), `plats` y `sp`; debe tener piso en x ±200, y 0, que es donde inicia el duelo. Si su arena final no está centrada, lleva `fin` (orillas) y `cara` (dónde empiezan los dos).

**Mazmorra** (`cerrada`; cámara fija con todo el mapa a la vista, `camaraFija`)
- Portales (también cruzan las espadas lanzadas), resortes, elevador, un láser horizontal que se prende por ratos, cajas que se rompen y barriles que explotan en cadena. El dueño quitó la palanca que subía la lava y el láser vertical: no regresarlos.
- La lava y el láser quitan un golpe; después protegen `AMB_INVUL` cuadros. No se pega a través de los muros (`tapado`).
- Lo que mueve (`aparatosPJ`) también lo predice el invitado; lo que daña o se rompe (`pasoAparatos`, `romper`) solo lo decide el anfitrión y viaja al final del estado.
- Los muros y el techo se caen completos al minuto (`e:2`): adelgazarlos dejaba que los lanzados los atravesaran.
- Los bots usan rutas (`hacerNav`, `rutaBot`) que se calculan solas al cambiar de etapa. Si cambias saltos o velocidad, las rutas se ajustan solas si usas `CFG`.

**Molino** (`molino`; abierto y un poco menos ancho que Ruinas; ajustes en `MOL`)
- Cuatro aspas giran con `G.reloj`. Inclinadas, se pisan y te cargan; casi verticales, te avientan sin quitar vida. El techo también se pisa. La torre es sólida y por su puerta se pasa. Todo está en `pisarMolino`, que también predice el invitado.
- El molino nunca se cae: la torre, las aspas y dos andamios (`fijo`) siguen también en el último duelo, a petición del dueño.
- Regla de dibujo: lo que se pisa lleva contorno oscuro y orilla clara; patas, puerta y paisaje van pálidos y sin contorno.
- Los bots usan las mismas rutas que en Mazmorra (`conRutas`), pero no buscan las aspas a propósito.

**Perrito** (`perro`; a petición del dueño, a partir de una imagen de meme; todos los modos)
- Es el único mapa con pisos inclinados: una plataforma con `c` (orilla de arriba) y, si hace falta, `b` (la de abajo). Nunca leas `p.y` directo para saber dónde está el piso: usa `yEn(p,x)` y `bajoDe(p,x)`. La colisión está en `pisarCurva`, que también predice el invitado.
- Porro y mano son sólidos; boca y nariz se suben desde abajo y nunca se caen (`fijo`). El perrito es fondo. Lo que se pisa lleva contorno oscuro de pixel art; lo demás no.
- Versión reducida (última etapa y último duelo), a petición del dueño: el porro desaparece y quedan solo la mano completa, la boca y la nariz. En `plats`, `u` marca lo que se cae ahí y `solo` cómo queda la mano.
- Son tres imágenes guardadas dentro de `index.html`: `perroP` (atrás, con el pelo rellenado donde iba la mano), `manoP` (lo que se pisa) y `soloP` (la mano sin porro, para la última etapa). El juego arranca cuando ya cargaron. Si cambia el dibujo, hay que volver a medir `c` y `b`.
- El porro está alargado a los dos lados de la foto, a petición del dueño: angosto, en Normal 87 % de las muertes eran por agua; así son 50 %, como en Molino. No angostarlo.
- El agua está más abajo que en los demás mapas (`agua`): usa `aguaY()`, no `CFG.AGUA`.
- El Juggernaut lleva aquí sus propios golpes (`jug` en `ARENAS`): así gana 47, 47, 52 y 50 %.
- Los bots usan rutas (`conRutas`). Cada piso donde se pueda quedar alguien debe estar en ellas, o se atoran.
- No se sabe de quién es la foto: antes de vender el juego hay que cambiarla por un dibujo propio.

**Mapas con tema** (`tema` en `ARENAS`; 10, escogidos por el dueño de un catálogo, `catalogo-mapas.html`)
- Azoteas (ductos que suben), Barco pirata (balas de cañón), Tren en marcha (valla), Luna (`grav`), Mina (carrito), Templo (puente de tablas que se rompen), Nevado (hielo y teleférico), Volcán (géiseres), Fábrica (bandas y prensas) y Feria (rueda).
- Regla que pidió el dueño: lo que se pisa se distingue claramente del fondo. Lo sólido lleva contorno oscuro y orilla clara (`pieza`, `MAT`); el fondo va pálido y sin contorno (`TEMAS`: `f` lejos, `e` fijo detrás, `g` lo que se mueve).
- Se escriben en píxeles de arte con `PZ` y `AP` (1 = 4 unidades). Un salto sube 50 y el doble 95.
- Casi todo sale de `G.reloj`: `chorros`, `golpes`, `temaPJ` (también los predice el invitado). Solo avientan; la prensa sí quita un golpe. Las tablas las decide el anfitrión (`temaAnfitrion`) y viajan en `U[14]`. En el último duelo los peligros se apagan (`quietoTema`).
- Plataforma que se mueve: `mov` como función del reloj, con `va` (hasta dónde llega) y `alto`. No las usan las rutas de los bots.
- No encimar dos pisos sólidos: las espadas caen dentro y los bots se atoran. Un escalón va al lado, hasta abajo.
- Entre bots en Caos, las muertes por caída van de 14 % (Luna) a cerca de 50 %, como en el Perrito.

**Modo Caos** (oculto: el dueño lo quitó por confuso; para locuras está Personalizado, que aún puede partir de sus reglas. No regresarlo al menú ni usarlo en la Historia)
- Hasta 8. Cada vida aguanta 4 golpes (tope 7) y empieza con una reliquia al azar. Caen más reliquias cada 20 s y con cada eliminado. Hay golpes múltiples; no hay metas de daño.
- Cada rato pasa un evento para todos (`GIROS` con `cao`, `CAOS_T`, `CAOS_ESPERA`): meteoros, espadas, tornados, cambio de lugares, gigantes, poca gravedad, hielo, velocidad y mega empuje.
- Con tantos poderes, cada quien los suelta con más pausa (`calma`).

**Modos con reglas propias** (sección 5g; `G.juego`: 1 bomba, 2 corona, 3 carrera; el letrero de arriba es `#regla`)
- **Equipos** (`G.eq`, `f.eq`): todo el cuerpo y la ropa de color van del color del equipo, naranja Fuego y azul Hielo (`PIEL`, `colCuerpo`), a petición del dueño, para reconocer a los tuyos. El color propio queda en la barra, el cuadro y el nombre. Un equipo de una sola persona conserva su color. Nadie lastima a los suyos (`rival`). Se escoge quién va con quién en el menú (`OP.eqs`).
- **La bomba** (`G.toque`): a petición del dueño, en PvP y en la Historia nadie pega ni hay espadas, hay una sola vida por jugador y la bomba se pasa tocando. Quien la recibe se queda quieto un instante para que no la regrese de inmediato. En Personalizado también se pasa tocando, pero las vidas se escogen.
- **La corona**: 60 puntos a 1.5 por segundo (`CORONA_V`); un golpe la tumba.
- **Ruleta**: cada 20 s cambia una regla (`GIROS` con `rul`, `ponerGiro`), con aviso 3 s antes. Golpes: 5 por vida, tope 8.
- **Carrera armada**: espada, espadón, lanzador y puño; dos eliminados por arma y se gana con el puño.
- **Gira de mapas** (`giraS`): una vida por ronda, otro mapa cada vez, derrumbe 1.8 veces más rápido (100 s); gana quien junte 5.
- `quienGana()` y `bandos()` deciden el final en todos los modos. El dueño descartó "Infectados": le pareció feo.

Lo que sigue son las reglas con vida en puntos. Hoy solo las usa Personalizado con "La vida es de: Puntos" (`R0` y `REG0`); movimiento, ataques, cubrirse y reliquias valen en todos los modos.

**Básico**
- 100 HP. La espada quita 10, el puño 5. 3 vidas por defecto. Caer al agua cuesta una vida.
- Cada vez que alguien pierde una vida, todos ganan 10 de vida máxima, incluido él (no en Práctica).
- Si esa era su última vida, los demás ganan 20 más (30 en total): `HP_POR_ELIMINADO`.
- La vida máxima nunca pasa de 200 (`HP_TOPE`). Ya en el tope, esas ganancias solo curan a quien esté herido.
- Dos alturas de espada: normal y agachada. El dueño quitó la alta; no regresarla. Arriba solo sirve para el golpe hacia arriba. Dos estocadas a la misma altura chocan y rebotan, así que dos normales de frente siempre chocan.

**Movimiento**
- Velocidad de lado (`CORRER`, `AIRE_VEL`): el dueño la bajó 12 % y luego la subió 5 %.
- Un solo toque da la altura máxima: no hay salto corto ni hay que mantener el botón, a petición del dueño. No regresarlo.
- Salto más alto (`SALTO`, `SALTO2`) y último tirón (`TIRON`): si al doble salto le falta poco para una plataforma fina, te sube solo. El dueño lo pidió porque llegar al hocico del Perrito era muy difícil.
- Correr, doble salto, salto contra la pared, rodar (abajo + saltar), bajar de plataformas finas.
- No hay impulso (doble toque): el dueño pidió quitarlo por completo, con su botón táctil y su opción en Personalizado. No regresarlo.

**Ataques**
- Arriba + atacar sin moverse a los lados: golpe hacia arriba. Con arriba + un lado + mantener atacar sale la bayoneta, no el golpe hacia arriba; lo pidió así el dueño.
- Abajo + atacar en el aire: picada acelerada. Mantener saltar atraviesa plataformas finas.
- Abajo + atacar en el piso: golpe largo y muy lento (`BAJA_INICIO`, `BAJA_FIN`): tarda medio segundo en salir, para que no sea una estocada normal pero mejor. El dueño lo pidió así.
- Avanzar + mantener atacar: carga de bayoneta, a petición del dueño (antes pedía también arriba). Empieza con una estocada y arranca si sigues presionando unos 12 cuadros (`CARGA_ESPERA`); un toque normal no la dispara. 15 % más rápida que antes (`CARGA_VEL`) y sin límite de tiempo; se puede saltar sin cortarla.
- Cubrirse + atacar: lanza la espada en línea recta sin límite. Repetirlo la hace caer.

**Cubrirse**
- Para cualquier golpe de frente, sin importar la altura. La espalda queda descubierta. La guardia gira hacia donde te mueves.
- Gasta energía; si se acaba por un golpe, la guardia se rompe y quedas aturdido.
- Parada perfecta: desarma al atacante. Sin espada, solo sirve la parada perfecta, y roba el arma.
- La pose es la espada cruzada en diagonal, como el bloqueo del Minecraft viejo.

**Adrenalina** (automática, en todos los modos menos Práctica)
- En la última vida, al llegar a 20 de vida o menos: todo el daño que haces se duplica y cubrirse gasta la mitad de energía. Dura hasta morir, aunque ganes vida. `ADREN_HP` y `ADREN_X`.

**Último duelo** (automático cuando empiezan 3 o más y quedan 2; no en Práctica)
- La arena se derrumba hacia el centro (`duelo` en `ARENAS`) y los dos quedan frente a frente. El duelo es solo HUD, arena encogida y apuestas: el dueño pidió que no lleve cámara lenta.
- HUD tipo juego de peleas: barras grandes arriba. Abajo, los eliminados muestran su apuesta sin nombre y en orden al azar. Saltar dos veces abre el modo apostar, cubrirse recorre a los dos y atacar apuesta; ya puesta no se cambia. Una leyenda lo explica en pantalla (`leerFuera`, `hudApostar`). De momento apostar no da nada.
- El anfitrión manda las apuestas ya revueltas: los invitados no saben de quién es cada una.

**Espadas:** siempre 3 en el piso (`ESPADAS`), ni más ni menos. Si falta una, cae otra en menos de un segundo; si sobra, desaparece la más lejana a todos, nunca la recién caída. Se toman pasando por encima.

**Golpes múltiples (un mismo ataque a 2 o más)**
- Lanzada: brocheta (atraviesa, persigue y regresa). Picada: terremoto. Agachado: boliche. Carga: tren, que arrastra y explota.

**Metas de daño:** 50 velocidad, 120 aguante, 200 alcance, 300 cura, 400 fuerza (15 de daño); después, 50 de vida cada 100. Duran toda la partida.

**Reliquias**
- Solo en partidas que empiezan con 4 combatientes o más, contando bots (`RELIQUIA_MIN`).
- Cuando alguien queda eliminado se anuncia una, 6 segundos antes, en un lugar al azar.
- Curan toda la vida, **sin dar vida extra**, y dan un poder. Se acumulan y solo duran la vida actual: al morir se pierden. Que caigan al piso o se conserven es opción de Personalizado (`G.reg.muere`).
- Poderes: gigante, huracán, meteoro, espadas, rayo, láser, imán, tiempo, caos, espadón. Deben hacer voltear a todos.
- Espadón (`tajo`): da una espada enorme que siempre vuelve a la mano. En vez de estocadas da espadazos que barren todo el frente a cualquier altura (+5 de daño); agachado, gira y pega a los dos lados. Cubrirse de frente lo para, y un ataque simultáneo lo choca.
- El aspecto evoluciona con la cantidad: aura y gema, halo, alas, columna de luz.

**Modo Juggernaut** (`jugger`, `G.jug` = su índice, o -1)
- Uno, humano o bot, aparece con reliquias al azar (nuevas en cada vida) y más golpes por vida, según cuántos lo enfrenten: `JUG_GOLPES` y `JUG_RELIQUIAS`. Se escoge en el menú, solo visible en este modo (`OP.jug`; -1 = al azar). No tiene adrenalina ni toma reliquias del piso. Los cazadores usan `RN`.
- Los cazadores son un equipo: no se lastiman entre sí y ganan juntos si lo eliminan. Todo ataque o efecto nuevo debe elegir víctimas con `rival(o,a)`.
- Tras un golpe casi no queda protegido (`JUG_INVUL`), para que atacar en equipo cuente, y sus poderes al atacar descansan (`JUG_PAUSA`).
- **No volver a medir ni balancear al Juggernaut con cada cambio**, hasta que el dueño lo pida explícitamente.
- Meta que pidió el dueño: que entre bots gane el 50 % de las partidas, con 8 puntos de margen, con 2, 3, 4 y 5 combatientes. Se mide con cientos de peleas por caso. Con más rivales pesan más las reliquias que los golpes. Antes, con un balance parecido, a tres personas les resultó invencible.

Raw, Esgrima y Caos están ocultos a petición del dueño (`oculto` en `MODOS`). El código sigue; para regresarlos, quita `oculto` y agrega su línea de ayuda.

**Modo Raw** (oculto)
- Pura esgrima: todos con 100 de vida toda la partida. Sin vida extra, metas de daño, reliquias, adrenalina, fantasmas ni golpes múltiples; la espada lanzada pega a uno y cae.
- Conserva todos los movimientos y ataques, y el último duelo con su HUD y sus apuestas. Se controla con `G.raw`: toda mejora nueva debe respetarlo.

**Modo Esgrima** (oculto)
- Todo lo de Raw (`G.raw` también es verdadero), más `G.esg`: cada vida aguanta 3 golpes (`GOLPES`) y cualquier golpe, de espada o puño, quita uno.
- La guardia se sostiene un segundo menos: unos 2.8 s en vez de 3.8 (`ESG_CUBRIR`). Parar golpes y recargar cuesta lo mismo.
- No hay espadas repartidas ni caen nuevas (`REGE`), y quien muere no deja la suya. Solo queda en el piso la que alguien lanza o pierde por una parada perfecta, para poder recuperarla.
- La vida se guarda como golpes (3, 2, 1) con los ajustes `RE`; el HUD muestra 3 cuadros.

**Modo Personalizado** (se elige en "Escoger modo"; se ajusta con el botón "Personalizar")
- Reglas de la partida (`G.reg`): cuándo aparecen reliquias, qué pasa con ellas al morir, cuáles existen, desde cuántos combatientes, espadas en el mapa y último duelo.
- Ajustes de cada uno de los 8 jugadores, bots incluidos (`f.r`): vidas, vida, daño, empuje, velocidad, salto, aguante, adrenalina, habilidades, ataques, metas y reliquias con las que empieza cada vida. "Aplicar para todos" copia los del jugador elegido.
- Un ataque especial apagado sale como estocada. Las reliquias propias no caen al morir, aunque esté puesto "Caen".
- Se guarda en el navegador (`PERS_CLAVE`) y viaja a los invitados en versión corta (`corto` y `largo`).
- Se puede empezar con las reglas de un modo (`PARTIR`, `partirDe`) y cambiarlas: cómo se gana, vida en puntos o golpes, equipos, ruleta o eventos, reliquias al empezar cada vida, empuje y derrumbe. Lo guardado en las versiones 2 y 3 se convierte solo a la 4.
- Personalizado parte de `R0` y `REG0`; Batalla usa `RN`, Caos `RC` y Esgrima `RE` y `REGE`. Todo ajuste nuevo va en `NUMS`, `SIS` o `REGN`; al cambiar esas listas, sube el número de `PERS_CLAVE`. El código debe leer `f.r` y `G.reg`, no `CFG`, para lo que sea personalizable.

**Fantasmas** (opción del menú, encendida por defecto; no es un modo; bloqueada en Raw y Esgrima)
- Quien pierde todas sus vidas vuela por el mapa como fantasma, con una forma al azar. También los bots. Atacar usa la forma; cubrirse cambia a otra.
- Pared: muro sólido que se mueve 3.5 s; empuja, se puede pisar y sirve para rebotar. Viento: empuja a quien esté enfrente; cubrirse lo resiste. Trampa: picos que quitan 10 y lanzan hacia arriba; 9 s de recarga.
- Molesta en silencio: sin nombre ni forma a la vista de los demás en línea, no recibe golpes y no suma bajas ni daño.
- Con humanos vivos en la misma pantalla, la cámara los sigue a ellos y el fantasma no sale del cuadro. Si no, sigue al fantasma.

**Controles táctiles** (celulares y tabletas; clase `tactil` en `body`)
- Aparecen solos con pantalla táctil y se quitan al usar un teclado. Hacen de Teclado 1: escriben `T_izq`, `T_atq`, etc. en `abajo` y `latch`, así que también sirven en línea.
- Palanca flotante a la izquierda; Atacar, Saltar, Cubrir y Lanzar a la derecha, y pausa arriba. En Práctica salen también Diana y Reliquia.
- Con controles táctiles el HUD va arriba; con el celular de lado, además, se achica y la cámara baja la acción para que no la tape.
- Lo que solo va con teclado lleva la clase `tecl`; lo que solo va en táctil, `sinTecl`.

## Ideas descartadas (no regresarlas sin preguntar)

- Tener que cubrirse a la misma altura del golpe.
- Desarmar al rival cambiando de altura.
- Lastimarse por correr contra una espada quieta.
- Vida extra por reliquia.

## En línea

- Hay dos conexiones con la misma interfaz (`peers`, `onPeers`, `presence`); el resto del juego no distingue cuál usa:
  - **Dentro de claude.ai:** la capacidad `room` de los artefactos (`claude.use('room')`).
  - **En cualquier otra página web (Vercel):** sala directa (`salaDirecta`), sin cuentas. Quien crea la sala comparte un enlace que termina en `#sala-código`. Las computadoras se conectan entre sí por WebRTC; PeerJS (cargado de jsDelivr con versión y huella fijas, solo al crear o entrar) las presenta con su servidor público gratuito.
- En una sala, pausa y fin muestran "Continuar en sala" grande (también es Enter) y "Salir de la sala" en pequeño (`botonesSala`). El anfitrión tiene además "Terminar la pelea" y "Revancha".
- El nombre siempre lo escribe la persona (`pedirNick`): no se guarda ni se rellena solo, y sin nombre no se entra en línea. El dueño lo pidió así.
- Salir de la sala siempre pregunta antes (`preguntarSalir`); el botón grande es "Quedarme". Cerrar la pestaña también pregunta.
- Invitar desde la pausa (`pintarInvita`): copia el enlace de la sala; si no hay sala, la abre con la pelea que ya va.
- Quien entra a media pelea, o con la sala llena, la ve como espectador (`red.yo` = -1, `pintarEspia`) y juega en la siguiente. También quien salió y regresa a la misma pelea (`red.tarde`): su personaje ya es de un bot. El chat avisa su llegada.
- `G.red` = se manda el estado; `compiten()` = hay otra persona jugando. Con puros espectadores, la pausa sí detiene la pelea.
- Chat de la sala (`chatear`, `leerChat`, `decir`): estilo Minecraft, con avisos en amarillo ("ANA salió de la partida", "entró a la sala"). En la pelea flota y cada línea se borra a los 8 s; se abre con T o Enter, o con el botón Chat en táctil. En menú, pausa y fin va en `.sitioChat`. El amigo manda su mensaje en la clave `c`; el anfitrión reparte los últimos en `ch`. Todo texto se pinta con `textContent`.
- Si el anfitrión cierra, los demás ven un aviso (`toast`) y regresan al menú.
- Todos ven quién está en la sala y quién se fue: en los lugares del menú, en la sección En línea, en la pausa y al final. El anfitrión manda la lista en la clave `l` (`publicarSala`); los amigos la leen con `leerLista`.
- Al abrir el archivo suelto (`file://`), la sección se oculta.
- En la sala directa, el estado (`s`) y los botones (`i`) van por un canal rápido que puede perder mensajes; lo demás, por uno seguro. Algunas redes (escuelas, datos móviles) pueden bloquearla; para asegurarlas haría falta un servidor TURN propio.
- Vercel publica solo cada push a `main` de GitHub. La página de claude.ai se actualiza aparte.
- Página de claude.ai: https://claude.ai/artifact/APczRAtTong9VwqooL7XYn. Declara las capacidades `room: {}` y `ui: {claims: "all"}`; consérvalas al actualizarla. Actualiza esa misma página, no crees otra.
- Para jugar juntos en claude.ai, los amigos necesitan cuenta de Claude e invitación por correo. Con el enlace público no entran a la sala.
- El anfitrión calcula la pelea y manda el estado 30 veces por segundo. Los invitados mandan botones y predicen solo a su personaje.
- Límite de 4 KB por mensaje: `empaquetar` recorta efectos y espadas fantasma si hace falta.
- Los modos nuevos viajan en `U[15]` (`estadoModo`, `aplicarModo`); los equipos en `h.e` y la ronda de la gira en `h.gi`.
- En el invitado (`G.cliente`) no se deciden golpes, muertes ni poderes. Todo efecto nuevo debe calcularse en el anfitrión y viajar en el estado o como evento (`ev` / `efecto`).
- Falta probarlo con personas y cuentas reales. La sala directa se probó con tres ventanas en una misma computadora, no entre redes distintas.
- Para vender el juego conviene un servidor propio para presentar y conectar jugadores.

## Pruebas

Necesitan Python, Google Chrome y `pip install playwright`. Se corren una por una, por ejemplo `python pruebas/mecanicas.py`.

- `mecanicas.py`: combate y movimiento; entre paréntesis sale el valor esperado.
- `reliquias.py`: poderes, golpes múltiples y duración de partidas con bots.
- `en_linea.py`: tres jugadores con una sala simulada (`sala_simulada.js`).
- `controles.py`, `combatientes.py`, `practica.py`, `fps.py`.

Imprimen resultados para revisarlos; no marcan aprobado o reprobado. Una línea `ERR` es un error de JavaScript. `mecanicas.py` y `reliquias.py` usan Personalizado, que conserva las reglas de 100 de vida; no se han vuelto a correr desde que existe la Historia. Las capturas quedan en `pruebas/capturas/`.

## Pendientes

- Modos de juego propuestos, sin decidir: boliche, traidor, jefe final, conquista.
- Más niveles y mapas para la Historia.
- Plan de venta platicado: itch.io primero, después portales web y al final Steam.
