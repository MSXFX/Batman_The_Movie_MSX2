#!/usr/bin/env python3
# Crea y aplica parches BPS (y mide un IPS) entre la cinta original y la ROM.
# BPS copia bloques del fichero original (SourceCopy), asi el parche no lleva
# el codigo de la cinta dentro; IPS solo puede escribir bytes literales.
# El origen puede ser varios ficheros: se usan uno tras otro (cara A + cara B).
# uso: parche_bps.py crea   parche.bps destino origen1 [origen2...]
#      parche_bps.py aplica parche.bps salida  origen1 [origen2...]
#      parche_bps.py ips    parche.ips destino origen
# Al aplicar, si las caras van en otro orden se prueban todos los ordenes.
import sys, zlib, struct

K = 6

def num(v):
    o = bytearray()
    while True:
        x = v & 0x7f; v >>= 7
        if v == 0:
            o.append(0x80 | x); return o
        o.append(x); v -= 1

def lee(d, p):
    v = 0; s = 1
    while True:
        x = d[p]; p += 1
        v += (x & 0x7f) * s
        if x & 0x80: return v, p
        s <<= 7; v += s

def indice(b):
    t = {}
    for i in range(len(b) - K + 1):
        t.setdefault(b[i:i+K], []).append(i)
    return t

def crea(src, dst):
    o = bytearray(b'BPS1') + num(len(src)) + num(len(dst)) + num(0)
    isrc = indice(src)
    itgt = {}
    lit = bytearray()
    srel = trel = 0
    stat = {'literal': 0, 'origen': 0, 'destino': 0}
    def vacia():
        nonlocal lit
        if lit:
            o.extend(num(((len(lit) - 1) << 2) | 1)); o.extend(lit)
            stat['literal'] += len(lit); lit = bytearray()
    i = 0; n = len(dst)
    while i < n:
        mejor = (0, 0, 0)
        if i + K <= n:
            k = dst[i:i+K]
            for p in isrc.get(k, [])[-64:]:
                l = 0
                while i + l < n and p + l < len(src) and src[p+l] == dst[i+l]: l += 1
                if l > mejor[0] or (l == mejor[0] and p == i): mejor = (l, 0, p)
            for p in itgt.get(k, [])[-64:]:
                l = 0
                while i + l < n and dst[p+l] == dst[i+l]: l += 1
                if l > mejor[0]: mejor = (l, 1, p)
        l, tipo, p = mejor
        if l >= 8:
            vacia()
            if tipo == 0 and p == i:
                o.extend(num(((l - 1) << 2) | 0))
            elif tipo == 0:
                d = p - srel
                o.extend(num(((l - 1) << 2) | 2)); o.extend(num((abs(d) << 1) | (d < 0)))
                srel = p + l
            else:
                d = p - trel
                o.extend(num(((l - 1) << 2) | 3)); o.extend(num((abs(d) << 1) | (d < 0)))
                trel = p + l
            stat['origen' if tipo == 0 else 'destino'] += l
            for j in range(i, min(i + l, n - K + 1)):
                itgt.setdefault(dst[j:j+K], []).append(j)
            i += l
        else:
            lit.append(dst[i])
            if i + K <= n: itgt.setdefault(dst[i:i+K], []).append(i)
            i += 1
    vacia()
    o.extend(struct.pack('<II', zlib.crc32(src), zlib.crc32(dst)))
    o.extend(struct.pack('<I', zlib.crc32(o)))
    return bytes(o), stat

def aplica(src, pa):
    assert pa[:4] == b'BPS1'
    assert zlib.crc32(pa[:-4]) == struct.unpack('<I', pa[-4:])[0], 'CRC del parche'
    assert zlib.crc32(src) == struct.unpack('<I', pa[-12:-8])[0], 'no es el fichero original'
    p = 4
    ss, p = lee(pa, p); ts, p = lee(pa, p); ms, p = lee(pa, p); p += ms
    out = bytearray(); srel = trel = 0
    while p < len(pa) - 12:
        d, p = lee(pa, p); c = d & 3; l = (d >> 2) + 1
        if c == 0: out += src[len(out):len(out)+l]
        elif c == 1: out += pa[p:p+l]; p += l
        else:
            v, p = lee(pa, p); v = -(v >> 1) if v & 1 else v >> 1
            if c == 2:
                srel += v; out += src[srel:srel+l]; srel += l
            else:
                trel += v
                for _ in range(l): out.append(out[trel]); trel += 1
    assert len(out) == ts and zlib.crc32(out) == struct.unpack('<I', pa[-8:-4])[0], 'CRC de la salida'
    return bytes(out)

def ips(src, dst):
    o = bytearray(b'PATCH'); i = 0; n = len(dst)
    while i < n:
        if i < len(src) and src[i] == dst[i]: i += 1; continue
        j = i
        while j < n and j - i < 0xffff and not (j < len(src) and src[j] == dst[j] and j+1 < len(src) and src[j+1] == dst[j+1]): j += 1
        if i == 0x454f46: i -= 1
        o += i.to_bytes(3, 'big') + (j - i).to_bytes(2, 'big') + dst[i:j]; i = j
    o += b'EOF'
    if n < len(src): o += n.to_bytes(3, 'big')
    return bytes(o)

def junta(nombres):
    return b''.join(open(n, 'rb').read() for n in nombres)

if __name__ == '__main__':
    import itertools
    op, pa, dst, src = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    if op == 'crea':
        a = junta(src); b = open(dst, 'rb').read()
        r, st = crea(a, b); open(pa, 'wb').write(r)
        print(len(r), 'bytes', st)
        assert aplica(a, r) == b; print('comprobado: aplicado da el destino exacto')
    elif op == 'aplica':
        r = open(pa, 'rb').read(); crc = struct.unpack('<I', r[-12:-8])[0]
        for orden in itertools.permutations(src):
            a = junta(orden)
            if zlib.crc32(a) == crc:
                open(dst, 'wb').write(aplica(a, r)); print('hecho:', dst); break
        else:
            sys.exit('error: estos ficheros no son los originales que pide el parche')
    elif op == 'ips':
        r = ips(junta(src), open(dst, 'rb').read()); open(pa, 'wb').write(r); print(len(r), 'bytes')
