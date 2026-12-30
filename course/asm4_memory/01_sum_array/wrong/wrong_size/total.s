        .intel_syntax noprefix
        .globl  total
total:
        xor     eax, eax
        xor     ecx, ecx
.Lnext:
        cmp     rcx, rsi
        jge     .Ldone
        add     rax, [rdi + rcx * 4]
        inc     rcx
        jmp     .Lnext
.Ldone:
        ret
