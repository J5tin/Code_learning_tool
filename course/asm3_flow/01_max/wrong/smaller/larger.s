        .intel_syntax noprefix
        .globl  larger
larger:
        mov     rax, rdi
        cmp     rdi, rsi
        jle     .Ldone
        mov     rax, rsi
.Ldone:
        ret
