        .intel_syntax noprefix
        .globl  length_of
length_of:
        xor     eax, eax
.Lnext:
        cmp     dword ptr [rdi + rax], 0
        je      .Ldone
        inc     rax
        jmp     .Lnext
.Ldone:
        ret
