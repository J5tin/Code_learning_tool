        .intel_syntax noprefix
        .globl  length_of
length_of:
        xor     eax, eax
.Lnext:
        cmp     byte ptr [rdi + rax], 0
        je      .Ldone
        inc     rax
        jmp     .Lnext
.Ldone:
        inc     rax
        ret
