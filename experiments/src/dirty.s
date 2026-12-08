.text
.globl _start

_start:
    la a0, A
    la a1, B
    li t1, 101
    li t2, 211
    li t3, 128

.loop:
    sd t1, 0(a0)
    sd t2, 0(a1)
    ld t0, 0(a0)
    bne t0, t1, fail
    ld t0, 0(a1)
    bne t0, t2, fail

    addi t1, t1, 1
    addi t2, t2, 3
    addi t3, t3, -1
    bnez t3, .loop

    addi t1, t1, -1
    addi t2, t2, -3

evict:
    la a2, C
    ld t0, 0(a2)
    la a2, D
    ld t0, 0(a2)

verify:
    ld t0, 0(a0)
    bne t0, t1, fail
    ld t0, 0(a1)
    bne t0, t2, fail

    li a0, 0
    j exit

fail:
    li a0, 42

exit:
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
