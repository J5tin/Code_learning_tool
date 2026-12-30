        .intel_syntax noprefix
        .globl  _start
_start:
        mov     rdi, 9
        mov     rsi, 12
        imul    rdi, rsi
        add     rdi, 15
        add     rdi, 4

        mov     rax, 60
        syscall
