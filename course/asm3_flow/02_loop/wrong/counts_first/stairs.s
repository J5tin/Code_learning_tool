        .intel_syntax noprefix
        .globl  blocks
blocks:
        xor     eax, eax        # the total so far
.Lnext:
        cmp     rdi, 0
        jle     .Ldone
        dec     rdi
        add     rax, rdi
        jmp     .Lnext
.Ldone:
        ret
