        .intel_syntax noprefix
        .globl  is_on, toggle
is_on:
        mov     rcx, rsi
        mov     rax, rdi
        shr     rax, cl
        and     rax, 1
        ret

toggle:
        mov     rcx, rsi
        mov     rax, 1
        shl     rax, cl
        or      rax, rdi
        ret
