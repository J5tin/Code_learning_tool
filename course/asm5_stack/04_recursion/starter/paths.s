        .intel_syntax noprefix
        .globl  fact
fact:
        dec     rdi
        call    fact
        imul    rax, rdi
        ret
