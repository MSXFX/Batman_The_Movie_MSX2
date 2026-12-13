# Batman The Movie MSX2 — parche v91

Parche que convierte la cinta MSX1 original de *Batman The Movie* (Ocean, 1989) en una
**MegaROM de 512 KB para MSX2**, con gráficos nuevos en Screen 5.

El parche **no incluye el juego**: hacen falta las dos caras de la cinta original, en `.cas` o en `.tsx`.

![Portada y comienzo de las fases 1 a 5](captura_v91.png)

## Qué hace falta

Las **dos caras** de la cinta original: o los dos `.cas` o los dos `.tsx` de esta tabla (nombres
TOSEC). Con otro volcado el parche no se aplica, porque el formato BPS comprueba el CRC32 del
original.

| Fichero | Bytes | SHA-1 | CRC32 |
|---|---:|---|---|
| `Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas` | 126 901 | `497cf8bad95d5d4197420f398bf95712cd13c518` | `b51ff961` |
| `Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas` | 103 901 | `152adff97a93aa1d9e4937d66faf574ef0ba61c9` | `9bf4001d` |
| `BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx` | 127 092 | `69eb5c56cbdc67328e10174283af2046c81020ae` | `ee013b1b` |
| `BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx` | 104 098 | `ea3bd43222544dc45d3b58d925a8cce637e3be4b` | `5bc412c4` |

Hay un parche para cada formato:

| Parche | Se aplica a |
|---|---|
| `batman_v91_cas.bps` | los dos `.cas`, la cara A y detrás la B |
| `batman_v91_tsx.bps` | los dos `.tsx`, la cara A y detrás la B |

