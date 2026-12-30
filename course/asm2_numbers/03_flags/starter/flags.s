        .intel_syntax noprefix
        .globl  less, below, above, zero, after_sub
less:
        mov     rcx, -1
        cmp     rcx, 1
        setl    al
        movzx   eax, al
        ret
below:
        mov     rcx, -1
        cmp     rcx, 1
        setb    al
        movzx   eax, al
        ret
above:
        mov     rcx, 5
        cmp     rcx, 5
        seta    al
        movzx   eax, al
        ret
zero:
        mov     rcx, 8
        test    rcx, rcx
        sete    al
        movzx   eax, al
        ret
after_sub:
        mov     rcx, 8
        sub     rcx, 8
        sete    al
        movzx   eax, al
        ret
