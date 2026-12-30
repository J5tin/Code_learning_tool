        .intel_syntax noprefix
        .globl  _start
_start:
        mov     rdi, 9
        mov     rsi, 12
        # your sums go here

        mov     rax, 60
        syscall
