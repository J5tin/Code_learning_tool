        .intel_syntax noprefix
        .globl  is_on, toggle
is_on:
        mov     rax, rdi
        ret

toggle:
        mov     rax, rdi
        ret
