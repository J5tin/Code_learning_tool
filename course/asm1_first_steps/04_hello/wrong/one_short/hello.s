        .intel_syntax noprefix
        .globl  _start

        .data
msg:    .ascii  "Hello from assembly!\n"
        .equ    len, . - msg

        .text
_start:
        mov     rax, 1
        mov     rdi, 1
        lea     rsi, msg[rip]
        mov     rdx, len - 1
        syscall

        mov     rax, 60
        mov     rdi, 0
        syscall
