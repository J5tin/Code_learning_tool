        .intel_syntax noprefix
        .globl  _start

        .data
poem:   .ascii  "Registers are few,\nso use them well.\n"
        .equ    len, . - poem

        .text
_start:
        mov     rax, 1
        mov     rdi, 1
        lea     rsi, poem[rip]
        mov     rdx, len
        syscall

        mov     rax, 60
        mov     rdi, 7
        syscall
