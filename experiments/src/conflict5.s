.text
.globl _start

_start:
    la a0, A
    la a1, B
    la a2, C
    la a3, D
    la a4, E
    li t1, 128

.loop:
    ld t0, 0(a0)
    ld t0, 0(a1)
    ld t0, 0(a2)
    ld t0, 0(a3)
    ld t0, 0(a4)
    addi t1, t1, -1
    bnez t1, .loop

exit:
    li a0, 0
    li a7, 93
    ecall

.bss
.balign 4096

A:
    .space 4096
B:
    .space 4096
C:
    .space 4096
D:
    .space 4096
E:
    .space 4096
