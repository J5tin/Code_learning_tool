        .intel_syntax noprefix
        .globl  larger
larger:
        mov     rax, rdi
        cmp     rdi, rsi
        jae     .Ldone
        mov     rax, rsi
.Ldone:
        ret
