.text
.globl _start

_start:
    la a0, A
    la a1, B
    la a2, C
    la a3, D
    la a4, E
    la a5, F
    la a6, G
    la a7, H
    li t1, 128

.loop:
    ld t0, 0(a0)
    ld t0, 0(a1)
    ld t0, 0(a2)
    ld t0, 0(a3)
    ld t0, 0(a4)
    ld t0, 0(a5)
    ld t0, 0(a6)
    ld t0, 0(a7)
    addi t1, t1, -1
    bnez t1, .loop

exit:
    li a0, 0
    li a7, 93
    ecall

.bss
.balign 4096

A:
    .space 16
C:
    .space 16
E:
    .space 16
G:
    .space 16
H:
    .space 4096 - 64
B:
    .space 4096 + 16
D:
    .space 8192 + 16
F:
    .space 16
