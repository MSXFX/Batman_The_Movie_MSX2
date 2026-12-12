; Menu nuevo de Batman The Movie MSX2 v91 (sobre el parche de joystick).
; START GAME / DEFINE KEYS / MUSIC IN GAME ON-OFF. Arriba/abajo y disparo con
; el joystick 1 o con cursores y espacio. La opcion elegida sale en amarillo.
; El codigo va en el bloque del motor (RAM #63a0-#edff = ROM + #6fb4), que el
; juego recarga de la ROM antes de cada menu: el hueco a ceros #ec63-#edff
; solo lo pisan las fases como bufer, nunca mientras corre el menu.

PRINTN  equ #6072       ; imprime B cadenas desde HL (pos.lo, pos.hi, texto, 0)
PRINT   equ #6078       ; imprime una cadena con posicion
PRINTC  equ #6080       ; sigue imprimiendo en la posicion actual
SHOW    equ #5f6f
ATTRACT equ #ebaf       ; sin pulsar nada: records y portada
START   equ #eb63       ; empezar partida
DEFKEYS equ #65bc       ; definir teclas (al acabar vuelve al menu)
JOY     equ #094f       ; joystick 1 -> A: b3 arriba, b2 abajo, b4 disparo
MUSIC   equ #f41d       ; 1 = musica puesta
MUSON   equ #f75c       ; A = melodia
MUSOFF  equ #f74d
KEYS    equ #611d       ; teclas en uso (5 pares fila/mascara)
DEFTAB  equ #6127       ; teclas por defecto o definidas
; Geometria. El bufer del menu tiene 8 filas de 16 lineas: la fila r sale en
; la linea 16*r+8 y una posicion con d=#f8 (en vez de #f0) baja 8 lineas.
; La columna c empieza en x = 8*c+9; el titulo (10 columnas) va en la 10.
TROW    equ 3           ; fila del titulo BATMAN (y = 56)
Y0      equ 96          ; linea de la primera opcion (cada 16)
COL1    equ 10          ; START GAME, centrada con el titulo
COL2    equ 9           ; DEFINE KEYS
COL3    equ 6           ; MUSIC IN GAME  OFF
        macro POS col,y
        db ((y-8)/16)*32 + col, #f0 + (((y-8)/8)&1)*8
        endm
; ON/OFF en pantalla: direccion Spectrum de la linea y, columna + 1
MY      equ Y0 + 32
MCOL    equ COL3 + 15 + 1
LIVE    equ #4000 + (MY/64)*#800 + ((MY/8)&7)*32 + MCOL
GARB    equ (MY/64)*#800 + (((MY/8)&7)*32 + MCOL)*8
YELLOW  equ #ee         ; color 14 de la paleta
WHITE   equ #22         ; color 2

; --- en el menu viejo: tras borrar la puntuacion, saltar al nuevo ---
        output "menu_6581.bin"
        org #6581
        jp NEWMENU

        outend
        output "menu_ec63.bin"
        org #ec63
NEWMENU:
        ld hl,STRS
        ld b,3
        call PRINTN             ; las tres lineas (la tercera sin ON/OFF)
        call PRV
        call TITLE2
        call SHOW
        xor a
        ld (SEL),a
        dec a
        ld (PREV),a             ; lo que ya este pulsado no cuenta
REDRAW: call PAINT
TOUT:   ld hl,#fd12             ; mismo tiempo de espera que el original
LOOP:   ei
        halt
        push hl
        call READ
        ld hl,PREV
        ld c,(hl)
        ld (hl),a
        ld b,a
        ld a,c
        cpl
        and b                   ; recien pulsado
        pop hl
        jr nz,PRESS
        inc hl
        ld a,h
        or l
        jr nz,LOOP
        jp ATTRACT

PRESS:  ld c,a
        ld hl,SEL
        ld a,(hl)
        bit 0,c
        jr z,.n1
        or a
        jr z,TOUT
        dec (hl)
        jr REDRAW
.n1:    bit 1,c
        jr z,.n2
        cp 2
        jr z,TOUT
        inc (hl)
        jr REDRAW
.n2:    or a
        jr nz,.d1
        ld hl,DEFTAB            ; START GAME
        ld de,KEYS
        ld bc,10
        ldir
        jp START
.d1:    dec a
        jp z,DEFKEYS            ; DEFINE KEYS
        ld a,(MUSIC)            ; MUSIC IN GAME
        xor 1
        ld (MUSIC),a
        ld a,6
        jr z,.off
        call MUSON
        jr .pm
.off:   call MUSOFF
.pm:    call PRSCR
        jr REDRAW

; A: b0 arriba, b1 abajo, b2 disparo (joystick 1, cursores, espacio)
READ:   call JOY
        ld c,a
        ld a,#f8
        rst 8                   ; fila 8 del teclado
        cpl
        ld b,a
        xor a
        bit 3,c
        jr nz,.u
        bit 5,b
        jr z,.nu
.u:     or 1
.nu:    bit 2,c
        jr nz,.d
        bit 6,b
        jr z,.nd
.d:     or 2
.nd:    bit 4,c
        jr nz,.f
        bit 0,b
        ret z
.f:     or 4
        ret

; Las posiciones #f0xx van al bufer que SHOW pasa a pantalla; para cambiar
; ON/OFF con el menu ya visible se escribe en la pantalla (columna + 1).
; La capa MSX2 escribe con el R#14 que encuentra: para la linea MY (>= 128)
; hace falta R#14 = 1. Deja ademas los glifos en crudo donde iria el patron
; de Screen 2 (GARB + #4000 con ese R#14, zona vacia bajo el menu): se borran.
; Despues PAINT vuelve a dejar R#14 = 0 (repinta de abajo arriba).
PRSCR:  di
        ld a,MY >> 7
        out (#99),a
        ld a,#8e
        out (#99),a
        ei
        ld de,LIVE
        ld (#5e3b),de
        call PRV
        ld b,24
        di
        ld a,MY >> 7
        out (#99),a
        ld a,#8e
        out (#99),a             ; la capa deja R#14 = 6 (su pagina de letras)
        ld a,GARB & #ff
        out (#99),a
        ld a,(GARB >> 8) + #40
        out (#99),a             ; escribir en GARB (con el mismo R#14)
        ld a,#11                ; fondo
.cl:    out (#98),a
        djnz .cl
        ei
        ret
PRV:    ld hl,SOFF
        ld a,(MUSIC)
        or a
        jr z,.p
        ld hl,SON
.p:     jp PRINTC

; El titulo lo dibuja #eb4a (color al azar + 16 lineas desde #ea1e) en la
; posicion que lleva en #eb59 (fila 1, columna 10); se baja a la fila TROW
; y se deja como estaba, porque los records usan la misma rutina.
TITLE2: ld a,TROW*32 + 10
        ld (#eb59),a
        call #eb4a
        ld a,#2a
        ld (#eb59),a
        ret

; Repinta las tres opciones en la VRAM (Screen 5, pagina 0): cada pixel que
; no sea fondo (color 1) pasa a amarillo en la elegida y a blanco en las demas.
PAINT:  ld c,2                  ; de abajo arriba: acaba con R#14 = 0
        ld d,Y0+32
.ln:    ld a,(SEL)
        cp c
        ld e,YELLOW
        jr z,.c1
        ld e,WHITE
.c1:    push bc
        ld b,8
.row:   push bc
        ld h,d
        ld l,0
        srl h
        rr l                    ; HL = y * 128
        ld b,128
.byte:  di
        ld a,h
        rlca
        rlca
        and 3
        out (#99),a
        ld a,#8e
        out (#99),a             ; R#14 = bits 14-15 de la direccion
        ld a,l
        out (#99),a
        ld a,h
        and #3f
        out (#99),a             ; leer
        ex (sp),hl
        ex (sp),hl
        in a,(#98)
        ld c,a
        and #f0
        cp #10
        jr z,.k1
        ld a,e
        xor c
        and #f0
        xor c
        ld c,a
.k1:    ld a,c
        and #0f
        dec a
        jr z,.k2
        ld a,e
        xor c
        and #0f
        xor c
        ld c,a
.k2:    ld a,l
        out (#99),a
        ld a,h
        and #3f
        or #40
        out (#99),a             ; escribir
        ld a,c
        out (#98),a
        ei
        inc hl
        djnz .byte
        pop bc
        inc d
        djnz .row
        pop bc
        ld a,d
        sub 24
        ld d,a
        dec c
        jp p,.ln
        ret

STRS:   POS COL1,Y0
        db "START@GAME",0
        POS COL2,Y0+16
        db "DEFINE@KEYS",0
        POS COL3,Y0+32
        db "MUSIC@IN@GAME@@",0
SON:    db "ON@",0
SOFF:   db "OFF",0
SEL:    db 0
PREV:   db 0
ENDB:
        assert ENDB <= #ee00
        outend
