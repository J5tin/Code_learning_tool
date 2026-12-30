        .intel_syntax noprefix
        .globl  blocks
blocks:
        xor     eax, eax        # the total so far
.Lnext:
        cmp     rdi, 0
        je      .Ldone
        cmp     rax, -1000
        jl      .Ldone
        add     rax, rdi
        dec     rdi
        jmp     .Lnext
.Ldone:
        ret
