#!/usr/bin/env python3
# Menu nuevo para batman_v91_joy.rom (salida de parche_joystick.py):
# START GAME / DEFINE KEYS / MUSIC IN GAME ON-OFF, con arriba/abajo y disparo
# (joystick 1 o cursores y espacio); la opcion elegida en amarillo.
# Las teclas por defecto pasan a ser cursores y espacio; el joystick 1 vale
# siempre a la vez (el juego ya junta las dos lecturas en #603e).
# El codigo sale de menu.asm (sjasmplus menu.asm -> menu_6581.bin, menu_ec63.bin).
# uso: parche_menu.py batman_v91_joy.rom salida.rom [salida.ips]
import sys, os, hashlib

JOY_SHA1 = '5c4d022d3489e4a8a976b23a5952784c06ff2fe8'
AQUI = os.path.dirname(os.path.abspath(__file__))

def motor(ram): return ram + 0x6fb4     # bloque del motor: RAM #63a0-#edff

def bloque(nombre):
    return open(os.path.join(AQUI, nombre), 'rb').read()

QAOP = bytes.fromhex('f801f440f240f410f420')     # disparo, arriba, abajo, izq., der.
CURSORES = bytes.fromhex('f801f820f840f810f880')
ec63 = bloque('menu_ec63.bin')

# (offset en ROM, bytes originales, bytes nuevos)
PATCHES = [
    (motor(0x6581), bytes.fromhex('060421'), bloque('menu_6581.bin')),
    (motor(0xec63), bytes(len(ec63)), ec63),
    (0xa31d, QAOP, CURSORES),       # RAM #611d, teclas en uso al arrancar
    (0xa327, QAOP, CURSORES),       # RAM #6127, teclas por defecto
]

def ips():
    o = bytearray(b'PATCH')
    for off, _, new in PATCHES:
        o += off.to_bytes(3, 'big') + len(new).to_bytes(2, 'big') + new
    return bytes(o + b'EOF')

if __name__ == '__main__':
    src = open(sys.argv[1], 'rb').read()
    if hashlib.sha1(src).hexdigest() != JOY_SHA1:
        sys.exit('error: no es batman_v91_joy.rom (aplica antes parche_joystick.py)')
    d = bytearray(src)
    for off, old, new in PATCHES:
        assert len(old) == len(new) and d[off:off + len(old)] == old, hex(off)
        d[off:off + len(new)] = new
    open(sys.argv[2], 'wb').write(d)
    print(sys.argv[2], hashlib.sha1(d).hexdigest())
    if len(sys.argv) > 3:
        open(sys.argv[3], 'wb').write(ips()); print(sys.argv[3])