Para jugar solo con joystick hay parches aparte: ver [Extra: jugar solo con joystick](#extra-jugar-solo-con-joystick-de-fransx).

## Cómo aplicarlo

### Con PatchFX

[PatchFX](https://github.com/MSXFX/PatchFX), del mismo GitHub (macOS y Windows), admite
varios ficheros de origen y los junta él mismo: no hace falta unir las caras antes. Se le dan
el `.bps` y las dos caras, **la A y detrás la B**.

En la versión de línea de órdenes (`patchfx` en macOS, `patchfx-cli.exe` en Windows):

```sh
patchfx apply batman_v91_cas.bps "Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas" "Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas" -o batman_v91.rom
patchfx apply batman_v91_tsx.bps "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" -o batman_v91.rom
```

Basta con la línea del formato que se tenga. `patchfx check` con los mismos ficheros dice si
son los que espera el parche. En la versión con ventana se añaden las dos caras en ese orden.

### Con el script incluido

Hace falta Python 3; no hay que instalar nada más. Se le pasan las dos caras y el script las
junta. Da igual el orden.

```sh
python3 parche_bps.py aplica batman_v91_cas.bps batman_v91.rom "Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas" "Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas"
```

Con los `.tsx`:

```sh
python3 parche_bps.py aplica batman_v91_tsx.bps batman_v91.rom "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx"
```

En Windows suele ser `python` o `py` en vez de `python3`. Si las caras no son las de la tabla,
el script lo dice y no genera nada.

### Con Flips, beat o Rom Patcher JS

Estos programas solo admiten un fichero de origen, así que primero hay que juntar las dos caras
en uno, **la A y detrás la B**. Las órdenes se escriben en la carpeta donde están las caras.

**Windows** (en la consola, `cmd`):

```
copy /b "Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas" + "Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas" batman_AB.cas
copy /b "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" + "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" batman_AB.tsx
```

**macOS / Linux** (en el terminal):

```sh
cat "Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas" "Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas" > batman_AB.cas
cat "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" > batman_AB.tsx
```

Basta con hacer la línea del formato que se tenga. Después:

- **Rom Patcher JS** (en el navegador): en *ROM file* elegir `batman_AB.cas` (o `.tsx`), en
  *Patch file* el `.bps` del mismo formato, y pulsar *Apply patch*.
- **Flips**: *Apply Patch*, elegir el `.bps`, luego `batman_AB.cas` (o `.tsx`) y guardar la
  salida como `batman_v91.rom`.

| Fichero juntado | Parche |
|---|---|
| `batman_AB.cas` | `batman_v91_cas.bps` |
| `batman_AB.tsx` | `batman_v91_tsx.bps` |

Si el programa dice que el CRC no coincide, las caras no son las de la tabla o se han juntado
en orden B, A.

El fichero juntado debe tener estos datos:

| Juntado | Bytes | SHA-1 | CRC32 |
|---|---:|---|---|
| `.cas` A + B | 230 802 | `1a5adf0edb461ff244dcf05aebe569a5de72ca30` | `635f97db` |
| `.tsx` A + B | 231 190 | `724b238e83411c1919911dd36508734eaa96d4ed` | `6d1264a5` |

### La ROM que sale

Debe ser esta, con los dos parches:

| | |
|---|---|
| Fichero | `batman_v91.rom` (524 288 bytes) |
| SHA-1 | `5169ba37a11db505208e5da4f7b266c9cfe80e14` |
| CRC32 | `f722287c` |
| SHA-256 | `52388655a2017bc769ee7133e551e9155be82e48fa7a58fa3b4e1aad24684364` |

### Por qué BPS y no IPS

La ROM no se parece byte a byte a la cinta, porque el código del juego va en otras posiciones.
Un IPS solo puede escribir bytes, así que ocuparía más de 500 KB con todo el juego dentro. El
BPS copia esos trozos de la cinta de quien lo aplica: ocupa 101 KB y solo lleva lo nuevo.

## Extra: jugar solo con joystick (de FranSX)

**FranSX** ([FranSX74](https://github.com/FranSX74)) ha hecho estos parches para poder jugar
sin teclado, por ejemplo en una MiSTer o en una Steam Deck. Los ha probado en openMSX y en
MiSTer FPGA (core MSX). Gracias, FranSX.

Hay dos versiones. Las dos son opcionales y se aplican a las mismas caras que el parche normal,
**en lugar de** `batman_v91_cas.bps` / `batman_v91_tsx.bps` (no encima):

| Parche | Qué lleva |
|---|---|
| `joystick/batman_v91_joy_cas.bps` / `_tsx.bps` | Solo joystick |
| `joystick/batman_v91_menu_cas.bps` / `_tsx.bps` | Joystick y menú nuevo |

**Solo joystick:**

- El disparo del joystick 1 (A o B) vale en todas las esperas: portada, menú, rótulo LEVEL,
  tras perder una vida y tabla de récords.
- En el menú, el disparo elige *3 JOYSTICK*.
- Al empezar fase y tras perder una vida hay que soltar y volver a pulsar, para que el disparo
  que se tenía pulsado no se salte el rótulo.
- El teclado funciona como antes.

**Joystick y menú nuevo:** lo mismo, y además cambia el menú de números por uno que se maneja
con arriba, abajo y disparo (joystick 1, o cursores y espacio):

- *START GAME*, *DEFINE KEYS* y *MUSIC IN GAME* (el disparo cambia entre ON y OFF). La opción
  elegida sale en amarillo.
- Por defecto se juega con joystick o cursores, y espacio dispara. *DEFINE KEYS* sirve para
  usar otras teclas, que se conservan entre partidas.
- Si no se pulsa nada, pasa a los récords y la portada como antes.
- En este menú no está el truco de energía infinita. El de pasar de fase sí funciona.

![Menú nuevo](joystick/captura_menu_joystick.png)

Se aplican igual que el parche normal (PatchFX, el script, o Flips / Rom Patcher JS con las
caras juntadas). Por ejemplo:

```sh
python3 parche_bps.py aplica joystick/batman_v91_joy_cas.bps batman_v91_joy.rom "Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas" "Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas"
python3 parche_bps.py aplica joystick/batman_v91_menu_tsx.bps batman_v91_menu.rom "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx"
```

| ROM que sale | SHA-1 | SHA-256 |
|---|---|---|
| `batman_v91_joy.rom` | `5c4d022d3489e4a8a976b23a5952784c06ff2fe8` | `7b6b3ef6cdb09abeaf9b234f1a551d1326ccc12ba3c2c38b200648f4378848ef` |
| `batman_v91_menu.rom` | `b497567dc1c5c402c827fdc5f28dff27681cc601` | `066fac6ecbd38ad1f8c26eb0e467bb92765ffc6eb4aac193b1aac50a7b42c11b` |

Quien ya tenga `batman_v91.rom` puede usar los IPS originales de FranSX, que van encima de esa
ROM: `joystick/batman_v91_joy.ips` sobre `batman_v91.rom` y después
`joystick/batman_v91_menu.ips` sobre la ROM que sale. También hay scripts que los aplican y
comprueban la ROM:

```sh
python3 joystick/parche_joystick.py batman_v91.rom batman_v91_joy.rom
python3 joystick/parche_menu.py batman_v91_joy.rom batman_v91_menu.rom
```

El código del menú está en `joystick/menu.asm` (sjasmplus). Estos parches son para la v91: con
otra versión del juego habrá que rehacerlos.

## La ROM

- **MegaROM con mapper Konami SCC**, de 512 KB. El SCC solo se usa como mapper y el sonido
  es el PSG original del juego. En emuladores, elegir el mapper *Konami SCC* si no lo
  detectan solos.
- Necesita **MSX2 con 128 KB de VRAM**, porque usa las cuatro páginas de Screen 5.
- Probada en openMSX (Panasonic FS-A1ST). Versiones anteriores se probaron también en
  blueMSX y en MSX real; la v91 todavía no.

## Novedades frente a la cinta MSX1

- **Gráficos MSX2 en Screen 5** (16 colores por píxel) en las cinco fases:
  - los fondos, figuras, marco y marcador redibujados;
  - el mapa completo de la catedral (fase 5);
  - la pantalla de carga y el menú.

  El juego se sigue dibujando en su pantalla de MSX1, y una capa nueva lo pasa a Screen 5
  con comandos del VDP. La lógica del juego es la original.
- **Doble búfer** en el área de juego: sin parpadeos al mover las figuras.
- **Velocidad**: en las fases de plataformas (1 y 5) el juego iba más lento que el original
  al hacer scroll. Ahora:
  - sobra trabajo de la versión de cinta que ya no se hace;
  - un limitador deja la velocidad como la del original y casi constante, a 50 y a 60 Hz.
- **Suelo que se rompe** de la catedral: al hundirse se ve el fondo nuevo.
- **Rótulos** (LEVEL n) con la fuente del juego, en amarillo. Las letras del menú cambian de
  color al azar, como en el original.
- **Caras de Batman y del Joker** del marcador redibujadas. Al perder una vida, la pantalla
  pasa a negro sin enseñar restos.
- **Fase 3 (puzle)**: los números de pista salen en el color de los rótulos.
- **Final del juego**: al llegar arriba de la catedral sale el mensaje del final. Con disparo
  se vuelve a la fase 1 conservando la puntuación.
- **Música** del Spectrum 128 (la del fichero AY original) por el PSG del MSX, en la portada,
  el menú y las cinco fases, al ritmo del Spectrum 128 (la de la fase 4, a un tercio de la
  velocidad del fichero AY, como en el juego). **Empieza apagada**: se enciende y se apaga con
  la tecla **M** en el menú, y también jugando. La línea de abajo del menú dice si está puesta; al
  pulsar M cambia solo esa línea.

  ![Menú con la opción de la música](captura_menu_v91.png)
- **Efectos de sonido**:
  - Con la música puesta, los efectos del chip de sonido del Spectrum 128 (disparo, vapor,
    granadas, el Joker en el ácido...). Sin ella, los sonidos de la cinta MSX.
  - Las granadas de las fases 1 y 5 suenan al lanzarlas y al explotar, con y sin música. En la
    cinta no tenían sonido.
  - Sonidos de la versión Spectrum que la cinta MSX no tenía: la batcuerda al alargarse y
    recogerse, las gotas al caer (fases 1 y 5) y el motor del batmóvil (fase 2). Las hélices
    del helicóptero (fase 4) suenan como en la cinta.
- **Carga** desde la ROM, sin las esperas de la cinta.
- **Trucos**: hay uno para pasar de fase y otro de energía infinita.

## Créditos

- Juego original: *Batman The Movie*, © 1989 Ocean Software. Música: Matthew Cannon.
- Gráficos MSX2: Guantxip.
- Port: FX, con ayuda de Claude (Anthropic).
- Parches de joystick y menú nuevo: FranSX.
