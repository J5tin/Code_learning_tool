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
        mov     eax, 1
        shl     eax, cl
        xor     rax, rdi
        ret
