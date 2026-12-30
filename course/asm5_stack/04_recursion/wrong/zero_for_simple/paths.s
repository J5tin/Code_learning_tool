        .intel_syntax noprefix
        .globl  fact
fact:
        cmp     rdi, 1
        jle     .Lsimple
        push    rdi
        dec     rdi
        call    fact
        pop     rdi
        imul    rax, rdi
        ret
.Lsimple:
        xor     eax, eax
        ret
