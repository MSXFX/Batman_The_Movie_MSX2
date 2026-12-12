#!/usr/bin/env python3
# Parche de joystick para batman_v91.rom (SHA-1 5169ba37...).
# - Toda espera de "pulsa una tecla" (portada, menu, rotulo LEVEL, tras perder
#   una vida, tabla de records) acepta tambien el disparo del joystick 1.
# - En el menu, el disparo elige "3 JOYSTICK".
# - Al empezar fase y tras perder una vida, la espera pide soltar antes de
#   pulsar, para que el disparo que se tenia pulsado no se salte el rotulo.
# Todo el codigo nuevo va en la pagina 0, residente en todas las fases
# (RAM = ROM - 0xbf00), sobre dos envoltorios a los que nada llama:
# 0x0abd (12 bytes) y 0x0ada (8 bytes).
# uso: parche_joystick.py entrada.rom salida.rom [salida.ips]
import sys, hashlib

ORIG_SHA1 = '5169ba37a11db505208e5da4f7b266c9cfe80e14'

def p0(ram): return ram + 0xbf00          # pagina 0 en la ROM

# 0x0ac9: bucle original de filas 0-8 sin cambios; su "ret" final (0x0ad9)
# pasa a mirar el disparo con la rutina de joystick del juego (0x094f).
fire = bytes([
    0xd5,              # 0ad9 push de
    0xcd, 0x4f, 0x09,  # 0ada call #094f   ; joystick 1, disparo en bit 4
    0xd1,              # 0add pop de
    0xe6, 0x10,        # 0ade and #10      ; NZ si disparo
    0xc9,              # 0ae0 ret
])
# 0x0abd: sustituye a call #0dd5 del menu (fila 0 >> 1).
menu = bytes([
    0xcd, 0xd9, 0x0a,  # 0abd call #0ad9   ; disparo?
    0xca, 0xd5, 0x0d,  # 0ac0 jp z,#0dd5   ; no: lectura original
    0x3e, 0x7b,        # 0ac3 ld a,#7b     ; si: como si se pulsara "3"
    0xc9,              # 0ac5 ret
])

# (offset en ROM, bytes originales, bytes nuevos)
PATCHES = [
    (p0(0x0abd), bytes.fromhex('f3c5d5e5cdc90ae1d1'), menu),
    (p0(0x0ad9), bytes.fromhex('c9e5c5cde20ac1e1'), fire),
    (0xd546, bytes.fromhex('cdd50d'), bytes.fromhex('cdbd0a')),   # RAM 0x6592, menu
] + [(o, bytes.fromhex('cd0a60'), bytes.fromhex('cd0060'))        # call #600a -> #6000
     for o in (0x13d60, 0x1b763, 0x1f462, 0x24b48)]

def ips():
    o = bytearray(b'PATCH')
    for off, _, new in PATCHES:
        o += off.to_bytes(3, 'big') + len(new).to_bytes(2, 'big') + new
    return bytes(o + b'EOF')

if __name__ == '__main__':
    src = open(sys.argv[1], 'rb').read()
    if hashlib.sha1(src).hexdigest() != ORIG_SHA1:
        sys.exit('error: no es batman_v91.rom original')
    d = bytearray(src)
    for off, old, new in PATCHES:
        assert len(old) == len(new) and d[off:off + len(old)] == old, hex(off)
        d[off:off + len(new)] = new
    open(sys.argv[2], 'wb').write(d)
    print(sys.argv[2], hashlib.sha1(d).hexdigest())
    if len(sys.argv) > 3:
        open(sys.argv[3], 'wb').write(ips()); print(sys.argv[3])
