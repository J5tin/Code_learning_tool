        .intel_syntax noprefix
        .globl  larger
larger:
        mov     rax, rdi
        cmp     rdi, rsi
        jge     .Ldone
        mov     rax, rsi
.Ldone:
        ret
