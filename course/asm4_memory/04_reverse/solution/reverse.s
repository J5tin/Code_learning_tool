        .intel_syntax noprefix
        .globl  reverse
reverse:
        lea     rsi, [rdi + rsi - 1]
.Lnext:
        cmp     rdi, rsi
        jae     .Ldone
        mov     al, [rdi]
        mov     cl, [rsi]
        mov     [rdi], cl
        mov     [rsi], al
        inc     rdi
        dec     rsi
        jmp     .Lnext
.Ldone:
        ret
