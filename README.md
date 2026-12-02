# Batman The Movie MSX2 — parche v80

Parche que convierte la cinta MSX1 original de *Batman The Movie* (Ocean, 1989) en una
**MegaROM de 512 KB para MSX2**, con gráficos nuevos en Screen 5.

El parche **no incluye el juego**: hacen falta las dos caras de la cinta original, en `.cas` o en `.tsx`.

![Recorrido de la v80: menú, LEVEL 1, LEVEL 4, LEVEL 5, final, LEVEL 1](captura_v80.png)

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
| `batman_v80_cas.bps` | los dos `.cas`, la cara A y detrás la B |
| `batman_v80_tsx.bps` | los dos `.tsx`, la cara A y detrás la B |

## Cómo aplicarlo

### Con el script incluido

Hace falta Python 3; no hay que instalar nada más. Se le pasan las dos caras y el script las
junta. Da igual el orden.

```sh
python3 parche_bps.py aplica batman_v80_cas.bps batman_v80.rom "Batman - The Movie (1989)(Ocean Software)(Side A)[RUN'CAS-'].cas" "Batman - The Movie (1989)(Ocean Software)(Side B)[RUN'CAS-'].cas"
```

Con los `.tsx`:

```sh
python3 parche_bps.py aplica batman_v80_tsx.bps batman_v80.rom "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side A)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx" "BatMan The Movie (1989)(Ocean, ERBE)(DoubleJewel)(Side B)(ES)(en)[!][RUN'CAS-'][v0.8.5b].tsx"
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
  salida como `batman_v80.rom`.

| Fichero juntado | Parche |
|---|---|
| `batman_AB.cas` | `batman_v80_cas.bps` |
| `batman_AB.tsx` | `batman_v80_tsx.bps` |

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
| Fichero | `batman_v80.rom` (524 288 bytes) |
| SHA-1 | `8d7379b530faee7be05a195f047010310a260dae` |
| CRC32 | `c47db189` |
| SHA-256 | `aaf788af34c555f0b2b9dc3d43c3c69f954fdc903a2ecfa207b968b77fe0b41c` |

### Por qué BPS y no IPS

La ROM no se parece byte a byte a la cinta, porque el código del juego va en otras posiciones.
Un IPS solo puede escribir bytes, así que ocuparía 526 KB con todo el juego dentro. El BPS
copia esos trozos de la cinta de quien lo aplica: ocupa 78 KB y solo lleva lo nuevo.

## La ROM

- **MegaROM con mapper Konami SCC**, de 512 KB. El SCC solo se usa como mapper y el sonido
  es el PSG original del juego. En emuladores, elegir el mapper *Konami SCC* si no lo
  detectan solos.
- Necesita **MSX2 con 128 KB de VRAM**, porque usa las cuatro páginas de Screen 5.
- Carga desde la ROM, sin las esperas de la cinta.
- Probada en openMSX (Philips NMS 8255 y Panasonic FS-A1ST). Las versiones anteriores se
  probaron también en blueMSX y en MSX real.

## Qué cambia frente a la cinta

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

## Novedades de la v80

- **F+X (pasar de fase)** solo funciona jugando:
  - En la portada, el menú y los rótulos no hace nada. Antes llevaba a la catedral sin marco
    ni marcador.
  - El salto espera a que la fase termine lo que estaba dibujando. Antes podía cortar el
    reloj a medias y el rótulo siguiente salía con el marcador roto.
  - En la fase 5 lleva al mensaje del final.
  - En la fase 3 hay que mantener F+X un segundo, porque allí el juego mira las teclas una
    vez por segundo.

## Créditos

- Juego original: *Batman The Movie*, © 1989 Ocean Software.
- Gráficos MSX2: Guantxip.
- Port: FX, con ayuda de Claude (Anthropic).
